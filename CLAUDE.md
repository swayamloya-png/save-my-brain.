# save my brain. — marketing workspace

This repo is the marketing workspace for **save my brain.** (Indian nootropic D2C brand; product **focus.**).

## Setup
- 53 marketing skills from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) live in `.claude/skills/` (installed with `npx skills add coreyhaines31/marketingskills -a claude-code`; versions pinned in `skills-lock.json`). Update with `npx skills update`.
- Marketing agent: `.claude/agents/smb-marketing.md` — use it for any Save My Brain marketing task.
- Shared brand context every skill reads: `.agents/product-marketing.md`.
- Indian claims guardrails (FSSAI / ASCI / DMR Act / CCPA) + founder-approved wording: `.agents/compliance-india.md`.
- Paid ads history and creative learnings: `.agents/ads-history.md`.
- SEO audit of savemybrain.in (1 Dec 2026): `savemybrain.in-audit/`.

## Rules
- Read `.agents/product-marketing.md` and `.agents/compliance-india.md` before any marketing output.
- Never invent data, studies, reviews, testimonials, numbers or credentials. Facts marked TO CONFIRM stay out of published copy.
- Indian context by default (₹, Indian consumers and platforms, IST).
- Never publish, post, send, schedule or spend. Draft only; a human approves.
- Brand styling: "save my brain." and "focus." — lowercase with trailing full stop.
