#!/usr/bin/env python3
"""
Production CLI template for external SaaS / Agent deployments calling
Google Gemini Image & Video APIs directly (google-genai SDK).

Stages supported:
  1. generate-image : Product studio normalization, 6-panel character sheets,
                      and 2K locked keyframes (up to 14 reference images).
  2. generate-video : Direct I2V, Start+End frame interpolation, and
                      reference-guided video generation with async polling
                      and immediate local download (within 2-day API retention).

Requirements:
  pip install google-genai pillow
  export GEMINI_API_KEY="your-api-key"
"""

import argparse
import os
import sys
import time
from pathlib import Path

try:
    from google import genai
    from google.genai import types
    from PIL import Image
except ImportError as exc:
    print(
        f"Missing dependency: {exc}. Install with: pip install google-genai pillow",
        file=sys.stderr,
    )
    sys.exit(1)


def get_client() -> genai.Client:
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable is not set.", file=sys.stderr)
        sys.exit(1)
    return genai.Client(api_key=api_key)


def cmd_generate_image(args: argparse.Namespace) -> None:
    client = get_client()
    contents: list = []
    for ref_path in args.ref_images or []:
        contents.append(Image.open(ref_path))
    contents.append(args.prompt)

    image_cfg = types.ImageConfig(
        aspect_ratio=args.aspect_ratio,
        image_size=args.image_size,
    )
    config = types.GenerateContentConfig(
        response_modalities=["IMAGE"],
        image_config=image_cfg,
    )

    print(
        f"[Image] Generating with model={args.model}, aspect={args.aspect_ratio}, "
        f"size={args.image_size}, refs={len(args.ref_images or [])}..."
    )
    response = client.models.generate_content(
        model=args.model,
        contents=contents,
        config=config,
    )

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    saved = False
    for part in response.parts:
        if part.inline_data is not None:
            img = part.as_image()
            img.save(out_path)
            saved = True
            break

    if not saved:
        print("Error: No image returned in API response.", file=sys.stderr)
        sys.exit(1)
    print(f"[Image] Saved to {out_path}")


def cmd_generate_video(args: argparse.Namespace) -> None:
    client = get_client()

    config_kwargs: dict = {
        "aspect_ratio": args.aspect_ratio,
        "resolution": args.resolution,
        "duration_seconds": str(args.duration),
        "person_generation": args.person_generation,
    }

    if args.last_frame:
        config_kwargs["last_frame"] = types.Image.from_file(location=args.last_frame)

    if args.ref_images:
        if len(args.ref_images) > 3:
            print("Error: Video API supports at most 3 reference images.", file=sys.stderr)
            sys.exit(1)
        config_kwargs["reference_images"] = [
            types.VideoGenerationReferenceImage(
                image=types.Image.from_file(location=p),
                reference_type="asset",
            )
            for p in args.ref_images
        ]
        if str(args.duration) != "8":
            print("[Video] Note: reference_images requires duration=8; overriding to 8s.")
            config_kwargs["duration_seconds"] = "8"

    if args.resolution in ("1080p", "4k") and str(config_kwargs["duration_seconds"]) != "8":
        print(f"[Video] Note: resolution={args.resolution} requires duration=8; overriding to 8s.")
        config_kwargs["duration_seconds"] = "8"

    call_kwargs: dict = {
        "model": args.model,
        "prompt": args.prompt,
        "config": types.GenerateVideosConfig(**config_kwargs),
    }
    if args.first_frame:
        call_kwargs["image"] = types.Image.from_file(location=args.first_frame)

    print(
        f"[Video] Submitting job: model={args.model}, aspect={args.aspect_ratio}, "
        f"res={args.resolution}, dur={config_kwargs['duration_seconds']}s..."
    )
    operation = client.models.generate_videos(**call_kwargs)

    while not operation.done:
        print("[Video] Rendering... waiting 10s")
        time.sleep(10)
        operation = client.operations.get(operation)

    if not operation.response or not operation.response.generated_videos:
        print("Error: Video generation returned no output.", file=sys.stderr)
        sys.exit(1)

    generated_video = operation.response.generated_videos[0]
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # Download immediately (API server retains generated videos for 2 days)
    client.files.download(file=generated_video.video)
    generated_video.video.save(str(out_path))
    print(f"[Video] Saved to {out_path}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Direct Gemini Image & Video API Pipeline (Commercial SaaS Mode)"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_img = sub.add_parser("generate-image", help="Generate normalized studio/character/keyframe image")
    p_img.add_argument("--prompt", required=True, help="Image generation prompt")
    p_img.add_argument("--output", required=True, help="Output image path (.png or .jpg)")
    p_img.add_argument("--ref-images", nargs="*", help="Up to 14 reference image paths")
    p_img.add_argument("--aspect-ratio", default="9:16", help="Aspect ratio (default: 9:16)")
    p_img.add_argument("--image-size", default="2K", choices=["1K", "2K", "4K"], help="Resolution (default: 2K)")
    p_img.add_argument(
        "--model",
        default="gemini-nano-banana-3",
        help="Gemini image model ID (default: gemini-nano-banana-3)",
    )
    p_img.set_defaults(func=cmd_generate_image)

    p_vid = sub.add_parser("generate-video", help="Directly generate video via Gemini Video API")
    p_vid.add_argument("--prompt", required=True, help="Motion & audio prompt (dialogue in double quotes)")
    p_vid.add_argument("--output", required=True, help="Output MP4 path")
    p_vid.add_argument("--first-frame", help="Locked keyframe path (I2V first frame)")
    p_vid.add_argument("--last-frame", help="Optional aligned end frame path (interpolation)")
    p_vid.add_argument("--ref-images", nargs="*", help="Up to 3 reference image paths")
    p_vid.add_argument("--aspect-ratio", default="9:16", help="Aspect ratio (default: 9:16)")
    p_vid.add_argument("--resolution", default="1080p", choices=["720p", "1080p", "4k"], help="Resolution")
    p_vid.add_argument("--duration", type=int, default=8, choices=[4, 6, 8], help="Duration in seconds")
    p_vid.add_argument(
        "--person-generation",
        default="allow_adult",
        choices=["allow_adult", "dont_allow"],
        help="Person generation policy (default: allow_adult)",
    )
    p_vid.add_argument(
        "--model",
        default="gemini-omni-1.2-flash",
        help="Video model ID (default: gemini-omni-1.2-flash; note veo-3.1-*-preview retired Oct 22, 2026)",
    )
    p_vid.set_defaults(func=cmd_generate_video)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
