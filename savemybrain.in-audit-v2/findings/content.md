# Content Quality, E-E-A-T and Metadata Re-Audit: https://savemybrain.in/ (2 Dec 2026)

Baseline: /home/user/save-my-brain./savemybrain.in-audit/findings/content.md (1 Dec 2026). Method: live `render_page.py --mode never` fetch of 60 unique URLs (all crawled pages incl. the 4 new articles, /pages/authors, /products/focus-student) plus the v2 `raw/crawl-summary.json` (66 crawled URLs, 60 unique). Scripts: `content_quality.py` on every extracted text, `metadata_template.py` on all 66 title/description pairs. No Chromium render was used (no sandbox warning applies).

**Limitation:** `/blogs/resources/what-to-look-for-when-buying-supplements-india-specific-checklist` returned Cloudflare HTTP 429 to my fetch twice (after waits). It is excluded from body-text and byline checks. Its metadata comes from the crawl (200, title 58, description 152, 3,013 words). Re-check it.

Not legal advice. Regulatory items are screening flags for counsel. Items marked TO CONFIRM need client input.

Scope notes: homepage and product-page visible copy/design were out of scope for the fixes (only hidden SEO fields changed there), so unchanged claims on `/`, `/products/focus` and `/products/focus-student` are reported as "Not fixed (out of scope)", not as a failed task. `/products/focus-student` is deliberately noindex (owner decision; HTML robots `noindex,nofollow` confirmed). "Doctor-made / made by doctors" wording and the non-display of doctors' qualifications are owner decisions and are not scored as defects.

## Scores (same rubric as before)

| Dimension | 1 Dec | 2 Dec | Note |
|---|---|---|---|
| Content quality (overall) | 74 | **77** | Blog strengthened; commercial copy unchanged |
| E-E-A-T composite | 66 | **67** | |
| Experience (20%) | 52 | 54 | Still no customer photos, reviews or first-hand data |
| Expertise (25%) | 74 | 77 | Authors page, B.Pharm shown, full citations on new posts; reviewer unchanged |
| Authoritativeness (25%) | 55 | 57 | Little external recognition added |
| Trustworthiness (30%) | 72 | 75 | Policy descriptions, cart/dup noindex; Gmail contact, one new factual contradiction |
| AI citation readiness | 80 | **83** | Keep-reading hubs, author-year refs on new posts |
| Metadata hygiene | 45 | **88** | Was length/omission; now almost clean |
| Claims-compliance risk | Elevated (commercial) | Elevated (unchanged, out of scope); new articles low risk | |

## Deterministic checks

`content_quality.py` (advisory, not an AI detector). Blogs, n=38 fetched (39 live; one 429):
- Mean overall_quality 87.4 (range 76 to 98); previous 86.8.
- Mean information_density 0.60; mean repetition_score 15.2; filler_score 0 on all.
- ai_pattern_score 0 on 37 of 38. Exception: `celebrities-who-do-digital-fasting` = 8 (match "game-changing"), unchanged.
- New articles: how-long-does-brahmi-take-to-work 98 (density 1.0), vitamin-b12-vitamin-d-and-brain-fog 92, natural-vs-synthetic-caffeine 90, brahmi-vs-gotu-kola 90. No flags, no AI-pattern hits.
- Lowest: anxiety-vs-stress 76 (density 0.16, `low-density`), neuroplasticity 79.
- Non-blog: /pages/authors 94, /pages/ingredients 83, /pages/bacomind 85, /products/focus 82, /products/focus-student 78, home 72 (rendered text 251 words, `low-density`, `thin-content`; unchanged), consultation 71 (density 0.09), /pages/events 67 (`low-density`, `thin-content`; "coming soon" page), /pages/impact 73, /pages/nootropics101 77.
- No `coverage` warning (Latin script).

`metadata_template.py`, 66 pairs: `site_risk` low, `templated_ratio` 0.0, `shared_cta_phrases` none. Only flags: `missing-metadata` on /cart (now noindex, so acceptable) and low-severity `brand-suffix-in-description` on /collections/all, /pages/authors, /pages/privacy-policy, 3 /policies/* pages (the brand name appears naturally in a sentence; cosmetic). The previous 7 `missing-metadata` flags dropped to 1. No bulk-template pattern.

## Metadata lengths across the crawl (60 unique URLs)

- Titles: max 60, 0 over 60 (was 41 of 56 over 60, max 81); 24 are 56 to 60 chars; none under 30. Title rule confirmed working: store name dropped when it would exceed about 60 (e.g. /pages/ingredients is 60, /blogs/resources/is-your-brain-ageing... 60).
- Descriptions: 56 of 60 are 140 to 160 chars; none over 160 (was 8 over 160, max 206); 9 are 155 to 160 (at the edge, fine). Exceptions: /pages/authors = 72 chars (too short), /cart = none (noindex, acceptable), /pages/events = 125 (fine), /blogs/resources 140.
- Duplicates: the 6 `?goal=` variants of /pages/nootropics101 still share title/description/H1 but all now carry a canonical to the base page. Fixed.
- /products/focus and /products/focus-student share one description ("...calm, clear focus in one daily capsule. 100% veg."). Focus-student is noindex, so no search impact. That phrase is an outcome claim (see claims).
- Source hygiene: raw `<title>` values contain a newline before " – save my brain." on every Liquid-rendered page (browsers collapse it, but it inflates raw length by 1 and is untidy). Low.
- Contact page description says "write to ... or call +91 98238 32205. A person replies to every message, usually within 2 days"; the page body shows no phone number (phone still appears only in ToS) and says "within 2 business days". Align body and description (Low, Trust).
- Style: separators now mostly " – "; home, about, product, events, nootropics101, privacy (pages/) still use " | " or no suffix. Cosmetic.
- Candidate rows: `/home/user/save-my-brain./savemybrain.in-audit-v2/fixes/04-titles-and-descriptions.csv` (2 rows: /pages/authors description to 153 chars; optional /collections/all brand-suffix cleanup). The old 55-row file was largely applied.

## The 4 new articles (published 2 Dec 2026)

All four: named byline (Swayam Loya, B.Pharm, BITS Pilani, linked to /pages/authors), "Published: December 2026", educational disclaimer, short answer, key takeaways, comparison table, FAQ, a labelled "From save my brain." product block, 3 to 6 references each with author, year, journal, volume and pages, every reference linked (DOI/PubMed/NIH). No efficacy claims for the product; the product blocks state doses and disclaimers only. Compliance risk: low. Citations of well-known sources check out against my knowledge (Stough 2001, Roodenrys 2002, Calabrese 2008, Morgan & Stevens 2010, Pase 2012, Kongkeaw 2014, Puttarak 2017, Goodwill & Szoeke 2017, EFSA 2015 caffeine opinion: 400 mg/day, 200 mg single dose, 200 mg in pregnancy). I did not open the PubMed pages (blocked host), so figures like "86% vegetarian of 220 patients" and the caffeine isotope sample counts are reproduced from the articles, not independently verified.

Issues:
1. **brahmi-vs-gotu-kola contradicts medhya-rasayana (Medium, accuracy).** gotu-kola says Brahmi (Bacopa) and Mandukaparni (Centella) "both are listed among the Medhya Rasayana" (cites Singh 2008). /blogs/resources/what-are-medhya-rasayana says the classical four are Mandukaparni, Yashtimadhu, Guduchi, Shankhapushpi and that Bacopa is "a separate ... herb outside the classical four-herb Medhya Rasayana group". The Charaka four-herb grouping supports the medhya post. Fix the gotu-kola sentence (and its first key takeaway wording) or qualify it as "Medhya (brain-supporting) herbs in later texts". TO CONFIRM against the Singh 2008 text.
2. **natural-vs-synthetic-caffeine cites a "2027" study (Medium, trust).** Yanay et al. (2027), Rapid Commun Mass Spectrom 41(2), e70201, quoted as "one 2027 analysis" and "a 2027 study" in an article dated December 2026. It may be an online-first paper with a 2027 issue date, but readers and fact-checkers will read it as a future date. TO CONFIRM the DOI and publication date and cite as "published online 2026, issue 2027" or similar. The key takeaway about US products is correct in the body ("products sold in the US") but the short answer drops that scope; add it.
3. **No reviewer on any of the four (Medium, E-E-A-T).** The older 35 articles say "Reviewed by: Dr. Annie Jain"; the new ones have none, and /pages/authors says she reviews 35 articles. The B12/vitamin D post gives health guidance (testing, deficiency) and is the one most in need of an independent clinical reviewer. Honest labelling, but it widens the gap.
4. Minor: how-long-does-brahmi table lists Roodenrys dose as "Bacopa extract" and Stough "Healthy adults" without n; "Weeks 1 to 4: usually nothing you can feel" and "taking it with food is a common way to reduce this" are uncited. Thin by the 1,500-word heuristic (1,151 to 1,361 words) but fit-for-purpose; do not pad.
5. Schema: Article `author.@id` still `/pages/about-us#swayam-loya` (the About page has no such anchor), though `url` now points to `/pages/authors#swayam-loya`. No `reviewedBy` in Article schema.

## /pages/authors

Live, indexable, 591 words, ProfilePage schema, title 43 chars, description 72 chars. Lists Swayam Loya ("Entrepreneur in Residence · B.Pharm, BITS Pilani", 31 articles incl. the 4 new ones), Mihika Degwekar ("Neuropsychologist", 8 articles listed), Dr. Annie Jain ("Founder · reviewer", "Reviewer for 35 articles"). Total 39 article links. Strengths: clear roles, article lists, real linking from every post (2 to 3 links per post: byline, "Who writes and reviews these articles" in the Keep-reading block). Gaps: no photos, no LinkedIn/registration links, Mihika's qualification/registration not shown (TO CONFIRM; this is not covered by the owner decision on doctors), no mention of independent review, and Mihika is still absent from /pages/about-us. Dr. Shuchi Arora (formulator) is not listed as a writer or reviewer, which is accurate. Dr. Annie Jain's degree is intentionally not shown (owner decision).

## Bylines and freshness

- Visible byline on 38 of 38 fetched posts: "Written by: <name>, <title>"; Swayam "B.Pharm, BITS Pilani" replaces "Pharmacist". Mihika bylines 8 posts.
- Visible dates: old posts "Last reviewed: <month>"; new posts "Published: December 2026". Some Mihika posts moved (neuroplasticity, do-nootropics to November 2026); anxiety-vs-stress, ageing, tired-vs-fatigue, sleep, scroll, exhausted still say June 2026; celebrities, famous-people, medhya still August 2026.
- Schema `dateModified` is 2026-12-02 on 34 of 38 fetched posts (the other 4: 24 Nov or 15 Nov). Visible "Last reviewed" is August to November, so the schema now claims a modification (bulk template/schema edit) that the page does not describe as a review. Align or only bump `dateModified` on substantive edits.
- Six posts (afternoon-slump, are-nootropics-legal, brahmi-vs-lions-mane, brain-fog, citicoline-vs-l-theanine, l-theanine-benefits) still share the identical datePublished 2026-11-15T00:00:26+05:30.
- "Keep reading" topic-hub block present on all 38 fetched posts (3 to 5 links + library + authors links). Good internal linking and AI-citation scaffolding.

## Previous findings: status

| # | Previous finding | Status | Evidence / page |
|---|---|---|---|
| A1 | Time-bound efficacy on /products/focus ("felt within the hour, from day one", "builds week by week", "no crash out") | Not fixed (out of scope) | Still on /products/focus; "from day one" also /products/focus-student (noindex) |
| A2 | Homepage timeline "After 1 day / 6 weeks / 12 weeks" and "sharper every week" | Not fixed (out of scope) | Home raw HTML |
| A3 | /products/focus-student "calm focus from day one ... months" | Not fixed (out of scope, noindex ads page) | |
| A4 | /pages/bacomind "full benefit", "Week 12 better learning and recall"; 98-person trial in over-55s | Not fixed | /pages/bacomind line "A three-month course gives you the full benefit" |
| A5 | Cart "think clearer, feel better and do more" | Not fixed | /cart (now noindex, lowers exposure; still shown to users) |
| A6 | "Think better, feel better, do better" (home footer CTA, /products/focus "Think, feel and do better") | Not fixed (out of scope) | |
| B | "Not habit-forming" / "safe every day" / "stop whenever you like" | Not fixed (out of scope) | /products/focus, /products/focus-student |
| C | Mood/sleep finder tiles ("Feeling low or flat"), unsourced anxiety/attention chart (labelled "illustrative index"), "burnout" wording | Not fixed (out of scope) | Home; "burnout" also /pages/about-us |
| C2 | Home "digital wellbeing doctor" vs consultation page "independent counsellor, not medical treatment" | Not fixed (home out of scope). Consultation page unchanged, still titles "Dr. Kruti Trivedi Abhyankar" with no qualification (TO CONFIRM) | Home vs /pages/digital-wellbeing-consultation |
| D | "Clinically studied" unscoped; ingredients subtitles ("Sharpens focus and alertness naturally", "mental clarity", "brain development", caffeine "neuroprotective") | Not fixed | /products/focus, /pages/bacomind, /pages/ingredients |
| E | "At studied doses" for 80/40 mg theanine/caffeine; "Paired 1:2" notation | Not fixed (out of scope) | /products/focus |
| F | Disparaging comparison cells vs coffee/Ayurvedic blends | Not fixed (out of scope) | /products/focus |
| G | "Doctor-formulated / made by doctors"; doctor credentials | Withdrawn: owner decisions (wording correct, qualifications intentionally hidden) | |
| H | Unquantified testimonials, anonymous consultation quotes | Not fixed | /products/focus, consultation page |
| EE1 | Only reviewer is founder; no independent reviewer | Not fixed; the 4 new posts have no reviewer at all | Authors page; new articles |
| EE2 | No author pages, bylines not linked, Mihika not on About, broken `#mihika-degwekar` anchor | Partly fixed | Authors page + linked bylines + Person `url` now resolve. Not fixed: Mihika still absent from About; `@id` anchors on /pages/about-us still do not exist; no credentials for Mihika |
| EE3 | "Pharmacist" title for Swayam | Fixed | Byline and jobTitle now "Entrepreneur in Residence, B.Pharm, BITS Pilani" |
| EE4 | Dr. Annie Jain degree/registration not shown | Withdrawn (owner decision) | |
| EE5 | Experience signals (no reviews, photos, original data) | Not fixed | |
| EE6 | Authority (no press/independent lab; "Tested by a lab" on student pack unnamed) | Not fixed | focus-student: "Tested by a lab." |
| EE7 | Weak citations (famous-people, celebrities) and missing author/year | Partly fixed | New 4 posts have full citations; famous-people (podcast/personal sites, 0 years), celebrities (0 years), medhya (0 years), B-vitamins (1 of 7 with year) unchanged |
| EE8 | Last-reviewed vs dateModified mismatch; identical datePublished on 6 posts | Not fixed (worse in kind) | dateModified 2 Dec on 34 of 38; see freshness |
| EE9 | Gmail contact; no phone/hours on contact page | Not fixed | Phone and hours still absent from contact body; description now mentions a phone |
| T1 | /cart indexable, no description | Fixed | `noindex, follow` |
| T2 | /collections/all: no intro, no description, title "Products" | Fixed (partly on length) | Intro paragraph with doses, packs and shipping added (about 45 words; recommended 100 to 150); description 141; title "shop focus. capsules" |
| T3 | /pages/brain-quiz thin, questionnaire unnamed | Partly fixed | Now says "Five questions from a published research questionnaire"; still unnamed, 62 extracted words (TO CONFIRM source) |
| T4 | /pages/corporate seasonal wording, "Rs." | Not fixed | "this Christmas and New Year", "Rs. 899"; "this festive season" on /products/focus |
| T5 | Contact page thin | Partly fixed | Description added; body still lacks phone/hours |
| T6 | Policies had no descriptions | Fixed | All 5 /policies/* have 140 to 156 char descriptions |
| T7 | Duplicate privacy policies | Partly fixed | /policies/privacy-policy now `noindex, follow`; /pages/privacy-policy (different, shorter text) remains the indexable one. TO CONFIRM which is canonical and that they agree |
| T8 | `?goal=` variants duplicate metadata | Fixed | canonical to base |
| M1 | 41 of 56 titles over 60 | Fixed | 0 over 60 |
| M2 | 7 pages without description | Fixed | 1 left (/cart, noindex) |
| M3 | Over-long descriptions (8 over 160) | Fixed | 0 over 160 |
| M4 | focus = focus-student description | Not fixed | noindex page, no SEO impact; both carry an outcome phrase |
| M5 | Title/description claims ("made by doctors" in About title; "calm, clear focus in one daily capsule") | About: owner decision. Product description: not fixed | |
| F1 to F16 | Fact contradictions | See below | |

## Cross-page fact consistency (`fact_contradictions`)

Resolved or withdrawn: #3 Swayam title (resolved), #1 doctor count and #2 role wording (owner decisions on "doctors"; the home vs consultation "doctor" wording remains), #4 Mihika partly, #13 support email (still two Gmail addresses: support vs teamsavemybrain on /pages/corporate, Low), #12 return wording (schema updated to itemDefectReturnFees by the schema team; visible "Refund if damaged" consistent with owner decision), #8, #5, #6, #7, #9 to #11, #15 unchanged.

Open contradictions (current):
| # | Fact | Page A | Page B | Severity |
|---|---|---|---|---|
| 1 | Is Bacopa a classical Medhya Rasayana? | /blogs/resources/brahmi-vs-gotu-kola: "both are listed among the Medhya Rasayana" | /blogs/resources/what-are-medhya-rasayana: Bacopa is "outside the classical four-herb group" | Medium (new) |
| 2 | Studied dose of L-theanine + caffeine | /products/focus "at studied doses" | l-theanine post: trials used 100 mg + 50 mg; focus. is 80 + 40 | Medium (out of scope) |
| 3 | "Clinically studied" | /products/focus badge | calm-focus-combo: "focus. itself has not been tested in a clinical trial" | Medium (out of scope) |
| 4 | Bacopa trial population | Product pages target adults 18+ | BacoMind headline trial: adults over 55 (and new posts correctly say "adults over 55") | Medium |
| 5 | Dr. Kruti's role | Home: "digital wellbeing doctor" | Consultation: independent counsellor, not medical treatment | Medium (home out of scope) |
| 6 | Student vs standard price/duration | /products/focus: 1 month 899, 3 months 2,292.45 (90 days) | /products/focus-student: 3 months 1,947 (shown "for 12 weeks", list 3,297); 749 per month | Medium, TO CONFIRM (noindex page, owner decision) |
| 7 | Review dates vs dateModified | Visible Aug to Nov 2026 | Schema 2 Dec 2026 on 34 posts | Low |
| 8 | Contact phone/response time | Contact meta description: phone, "usually within 2 days" | Contact body: no phone, "within 2 business days" | Low (new) |
| 9 | Currency format | "Rs." on home CTA, /pages/corporate | "₹" elsewhere | Low |
| 10 | B-vitamin amounts | /pages/ingredients (B6 2 mg, folic acid 176 mcg, B12 2.2 mcg); B12 post says 2.2 mcg is "100% of the daily requirement" | /products/focus shows "B6 · B9 · B12" with no amounts | Low |

Verified consistent: BacoMind 300 mg, L-theanine 80 mg, caffeine 40 mg across home, product, ingredients, corporate, collections, new articles; FSSAI licence numbers; manufacturer (Walpar) and legal entity (Anitya Mind) on contact page and product footer; B12 2.2 mcg on ingredients and the new B12 post.

## E-E-A-T narrative

Strengths added: authors page with article lists, linked bylines, B.Pharm credential visible, four new well-cited, claim-free articles that candidly state evidence gaps ("very few trials tested people before week 12", "not the same as proof that it does nothing", "vitamin D supplements ... not proven to sharpen thinking"), topic-hub internal links. Remaining gaps: one internal reviewer who is also the founder (and none on new posts); Mihika's credentials; no customer-experience content; unchanged commercial-page claim risk; Gmail-only contact.

## AI citation readiness: 83 / 100

Question-form FAQs, short answers, key takeaways, tables and now author-year references with DOIs on the new posts. Weaker: older reference lists without years (medhya, celebrities, famous-people, B-vitamins), dynamic finder content, no named independent reviewer.

## Prioritised recommendations

1. (Medium, Low) Correct the Medhya Rasayana sentence on brahmi-vs-gotu-kola; verify the "2027" caffeine citation and add "US products" to its short answer.
2. (Medium, Low) Name a reviewer for the four new articles (ideally an independent clinician for the B12/D post). Add `reviewedBy` to Article schema.
3. (Medium, Low) Align `dateModified` with visible "Last reviewed"/updated notes; stop bulk-bumping dateModified.
4. (Medium, Low) Show Mihika's qualification (TO CONFIRM) and list her on /pages/about-us; fix `@id` anchors or point `@id` at /pages/authors.
5. (Low) /pages/authors description to ~150 chars; contact page body to show phone and "2 business days"; branded support email.
6. (Out of scope this round, still the largest risk) Regulatory review of the unchanged commercial-copy claims A to F above, when homepage/product copy is reopened.
