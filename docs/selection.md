# Selection notes / 取舍说明

Why these five skills are in this repo, and why the rest of the
author's skill library is not (yet). The discipline is the point:
a skill earns open-sourcing when it is general, auditable, and free
of personal data, accounts, and third-party code.

为什么选这五个、其余为什么暂不开源。取舍本身就是纪律：
技能要通用、可审计、不含个人数据与账号、不含第三方代码，
才配开源。

## Included / 已收录

- **capability_scout** — the highest ecosystem value right now:
  fake and malicious skills are circulating, and "read it before
  you install it" needs a concrete rubric, not vibes.
- **social_picks_curation** — small, general, and battle-tested,
  including a public correction workflow when a pick turns out stale.
- **agent_ops_review** — verification discipline transfers to any
  agent and any task; no personal workflow assumptions remain after
  generalization.
- **web_data_collection** — compliance-first collection is the
  opposite of most scraping skills; the script enforces robots.txt
  and refuses bypasses by design.
- **ui_ux_design** — system-first design with computed contrast;
  the helper script's palette set is small and curated, not copied.

## Not included (yet) / 暂未收录

- **ppt_studio** — already open-sourced separately as
  [ppt-studio-skill](https://github.com/Javwei666/ppt-studio-skill).
- **deal_radar** — wired to the author's personal deal sources,
  schedules, and preferences; needs a generalization pass first.
- **cloudflare_deploy** — account- and credential-adjacent; deploy
  skills deserve their own security review before publishing.
- **long_video_studio** — depends on external generation services
  and paid routes; not dependency-free enough yet.
- **browser_game_studio** — fine method, but overlaps ui_ux_design
  and web_app_builder; will ship when it stands on its own.
- **perspective_analysis** — useful but niche, and its source
  attribution needs a careful pass before publishing.
- **web_app_builder** — the largest skill, still evolving weekly;
  publishing now would freeze a moving target.

## Audit standard / 审计标准

Every included skill was checked for: source and license of any
absorbed method, scripts with no network exfiltration or credential
access, no personal names/paths/accounts, and a runnable harmless
test for each bundled script.
