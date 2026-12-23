#!/usr/bin/env python3
"""Fetch one public URL as readable text, respecting robots.txt.

No cookies, no login, no anti-bot bypass. Uses curl for robust HTTP handling.
"""

import argparse
from datetime import datetime, timezone
import html
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.robotparser


def curl_get(url: str, max_bytes: int = 2_000_000) -> bytes:
    completed = subprocess.run(
        ["curl", "-sS", "--max-time", "30", "--max-redirs", "3",
         "--max-filesize", str(max_bytes),
         "-A", "agent-skills public page reader",
         url],
        capture_output=True, timeout=45,
    )
    if completed.returncode != 0:
        raise SystemExit(f"fetch failed (curl exit {completed.returncode})")
    return completed.stdout


def robots_allows(url: str) -> bool:
    parts = urllib.parse.urlsplit(url)
    robots_url = f"{parts.scheme}://{parts.netloc}/robots.txt"
    try:
        raw = curl_get(robots_url, max_bytes=200_000).decode("utf-8", "replace")
    except SystemExit:
        return True  # no robots.txt reachable: treat as no restriction
    parser = urllib.robotparser.RobotFileParser()
    parser.parse(raw.splitlines())
    return parser.can_fetch("*", url)


def html_to_text(raw: bytes) -> tuple[str, str]:
    text = raw.decode("utf-8", "replace")
    title_match = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    title = html.unescape(title_match.group(1)).strip() if title_match else ""
    text = re.sub(r"<(script|style|noscript)[^>]*>.*?</\1>", " ", text, flags=re.I | re.S)
    text = re.sub(r"</(p|div|li|h[1-6]|tr|section|article)>", "\n", text, flags=re.I)
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    lines = [re.sub(r"\s+", " ", line).strip() for line in text.splitlines()]
    return title, "\n".join(line for line in lines if line)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--max-chars", type=int, default=20000)
    args = parser.parse_args()
    parts = urllib.parse.urlsplit(args.url)
    if parts.scheme not in ("http", "https") or not parts.netloc:
        parser.error("url must be http(s)")
    if not robots_allows(args.url):
        print(json.dumps({"url": args.url, "error": "robots.txt disallows this path"},
                         ensure_ascii=False))
        return 1
    title, text = html_to_text(curl_get(args.url))
    print(json.dumps({
        "url": args.url,
        "title": title,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "text": text[: args.max_chars],
        "truncated": len(text) > args.max_chars,
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
