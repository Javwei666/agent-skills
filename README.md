# agent-skills

**Five small, audited skills for AI agents: vet before you install, verify before you share, prove before you claim done.**
**五个小而经过审计的 Agent 技能：装之前先审、分享之前先核、说完成之前先验。**

These skills were distilled from daily use with a personal AI agent.
Each one is a method, not a framework: a `SKILL.md` playbook (plus a
tiny standard-library script where one helps), no dependencies, no
install scripts, no accounts, no network calls except the one skill
whose whole job is fetching a public page you name.

这些技能来自与个人 AI Agent 的日常实战。每个都是方法而非框架：
一份 `SKILL.md` 手册（必要时带一个标准库小脚本），零依赖、
无安装脚本、不绑账号；除「抓取你指定的公开页面」那个技能外，
都不联网。

## Install / 安装

```bash
npx skills add Javwei666/agent-skills
```

Claude Code:

```text
/plugin marketplace add Javwei666/agent-skills
/plugin install agent-skills@javwei666
```

Or manually copy any `skills/<name>/` folder into your agent's skills
directory (e.g. `~/.claude/skills/` or `~/.codex/skills/`).
也可以手动复制 `skills/<name>/` 到你的 Agent 技能目录。

## The skills / 技能清单

| Skill | What it does 做什么 | Use it when 适用场景 |
|---|---|---|
| [capability-scout](skills/capability-scout/SKILL.md) | Six-dimension safety/cost/fit scoring for external skills & plugins before adopting them 对外部技能/插件做安全、成本、契合六维打分 | Someone recommends a skill, plugin, or MCP server; fake-skill scares 有人推荐技能/插件时；防假技能 |
| [social-picks-curation](skills/social-picks-curation/SKILL.md) | Curate few worthwhile posts, each verified against its official source 精选少量帖子并逐条核官方源 | Timeline digests, curated shares 时间线精选分享 |
| [agent-ops-review](skills/agent-ops-review/SKILL.md) | Plan by risk, debug by root cause, verify with fresh evidence 按风险规划、查根因、拿新证据验收 | Complex multi-step agent work 复杂多步任务 |
| [web-data-collection](skills/web-data-collection/SKILL.md) | Compliant public-page collection: robots, rate limits, no bypass 合规采集公开页：守 robots、限速、不绕墙 | Batch-reading public pages 批量读公开页面 |
| [ui-ux-design](skills/ui-ux-design/SKILL.md) | Style/palette/typography as a system, contrast-checked 风格配色字体成系统、查对比度 | Building pages & apps 做页面和应用 |

Companion repo: [ppt-studio-skill](https://github.com/Javwei666/ppt-studio-skill)
— scene-first presentation routing (editable PPTX / HTML slides / Gamma).
姊妹仓库 ppt-studio-skill：按场景选路线的 PPT 技能。

## Install / 安装使用

Works with any agent that supports the `SKILL.md` convention
(Claude Code, Codex, Cursor, and similar). Pick only the skills you
need — each folder is self-contained.

适用于支持 `SKILL.md` 约定的 Agent（Claude Code、Codex、Cursor 等）。
按需取用，每个技能文件夹自包含。

```bash
git clone https://github.com/Javwei666/agent-skills.git
# copy the skills you want into your agent's skills directory, e.g.:
#   Claude Code: ~/.claude/skills/<name>/SKILL.md
#   Codex:       ~/.codex/skills/<name>/SKILL.md
```

Or download a single `SKILL.md` and place it wherever your agent
loads skills from. Scripts are optional helpers; read them before
running — that is literally what capability-scout teaches.

也可以只下载单个 `SKILL.md` 放到你的 Agent 加载技能的目录。
脚本是可选辅助，运行前先读一遍——这正是 capability-scout 教的事。

## How this was made / 来源与致谢

Methods were absorbed and rewritten in our own words after auditing
the sources; no third-party code, templates, or text are included.
See [docs/selection.md](docs/selection.md) for why these five were
chosen and what was left out.

方法经审计后吸收改写，不含第三方代码、模板或原文。
选这五个、舍弃其余的理由见 docs/selection.md。

- capability-scout — scoring rubric adapted from the plugin-eval
  method in [openai/plugins](https://github.com/openai/plugins).
- agent-ops-review — planning/debugging/verification methods adapted
  from the superpowers plugin in openai/plugins.
- web-data-collection — compliance-first subset inspired by
  [Scrapling](https://github.com/D4Vinci/Scrapling) (BSD-3), with its
  anti-bot bypass deliberately excluded.
- ui-ux-design — system-first design method adapted from
  nextlevelbuilder/ui-ux-pro-max-skill (MIT) and the product-design
  plugin in openai/plugins; palette data is a small curated set.
- social-picks-curation — distilled from daily curation practice,
  including a correction after sharing a deprecated project.

## License / 许可证

MIT — see [LICENSE](LICENSE). Copyright (c) 2026 Javwei666.
