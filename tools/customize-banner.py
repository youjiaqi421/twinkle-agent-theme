#!/usr/bin/env python3
"""Generate a custom-text Twinkle Star banner wallpaper from assets/princess-rich-blank.jpg.

Usage:
  python3 tools/customize-banner.py "小宝请发财"
  python3 tools/customize-banner.py "大宝请发财" --out assets/princess-rich.jpg
"""
import argparse
import os
import sys

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print("Pillow is required: pip install pillow", file=sys.stderr)
    sys.exit(1)

MACARON_COLORS = ["#C59AD9", "#EB938A", "#A6C48A", "#8BBCE0", "#EFC264"]
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Yuanti.ttc",
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Bold.ttc",
    "C:/Windows/Fonts/msyhbd.ttc",
]


def load_font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                continue
    return ImageFont.load_default()


def main():
    repo_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    parser = argparse.ArgumentParser(description="Customize the Twinkle Star banner wallpaper text.")
    parser.add_argument("text", help="Banner text, e.g. 小宝请发财 / 宝宝请发财 / 大宝请发财")
    parser.add_argument("--blank", default=os.path.join(repo_root, "assets", "princess-rich-blank.jpg"))
    parser.add_argument("--out", default=os.path.join(repo_root, "assets", "princess-rich.jpg"))
    args = parser.parse_args()

    img = Image.open(args.blank).convert("RGBA")
    w, h = img.size
    chars = list(args.text.strip())
    if not chars:
        print("Text cannot be empty.", file=sys.stderr)
        sys.exit(1)

    max_width = int(w * 0.53)
    base_size = int(min(185, max_width / max(len(chars) * 1.15, 1)))
    font = load_font(base_size)
    gap = int(base_size * 0.18)
    total_w = len(chars) * base_size + max(0, len(chars) - 1) * gap
    start_x = int(w * 0.505 - total_w / 2 + base_size / 2)
    center_y = int(h * 0.455)

    draw = ImageDraw.Draw(img)
    stroke_w = max(5, int(base_size * 0.045))

    for i, ch in enumerate(chars):
        x = start_x + i * (base_size + gap)
        y = center_y + (-5 if i % 2 == 0 else 5)
        color = MACARON_COLORS[i % len(MACARON_COLORS)]
        draw.text(
            (x, y),
            ch,
            font=font,
            fill=color,
            anchor="mm",
            stroke_width=stroke_w,
            stroke_fill="#6B4539",
        )

    img.convert("RGB").save(args.out, quality=94)
    print(f"Saved custom banner ({args.text}) -> {args.out}")


if __name__ == "__main__":
    main()
