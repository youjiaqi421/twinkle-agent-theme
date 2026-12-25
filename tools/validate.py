#!/usr/bin/env python3
"""Zero-dependency validator for twinkle-agent-theme.

Checks:
  1. JSON syntax for plugin.json, dsh/package.json, dsh/locale/*.json,
     vscode/settings-snippets.json, and themes/*.json
  2. Theme schema (required fields, unique IDs, filename match, mode, <= 32 cap)
  3. Asset path existence (logo, theme wallpapers, dsh exports)
  4. Codex desktop import strings (codex/codex-app-themes.txt)
  5. DSH wallpaper mirror parity (dsh/assets/* matches root assets/* via SHA-256)
  6. WCAG AA contrast (>= 4.5:1) for foreground on background (error) and
     primary/link on background (warning)
"""
import glob
import hashlib
import json
import os
import re
import sys

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_PLUGIN_THEMES = 32
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?$")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_hex(val):
    if not isinstance(val, str) or not HEX_RE.match(val):
        return None
    val = val.lstrip("#")[:6]
    return tuple(int(val[i : i + 2], 16) for i in (0, 2, 4))


def relative_luminance(rgb):
    def ch(c):
        x = c / 255.0
        return x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(c1, c2):
    l1, l2 = relative_luminance(c1), relative_luminance(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def load_json(rel_path, errors):
    full = os.path.join(REPO_ROOT, rel_path)
    if not os.path.exists(full):
        errors.append(f"Missing required file: {rel_path}")
        return None
    try:
        with open(full, encoding="utf-8") as f:
            return json.load(f)
    except Exception as exc:
        errors.append(f"Invalid JSON in {rel_path}: {exc}")
        return None


def main():
    errors = []
    warnings = []

    # 1. Core JSON files
    plugin = load_json("plugin.json", errors)
    if plugin:
        logo = plugin.get("logo")
        if logo and not os.path.exists(os.path.join(REPO_ROOT, logo)):
            errors.append(f"plugin.json logo missing: {logo}")

    dsh_pkg = load_json("dsh/package.json", errors)
    if dsh_pkg:
        for rel in ("index.js", "client.js", "cordis.patch.yml", "icon.svg"):
            if not os.path.exists(os.path.join(REPO_ROOT, "dsh", rel)):
                errors.append(f"dsh/{rel} missing")

    for loc in sorted(glob.glob(os.path.join(REPO_ROOT, "dsh/locale/*.json"))):
        load_json(os.path.relpath(loc, REPO_ROOT), errors)

    load_json("vscode/settings-snippets.json", errors)

    # 2. Themes validation
    theme_files = sorted(glob.glob(os.path.join(REPO_ROOT, "themes/*.json")))
    if len(theme_files) > MAX_PLUGIN_THEMES:
        errors.append(
            f"Theme count {len(theme_files)} exceeds Antigravity limit {MAX_PLUGIN_THEMES}"
        )

    seen_ids = set()
    missing_syntax = []
    for tf in theme_files:
        rel = os.path.relpath(tf, REPO_ROOT)
        stem = os.path.splitext(os.path.basename(tf))[0]
        data = load_json(rel, errors)
        if not isinstance(data, dict):
            continue

        for req in ("id", "label", "mode", "seeds", "wallpapers"):
            if req not in data:
                errors.append(f"{rel}: missing required key '{req}'")

        tid = data.get("id")
        if tid in seen_ids:
            errors.append(f"{rel}: duplicate id '{tid}'")
        seen_ids.add(tid)
        if tid and tid != stem:
            warnings.append(f"{rel}: id '{tid}' differs from filename '{stem}'")

        mode = data.get("mode")
        if mode not in ("light", "dark"):
            errors.append(f"{rel}: invalid mode '{mode}'")

        if "syntax" not in data:
            missing_syntax.append(stem)

        wallpapers = data.get("wallpapers", {})
        if isinstance(wallpapers, dict):
            for slot, cfg in wallpapers.items():
                if isinstance(cfg, dict):
                    src = cfg.get("src")
                    if src and not os.path.exists(os.path.join(REPO_ROOT, src)):
                        errors.append(f"{rel}: missing wallpaper '{src}' ({slot})")

        seeds = data.get("seeds", {})
        if isinstance(seeds, dict):
            bg = parse_hex(seeds.get("background"))
            fg = parse_hex(seeds.get("foreground"))
            if bg and fg:
                ratio = contrast_ratio(fg, bg)
                if ratio < 4.5:
                    errors.append(
                        f"{rel}: foreground/background contrast {ratio:.2f}:1 < 4.5:1"
                    )
            for key in ("primary", "link"):
                c = parse_hex(seeds.get(key))
                if bg and c:
                    ratio = contrast_ratio(c, bg)
                    if ratio < 4.5:
                        warnings.append(
                            f"{rel}: {key}/background contrast {ratio:.2f}:1 < 4.5:1"
                        )

    if missing_syntax:
        warnings.append(
            f"{len(missing_syntax)} themes omit optional 'syntax' block"
        )

    # 3. Codex desktop import strings
    codex_path = os.path.join(REPO_ROOT, "codex/codex-app-themes.txt")
    codex_count = 0
    if not os.path.exists(codex_path):
        errors.append("Missing codex/codex-app-themes.txt")
    else:
        with open(codex_path, encoding="utf-8") as f:
            for idx, raw in enumerate(f, 1):
                line = raw.strip()
                if line.startswith("codex-theme-v1:"):
                    payload_str = line[len("codex-theme-v1:") :]
                    try:
                        payload = json.loads(payload_str)
                        for k in ("codeThemeId", "theme", "variant"):
                            if k not in payload:
                                errors.append(
                                    f"codex/codex-app-themes.txt:{idx}: missing '{k}'"
                                )
                        codex_count += 1
                    except Exception as exc:
                        errors.append(
                            f"codex/codex-app-themes.txt:{idx}: invalid JSON ({exc})"
                        )

    # 4. DSH wallpaper mirror parity
    dsh_assets = os.path.join(REPO_ROOT, "dsh/assets")
    dsh_checked = 0
    if os.path.isdir(dsh_assets):
        for name in sorted(os.listdir(dsh_assets)):
            if name.startswith("."):
                continue
            dsh_file = os.path.join(dsh_assets, name)
            root_file = os.path.join(REPO_ROOT, "assets", name)
            if not os.path.isfile(dsh_file):
                continue
            if not os.path.exists(root_file):
                warnings.append(f"dsh/assets/{name} has no matching root assets/{name}")
                continue
            if sha256_file(dsh_file) != sha256_file(root_file):
                errors.append(
                    f"dsh/assets/{name} differs from root assets/{name} (out of sync)"
                )
            dsh_checked += 1

    print(
        f"Checked {len(theme_files)} themes (limit {MAX_PLUGIN_THEMES}), "
        f"{codex_count} Codex import strings, {dsh_checked} mirrored DSH assets."
    )
    if warnings:
        print(f"Warnings ({len(warnings)}):")
        for w in warnings:
            print(f"  [WARN] {w}")
    if errors:
        print(f"Errors ({len(errors)}):", file=sys.stderr)
        for e in errors:
            print(f"  [ERR]  {e}", file=sys.stderr)
        sys.exit(1)
    print("OK: all validation checks passed.")


if __name__ == "__main__":
    main()
