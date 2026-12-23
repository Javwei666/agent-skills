---
name: web-data-collection
description: Collect public web page data compliantly — robots.txt and terms first, rate-limited, no stealth bypass, no cookies or login walls. Use when the user asks to scrape, crawl, batch-read, or export public pages, 采集公开网页数据, or build a dataset from public sources. Records sources and exports clean text or Markdown.
---

# Web Data Collection

Adapted 2026-12-20 from the useful parts of Scrapling
(github.com/D4Vinci/Scrapling, BSD-3) without its anti-bot bypass,
fingerprint spoofing, proxy rotation, or cookie/session persistence.

## Choose the lightest route first

- One page or a quick fact: use `a page reader`, a web fetch tool,
  or a real browser. Do not scrape what a search already answers.
- A public API, RSS feed, or official export beats HTML scraping.
- Batch collection of public pages: use `scripts/fetch_public.py`,
  one URL at a time, with a pause between requests to the same host.

## Compliance rules

- Check the site's robots.txt and terms before batch collection; the
  script refuses paths robots.txt disallows for `*`.
- Never bypass logins, paywalls, CAPTCHAs, or bot walls; never spoof
  fingerprints, rotate proxies to evade limits, or import/export
  cookies. If a site blocks collection, stop and tell the user.
- Keep volume close to ordinary browsing: small batches, delays,
  cache results, and do not re-fetch unchanged pages.
- Personal data from public pages is still personal data: collect the
  minimum, do not build profiles of private individuals, and do not
  republish contact details.
- Record source URL and fetch time with every dataset; prices,
  availability, and rankings are snapshots, not guarantees.

## Script

```text
python3 skills/web-data-collection/scripts/fetch_public.py <url> [--max-chars N]
```

Fetches one public URL (no cookies, no login),
strips markup to readable text, and prints JSON with url, title,
fetched_at, and text. JavaScript-heavy pages belong in the live
browser instead.
