# Agent readiness re-audit: savemybrain.in (2026-12-02)
Previous: 2026-12-01.

Lighthouse Agentic Browsing: unavailable (PSI HTTP 429 keyless daily quota, mobile and desktop). No X/N.
Agent-UX heuristic: 100/100, status complete (separate from Lighthouse). 755 a11y nodes, 55 interactive, 0 unnamed, 0 unlabeled inputs, 21 landmarks. Unchanged.

## Access policy (robots.txt, 2 groups, all via `User-agent: *`, nothing blocked)
- Training (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended): allowed; no Content-Signal.
- Search (OAI-SearchBot, Claude-SearchBot, PerplexityBot): allowed.
- User-triggered (ChatGPT-User, Claude-User, Perplexity-User, Google-Agent): allowed; several may ignore robots.txt per vendor docs.

## Previous findings status
- Server rendering / robots.txt reachable (P0 pass): Fixed/n.a., still pass (1,081 words without JS; robots 200).
- No Content-Signal (P1 info, draft, checked 2026-09-23): Not fixed (owner decision on ai-train still TO CONFIRM; optional).
- llms.txt (P1 pass): Still pass; updated (16,485 bytes, was 15,225; lists /pages/authors). Hygiene: 1 warn (line 7 "Brand ... Website: https:/..." not written as [name](url)), 17 link-less items, 1 link-not-at-start (contact line). Previously 2 warnings, 16 link-less: Partly improved, cosmetic only.
- Markdown delivery absent (opportunity): Not fixed; /index.md returns HTML 200 (not Markdown). Optional.
- WebMCP absent, 3 forms unannotated (product_form, smw-form, smw-shopify): Not fixed (draft, opportunity). ai-catalog.json, api-catalog, agent-card.json 404 (opportunities).
- /.well-known ucp, oauth-protected-resource, oauth-authorization-server: still 200 valid JSON. UCP host vs /agents.md endpoint mismatch: not re-verified, remains TO CONFIRM.
- Observation (untrusted SKILL.md recommendation in robots.txt and /agents.md): unchanged, not followed.
- 404 handling: still correct (404, no catch-all).

## Findings (current)
- P0 pass: server-rendered; robots.txt 200.
- P1 info: no Content-Signal (draft proposal, checked 2026-09-23).
- P1 pass: llms.txt valid per Lighthouse rules; minor format notes above.
- P1 info: Markdown delivery absent (opportunity, not a defect).
- P2 info: WebMCP absent (W3C CG draft); ai-catalog.json absent (draft). Opportunities.
- P2 pass: well-known documents valid.
- Note: Chromium rendered unsandboxed as root on this system (known, reported).

Change since last audit: none material for agent readiness; new pages (/pages/authors, 4 articles) are server-rendered storefront pages covered by the same policy.
