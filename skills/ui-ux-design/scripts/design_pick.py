#!/usr/bin/env python3
"""Suggest a style/palette/typography system and check color contrast."""

import argparse
import json

DIRECTIONS = [
    {"name": "calm minimal", "moods": ["calm", "trust", "clean"],
     "industries": ["finance", "health", "productivity"],
     "palette": {"background": "#F7F8F7", "surface": "#FFFFFF", "text": "#1C2420",
                 "muted": "#5A6660", "accent": "#1F6F54", "on_accent": "#FFFFFF"},
     "fonts": {"heading": "Source Serif 4 / Noto Serif SC", "body": "Inter / Noto Sans SC"},
     "notes": "Generous whitespace, 12px radius, hairline borders, almost no shadow."},
    {"name": "bold editorial", "moods": ["bold", "creative", "energetic"],
     "industries": ["media", "fashion", "culture"],
     "palette": {"background": "#101014", "surface": "#1A1A21", "text": "#F4F1EA",
                 "muted": "#A7A29A", "accent": "#E8B33C", "on_accent": "#16130A"},
     "fonts": {"heading": "Fraunces / Noto Serif SC", "body": "Inter / Noto Sans SC"},
     "notes": "Oversized headings, sharp corners, one warm accent, strong grid."},
    {"name": "soft friendly", "moods": ["friendly", "warm", "playful"],
     "industries": ["education", "food", "family", "shopping"],
     "palette": {"background": "#FFF9F2", "surface": "#FFFFFF", "text": "#33241A",
                 "muted": "#7A6656", "accent": "#C4502B", "on_accent": "#FFFFFF"},
     "fonts": {"heading": "Nunito / Noto Sans SC", "body": "Nunito Sans / Noto Sans SC"},
     "notes": "16-20px radius, soft shadows, rounded shapes, warm neutrals."},
    {"name": "precise technical", "moods": ["precise", "technical", "serious"],
     "industries": ["developer", "data", "ai", "tools"],
     "palette": {"background": "#0D1117", "surface": "#161B22", "text": "#E6EDF3",
                 "muted": "#8B949E", "accent": "#3B82F6", "on_accent": "#FFFFFF"},
     "fonts": {"heading": "IBM Plex Sans / Noto Sans SC", "body": "IBM Plex Sans / Noto Sans SC",
               "mono": "IBM Plex Mono"},
     "notes": "Dense but aligned, 6-8px radius, mono for numbers and code."},
    {"name": "elegant luxury", "moods": ["elegant", "luxury", "quiet"],
     "industries": ["beauty", "hotel", "jewelry", "wine"],
     "palette": {"background": "#FAF7F2", "surface": "#FFFFFF", "text": "#26221D",
                 "muted": "#7D7468", "accent": "#8C6D3F", "on_accent": "#FFFFFF"},
     "fonts": {"heading": "Cormorant Garamond / Noto Serif SC", "body": "Jost / Noto Sans SC"},
     "notes": "Thin rules, letter-spaced small caps labels, restrained gold accent."},
]


def luminance(hex_color: str) -> float:
    value = hex_color.lstrip("#")
    channels = [int(value[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    lighter, darker = max(la, lb), min(la, lb)
    return round((lighter + 0.05) / (darker + 0.05), 2)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mood", default="")
    parser.add_argument("--industry", default="")
    parser.add_argument("--contrast", nargs=2, metavar=("FG", "BG"))
    args = parser.parse_args()
    if args.contrast:
        ratio = contrast(*args.contrast)
        print(json.dumps({"foreground": args.contrast[0], "background": args.contrast[1],
                          "ratio": ratio, "passes_body_text_4_5": ratio >= 4.5},
                         ensure_ascii=False))
        return 0
    mood, industry = args.mood.lower(), args.industry.lower()
    ranked = sorted(
        DIRECTIONS,
        key=lambda d: (mood in d["moods"]) + (industry in d["industries"]),
        reverse=True,
    )
    picks = []
    for direction in ranked[:3]:
        palette = direction["palette"]
        picks.append({
            **direction,
            "contrast_text_on_background": contrast(palette["text"], palette["background"]),
            "contrast_on_accent": contrast(palette["on_accent"], palette["accent"]),
        })
    print(json.dumps({"picks": picks}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
