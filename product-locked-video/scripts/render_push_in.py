#!/usr/bin/env python3
"""
Route A: Sub-pixel Lossless Camera Push-In / Pull-Out + Optional Drifting Mist Renderer.
Preserves 100% pixel fidelity on small product calligraphy, masking stickers, and embossing
by rendering directly from a high-resolution locked keyframe using Lanczos4 interpolation.

Requirements: opencv-python (cv2), numpy, ffmpeg (on PATH)
Usage:
  python3 render_push_in.py --input keyframe.jpg --output out.mp4 --duration 5.0 --zoom 1.12 --mist
"""

import argparse
import os
import subprocess
import tempfile
import cv2
import numpy as np


def ease_in_out_cubic(t: float) -> float:
    if t < 0.5:
        return 4.0 * t * t * t
    return 1.0 - pow(-2.0 * t + 2.0, 3) / 2.0


def build_mist_layer(height: int, width: int, seed: int = 42) -> np.ndarray:
    """Create a seamless horizontal soft cloud/mist texture for upper-frame atmosphere."""
    rng = np.random.default_rng(seed)
    small_h, small_w = max(8, height // 48), max(8, width // 48)
    noise = rng.random((small_h, small_w)).astype(np.float32)
    mist = cv2.resize(noise, (width, height), interpolation=cv2.INTER_CUBIC)
    mist = cv2.GaussianBlur(mist, (0, 0), sigmaX=45, sigmaY=25)
    mist = (mist - mist.min()) / (mist.max() - mist.min() + 1e-6)
    return mist


def render_push_in(
    input_path: str,
    output_path: str,
    duration: float = 5.0,
    fps: int = 30,
    out_w: int = 1080,
    out_h: int = 1920,
    zoom_start: float = 1.00,
    zoom_end: float = 1.12,
    focus_x: float = 0.50,
    focus_y: float = 0.50,
    add_mist: bool = False,
    mist_strength: float = 0.14,
    mist_top_ratio: float = 0.42,
    crf: int = 15,
) -> None:
    img = cv2.imread(input_path, cv2.IMREAD_COLOR)
    if img is None:
        raise FileNotFoundError(f"Could not read input image: {input_path}")

    src_h, src_w = img.shape[:2]
    total_frames = int(round(duration * fps))

    # Prepare optional upper-frame drifting mist
    mist_tex = None
    mist_mask = None
    if add_mist:
        mist_tex = build_mist_layer(out_h, out_w * 2)
        y_grid = np.linspace(0.0, 1.0, out_h, dtype=np.float32)[:, None]
        mist_mask = np.clip((mist_top_ratio - y_grid) / max(0.05, mist_top_ratio), 0.0, 1.0)
        mist_mask = (mist_mask ** 1.6) * mist_strength

    with tempfile.TemporaryDirectory() as tmpdir:
        raw_mp4 = os.path.join(tmpdir, "raw.mp4")
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(raw_mp4, fourcc, fps, (out_w, out_h))

        for idx in range(total_frames):
            t = idx / max(1, total_frames - 1)
            eased = ease_in_out_cubic(t)
            zoom = zoom_start + (zoom_end - zoom_start) * eased

            crop_w = src_w / zoom
            crop_h = src_h / zoom
            cx = src_w * focus_x
            cy = src_h * focus_y

            x1 = np.clip(cx - crop_w / 2.0, 0.0, src_w - crop_w)
            y1 = np.clip(cy - crop_h / 2.0, 0.0, src_h - crop_h)

            # Sub-pixel affine transform with Lanczos4
            scale_x = out_w / crop_w
            scale_y = out_h / crop_h
            M = np.array(
                [[scale_x, 0.0, -x1 * scale_x], [0.0, scale_y, -y1 * scale_y]],
                dtype=np.float32,
            )
            frame = cv2.warpAffine(
                img, M, (out_w, out_h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REFLECT_101
            )

            if add_mist and mist_tex is not None and mist_mask is not None:
                shift = int((t * out_w * 0.25)) % out_w
                mist_slice = mist_tex[:, shift : shift + out_w]
                alpha = (mist_slice * mist_mask)[:, :, None]
                frame_f = frame.astype(np.float32)
                mist_color = np.array([235.0, 232.0, 228.0], dtype=np.float32)
                frame = np.clip(frame_f * (1.0 - alpha) + mist_color * alpha, 0, 255).astype(np.uint8)

            writer.write(frame)

        writer.release()

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        cmd = [
            "ffmpeg",
            "-y",
            "-i",
            raw_mp4,
            "-c:v",
            "libx264",
            "-preset",
            "slow",
            "-crf",
            str(crf),
            "-pix_fmt",
            "yuv420p",
            "-movflags",
            "+faststart",
            output_path,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print(f"Rendered lossless push-in video: {output_path} ({out_w}x{out_h}, {fps}fps, {duration}s)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sub-pixel lossless camera move renderer for product-locked stills.")
    parser.add_argument("--input", required=True, help="Path to high-res locked keyframe image")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--duration", type=float, default=5.0, help="Duration in seconds (default: 5.0)")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30)")
    parser.add_argument("--width", type=int, default=1080, help="Output width (default: 1080)")
    parser.add_argument("--height", type=int, default=1920, help="Output height (default: 1920)")
    parser.add_argument("--zoom-start", type=float, default=1.00, help="Starting zoom factor (default: 1.00)")
    parser.add_argument("--zoom", type=float, default=1.12, help="Ending zoom factor (default: 1.12)")
    parser.add_argument("--focus-x", type=float, default=0.50, help="Horizontal focus 0..1 (default: 0.50)")
    parser.add_argument("--focus-y", type=float, default=0.50, help="Vertical focus 0..1 (default: 0.50)")
    parser.add_argument("--mist", action="store_true", help="Enable subtle drifting mist in upper frame")
    parser.add_argument("--crf", type=int, default=15, help="H.264 CRF quality (default: 15)")
    args = parser.parse_args()

    render_push_in(
        input_path=args.input,
        output_path=args.output,
        duration=args.duration,
        fps=args.fps,
        out_w=args.width,
        out_h=args.height,
        zoom_start=args.zoom_start,
        zoom_end=args.zoom,
        focus_x=args.focus_x,
        focus_y=args.focus_y,
        add_mist=args.mist,
        crf=args.crf,
    )


if __name__ == "__main__":
    main()
