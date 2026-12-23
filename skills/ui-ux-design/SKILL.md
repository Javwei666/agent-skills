---
name: ui-ux-design
description: Choose a coherent visual direction for pages and apps: style, color palette with computed contrast checks, typography pairing, spacing, and accessibility. Use when designing or redesigning a website, landing page, dashboard, or app UI, 配色, 排版, or reviewing visual quality. System-first decisions, not decoration.
---

# UI/UX Design

Adapted 2026-12-20 from the method of nextlevelbuilder/ui-ux-pro-max-skill
(MIT): pick style, palette, and typography as a system before building,
instead of defaulting to generic AI-looking pages. Data here is a small
curated set, not their catalog; no paid premium tier, no auto-update.

## Workflow

1. Name the product type, audience, and mood in one sentence. The
   visual direction must serve that, not decorate around it.
2. Pick one style direction and stick to it across the whole surface:
   layout density, corner radius, shadow depth, and motion all follow
   from that choice.
3. Pick a palette with roles (background, surface, text, muted,
   accent, on-accent) and verify text contrast is at least 4.5:1
   before using it. `scripts/design_pick.py` suggests combinations
   and computes contrast ratios.
4. Pair at most two typefaces: one for headings, one for body, with a
   clear size scale. Chinese interfaces need a font stack that renders
   Chinese well; Latin display fonts alone are not enough.
5. Design light and dark themes together when the surface supports
   both; never hard-code white backgrounds with gray text.
6. Check the boring essentials before calling it done: focus states,
   touch target size, empty/loading/error states, text overflow at
   narrow widths, and no emoji as UI icons.

## Prototype workflow (product-design, adapted 2026-12-21)

Method adapted from the product-design plugin in
github.com/openai/plugins, rewritten in our own words.

1. Brief before pixels: confirm target (component, screen, flow,
   or whole product), intended user, surface, goal, and hard
   constraints. Do not generate concepts until the brief is clear;
   a vague brief produces pretty but useless directions.
2. Explore directions: produce 2-3 distinct visual directions
   (concept images or quick mockups) from the brief, reusing any
   references the user supplied (screenshots, links, brand assets).
   Inspect only the references the task needs.
3. The user picks a direction; that pick becomes the spec. Build the
   prototype to match it instead of re-deciding layout mid-build.
4. Design QA before handoff: put the chosen concept and a
   screenshot of the built result side by side and list visible
   differences by severity; fix, re-screenshot at the same
   viewport, compare again. Build success is not design QA.
5. Audit existing flows from evidence: capture screenshots of
   each step first, tie every UX/accessibility finding to a
   specific screenshot, and state what screenshots cannot prove.

## Screenshot / page to code

- Image-to-code: only start from a selected visual target
  (screenshot, mockup, concept image), never from a text brief
  alone. Extract layout grid, spacing, type scale, and palette
  roles first, then implement responsively; verify by the
  side-by-side QA loop above.
- URL-to-code (recreating a live page): only for sites the user owns
  or has permission to recreate, and respect the site's terms.
  Learn layout and interaction ideas; never copy another site's
  text, images, logos, or brand assets into the user's product —
  replace with their own content and identity. If the page shows a
  login wall, block, or wrong content, stop and report what is
  visible instead of guessing the design.

## Script

```text
python3 skills/ui-ux-design/scripts/design_pick.py --mood calm --industry finance
python3 skills/ui-ux-design/scripts/design_pick.py --contrast "#1a1a2e" "#f5f5f0"
```
