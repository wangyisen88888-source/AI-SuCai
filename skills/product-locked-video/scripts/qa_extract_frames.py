#!/usr/bin/env python3
"""
Stage 3: Automated QA Frame Extractor.
Extracts evenly spaced verification frames (start, 25%, 50%, 75%, end) from a rendered MP4
so an agent or human can visually verify text integrity, masking stickers, and compliance.

Requirements: opencv-python (cv2)
Usage:
  python3 qa_extract_frames.py --video output.mp4 --outdir qa_frames/
"""

import argparse
import os
import cv2


def extract_qa_frames(video_path: str, outdir: str, count: int = 5) -> None:
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise FileNotFoundError(f"Could not open video: {video_path}")

    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total <= 0:
        raise ValueError(f"Video has no readable frames: {video_path}")

    os.makedirs(outdir, exist_ok=True)
    indices = [int(round(i * (total - 1) / max(1, count - 1))) for i in range(count)]

    saved = []
    for idx in sorted(set(indices)):
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ok, frame = cap.read()
        if ok:
            out_file = os.path.join(outdir, f"qa_frame_{idx:04d}.jpg")
            cv2.imwrite(out_file, frame, [int(cv2.IMWRITE_JPEG_QUALITY), 95])
            saved.append(out_file)

    cap.release()
    print(f"Extracted {len(saved)} QA frames from {video_path} (total={total}):")
    for p in saved:
        print(f"  - {p}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract QA verification frames from a rendered video.")
    parser.add_argument("--video", required=True, help="Input MP4 video path")
    parser.add_argument("--outdir", required=True, help="Output directory for QA JPEGs")
    parser.add_argument("--count", type=int, default=5, help="Number of frames to extract (default: 5)")
    args = parser.parse_args()
    extract_qa_frames(args.video, args.outdir, args.count)


if __name__ == "__main__":
    main()
