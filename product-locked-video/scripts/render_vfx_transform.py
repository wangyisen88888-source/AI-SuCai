#!/usr/bin/env python3
"""
Route B: Same-Angle Golden-Halo VFX Transformation + Procedural Cinematic Audio Renderer.
Transitions seamlessly from an aligned start frame to an aligned end frame with a glowing
radial golden halo, floating warm particles, smooth camera micro-push, and optional
synchronized pentatonic chime/riser audio.

Requirements: opencv-python (cv2), numpy, ffmpeg (on PATH)
Usage:
  python3 render_vfx_transform.py --start old.jpg --end new.jpg --output out.mp4 --duration 5.0 --with-audio
"""

import argparse
import math
import os
import subprocess
import tempfile
import wave
import cv2
import numpy as np


def smoothstep(edge0: float, edge1: float, x: float) -> float:
    t = max(0.0, min(1.0, (x - edge0) / max(1e-6, edge1 - edge0)))
    return t * t * (3.0 - 2.0 * t)


def generate_cinematic_audio(wav_path: str, duration: float = 5.0, sample_rate: int = 48000) -> None:
    """Synthesize a clean stereo pentatonic ambient pad, golden transition riser, and warm chime."""
    n = int(round(duration * sample_rate))
    t = np.linspace(0.0, duration, n, endpoint=False, dtype=np.float64)

    # Warm pentatonic drone (D3, A3, D4)
    pad = (
        0.10 * np.sin(2 * np.pi * 146.83 * t)
        + 0.07 * np.sin(2 * np.pi * 220.00 * t)
        + 0.05 * np.sin(2 * np.pi * 293.66 * t)
    ) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.2 * t))

    # Gentle shimmer riser peaking at 45% duration
    peak_t = duration * 0.45
    riser_env = np.exp(-0.5 * ((t - peak_t) / (duration * 0.14)) ** 2)
    riser_freq = 220.0 + 360.0 * np.clip(t / max(0.1, peak_t), 0.0, 1.2)
    riser = 0.12 * riser_env * np.sin(2 * np.pi * np.cumsum(riser_freq) / sample_rate)

    # Pentatonic bronze chime right at transition peak
    chime = np.zeros_like(t)
    notes = [(peak_t, 587.33), (peak_t + 0.12, 659.25), (peak_t + 0.24, 880.00), (peak_t + 0.38, 1174.66)]
    for start_t, freq in notes:
        dt = np.maximum(0.0, t - start_t)
        mask = (t >= start_t).astype(np.float64)
        env = mask * np.exp(-dt * 2.2) * (1.0 - np.exp(-dt * 120.0))
        chime += 0.11 * env * (np.sin(2 * np.pi * freq * dt) + 0.35 * np.sin(2 * np.pi * freq * 2.0 * dt))

    # Global fade in / fade out
    fade_in = np.clip(t / 0.25, 0.0, 1.0)
    fade_out = np.clip((duration - t) / 0.45, 0.0, 1.0)
    mix = (pad + riser + chime) * fade_in * fade_out
    mix = np.tanh(mix * 1.15) * 0.85

    left = np.clip(mix, -1.0, 1.0)
    right = np.clip(np.roll(mix, 48) * 0.98, -1.0, 1.0)
    stereo = np.stack([left, right], axis=1)
    pcm = (stereo * 32767.0).astype(np.int16)

    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sample_rate)
        wf.writeframes(pcm.tobytes())


def render_vfx_transform(
    start_path: str,
    end_path: str,
    output_path: str,
    duration: float = 5.0,
    fps: int = 30,
    out_w: int = 1080,
    out_h: int = 1920,
    center_x: float = 0.50,
    center_y: float = 0.52,
    zoom_end: float = 1.05,
    with_audio: bool = False,
    crf: int = 15,
) -> None:
    img_a = cv2.imread(start_path, cv2.IMREAD_COLOR)
    img_b = cv2.imread(end_path, cv2.IMREAD_COLOR)
    if img_a is None or img_b is None:
        raise FileNotFoundError("Could not read start or end keyframe image.")

    img_a = cv2.resize(img_a, (out_w, out_h), interpolation=cv2.INTER_LANCZOS4)
    img_b = cv2.resize(img_b, (out_w, out_h), interpolation=cv2.INTER_LANCZOS4)

    total_frames = int(round(duration * fps))
    yy, xx = np.mgrid[0:out_h, 0:out_w].astype(np.float32)
    cx, cy = out_w * center_x, out_h * center_y
    dist = np.sqrt(((xx - cx) / out_w) ** 2 + ((yy - cy) / (out_h * 0.72)) ** 2)

    # Pre-generate warm golden floating motes
    rng = np.random.default_rng(7)
    num_particles = 55
    px = rng.uniform(0.15 * out_w, 0.85 * out_w, num_particles)
    py = rng.uniform(0.25 * out_h, 0.85 * out_h, num_particles)
    pr = rng.uniform(2.0, 5.5, num_particles)
    pspeed = rng.uniform(35.0, 95.0, num_particles)
    pphase = rng.uniform(0.0, 2.0 * math.pi, num_particles)

    gold_bgr = np.array([95.0, 205.0, 255.0], dtype=np.float32)

    with tempfile.TemporaryDirectory() as tmpdir:
        raw_mp4 = os.path.join(tmpdir, "raw.mp4")
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        writer = cv2.VideoWriter(raw_mp4, fourcc, fps, (out_w, out_h))

        for idx in range(total_frames):
            t = idx / max(1, total_frames - 1)

            # Radial wipe from doorway center outward between t=0.25 and t=0.68
            wipe_p = smoothstep(0.25, 0.68, t)
            radius = wipe_p * 1.25
            feather = 0.16
            alpha_b = np.clip((radius - dist) / feather, 0.0, 1.0)
            alpha_b = alpha_b * alpha_b * (3.0 - 2.0 * alpha_b)

            # Golden halo ring along the expanding transformation wave
            halo_env = math.sin(math.pi * smoothstep(0.18, 0.76, t))
            ring = np.exp(-((dist - max(0.08, radius - 0.04)) / 0.11) ** 2) * halo_env * 0.65

            blended = img_a.astype(np.float32) * (1.0 - alpha_b[:, :, None]) + img_b.astype(np.float32) * alpha_b[:, :, None]
            blended = blended + gold_bgr[None, None, :] * ring[:, :, None]

            # Warm golden particles rising during peak transformation
            if halo_env > 0.02:
                overlay = np.zeros((out_h, out_w, 3), dtype=np.float32)
                for p in range(num_particles):
                    x_cur = int(px[p] + 18.0 * math.sin(t * 6.0 + pphase[p]))
                    y_cur = int((py[p] - t * pspeed[p] * duration) % out_h)
                    brightness = halo_env * (0.55 + 0.45 * math.sin(t * 14.0 + pphase[p]))
                    cv2.circle(overlay, (x_cur, y_cur), int(pr[p]), (gold_bgr * brightness).tolist(), -1, cv2.LINE_AA)
                overlay = cv2.GaussianBlur(overlay, (0, 0), sigmaX=2.5, sigmaY=2.5)
                blended = blended + overlay

            frame = np.clip(blended, 0, 255).astype(np.uint8)

            # Subtle smooth zoom across the shot
            zoom = 1.0 + (zoom_end - 1.0) * smoothstep(0.0, 1.0, t)
            if zoom > 1.0001:
                crop_w = out_w / zoom
                crop_h = out_h / zoom
                x1 = (out_w - crop_w) / 2.0
                y1 = (out_h - crop_h) / 2.0
                M = np.array([[zoom, 0.0, -x1 * zoom], [0.0, zoom, -y1 * zoom]], dtype=np.float32)
                frame = cv2.warpAffine(frame, M, (out_w, out_h), flags=cv2.INTER_LANCZOS4)

            writer.write(frame)

        writer.release()

        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        if with_audio:
            wav_path = os.path.join(tmpdir, "audio.wav")
            generate_cinematic_audio(wav_path, duration=duration)
            cmd = [
                "ffmpeg", "-y",
                "-i", raw_mp4,
                "-i", wav_path,
                "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                "-shortest", "-movflags", "+faststart",
                output_path,
            ]
        else:
            cmd = [
                "ffmpeg", "-y",
                "-i", raw_mp4,
                "-c:v", "libx264", "-preset", "slow", "-crf", str(crf), "-pix_fmt", "yuv420p",
                "-movflags", "+faststart",
                output_path,
            ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    print(f"Rendered VFX transformation video: {output_path} ({out_w}x{out_h}, {fps}fps, {duration}s, audio={with_audio})")


def main() -> None:
    parser = argparse.ArgumentParser(description="Same-angle golden-halo VFX transformation renderer.")
    parser.add_argument("--start", required=True, help="Path to aligned start keyframe")
    parser.add_argument("--end", required=True, help="Path to aligned end keyframe")
    parser.add_argument("--output", required=True, help="Output MP4 path")
    parser.add_argument("--duration", type=float, default=5.0, help="Duration in seconds (default: 5.0)")
    parser.add_argument("--fps", type=int, default=30, help="Frames per second (default: 30)")
    parser.add_argument("--width", type=int, default=1080, help="Output width (default: 1080)")
    parser.add_argument("--height", type=int, default=1920, help="Output height (default: 1920)")
    parser.add_argument("--center-x", type=float, default=0.50, help="Halo center X 0..1 (default: 0.50)")
    parser.add_argument("--center-y", type=float, default=0.52, help="Halo center Y 0..1 (default: 0.52)")
    parser.add_argument("--zoom", type=float, default=1.05, help="Subtle end zoom (default: 1.05)")
    parser.add_argument("--with-audio", action="store_true", help="Synthesize and mux cinematic audio")
    parser.add_argument("--crf", type=int, default=15, help="H.264 CRF quality (default: 15)")
    args = parser.parse_args()

    render_vfx_transform(
        start_path=args.start,
        end_path=args.end,
        output_path=args.output,
        duration=args.duration,
        fps=args.fps,
        out_w=args.width,
        out_h=args.height,
        center_x=args.center_x,
        center_y=args.center_y,
        zoom_end=args.zoom,
        with_audio=args.with_audio,
        crf=args.crf,
    )


if __name__ == "__main__":
    main()
