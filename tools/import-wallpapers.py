#!/usr/bin/env python3
"""Local Album Auto-Theme Generator (本地相册全自动变主题).

Drop your own collected personal images (.jpg/.jpeg/.png/.webp) into
`my-wallpapers/` (gitignored so local images are never pushed to public GitHub),
then run:
  python3 tools/import-wallpapers.py

It automatically:
  1. Copies images into `assets/custom/` (gitignored)
  2. Extracts dominant colors & luminance from each image via Pillow
  3. Builds WCAG-AA-safe Light or Dark Antigravity themes (`themes/custom-*.json`,
     respecting Antigravity's 32-theme-per-plugin limit)
  4. Exports matching Codex Desktop App `codex-theme-v1` import strings into
     `codex/custom-codex-app-themes.txt` (gitignored)
"""
import argparse
import colorsys
import json
import os
import re
import shutil
import sys

try:
    from PIL import Image
except ImportError:
    print("Pillow is required: pip install pillow", file=sys.stderr)
    sys.exit(1)

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_PLUGIN_THEMES = 32
VALID_EXTS = {".jpg", ".jpeg", ".png", ".webp"}


def rgb_to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(*[max(0, min(255, int(round(c)))) for c in rgb])


def hex_to_rgb(h):
    h = h.lstrip("#")[:6]
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    def ch(c):
        x = c / 255.0
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(c1, c2):
    l1 = relative_luminance(c1)
    l2 = relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def ensure_contrast(fg_rgb, bg_rgb, is_light, min_ratio=4.5):
    if contrast_ratio(fg_rgb, bg_rgb) >= min_ratio:
        return fg_rgb
    h, s, v = colorsys.rgb_to_hsv(*(c / 255.0 for c in fg_rgb))
    for _ in range(40):
        if is_light:
            v = max(0.05, v - 0.04)
        else:
            v = min(1.0, v + 0.04)
            s = max(0.0, s - 0.02)
        cand = tuple(c * 255.0 for c in colorsys.hsv_to_rgb(h, s, v))
        if contrast_ratio(cand, bg_rgb) >= min_ratio:
            return cand
    return (0, 0, 0) if is_light else (255, 255, 255)


def extract_palette(img_path):
    img = Image.open(img_path).convert("RGB")
    small = img.resize((96, 96), Image.Resampling.BILINEAR)
    pixels = list(small.getdata())
    avg_r = sum(p[0] for p in pixels) / len(pixels)
    avg_g = sum(p[1] for p in pixels) / len(pixels)
    avg_b = sum(p[2] for p in pixels) / len(pixels)
    lum = (0.2126 * avg_r + 0.7152 * avg_g + 0.0722 * avg_b) / 255.0
    is_light = lum >= 0.45

    # Find most saturated vivid color for accent/primary
    best_sat = -1.0
    best_hsv = (0.95, 0.65, 0.75)
    for r, g, b in pixels[::3]:
        h, s, v = colorsys.rgb_to_hsv(r / 255.0, g / 255.0, b / 255.0)
        if 0.25 <= v <= 0.92 and s > best_sat:
            best_sat = s
            best_hsv = (h, s, v)

    ah, asat, _ = best_hsv
    if is_light:
        # Soft pastel tint of average color for background & sidebar
        bh, bs, _ = colorsys.rgb_to_hsv(avg_r / 255.0, avg_g / 255.0, avg_b / 255.0)
        bg_rgb = tuple(c * 255 for c in colorsys.hsv_to_rgb(bh, min(0.14, bs * 0.45 + 0.04), 0.99))
        sb_rgb = tuple(c * 255 for c in colorsys.hsv_to_rgb(bh, min(0.22, bs * 0.65 + 0.07), 0.96))
        pr_rgb = ensure_contrast(
            tuple(c * 255 for c in colorsys.hsv_to_rgb(ah, max(0.55, min(0.82, asat)), 0.72)),
            bg_rgb,
            True,
            4.5,
        )
        fg_rgb = ensure_contrast(hex_to_rgb("#3B221D"), bg_rgb, True, 4.5)
        pr_fg = "#FFFDFC" if contrast_ratio((255, 253, 252), pr_rgb) >= 4.5 else "#20151C"
        return {
            "mode": "light",
            "background": rgb_to_hex(bg_rgb),
            "sidebar": rgb_to_hex(sb_rgb),
            "primary": rgb_to_hex(pr_rgb),
            "primaryForeground": pr_fg,
            "foreground": rgb_to_hex(fg_rgb),
            "card": "#FFF9FAEB",
        }
    else:
        bh, bs, _ = colorsys.rgb_to_hsv(avg_r / 255.0, avg_g / 255.0, avg_b / 255.0)
        bg_rgb = tuple(c * 255 for c in colorsys.hsv_to_rgb(bh, min(0.32, bs * 0.5 + 0.12), 0.16))
        sb_rgb = tuple(c * 255 for c in colorsys.hsv_to_rgb(bh, min(0.36, bs * 0.5 + 0.14), 0.12))
        pr_rgb = ensure_contrast(
            tuple(c * 255 for c in colorsys.hsv_to_rgb(ah, max(0.45, min(0.75, asat)), 0.92)),
            bg_rgb,
            False,
            4.5,
        )
        fg_rgb = ensure_contrast(hex_to_rgb("#FDF2F6"), bg_rgb, False, 4.5)
        pr_fg = "#20151C" if contrast_ratio((32, 21, 28), pr_rgb) >= 4.5 else "#FFFDFC"
        return {
            "mode": "dark",
            "background": rgb_to_hex(bg_rgb),
            "sidebar": rgb_to_hex(sb_rgb),
            "primary": rgb_to_hex(pr_rgb),
            "primaryForeground": pr_fg,
            "foreground": rgb_to_hex(fg_rgb),
            "card": "#2C2130EB",
        }


def slugify(name):
    s = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff_-]+", "-", name).strip("-").lower()
    return s[:36] or "wallpaper"


def main():
    parser = argparse.ArgumentParser(description="Import local wallpapers into Antigravity & Codex themes.")
    parser.add_argument("--src", default=os.path.join(REPO_ROOT, "my-wallpapers"), help="Folder containing your images")
    parser.add_argument("--opacity", type=float, default=0.42, help="Chat wallpaper opacity (default 0.42)")
    args = parser.parse_args()

    os.makedirs(args.src, exist_ok=True)
    files = sorted(
        f for f in os.listdir(args.src)
        if os.path.splitext(f)[1].lower() in VALID_EXTS and not f.startswith(".")
    )
    if not files:
        print(f"📂 文件夹为空：{args.src}")
        print("👉 请把你本地收藏的图片（.jpg/.png/.webp）放进 my-wallpapers/ 后重新运行本脚本！")
        return

    themes_dir = os.path.join(REPO_ROOT, "themes")
    existing_builtin = [f for f in os.listdir(themes_dir) if f.endswith(".json") and not f.startswith("custom-")]
    slots = max(0, MAX_PLUGIN_THEMES - len(existing_builtin))
    if len(files) > slots:
        print(f"⚠️ Antigravity 单插件最多 32 个主题，已有 {len(existing_builtin)} 个内置主题，本次将自动导入前 {slots} 张图片。")
        files = files[:slots]

    custom_assets = os.path.join(REPO_ROOT, "assets", "custom")
    os.makedirs(custom_assets, exist_ok=True)
    codex_lines = ["# Custom Album Codex Desktop App Import Strings\n"]

    for idx, fname in enumerate(files, 1):
        src_path = os.path.join(args.src, fname)
        stem, ext = os.path.splitext(fname)
        slug = f"custom-{idx:02d}-{slugify(stem)}"
        dst_asset = os.path.join(custom_assets, f"{slug}{ext.lower()}")
        shutil.copy2(src_path, dst_asset)

        pal = extract_palette(dst_asset)
        is_light = pal["mode"] == "light"
        theme_obj = {
            "id": slug,
            "label": f"我的星星人 · {stem}",
            "mode": pal["mode"],
            "seeds": {
                "background": pal["background"],
                "foreground": pal["foreground"],
                "primary": pal["primary"],
                "primaryForeground": pal["primaryForeground"],
                "codeForeground": pal["primary"],
                "sidebar": pal["sidebar"],
                "card": pal["card"],
                "link": pal["primary"],
                "success": "#2F7A47" if is_light else "#85DBA0",
                "warning": "#9E5C06" if is_light else "#FBD872",
                "error": "#C23456" if is_light else "#FF8FA8",
            },
            "wallpapers": {
                "home": {"src": f"assets/custom/{slug}{ext.lower()}", "rendering": "auto", "opacity": 1 if is_light else 0.62},
                "chat": {"src": f"assets/custom/{slug}{ext.lower()}", "rendering": "auto", "opacity": args.opacity if is_light else min(0.32, args.opacity)},
            },
        }
        out_json = os.path.join(themes_dir, f"{slug}.json")
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(theme_obj, f, indent=2, ensure_ascii=False)
            f.write("\n")

        codex_payload = {
            "codeThemeId": "github-light" if is_light else "catppuccin",
            "theme": {
                "accent": pal["primary"],
                "contrast": 55 if is_light else 60,
                "fonts": {"code": None, "ui": None},
                "ink": pal["foreground"],
                "opaqueWindows": True,
                "semanticColors": {
                    "diffAdded": "#2F7A47" if is_light else "#85DBA0",
                    "diffRemoved": "#C23456" if is_light else "#FF8FA8",
                    "skill": pal["primary"],
                },
                "surface": pal["background"],
            },
            "variant": pal["mode"],
        }
        codex_lines.append(f"## {stem} ({pal['mode']})\ncodex-theme-v1:{json.dumps(codex_payload, separators=(',', ':'))}\n")
        print(f"✅ [{idx:02d}/{len(files):02d}] {fname} → themes/{slug}.json ({pal['mode']}, primary={pal['primary']})")

    codex_out = os.path.join(REPO_ROOT, "codex", "custom-codex-app-themes.txt")
    with open(codex_out, "w", encoding="utf-8") as f:
        f.write("\n".join(codex_lines))
    print(f"\n🎉 完成！共导入 {len(files)} 套本地主题（Antigravity 自动热加载，Codex 导入串已写入 codex/custom-codex-app-themes.txt）。")


if __name__ == "__main__":
    main()
