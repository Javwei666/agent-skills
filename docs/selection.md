# Selection notes / 取舍说明

Why these five skills are in this repo, and why the rest of the
author's skill library is not (yet). The discipline is the point:
a skill earns open-sourcing when it is general, auditable, and free
of personal data, accounts, and third-party code.

为什么选这五个、其余为什么暂不开源。取舍本身就是纪律：
技能要通用、可审计、不含个人数据与账号、不含第三方代码，
才配开源。

## Included / 已收录

- **capability-scout** — the highest ecosystem value right now:
  fake and malicious skills are circulating, and "read it before
  you install it" needs a concrete rubric, not vibes.
- **social-picks-curation** — small, general, and battle-tested,
  including a public correction workflow when a pick turns out stale.
- **agent-ops-review** — verification discipline transfers to any
  agent and any task; no personal workflow assumptions remain after
  generalization.
- **web-data-collection** — compliance-first collection is the
  opposite of most scraping skills; the script enforces robots.txt
  and refuses bypasses by design.
- **ui-ux-design** — system-first design with computed contrast;
  the helper script's palette set is small and curated, not copied.

## Not included (yet) / 暂未收录

- **ppt-studio** — already open-sourced separately as
  [ppt-studio-skill](https://github.com/Javwei666/ppt-studio-skill).
- **deal-radar** — wired to the author's personal deal sources,
  schedules, and preferences; needs a generalization pass first.
- **cloudflare-deploy** — account- and credential-adjacent; deploy
  skills deserve their own security review before publishing.
- **long-video-studio** — depends on external generation services
  and paid routes; not dependency-free enough yet.
- **browser-game-studio** — fine method, but overlaps ui-ux-design
  and web-app-builder; will ship when it stands on its own.
- **perspective-analysis** — useful but niche, and its source
  attribution needs a careful pass before publishing.
- **web-app-builder** — the largest skill, still evolving weekly;
  publishing now would freeze a moving target.

## Audit standard / 审计标准

Every included skill was checked for: source and license of any
absorbed method, scripts with no network exfiltration or credential
access, no personal names/paths/accounts, and a runnable harmless
test for each bundled script.
