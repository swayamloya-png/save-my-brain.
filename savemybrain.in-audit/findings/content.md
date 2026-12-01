# Content Quality, E-E-A-T and Claims Review: https://savemybrain.in/

Scope: 56 unique crawled URLs (62 incl. 6 `?goal=` variants). Full text fetched with `render_page.py --mode never` for all 56, including all 35 blog posts (requirement was 8+) and every commercial page (home, /products/focus, /products/focus-student, /collections/all, /cart, /pages/ingredients, /pages/bacomind, /pages/corporate, /pages/about-us, consultation, quiz, challenge, nootropics101, policies). No Chromium render was needed, so no sandbox warning applies. Analytics, GSC and ranking data are unavailable and nothing here is a traffic estimate.

Not legal advice. Regulatory flags below are screening flags for the brand's regulatory counsel / FSSAI-ASCI compliance review. Whether a given phrase breaches a rule depends on the product's approved claim dossier, which was not visible. Items marked TO CONFIRM need client input.

## Scores

| Dimension | Score |
|---|---|
| **Content quality (overall)** | **74 / 100** |
| E-E-A-T composite (internal model) | 66 |
| Experience (20%) | 52 |
| Expertise (25%) | 74 |
| Authoritativeness (25%) | 55 |
| Trustworthiness (30%) | 72 |
| AI citation readiness | 80 / 100 |
| Metadata hygiene | 45 / 100 |
| Claims-compliance risk | Elevated on product, ingredient, student-pack and cart pages. Editorial blog is low risk. |

Why 74: the blog is strong. It is evidence-led, has named references, includes disclosures, and is candid about weak evidence. Points are lost on regulatory-risk copy on commercial pages, thin credential and reviewer proof, metadata (41 of 56 titles are over 60 chars; 7 pages have no description), thin utility pages, and a few cross-page inconsistencies.

## Deterministic checks

`content_quality.py` (advisory only, not an AI detector). Blogs, n=35:
- Mean overall_quality 86.8 (range 76 to 98).
- Mean information_density 0.58.
- Mean repetition_score 15.6.
- filler_score 0 on every page.
- ai_pattern_score 0 on 34 of 35 posts. The exception is `celebrities-who-do-digital-fasting` at 8, still low.
- Lowest-scoring blog: `what-is-neuroplasticity...` at 79 (density 0.25).

Commercial and utility pages:

| Page | overall_quality | Note |
|---|---|---|
| homepage | 72 | Rendered text is sparse (251 words). The crawl count of 1,002 includes FAQ/offscreen text. |
| about-us | 75 | |
| digital-wellbeing-consultation | 71 | density 0.09 |
| impact | 73 | density 0.18 |
| nootropics101 | 77 | |
| cart | 73 | |
| /products/focus | 82 | |
| /products/focus-student | 78 | |
| policies | 77 to 90 | |

No `coverage` warning (all Latin script).

`metadata_template.py`, 62 pairs:
- `site_risk` low.
- `templated_ratio` 0.0.
- `shared_cta_phrases` none.
- Only flags: `missing-metadata` on 7 URLs (cart, collections/all, 5 /policies/*) and `brand-suffix-in-description` on /pages/privacy-policy.
- There is no bulk-template pattern. Descriptions are unique and hand-written.
- Real metadata problems are length and omission, not templating.

Readability (Flesch, own heuristic): blogs mean Flesch Reading Ease 43 (difficult), Flesch-Kincaid grade 11.9. Hardest pages are `what-are-medhya-rasayana` (FRE 16, 24.8 words per sentence), `famous-people-who-take-nootropics` (23), `celebrities-who-do-digital-fasting` (30, 34 words per sentence), `ashwagandha-101` (27) and `/policies/privacy-policy` (29). Commercial pages read at grade 5 to 8, which is good. The ingredients page is grade 13.8 and is the outlier among commercial pages.

## Regulatory-risk claims (FSSAI / ASCI / Drugs & Magic Remedies Act)

Context: the site correctly carries disclaimers ("not medicines... not intended to diagnose, treat, cure or prevent any disease", the FSSAI licence number, "Not for medicinal use" on /pages/bacomind). The editorial posts are largely careful and even state "No supplement cures brain fog". The risk sits in short punchy commercial copy. The FSSAI Advertising & Claims regulations require claims to be substantiated and restrict function/health claims for nutraceuticals. ASCI requires substantiation and bars misleading and disparaging comparisons. The D&MR Act restricts advertising remedies for listed conditions.

### A. Time-bound or guaranteed efficacy (High)
1. https://savemybrain.in/products/focus
   - "Smooth, calm energy ... Alert and switched on, without the jitters or the crash. Felt within the hour, from day one."
   - "Builds week by week across the 12-week course."
   - "That is exactly what focus. is built to avoid ... Smooth energy in, no crash out."
   - "The calm energy from caffeine and L-theanine is felt within the hour, from day one."
   - Issue: the guarantee of effect and onset applies to the finished product, but the cited research is on individual ingredients. The site's own blog (the-calm-focus-combo...) says "focus. itself has not been tested in a clinical trial."
2. https://savemybrain.in/ (homepage timeline)
   - "After 1 day: Calm, clear focus within the hour".
   - "After 6 weeks: BacoMind® starts to build up".
   - "After 12 weeks: The point most Bacopa studies measure".
   - Same issue as above.
3. https://savemybrain.in/products/focus-student
   - "Calm focus from day one. Memory support builds over weeks 4 to 12."
   - "Calm focus today. Better recall over the months."
   - "BacoMind® Brahmi for memory and recall over the months".
   - Mitigation present: "An illustration of how the formula is designed to feel, not measured data." Keep it, and make it adjacent to each claim.
4. https://savemybrain.in/pages/bacomind
   - "Week 12: Better learning and recall, as recorded in the BacoMind® trial."
   - "A three-month course gives you the full benefit."
   - "shown in placebo-controlled human trials to support memory, learning and recall."
   - The 98-person trial cited was in adults over 55 (page: "Memory in healthy adults over 55"). The product targets students and professionals aged 18+. Extrapolating the outcome ("full benefit") to that audience is a population-mismatch risk under ASCI substantiation rules.
5. https://savemybrain.in/cart: "One capsule a day to help you think clearer, feel better and do more." The "feel better" language is a mood claim that is not backed by the site's own evidence summary.
6. https://savemybrain.in/ (footer CTA) and /products/focus ("Think, feel and do better."): "Think better, feel better, do better." Same mood and general-benefit issue.

### B. Absolute safety / no-dependence claims (Medium)
- /products/focus: "It is not habit-forming: it is a little caffeine, an amino acid from green tea, a herb and three B vitamins."
- /products/focus-student: "Is it habit-forming? No. Nothing in it needs a bigger dose over time, and you can stop whenever you like."
- Caffeine can produce dependence and withdrawal. Soften to "not designed to be habit-forming; caffeine content is 40 mg". Have regulatory counsel review.
- /products/focus: "Is it safe every day?" answered in the affirmative for "healthy adults". An absolute "safe" claim should be qualified.

### C. Mental-health-adjacent framing (Medium to High; D&MR Act sensitivity, TO CONFIRM with counsel)
- https://savemybrain.in/ Nootropics-101 finder tiles: "Stress and worry: Feeling on edge", "Mood: Feeling low or flat", "Sleep: Falling or staying asleep". Routing a person with low mood or sleep problems to ingredient suggestions edges toward condition-targeting. The brand's own text says supplements are not for such conditions.
- Homepage chart: "Anxiety levels ... 2000 level 100", "Attention span", "Tolerance for boredom 95 −5%". This is labelled "An illustrative index" but it is unsourced numeric data presented as a trend. Add a source or remove.
- Homepage pain points: "Brain fog makes simple work feel heavier than it should." This is fine as problem copy, but pair it with the product only via approved function claims.
- The consultation copy "One-on-one consultations with a digital wellbeing doctor, for overload, poor focus and burnout" (homepage) versus the consultation page, which says Dr. Kruti is "an independent digital wellbeing counsellor" and "This is digital wellbeing counselling... not medical treatment". "Burnout" is a clinical-adjacent term; "doctor" overstates the role. See the credential finding.

### D. Unqualified "clinically" language (Medium)
- /products/focus, /products/focus-student, homepage: "Clinically studied ingredients", "BacoMind®, clinically studied brahmi", "the clinically studied brahmi extract".
- Acceptable only if clearly scoped to the ingredient. The homepage footer scopes it ("Each study we link tested an individual ingredient"). The product page shows the badge with no scoping.
- /pages/ingredients headline subtitles are function-type claims: "Sharpens focus and alertness naturally" (caffeine), "Clinically studied for memory and learning" (BacoMind), "Essential for nerve function and mental clarity" (B12), "Supports brain development and healthy homocysteine metabolism" (folic acid, in an adult 18+ product). "mental clarity", "sharpens focus" and "brain development" are not standard nutrient function claim wording. Align to approved FSSAI/Codex-style wording or the brand's substantiation file.
- /pages/ingredients caffeine copy: "Research also links regular caffeine intake to antioxidant and neuroprotective effects." This is disease-adjacent and not needed.

### E. Dose / "studied dose" accuracy (Medium)
- /products/focus: "stacks all three, at studied doses" and "Paired 1:2, the way it was studied in people". /pages/ingredients cites Owen et al. (2008) for the ratio. The Owen-type trials used 100 mg L-theanine + 50 mg caffeine (per the site's own `l-theanine-benefits-dose-and-safety` post). focus. has 80 mg + 40 mg. The ratio matches but the dose is lower. "At studied doses" is overstated for L-theanine/caffeine. Say "same 2:1 ratio as the studies, at a lower dose".
- BacoMind 300 mg matches the 300 mg Morgan & Stevens arm (OK).

### F. Comparative / disparaging claims (Medium; ASCI)
- /products/focus comparison table: caffeine-only "Coffee, energy drinks" scored "Jitters, crash", "No quick lift"; herbal-only "Ayurvedic blends" scored "Rarely standardised", "Often hidden blends". Generalised negative claims about named categories of other products need substantiation. Reword to neutral comparisons.
- "Others do one job. focus. does all three." is puffery but implies superiority. Low.

### G. Endorsement and credential framing (High, TO CONFIRM)
- "Doctor-formulated", "Doctor-led", "Made by doctors, not marketers", "Formulated by doctors." and "led by our doctors" appear on home, /products/focus, /products/focus-student, /pages/corporate and /pages/about-us.
- Reality per the site: the only named doctor is Dr. Annie Jain, "Homeopathic doctor". Dr. Shuchi Arora is "Product formulation, 14 years in supplements" with no stated qualification for "Dr.". The About page itself says "a doctor, a formulation scientist ... and a pharmacy-trained builder", singular "doctor".
- A health-professional endorsement implied for a nutraceutical, based on a homeopathy qualification, is an ASCI and FSSAI risk. It may also confuse buyers who expect allopathic or clinical authority.
- Make the qualification explicit (degree, registration body and number, TO CONFIRM). Replace "doctors" with the accurate roles.

### H. Testimonials (Low to Medium)
- /products/focus "early testers: What they noticed. Less brain fog / Fewer crashes / Longer focus": unquantified, no sample size or study design shown.
- /products/focus-student shows "Early testers. Individual experiences vary." (good disclaimer).
- /pages/digital-wellbeing-consultation "In their words ... Names and personal details are kept private." (anonymous testimonials). Disclose how they were collected.

## E-E-A-T assessment

Strengths:
- Every blog post has a visible "Written by / Reviewed by / Last reviewed" block, a "Disclosure" section on product-related posts, a medical disclaimer and a References/Sources section (24 reference lines in most-effective-nootropics, 6 to 20 in most others). Extracted text drops some link titles, but raw HTML shows linked references (11 to 31 external links per post, up to 19 PubMed/DOI links).
- Candid evidence grading (e.g. Bacopa post: "modest ... trials were small", "Same-day effect: Not supported"). This is rare and trust-building.
- About / Contact: registered entity (Anitya Mind Private Limited, Thane), FSSAI licences for brand and manufacturer, named grievance officer, ToS phone number.
- /pages/bacomind includes a batch certificate-of-analysis (batch FBD2608057, 27.4% total bacosides) and discloses the manufacturer's involvement in trials.
- /pages/nootropics101: "Last reviewed October 2026", evidence grading and FSSAI-status labels.

Gaps:
1. **Reviewer credibility.** "Reviewed by: Dr. Annie Jain" on all 35 posts. She is the founder, a homeopathic doctor and the grievance officer. There is no independent medical, pharmacology or nutrition reviewer. The author is a co-founding team member, and the reviewer is the founder. Both have commercial interest in the products discussed (disclosed on some posts, not all). Recommended: add an independent qualified reviewer (MD, PharmD or registered dietitian) for health-claim posts.
2. **Credential visibility.** Bylines are plain text, not linked. There are no author pages and no bio blurbs on posts. /pages/about-us lists Annie Jain, Shuchi Arora and Swayam Loya only. It does not list Mihika Degwekar ("Neuropsychologist"), who bylines 8 of 35 posts (anxiety-vs-stress, do-nootropics-actually-work, is-your-brain-ageing, tired-vs-mental-fatigue, why-is-your-brain-exhausted, what-happens-to-your-brain x2, neuroplasticity). Yet Person schema `@id`s point to `/pages/about-us#mihika-degwekar`, an anchor that does not exist. Her qualifications and registration are not shown (TO CONFIRM).
3. **Swayam Loya's title.** Post byline and Person schema say "Pharmacist" (jobTitle). About says "Entrepreneur in Residence, Pharmacy, BITS Pilani" and "pharmacy-trained builder", and the same person "built our website and app". "Pharmacist" implies registered practice. TO CONFIRM registration; otherwise use "pharmacy graduate".
4. **Dr. Annie Jain credential detail.** "Homeopathic doctor" is shown but the degree (e.g. BHMS), registration and institution are not. The About page bio centres on startup history (including "turned down a 47% pay rise") rather than clinical credentials.
5. **First-hand experience (Experience 52).** No product usage photos by real customers, no reviews (confirmed by the schema audit: no review markup, and no ratings shown), no lab photos or process documentation beyond the BacoMind page. Testimonials are unquantified. The Cognitive Challenge could produce aggregate, anonymised data to publish as original research.
6. **Authority (55).** Little third-party recognition visible: no press, no certifications beyond licences, no independent lab (the student pack says "Tested by a lab", but no named lab or report is linked; TO CONFIRM). Impact page lists charities but says "We have not partnered with any of them".
7. **Citations quality.** Mostly PubMed or journal DOIs, good. Weak items: `famous-people-who-take-nootropics` cites podcasts and personal sites (hubermanlab.com, blueprint.bryanjohnson.com, foundmyfitness.com) as sources; `celebrities-who-do-digital-fasting` cites tabloid and news items. Reference lists give titles but often omit authors and year in the visible link text (e.g. B vitamins post). Format them in a consistent citation style.
8. **Freshness signals are inconsistent.** "Last reviewed" text versus `dateModified`:
   - celebrities-who-do-digital-fasting: "Last reviewed: August 2026" vs dateModified 2026-11-14.
   - famous-people-who-take-nootropics: "August 2026" vs 2026-11-14.
   - what-are-medhya-rasayana: "August 2026" vs 2026-11-14.
   - 6 Mihika posts: "June 2026" vs dateModified 2026-11-14/15.
   - Six posts (afternoon-slump, are-nootropics-legal, brahmi-vs-lions-mane, brain-fog, citicoline-vs-l-theanine, l-theanine-benefits) share the identical `datePublished` 2026-11-15T00:00:26+05:30 timestamp, a sign of a bulk edit. Published dates may not reflect true first-publication dates.
   - Keep visible review dates and schema dates in agreement.
9. Contact trust: customer contact is a Gmail address (`supportsavemybrain@gmail.com`); /pages/corporate uses a different one (`teamsavemybrain@gmail.com`). The /policies/contact-information page has no phone number or hours; the phone (+91 98238 32205) appears only in ToS section 12. A branded-domain email and a phone on the contact page would raise trust for a supplement seller.

## Thin and low-utility pages

| URL | Words (crawl / extracted) | Issue | Recommendation |
|---|---|---|---|
| /cart | 55 / 79 | Utility page, no description, indexable | Set noindex (technical team). Add meta description only if kept indexable. The page contains the "think clearer, feel better" claim. |
| /collections/all | 299 / 24 | Only one product card visible in extracted text (student pack); no intro copy; no description; title "Products" | Add 100 to 150 words intro (what focus. is, who it is for, doses, shipping, FSSAI line) and a description. Consider a single collection of both SKUs. |
| /pages/brain-quiz | 234 / 62 | Tool landing page; app-rendered body invisible to crawlers | Add 250+ words: which questionnaire the 5 questions come from (currently unnamed, TO CONFIRM), how scoring works, what the result means, disclaimer, privacy. |
| /pages/memory-challenge | 428 / 281 | Reasonable; cites source tests | OK. Add expected score interpretation. |
| /pages/corporate | 477 / 277 | Light, seasonal wording ("this Christmas and New Year"; product page: "this festive season") | Make evergreen or schedule removal. |
| /policies/contact-information | 123 / 91 | Thin but complete legally | Add phone, hours, branded email. Add description. |
| /policies/refund-policy | 228 / 208 | Fine for policy | Add description. |
| /policies/shipping-policy | 190 / 167 | Fine | Add description. |
| /policies/terms-of-service | 699 / 668 | Fine | Add description. |
| Policy duplication | /pages/privacy-policy (1,700 words) and /policies/privacy-policy (2,290 words) | Two different privacy policies live at once; the older /pages/ copy has title "privacy policy" and desc "save my brain." | Keep only the Shopify /policies/ one, 301 the other. Check they say the same thing (TO CONFIRM). |
| /pages/nootropics101?goal= | 6 variants, identical title/desc/H1 | Duplicate metadata (crawl-summary duplicates) | Canonical to base page; technical team to confirm. |
| /pages/impact | 638 | OK; density low | Fine. |

Blog length vs page-type floors: 35 posts, 31 at or above the 1,500-word floor (crawl counts). Under the floor: are-nootropics-legal-in-india (765), brahmi-vs-lions-mane (1,011), citicoline-vs-l-theanine-vs-l-tyrosine (903), afternoon-slump (1,086). l-theanine-benefits-dose-and-safety (1,519) is a borderline pass. Floors are coverage heuristics, not targets. The comparison posts are well-targeted short answers; do not pad.

Product pages: /products/focus 1,645 words (crawl) and /products/focus-student 1,030 exceed the 300+ floor. /pages/ingredients 1,365 and /pages/bacomind 2,120 are strong.

## Cross-page fact consistency (`fact_contradictions`)

Verified consistent: BacoMind 300 mg, L-theanine 80 mg, caffeine 40 mg (home, product, ingredients, corporate, bacomind, blog); B6 2 mg, folic acid 176 mcg (300 mcg DFE), B12 2.2 mcg (/pages/ingredients only); FSSAI licence numbers (11526998000585 / 10722999001018) on product, contact; price 899 / 1,618.20 / 2,292.45 matches structured data; "₹25 a day" (2,292.45 / 90 = 25.47) OK; "five published human studies" consistent between BacoMind page counts.

Contradictions and inconsistencies:

| # | Fact | Page A | Page B | Severity |
|---|---|---|---|---|
| 1 | Number and role of "doctors" | /pages/about-us: "a doctor, a formulation scientist ... and a pharmacy-trained builder" | /products/focus: "Formulated by Dr. Annie Jain and Dr. Shuchi Arora"; home/corporate: "Made by doctors"; corporate: "led by our doctors" | High |
| 2 | Dr. Kruti's role | Homepage: "A doctor for your screen habits... a digital wellbeing doctor" | Consultation page: "independent digital wellbeing counsellor ... counselling and guidance, not medical treatment" | High |
| 3 | Swayam Loya title | Blog bylines + Person schema: "Pharmacist" | About/home: "Entrepreneur in Residence, Pharmacy, BITS Pilani" | Medium |
| 4 | Mihika Degwekar | Bylines 8 posts, schema @id → `/pages/about-us#mihika-degwekar` | Not on About page; no anchor | Medium |
| 5 | Studied dose of L-theanine + caffeine | /products/focus "at studied doses"; ingredients "same 2:1 ratio used in ... Owen et al. (2008)" | Blog `l-theanine-benefits-dose-and-safety`: "known focus trial used 100 mg of L-theanine with 50 mg of caffeine"; focus. is 80 / 40 | Medium |
| 6 | "Clinically studied" product vs ingredient | /products/focus badge "Clinically studied ingredients" | Blog calm-focus-combo: "focus. itself has not been tested in a clinical trial" | Medium |
| 7 | Ratio notation | /products/focus "Paired 1:2" (caffeine:theanine) | Ingredients, blog: "2:1" (theanine:caffeine) | Low |
| 8 | Bacopa trial population | Product pages target students/professionals 18+ | BacoMind page headline trial: adults over 55 (98 people); two trials in children shaded | Medium |
| 9 | Student pack course length | /products/focus-student: "for 12 weeks", ₹1,947 | /products/focus 3-month option (₹2,292.45, 90 days). Per-day math: 1,947 ≈ ₹22/day implies ~88 to 90 capsules, not 84 | Low, TO CONFIRM |
| 10 | Price of same capsule across the two SKUs | /products/focus: 1 month ₹899, 3 months ₹2,292.45 | /products/focus-student: 1 month ₹749, 3 months ₹1,947; list ₹1,099 on both | Medium, TO CONFIRM that the formula is identical and why the price differs |
| 11 | Currency format | Product/policy: "₹" | Home CTA and /pages/corporate and /collections/all: "Rs." | Low |
| 12 | Return wording | Product trust bar "Refund if damaged"; refund policy matches (10 days) | Product Offer schema: `MerchantReturnNotPermitted` (schema team notes this) | Low |
| 13 | Support email | supportsavemybrain@gmail.com (home, policies) | teamsavemybrain@gmail.com (/pages/corporate) | Low |
| 14 | Last-reviewed vs dateModified | see E-E-A-T item 8 | | Low |
| 15 | B-vitamin doses | /pages/ingredients lists B6 2 mg, folic acid 176 mcg, B12 2.2 mcg | /products/focus text lists only "B6 · B9 · B12" with no amounts while claiming "Disclosed doses" | Low (amounts may be in the supplement-facts image; add as text) |
| 16 | Ingredient count | /products/focus-student: "Six ingredients" | Ingredients page lists 6 (OK); /pages/ingredients says "One capsule. Six ingredients." (OK) | None |

## Title and description findings

Counts from the crawl (56 unique URLs):
- 41 have titles over 60 chars; 28 are over 70; the maximum is 81 (/pages/ingredients).
- Of 35 blog posts, 34 are over 60.
- The cause is the " – save my brain." suffix (17 chars), which leaves 43 characters of usable title. Google shows roughly the first 55 to 60 chars. The suffix is the part that gets cut, and the unique keywords sit just before it.
- Descriptions: 15 of 35 blog descriptions are over 155; 8 pages are over 160; the longest are 206 (medhya), 199 (famous people), 191 (celebrities); 3 blogs are under 140.
- 7 pages have no description: /cart, /collections/all, 5 x /policies/*.
- Duplicate description: /products/focus = /products/focus-student.
- 6 `?goal=` variants of nootropics101 share title/description/H1.
- Style inconsistency: titles mix pipe (`|`) and en dash separators, sentence case and Title Case (e.g. "Anxiety vs Stress: What Is Different in Your Brain?"). The proposals use one style: lowercase, en dash and trailing "– save my brain.".
- Some descriptions contain claims. "nootropics made by doctors, not marketers" (About title) and "calm, clear focus in one daily capsule" (/products/focus description) are outcome and credential statements; the proposed text removes them.

Candidate rows: `/home/user/save-my-brain./savemybrain.in-audit/fixes/04-titles-and-descriptions.csv`, 55 rows, all proposed titles ≤60 chars and all descriptions 140 to 155 chars (programmatically verified). The homepage (49-char title, 153-char description) needs no change. Variant `?goal=` URLs are excluded (handle by canonical). Flagged TO CONFIRM in the rationale column: the student-pack "12-week" wording, which privacy policy is canonical, and the consultation counsellor wording.

## AI citation readiness: 80 / 100

- Strong: question-form FAQs, "The short answer", "Key takeaways", comparison tables, dated review lines, named sources, and FAQPage markup on the homepage and product page. The tool and finder pages state their evidence grading methodology.
- Weak: the Nootropics-101 finder content is dynamic (7 `?goal=` variants with identical text). References render as link text only, with no consistent author-year pattern. The Bacopa and other claim-heavy posts lack a named independent reviewer. Posts have no per-claim inline citations on every sentence (some use superscripts, which is good).

## Prioritised recommendations

1. (High, Low effort) Legal/regulatory pass on the claims in sections A to G. Reword time-bound and mood claims, scope "clinically studied" to the ingredient, qualify "not habit-forming" and "safe every day", and drop disparaging comparison cells.
2. (High, Low to Medium) Make credentials accurate and visible: degree, registration and institution for Dr. Annie Jain, Dr. Shuchi Arora, Mihika Degwekar, Swayam Loya. Add author pages, link bylines, add Mihika to About, fix schema anchors. Add an independent medical/pharmacology reviewer for the top 10 health posts.
3. (Medium, Low) Apply the 55 title/description rows, add descriptions to the 7 pages that lack them, then recheck lengths.
4. (Medium, Low) Resolve the contradictions in the fact table, especially doctor count, Dr. Kruti's role, the student vs focus pricing and 12 weeks vs 3 months.
5. (Medium, Medium) Expand /collections/all and /pages/brain-quiz; noindex /cart; consolidate the duplicate privacy policy.
6. (Low) Align review dates with `dateModified`; add a branded support email and phone to the contact page; evergreen the festive wording; use ₹ consistently.
