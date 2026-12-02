# GEO / AI Search Readiness - RE-AUDIT - https://savemybrain.in/ (2026-12-02; previous audit 2026-12-01)

GEO Readiness Score (heuristic checklist, not a predicted citation rate): **74/100** (previous 71)

| Dimension | Weight | Now | Prev |
|---|---|---|---|
| Citability | 25% | 80 | 78 |
| Structural readability | 20% | 84 | 82 |
| Multi-modal content | 15% | 50 | 50 |
| Authority & brand signals | 20% | 62 | 55 |
| Technical accessibility | 20% | 88 | 85 |

Sandbox note: no browser rendering used in this pass (raw HTML via curl); the orchestrator already reported unsandboxed Chromium.
Timing note: this re-audit runs about one day after the changes. Search/assistant visibility changes are NOT expected yet (crawl, indexing and third-party corroboration take weeks), so the grounding results below are a baseline, not a measure of the fixes.

## 1. AI crawler access (unchanged, healthy)
robots.txt: `User-agent: *` (Allow /, Shopify transactional Disallows) plus `adsbot-google`; no bot-specific rules; Sitemap declared. All AI crawlers allowed by default: OAI-SearchBot (ChatGPT Search), Claude-SearchBot (Claude search), PerplexityBot (Perplexity) = allowed; GPTBot, ClaudeBot, CCBot, cohere-ai (training) = allowed; Google-Extended (Gemini training/grounding, not Search/AIO) and Applebot-Extended (Apple Intelligence training only) = allowed; Googlebot/Bingbot = allowed. Spoofed-UA curl of a new article returned 200 for OAI-SearchBot, Claude-SearchBot, PerplexityBot, GPTBot, Googlebot (sandbox IP; not verification). TO CONFIRM in Cloudflare (Security > Bots) that verified AI search bots are not challenged. robots.txt Shopify boilerplate addressed to AI agents still present: observation only, not followed. RSL 1.0: none (optional).

## 2. llms.txt
PRESENT, 200, text/markdown, 122 lines / 16.5 KB (was 115 / ~15 KB). Well-formed, factual, no hidden or prompt-like instructions. Updated: all 4 new articles listed with descriptions, /pages/authors linked, Walpar Wellness manufacturer + FSSAI licences, "reviewed articles name Dr. Annie Jain as reviewer" (accurate wording). Remaining: the "Agent instructions" link points to Shopify-default /agents.md (200); /.well-known/ucp still 200 (Shopify-managed, myshopify host in endpoints, note only). llms.txt gives no Google ranking weight. Minor: it still names "doctor-led" (owner-confirmed wording) and does not mention Anitya Mind Private Limited as brand owner (schema does) - optional.

## 3. Citability (new article + /pages/authors + re-sample)
New article /blogs/resources/natural-vs-synthetic-caffeine: 1,247 words, answer-first "The short answer" block directly after byline, "Key takeaways" list, 1 comparison table, question-style FAQ (4 Qs), 3 references (14 distinct external links on page incl. nav/footer), "Keep reading" topic-hub block, cover image with alt. BlogPosting JSON-LD with author Person (url -> /pages/authors#swayam-loya, jobTitle, alumniOf BITS Pilani), visible "Written by ... Published: December 2026" byline. Title "natural vs synthetic caffeine: what differs - save my brain." fits the title rule.
Observations on the new article:
- No `reviewedBy` and no visible reviewer line: consistent with llms.txt ("reviewed articles"), but it is unclear whether it was reviewed. Authors page claims Dr. Annie Jain is "Reviewer for 35 articles"; this article makes ~36+. TO CONFIRM whether review is pending (YMYL).
- Thinner sourcing than older posts (3 references vs 14-27 external citations on bacopa-monnieri-101); the headline statistic ("46% of products off by >20%", "2027 study, 75 samples") rests on one reference (Yanay et al., Rapid Commun Mass Spectrom 41(2), e70201). The "2027" date is odd for a Dec 2026 post (may be a journal volume/e-pub year); verify the citation before it is quoted by assistants.
- Statistic claims are inline-numbered, good for attribution.
Bacopa-monnieri-101 re-sample: 2,567 words, dateModified 2026-12-02 (updated), author + reviewedBy (Dr. Annie Jain) now both carry `url` to /pages/authors anchors; "Keep reading" block present; 23 external links; FAQ and table present. No FAQPage JSON-LD (still absent; Low).
/pages/authors: 823 words, ProfilePage JSON-LD with hasPart Person for Swayam Loya, Mihika Degwekar, Dr. Annie Jain (stable @id values reused by article schema, anchors per person, descriptions, jobTitle, worksFor, alumniOf for Swayam), per-author article lists, "Reviewer for 35 articles". Good entity hub. Gaps: Person nodes have no `sameAs` (no LinkedIn etc.); credentials for reviewer deliberately not displayed (owner decision, not a defect, but it caps E-E-A-T signal for YMYL); Person `@id` points to about-us#... while `url` points to authors#... (works, slightly split); page `<title>` is "Our writers and reviewers - save my brain." fine.

## 4. SSR vs CSR
Unchanged: Liquid SSR; article body, headings, tables, references, JSON-LD all in raw HTML. Authors page content and schema also server-rendered. Technical accessibility high.

## 5. Search & Entity Grounding Check (WebSearch Proxy)
Run 2026-12-02 with the same 6 queries, WebSearch only (NOT a Live Assistant Visibility Snapshot). Point-in-time disclaimer: LLM/search answers vary by model, session, and location. recheck_date: **2027-01-01** (+30 days; compare again then). Expectation: no change after one day.

| # | query | query_type | appeared | domain_cited | sources_cited | factual_errors |
|---|---|---|---|---|---|---|
| 1 | save my brain nootropics | brand | No | No | tampabay.com, scribd.com, healthline.com, fortune.com, naturalgrocers.com, hims.com, reviewjournal.com, thorne.com, mindbodygreen.com, bulletproof.com | none; engine found nothing called "Save My Brain" |
| 2 | save my brain focus review | brand | No | No | coda.io (Brain Song), buttondown.com, outliyr.com, financialcontent.com (Brain Savior), brain.fm, thetechreviewer.com, sites.google.com (Neurozenix), dhruvirzala.com | none; collides with Brain.fm, Brain Song, Brain Savior |
| 3 | best nootropics India | category | No | No | outlookindia.com, purenutrition.in, mindlabpro.com, fortune.com, theswaddle.com, tribuneindia.com, deccanherald.com, jpost.com | none |
| 4 | bacopa supplement India | category | No | No | himalayawellness.in, 1mg.com, indiamart.com, cureka.com, healthyhey.com, healthkart.com, smytten.com, merckmanuals.com, alzdiscovery.org | none |
| 5 | supplement for brain fog India | use-case | No | No | 1mg.com, apollopharmacy.in, clinikally.com, outlookindia.com, healthline.com, medicinenet.com, m3india.in | none |
| 6 | L-theanine caffeine India | use-case | No | No | 1mg.com, bigbasket.com, pharmeasy.in, apollopharmacy.in, healthkart.com, healthyhey.com, flipkart.com, purenutrition.in, examine.com | none |

Result: identical to baseline (0/6 appeared, 0/6 domain cited). Entity still unindexed off-site for this tool. Not a regression and not expected to move within 24 hours.

## 6. Off-Site Entity Consistency Matrix
sameAs declared in Organization JSON-LD (unchanged, 4 profiles). I did not fetch profiles (hosts blocked); WebSearch surfaced none of them. Statuses are therefore "not verifiable", same as baseline.

| platform | url | links_to_site | name_match | facts_status | notes |
|---|---|---|---|---|---|
| Website | https://savemybrain.in | n/a | "save my brain." consistent in title, schema, llms.txt | consistent; manufacturer/brand-owner facts now aligned per owner | alternateName "Save My Brain" kept (helps matching) |
| Instagram | instagram.com/savingmybrain/ | TO CONFIRM | handle "savingmybrain" differs | not verifiable | Not fixed |
| LinkedIn | linkedin.com/company/savemybrain/ | TO CONFIRM | slug ok | not verifiable | |
| YouTube | youtube.com/@DoctorSaveMyBrain | TO CONFIRM | variant handle | not verifiable | |
| X | x.com/SaveMyBrain4you | TO CONFIRM | variant handle | not verifiable | |
| Amazon India | amazon.in/gp/product/B0HQP46GDC (llms.txt) | TO CONFIRM | TO CONFIRM | no search hit | |
| Google Business Profile | none found | - | - | - | coworking address; eligibility TO CONFIRM |
| Founder / team Person | savemybrain.in/pages/authors | yes (on-site) | consistent across articles, authors page, llms.txt | no sameAs on Person | improved on-site, still no off-site profile links |
| Press / Wikipedia / Reddit / YouTube coverage | none found | - | - | - | unchanged |

fact_contradictions: (1) four social handle variants for one brand (unchanged); (2) Person @id (about-us#...) vs url (authors#...) split, cosmetic; (3) authors page says reviewer of 35 articles while the library now has more articles and the newest shows no review marker - TO CONFIRM; (4) UCP endpoint myshopify host (Shopify default). Dropped as defects per owner: doctor-made wording, undisplayed doctor credentials, Walpar/Anitya roles.

## 7. Platform readiness (qualitative; no paid-tool data)
Google AIO: technically ready, stronger author entity than yesterday; limited by new-domain authority. ChatGPT Search / Perplexity / Bing Copilot: crawl allowed; not surfaced for any query yet; needs third-party corroboration. Bing Webmaster/IndexNow status unknown.

## 8. Previous findings status
1. Normalize social handles/bios (Off-Site): Not fixed (sameAs unchanged; off-site not verifiable).
2. Person profiles + sameAs on Person JSON-LD, explicit credentials: Partly fixed (authors page, ProfilePage, Person urls added; no sameAs; credentials deliberately hidden by owner).
3. Third-party corroboration (Amazon parity, YouTube, Reddit, press): Not fixed (zero footprint in 6 queries; too early).
4. Visible "last reviewed" date + reviewer line; FAQPage JSON-LD; nootropics101 ?goal= variants: Partly fixed (authors page says reviewed articles show the review date; byline now shows Written by/Published; bacopa dateModified honest; FAQPage still absent; ?goal= variants not re-checked here, SEO agent scope).
5. Cloudflare bot check / explicit Allow / Bing-IndexNow: Not fixed / unverifiable (no dashboard access; spoofed UAs return 200).
6. llms.txt sync (Kruti Trivedi, Amazon link, reviewer wording): Fixed for new content (new posts, authors page, manufacturer, reviewer wording); Amazon link and consultant remain as before (TO CONFIRM).
7. ~7 posts with 1 inlink: Fixed (topic-hub "Keep reading" blocks on all articles; confirmed on 2 sampled posts).
8. Multi-modal (1-2 images/article, no video): Not fixed (cover alt texts added; Low impact on score).
9. UCP myshopify host leak: Not fixed (Shopify-managed).
10. "Reviewed by" not dated in schema: Partly fixed (reviewedBy has url; dated review shown visibly per authors page, not in schema).

## 9. Top 5 changes
1. Verify and complete review status of the new article; add reviewedBy + visible review date, and add 3-5 more primary sources to natural-vs-synthetic-caffeine (verify the Yanay et al. citation/year). Low. Codebase/CMS.
2. Add `sameAs` (LinkedIn etc.) to Person nodes on /pages/authors and unify the @id/url pattern. Low. Codebase/CMS + Off-Site.
3. Normalize the four social handles/bios, link each to savemybrain.in. Low. Off-Site Accounts.
4. Build third-party corroboration (Amazon listing parity, founder YouTube explainers, disclosed Reddit/press). High. Off-Site.
5. Confirm Cloudflare does not challenge OAI-SearchBot/Claude-SearchBot/PerplexityBot; submit sitemap to Bing/IndexNow; consider FAQPage JSON-LD. Low. Hosting/DNS + Codebase.

Compliance flag: keep GEO copy within FSSAI/ASCI; no new efficacy claims added in this audit.
