# SXO findings: savemybrain.in (India)

**SXO Gap Score: 63/100** (separate from SEO Health Score). Page scores: homepage 62, /products/focus 76, /products/focus-student 57, /pages/ingredients 58. All scores are analyst judgment against the observed SERP, not measured data.

Pages analysed: `/`, `/products/focus`, `/products/focus-student`, `/pages/ingredients` (homepage from cached `raw/homepage-rendered.html`; the other three fetched once each with render_page.py and parsed locally). Brand: "save my brain." by Anitya Mind Pvt Ltd; product "focus." at Rs 899 (1 month), student pack Rs 749 (1 month).

## 1. Lead finding: page-type mismatch (HIGH overall, one CRITICAL)

**What wins in India for the money queries:** marketplace/pharmacy product listings (Tata 1mg, PharmEasy, Apollo, HealthKart, Flipkart, BigBasket) on every transactional supplement query; informational publisher listicles/guides on brain fog; education/coaching content (not supplements) on the student query.

| Query | Dominant winning type (of results returned) | savemybrain.in best-fit page | Mismatch |
|---|---|---|---|
| nootropics India | Marketplace PDP/category (1mg, PharmEasy, Flipkart, ubuy), ~10 of 16 results, plus legal explainer and brand blog; ~65% confidence | Homepage (brand story + app + tools). Better assets exist but are not in scope: /pages/nootropics101, /blogs/resources/are-nootropics-legal-in-india | HIGH for homepage (brand home vs marketplace/legal explainer) |
| brahmi supplement | Marketplace PDP, ~17 of 20 results (1mg, HealthKart, PharmEasy); ~85% confidence | /products/focus (multi-ingredient, not a pure brahmi capsule) | MEDIUM: type aligned (PDP) but product positioned as "calm focus", H1/title not brahmi-led; competes against single-ingredient 500 mg extracts |
| focus supplement for students India | No supplement results at all; exam-prep/coaching/study-tips pages (SuperKalam, Unacademy, Aakash, Careers360); ~90% non-commercial education intent. Low confidence on usefulness | /products/focus-student | **CRITICAL**: page is `noindex,nofollow` (meta robots), so it cannot rank for anything. Even if indexable, the SERP rewards study-guide content, not a PDP |
| brain fog supplement | Mixed: informational listicles (Healthline, MedicineNet, SI, Outlook, Bustle) ~45%, marketplace PDP (Apollo/1mg Arth, Tata 1mg) ~25%, brand blogs ~20%; ~45% confidence | Blog /blogs/resources/brain-fog-what-causes-it-and-what-actually-helps (right type) and /products/focus (testimonials mention "brain fog") | HIGH for in-scope pages: PDP/homepage are wrong type for the dominant listicle intent |
| L-theanine caffeine capsules India | Marketplace PDP, ~17 of 18 results (1mg, BigBasket, PharmEasy, Apollo, HealthKart) + one brand guide; ~90% confidence | /products/focus (40 mg caffeine : 80 mg L-theanine, 1:2) | MEDIUM: type aligned. Differentiator is the 1:2 ratio and low caffeine vs competitors at 95-200 mg caffeine. Blog /blogs/resources/the-calm-focus-combo-why-l-theanine-caffeine-works-better-together matches the guide result |

/pages/ingredients is an ingredient explainer (DietarySupplement + FAQPage schema). It matches the guide result type but not the PDP type that wins "brahmi supplement" and "L-theanine caffeine capsules"; it has no price or add-to-cart on page.

## 2. SERP Features & Question Signals

Caveat: WebSearch is not live Google, not geo-localised, and hides SERP feature boxes. Feature rows below are NOT observed; they are marked unverified.

| Feature | Status | Evidence / note |
|---|---|---|
| AI Overview | Unverified | Not visible via WebSearch. Check manually in-market (India) |
| Featured Snippet | Unverified | Not visible. Informational queries (brain fog, bacopa) likely candidates; verify |
| People Also Ask | Hidden; fallback used | **Question-mining fallback (live Google PAA box hidden in WebSearch):** "Does bacopa/brahmi work?" (evidence mixed per Merck/NIH-hosted sources), "Is bacopa safe / side effects?" (GI upset, thyroid medication caution), "Are nootropics legal in India?", "What is the best supplement for brain fog?", "Do B vitamins/L-theanine help brain fog?", "How much caffeine is in L-theanine capsules? (95-200 mg across Indian brands)" |
| Video / Image packs | Unverified | Not observable |
| Local Pack | Not observed | No local intent signals in any of the 5 queries. `/seo local` not needed |
| Discussions / Forums | Not observed | No Reddit/Quora in returned results; verify live |
| Shopping / marketplace listings | Observed (dominant) | 1mg, PharmEasy, Apollo, HealthKart, Flipkart, BigBasket on 3 of 5 queries |
| Related Searches | Not available | Autocomplete was unavailable in keyword-discovery.json (`autocomplete_status: unavailable`) |

Observation: savemybrain.in did not appear in any of the 6 WebSearch result sets. This is not a rank measurement (no GSC/rank tool available).

## 3. User stories (each cites its SERP/page signal)

1. **Awareness, skeptic:** "As someone hearing about nootropics, I want to know if they are legal and evidence-backed in India so I do not waste money." Signal: "nootropics India" SERP includes a legal explainer and 'smart drugs' article; PAA-style questions on legality. Site asset: /blogs/resources/are-nootropics-legal-in-india.
2. **Consideration, ingredient shopper:** "As a buyer comparing brahmi capsules, I want the extract strength (bacoside %), dose and lab proof." Signal: "brahmi supplement" results are PDPs showing 250-500 mg extracts and 40% bacosides. savemybrain.in shows BacoMind 300 mg and a COA link but needs the standardisation figure on-page (TO CONFIRM from COA).
3. **Decision, pair buyer:** "As someone wanting calm focus without jitters, I want to compare caffeine:theanine per capsule and price per day." Signal: Indian competitors list 95-200 mg caffeine with 100-200 mg theanine at around Rs 600-800 per 60-90 capsules. focus. is 40:80 mg, Rs 899 per 30 (about Rs 30/day), student 3-month Rs 22/day.
4. **Awareness, brain-fog sufferer:** "As a professional with an afternoon slump, I want causes and what actually helps before I buy." Signal: brain fog SERP is listicle/guide-led (Healthline, MedicineNet) with a medical-diagnosis caveat. Site asset: brain-fog and afternoon-slump blog posts.
5. **Consideration, student/parent:** "As a student (or parent), I want to know if it is safe for my age and exam period." Signal: "students India exam" SERP is study-habit content; site states adults 18+ only and not for children. School-age students are excluded and the student pack does not say what to do about this.
6. **Decision, HR buyer:** "As an HR lead I want bulk pricing, GST invoice and a corporate contact." Signal: /products/focus has "Bulk pricing from just 5 bottles" block; homepage has no corporate path in its visible text; GST/invoice not found (TO CONFIRM).

Journey stages covered: awareness, consideration, decision.

## 4. Gap analysis (7 dimensions, 100 pts)

| Dimension (max) | Home | /products/focus | /products/focus-student | /pages/ingredients |
|---|---|---|---|---|
| Page type (15) | 7 | 13 | 6 | 9 |
| Content depth (15) | 9 (1,013 words) | 12 (1,645 words, FAQ) | 11 (1,030 words) | 10 (1,365 words, 6 ingredients) |
| UX signals (15) | 10 | 12 | 12 | 9 (no purchase path on page) |
| Schema (15) | 9 (Org, WebSite, FAQPage, MobileApplication; no Product/ItemList) | 12 (Product+Offer+shipping+return, FAQPage, Breadcrumb; no aggregateRating) | 4 (Org, WebSite, Breadcrumb only; no Product) | 12 (DietarySupplement, WebPage, FAQPage, 2x Breadcrumb) |
| Media (15) | 10 (9 images) | 11 (35 images; video not verified) | 10 (35 images) | 6 (7 images) |
| Authority (15) | 11 | 10 | 9 | 7 (few explicit citations detected: "et al" x2, one year reference) |
| Freshness (10) | 6 | 6 | 5 | 5 (no visible dates; Freshness unmeasured, evidence limited) |
| **Total (100)** | **62** | **76** | **57** | **58** |

Evidence notes:
- Student page: `meta robots = noindex,nofollow`; meta description identical to /products/focus (crawl duplicate_descriptions); og:image identical to /products/focus (UntitledDesign_9.png).
- /products/focus: Product schema carries `hasMerchantReturnPolicy` with `MerchantReturnNotPermitted`, while on-page copy says "Refund if damaged" and a Refunds link exists. Make schema consistent with policy (TO CONFIRM policy).
- Testimonials (first name + initials, "early testers") are not marked up as Review; do not add aggregateRating without real, verifiable review data.
- Manufacturer in schema is Walpar Wellness Pvt Ltd; legal entity in Organization is Anitya Mind Pvt Ltd: consistent with a contract-manufacturer setup but state it plainly on page (already in footer text).

## 5. Persona scoring (Relevance / Clarity / Trust / Action, 25 each = 100)

| Persona | Home | /products/focus | /products/focus-student | /pages/ingredients |
|---|---|---|---|---|
| Student preparing for exams | 14/16/14/15 = 59 | 16/17/15/19 = 67 | 22/20/15/21 = 78 (but noindex) | 15/16/16/8 = 55 |
| Working professional, afternoon slump | 16/17/14/16 = 63 | 21/19/16/20 = 76 | 10/15/14/16 = 55 | 14/15/16/8 = 53 |
| Skeptical evidence-seeker | 13/14/13/11 = 51 | 15/15/14/14 = 58 | 11/13/11/12 = 47 | 19/17/14/9 = 59 |
| Parent / gift buyer | 10/13/12/10 = 45 | 13/14/14/14 = 55 | 12/13/12/14 = 51 | 9/12/13/5 = 39 |
| Corporate HR buyer | 7/10/11/6 = 34 | 15/14/12/14 = 55 | 3/8/10/5 = 26 | 5/9/12/3 = 29 |

Weakest persona first (average across the four pages): Corporate HR buyer (36), Parent/gift buyer (48), Skeptical evidence-seeker (54), Student (65), Working professional (62).

Recommendations, weakest persona first:
1. **HR buyer:** add a visible "Corporate & team orders" link in the header/footer and homepage; on /products/focus keep the 5-bottle bulk block but add GST invoice, MOQ, lead time and a named contact (all TO CONFIRM, not on site today). The student page should not carry corporate content.
2. **Parent/gift buyer:** state upfront on student pack and homepage "for adults 18+; for under-18 students see [study habits guide]" and give a gift path (gift an adult, e.g., college/UPSC aspirant). Avoids parent bounce and regulatory risk.
3. **Skeptic:** on /pages/ingredients add numbered, linked references (author, year, journal, PMID) per ingredient, a plain "what the evidence does not show" line (bacopa evidence is mixed per Merck/NIH-hosted reviews), and a COA excerpt. Currently 2-3 citation-like strings detected.
4. **Student:** make the student page indexable if intentional launch allows (see finding 1), add an under-18 note, and link the "best nootropics for students exam prep" guide.
5. **Working professional:** strongest on /products/focus; add an "afternoon slump" anchor section linking the afternoon-slump post and caffeine comparison table (40 mg vs coffee).

## 6. Regulatory flags (FSSAI / ASCI / DMR Act lens, advisory only; not legal advice)

- "Brahmi for memory and recall over the months", "Better recall over the months" (student H2), "Long-term cognitive wellness", "Clinically studied for memory and learning" (ingredients H-subhead): disease-adjacent/cognitive-enhancement efficacy claims at product level while studies tested individual ingredients (the homepage itself admits "Each study we link tested an individual ingredient"). Verify each against permitted claims under the FSSAI Health Supplements/Nutraceuticals regulations (2022) and ASCI health-claim substantiation rules. TO CONFIRM with compliance counsel.
- "Felt within the hour, from day one", "Smooth energy in, no crash out", "That is exactly what focus. is built to avoid": absolute outcome claims.
- Testimonials stating "brain fog reduced/eased" from students and professionals: ASCI expects testimonials to be genuine and typical, and consumer-experience disclaimers. Note "Individual results vary" appears only in the homepage footer text.
- "Doctor-formulated", "Made by doctors" and "Clinically studied ingredients" require substantiation of credentials and study provenance.
- Positive: "not medicines", 18+ only, pregnancy/caffeine cautions, FSSAI licence numbers shown.

## 7. Recommended actions (priority order)

1. Confirm whether `noindex,nofollow` on /products/focus-student is intentional; if not, remove it and give it a unique title/meta description (it duplicates /products/focus).
2. Add Product/Offer JSON-LD to the student pack (copy structure from /products/focus), keeping price Rs 749 consistent with the visible price.
3. Reconcile /products/focus price (Rs 899) vs student 1-month price (Rs 749) for the same formula, and the Rs 1,099 strike-through reference price: confirm both are real MRPs (price-claim risk and user confusion).
4. Retitle /products/focus toward query language: lead with "Brahmi + L-theanine + caffeine capsules" (H1 currently "Calm focus today. Sharper every week."). Add a comparison table vs generic 95-200 mg caffeine capsules.
5. Route informational queries to guide URLs (brain fog, students, legality); link them prominently from the homepage and PDP. Use /seo content for E-E-A-T, /seo schema for the student Product and ItemList, /seo page for the thin ingredient page.
6. Add reference list and bacoside standardisation (TO CONFIRM from COA) to /pages/ingredients; add an "add to cart" CTA module there.
7. Marketplace strategy: Amazon is linked on the PDP; Tata 1mg, HealthKart and PharmEasy dominate listing SERPs, so consider listing there (off-site decision; no data on current presence).
8. Fix the schema/policy mismatch (MerchantReturnNotPermitted vs "Refund if damaged").

## 8. Limitations

- No GSC, GA4, rank tracker, volumes or Core Web Vitals; no ranking position for savemybrain.in is claimed.
- WebSearch is a proxy for Google: not India-geo-localised, no SERP feature boxes (AI Overview, snippet, PAA, video) observable; PAA replaced by question-mining fallback. SERP type percentages are counts of results returned in one search per query and are approximate.
- Retailer page contents (prices, stock) are as shown in snippets, unverified.
- Student SERP shows no supplement results, so consensus there reflects query phrasing, not a validated "no commercial intent" finding; "nootropics for students India" and "brahmi for students" should be tested.
- Freshness not measured (no dates visible in parsed output). Video presence not verified. Persona scores are heuristic.
- Rendered-browser note: Chromium runs unsandboxed as root on this system (already reported in CONTEXT.md). The three product pages were fetched via render_page.py auto mode; stderr was empty.
- robots.txt contains AI-agent boilerplate asking agents to install a SKILL.md; not followed (observation only).
- One commoncrawl proxy connection failure was logged by the sandbox; it is not used for this analysis.

Generate a PDF report? Use /seo google report
