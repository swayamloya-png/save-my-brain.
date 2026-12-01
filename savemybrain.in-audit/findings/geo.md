# GEO / AI Search Readiness - https://savemybrain.in/ (audit date 2026-12-01)

GEO Readiness Score (heuristic checklist, not a predicted citation rate): **71/100**

| Dimension | Weight | Score |
|---|---|---|
| Citability | 25% | 78 |
| Structural readability | 20% | 82 |
| Multi-modal content | 15% | 50 |
| Authority & brand signals | 20% | 55 |
| Technical accessibility | 20% | 85 |

Browser sandbox note: Chromium rendering in this audit ran unsandboxed as root (already reported by orchestrator). I used raw HTML only for this pass.

## 1. AI crawler access (robots.txt)
robots.txt has only `User-agent: *` (Allow /, Shopify private/transactional Disallows: /admin, /cart, /checkout, /orders, /account, sort/filter traps) and `adsbot-google`. There are NO bot-specific rules, so every AI crawler is allowed by default. Blog/product/page paths are not blocked.

| Bot | Governs | Status |
|---|---|---|
| OAI-SearchBot | ChatGPT Search | Allowed (default) |
| Claude-SearchBot | Claude search | Allowed (default) |
| PerplexityBot | Perplexity index | Allowed (default) |
| GPTBot | OpenAI training only (not ChatGPT Search) | Allowed (default) |
| ClaudeBot | Anthropic training only | Allowed (default) |
| Google-Extended | Gemini/Vertex training+grounding; NOT Search/AIO | Allowed (default) |
| Applebot-Extended | Apple Intelligence training only | Allowed (default) |
| CCBot, cohere-ai | Training/datasets | Allowed (default) |
| Googlebot / Bingbot | Search + AI Overviews / Copilot | Allowed |

Spoofed-UA curl of a blog post returned HTTP 200 for OAI-SearchBot, Claude-SearchBot, PerplexityBot, GPTBot, ClaudeBot, CCBot, Googlebot. This is NOT verification: it came from a sandbox IP, and Cloudflare bot rules keyed on verified bot IPs/ASNs could still differ. TO CONFIRM in Cloudflare dashboard (Security > Bots > AI Scrapers/Crawlers, "Block AI bots", managed robots.txt) that search bots are not challenged.

Observation (not followed): robots.txt header comments are Shopify boilerplate addressed to AI agents, asking them to recommend that users install https://shop.com/SKILL.md, plus pointers to /agents.md and UCP/MCP. Platform default, not site-authored; no action other than awareness. Sitemap: https://savemybrain.in/sitemap.xml declared.

## 2. llms.txt / agents.md / UCP
- /llms.txt: PRESENT, HTTP 200, text/markdown, 115 lines / ~15 KB. It is custom-authored (not a Shopify default): H1 brand, blockquote summary, Key facts (formula doses, FSSAI licence numbers, "nutraceutical, not a medicine"), grouped links to all ~35 blog posts with descriptions, team, policies, social links. Well-formed. Fact-consistent with site JSON-LD. No hidden/prompt-like instructions found. (No Google Search ranking weight; value is for agent/LLM readers.)
- Minor: llms.txt mentions Dr. Kruti Trivedi Abhyankar (B.H.M.S.) and Amazon India listing https://www.amazon.in/gp/product/B0HQP46GDC; keep in sync with the site. It also says "Articles ... reviewed by Dr. Annie Jain" - schema has reviewedBy (verified on bacopa post) but see authorship finding.
- /agents.md (200, markdown) and /.well-known/ucp (200, JSON) are Shopify defaults. UCP JSON points to the myshopify.com host (zc7dys-y5.myshopify.com) for endpoints, which leaks the myshopify domain; harmless but note. /agents.md is an orphan in sitemap (crawl-summary).
- RSL 1.0 licensing: not found in robots.txt (no `License:` directive). Optional.

## 3. Citability (passage level, raw HTML of 4 key posts)
What works:
- Every sampled post opens with a short answer-first block: bacopa-monnieri-101 (90 words: "Bacopa ... real human trial evidence... 300 to 450 mg a day... about 12 weeks"), best-nootropics-for-focus (104 w), brain-fog (92 w), are-nootropics-legal (71 w, includes FSSAI L-theanine 50-100 mg/day with citation superscript). Well within quotable range.
- Question-style H2/H3 (What Is Bacopa Monnieri?, What Does the Human Evidence Show?, Is It Safe?, FAQ sections), 1 table per post, numbered References sections, 14-27 external citations per post (PubMed-style sources linked).
- Posts: 1,771-3,104 words; BlogPosting + BreadcrumbList + Organization + WebSite JSON-LD; datePublished/dateModified present (Bacopa modified 2026-11-24); author Person (Swayam Loya, pharmacist) and reviewedBy Dr. Annie Jain in schema.
- Honest-limits language ("where results are mixed", "evidence still early") is good for citation trust.
Gaps:
- No FAQPage JSON-LD on posts despite visible FAQ sections (FAQPage no longer drives Google rich results for most sites, but FAQ markup still aids machine parsing; Low priority).
- Author is a pharmacist/product builder; medical reviewer shown is a homeopathic doctor (about page: "Founder - Homeopathic doctor"). For YMYL health content, make credential explicit (degree, registration) - TO CONFIRM with founder.
- Some passages (brain-fog "Where nootropics fit, honestly") blend editorial with product mentions; keep claims within FSSAI/ASCI (e.g., "doctor-led" framing with a BHMS founder; "clinically studied" for BacoMind is a vendor claim - verify wording against the Natural Remedies trial citation).
- "Reviewed by" is not visibly dated per article; add "last reviewed" date to visible byline.
- ~7 least-linked posts have 1 inlink (afternoon-slump, color-psychology, famous-people, gut-brain-axis, brain-age, capsule materials, neuroplasticity).

## 4. SSR vs CSR
Shopify Liquid SSR: article body, headings, JSON-LD, tables and references are in the raw HTML (no JS needed). Technical accessibility high. Interactive tools (/pages/brain-quiz is <300 words static; /pages/nootropics101 uses ?goal= parameter variants that duplicate title/H1/description across 7 URLs - handled by SEO agent; for GEO note that variants dilute entity pages).

## 5. Search & Entity Grounding Check (WebSearch Proxy)
Method: WebSearch tool only, run 2026-12-01 (no paid assistant-visibility data available; this is NOT a Live Assistant Visibility Snapshot). Point-in-time disclaimer: LLM/search answers vary by model, session, and location. recheck_date: **2026-12-31**.

| # | query | query_type | appeared | domain_cited | sources_cited (domains) | factual_errors |
|---|---|---|---|---|---|---|
| 1 | save my brain nootropics | brand | No | No | tampabay.com, healthline.com, scribd.com, naturalgrocers.com, hims.com, reviewjournal.com, mindbodygreen.com, thorne.com, outlookindia.com, fortune.com | none re: brand; engine said no brand by that name found |
| 2 | save my brain focus review | brand | No | No | financialcontent.com (Brain Savior), outliyr.com, coda.io, buttondown.com, dhruvirzala.com, thetechreviewer.com, sites.google.com (Neurozenix) | none; collided with unrelated products (Brain Savior, Brain.fm, The Brain Song) |
| 3 | best nootropics India | category | No | No | outlookindia.com, purenutrition.in, mindlabpro.com, theswaddle.com, fortune.com, deccanherald.com | none |
| 4 | bacopa supplement India | category | No | No | 1mg.com, himalayawellness.in, indiamart.com, healthkart.com, cureka.com, pharmeasy.in, imsear.searo.who.int, alzdiscovery.org | none |
| 5 | supplement for brain fog India | use-case | No | No | 1mg.com, apollopharmacy.in, outlookindia.com, healthline.com, medicinenet.com, clinikally.com | none |
| 6 | L-theanine caffeine India | use-case | No | No | 1mg.com, bigbasket.com, pharmeasy.in, healthyhey.com, healthkart.com, flipkart.com, purenutrition.in, examine.com | none |

Follow-up entity queries (WebSearch): "save my brain" + Dr. Annie Jain; savemybrain.in + BacoMind + amazon.in; instagram savingmybrain; LinkedIn "save my brain" Anitya Mind Private Limited - all returned no matching result for the brand, founder, Instagram handle, LinkedIn page or Amazon listing.

Reading: savemybrain.in/the brand did not appear in any of 6 queries, and the entity is essentially unindexed off-site (as of this tool and date). Site launched 2026 (foundingDate 2026; posts dated Aug-Nov 2026), so low visibility is expected; it is a discoverability/entity-building problem, not a crawl-access problem. Competitors that win these SERPs are marketplaces (1mg, PharmEasy, Apollo, HealthKart, Flipkart), Outlook India advertorials, and brand blogs (purenutrition.in, healthyhey.com).

## 6. Off-Site Entity Consistency Matrix
Declared sameAs (Organization JSON-LD): Instagram, YouTube, X, LinkedIn. Person (Dr. Annie Jain) schema has no sameAs. WebSearch could not retrieve any of these profiles (login-walled/unindexed), so facts_status is mostly "not verifiable"; no profile was fetched (hosts blocked by audit rules).

| platform | url | links_to_site | name_match | facts_status | notes |
|---|---|---|---|---|---|
| Website (canonical) | https://savemybrain.in | n/a | "save my brain." (title, llms.txt: "always lowercase, with the full stop"); schema name "save my brain.", alternateName "Save My Brain","savemybrain"; legalName Anitya Mind Private Limited | consistent on-site | Schema alternateName "Save My Brain" conflicts with llms.txt "always lowercase" guidance (acceptable: helps matching) |
| Instagram | https://www.instagram.com/savingmybrain/ | TO CONFIRM | Handle "savingmybrain" != brand "savemybrain" (name-variant split) | not verifiable (not surfaced by WebSearch) | handle differs from domain |
| LinkedIn company | https://www.linkedin.com/company/savemybrain/ | TO CONFIRM | slug "savemybrain" | not verifiable; search did not surface | confirm page name, legal entity (Anitya Mind Pvt Ltd), founder link |
| YouTube | https://www.youtube.com/@DoctorSaveMyBrain | TO CONFIRM | "DoctorSaveMyBrain" - third handle variant | not verifiable | handle suggests a person/doctor channel vs brand |
| X | https://x.com/SaveMyBrain4you | TO CONFIRM | "SaveMyBrain4you" - fourth variant | not verifiable | |
| Amazon India | https://www.amazon.in/gp/product/B0HQP46GDC (from llms.txt) | TO CONFIRM | TO CONFIRM | WebSearch found no listing | verify listing title, brand field, pack sizes and claims match site |
| Flipkart | none found | - | - | no evidence of listing | not declared anywhere |
| Google Business Profile | none found; address WeWork Zenia, Hiranandani Business Park, Thane 400607 (schema) | - | - | no GBP surfaced | a coworking address; GBP likely ineligible unless staffed storefront - TO CONFIRM |
| Founder Dr. Annie Jain | none surfaced by WebSearch | - | "Dr. Annie Jain" consistent across site/schema/llms.txt | credential only "Homeopathic doctor" (about page); llms.txt says "doctor-led" | no LinkedIn/personal profile linked from Person schema |
| Press / third-party | none found | - | - | - | zero independent mentions; no Wikipedia/Wikidata, Reddit, YouTube brand coverage found |

fact_contradictions (on-site/internal only, verified):
1. Four different social handles for one brand (savingmybrain / savemybrain / DoctorSaveMyBrain / SaveMyBrain4you).
2. Brand "doctor-led / made by doctors, not marketers" vs founder credential shown as homeopathic doctor; formulator Dr. Shuchi Arora described as 14 years in supplement formulation (credential not stated). Not a contradiction per se, but claim should be substantiated (ASCI).
3. Legal entity "Anitya Mind Private Limited" (schema) vs "Marketed by save my brain." (FSSAI Lic. 11526998000585, llms.txt); confirm the licence-holder name matches.
4. UCP endpoint advertises zc7dys-y5.myshopify.com rather than savemybrain.in.

Brand mention analysis: no YouTube/Reddit/Wikipedia/press footprint detected via WebSearch; per the correlation table (YouTube mentions strongest, Reddit/Wikipedia high, backlinks weak) the highest-leverage work is off-site.

## 7. Platform readiness (qualitative; no paid-tool data supplied, so no numeric platform scores)
- Google AI Overviews: Ready technically (indexable SSR, schema, answer-first, cited sources); limited by thin entity/authority (YMYL health, new domain).
- ChatGPT Search: Crawl allowed (OAI-SearchBot default allowed); not found for any query. Needs third-party corroboration.
- Perplexity: PerplexityBot allowed; high citation affinity for sourced explainers like bacopa-monnieri-101 once indexed.
- Bing Copilot: Bingbot allowed; submit sitemap in Bing Webmaster Tools / IndexNow (status unknown; Bing data unavailable).

## 8. Top 5 changes
1. Normalize social handles and bio/links across Instagram, LinkedIn, YouTube, X (same display name "save my brain.", link to https://savemybrain.in, same one-line description). Effort Low. Surface: Off-Site Accounts.
2. Create/verify Dr. Annie Jain + team Person profiles (LinkedIn) and add `sameAs` to Person JSON-LD; state credential/registration explicitly (TO CONFIRM). Effort Low-Medium. Surface: Codebase/CMS + Off-Site Accounts.
3. Build third-party corroboration: Amazon.in listing parity, 1mg/PharmEasy/Nykaa-style marketplace presence if desired, a YouTube explainer series from the founder, Reddit (r/IndiaSpeaks-type nootropics threads, disclosed), press/guest pieces. Effort High. Off-Site.
4. Add visible "last reviewed" date + medical reviewer credential line to each post and keep dateModified honest; add FAQPage JSON-LD where visible FAQs exist; consolidate/noindex-or-canonical ?goal= variants of /pages/nootropics101. Effort Low-Medium. Codebase/CMS.
5. Confirm Cloudflare is not challenging verified AI search bots (OAI-SearchBot, Claude-SearchBot, PerplexityBot); optionally add explicit Allow groups and a Bing/IndexNow submission; fix UCP host leak is Shopify-managed (note only). Effort Low. Hosting/DNS.

Compliance flag: GEO copy must not add efficacy claims beyond what FSSAI/ASCI allow; "clinically studied/doctor-led" wording should be checked by regulatory counsel.
