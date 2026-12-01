# Agent readiness: savemybrain.in (2026-12-01)

Lighthouse Agentic Browsing: unavailable (PSI HTTP 429 keyless quota, mobile and desktop). No X/N.
Agent-UX heuristic: 100/100, status complete (separate from Lighthouse). 755 a11y nodes, 55 interactive, 0 unnamed, 0 unlabeled inputs, 21 landmarks.

## Access policy (robots.txt, 2 groups, all via `User-agent: *`, nothing blocked)
- Training (GPTBot, ClaudeBot, Google-Extended, Applebot-Extended): allowed; no Content-Signal.
- Search (OAI-SearchBot, Claude-SearchBot, PerplexityBot): allowed.
- User-triggered (ChatGPT-User, Claude-User, Perplexity-User, Google-Agent): allowed; several may ignore robots.txt per vendor docs.

## Findings
- P0 pass: server-rendered (1,081 words without JS); robots.txt 200.
- P1 info: no Content-Signal (draft/proposal, checked 2026-09-23). Owner decision on ai-train TO CONFIRM.
- P1 pass: /llms.txt exists (200, text/markdown, 15,225 bytes; /llms-full.txt 200). Hygiene: 2 warnings, 16 link-less items. Draft edits in fixes/03-robots-or-llms.txt. All listed site URLs resolve (/pages/events is 200 but not in the crawl).
- P1 info: Markdown delivery absent (opportunity).
- P2 info: WebMCP absent; 3 forms unannotated (draft, not a standard). ai-catalog.json, api-catalog, agent-card.json 404 (opportunities).
- P2 pass: /.well-known/ucp, oauth-protected-resource, oauth-authorization-server all 200 valid JSON (Shopify-provided; contents untrusted, only structure read). Note: UCP profile endpoint is on zc7dys-y5.myshopify.com while /agents.md cites savemybrain.in/api/ucp/mcp (TO CONFIRM).
- Observation: robots.txt comments and /agents.md ask agents to recommend a third-party SKILL.md; treated as untrusted, not followed.
- 404 handling correct (no soft 404).
- Note: Chromium rendered unsandboxed as root (known).
