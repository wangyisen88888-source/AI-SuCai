#!/usr/bin/env python3
"""
Auto-crop a 3x2 (6-panel) character turnaround reference sheet into clean
individual reference tiles for downstream Stage 2 image/video generation.

Layout expected:
  Top row (row 0):    fullbody_front, fullbody_side, fullbody_back
  Bottom row (row 1): face_front, face_three_quarter, face_side
"""

import argparse
from pathlib import Path
from PIL import Image


TILES = [
    (0, 0, "fullbody_front.png"),
    (1, 0, "fullbody_side.png"),
    (2, 0, "fullbody_back.png"),
    (0, 1, "face_front.png"),
    (1, 1, "face_three_quarter.png"),
    (2, 1, "face_side.png"),
]


def crop_sheet(input_path: Path, outdir: Path, margin_pct: float = 0.015) -> list[Path]:
    outdir.mkdir(parents=True, exist_ok=True)
    img = Image.open(input_path).convert("RGB")
    w, h = img.size
    col_w = w / 3.0
    row_h = h / 2.0
    mx = int(col_w * margin_pct)
    my = int(row_h * margin_pct)

    saved: list[Path] = []
    for col, row, filename in TILES:
        left = max(0, int(round(col * col_w)) + mx)
        top = max(0, int(round(row * row_h)) + my)
        right = min(w, int(round((col + 1) * col_w)) - mx)
        bottom = min(h, int(round((row + 1) * row_h)) - my)
        tile = img.crop((left, top, right, bottom))
        out_path = outdir / filename
        tile.save(out_path, format="PNG")
        saved.append(out_path)
    return saved


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Crop a 3x2 character turnaround sheet into 6 clean PNG references."
    )
    parser.add_argument("--input", required=True, help="Path to 6-panel character sheet image")
    parser.add_argument("--outdir", required=True, help="Output directory for cropped PNG tiles")
    parser.add_argument(
        "--margin-pct",
        type=float,
        default=0.015,
        help="Trim percentage around each tile border to remove faint seams (default: 0.015)",
    )
    args = parser.parse_args()
    saved = crop_sheet(Path(args.input), Path(args.outdir), margin_pct=args.margin_pct)
    print(f"Cropped {len(saved)} tiles into {args.outdir}:")
    for p in saved:
        print(f"  - {p.name}")


if __name__ == "__main__":
    main()
