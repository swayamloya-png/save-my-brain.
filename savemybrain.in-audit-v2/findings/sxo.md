# SXO re-audit: savemybrain.in (India), 2 Dec 2026

**SXO Gap Score: 65/100** (previous 63). Separate from SEO Health Score. Analyst judgment against the observed SERP, not measured data.
Page scores (prev -> now): homepage 62 -> 63, /products/focus 76 -> 79, /products/focus-student 57 -> 58 (noindex by owner decision, ads-only), /pages/ingredients 58 -> 59. Average 65 (67 if the ads-only student page is excluded).

Method: live re-fetch with render_page.py (auto) + parse_html.py for /products/focus, /products/focus-student, /pages/ingredients, /pages/authors and one new article; homepage from cached raw/homepage-rendered.html. WebSearch limited to 3 queries (brahmi supplement India buy; L-theanine caffeine capsules India; brand query). Other SERP observations reused from the 1 Dec audit.

## 1. Lead finding (unchanged): page-type mismatch
Product-query SERPs in India are still marketplace/pharmacy PDPs. Re-observed: "brahmi supplement India buy" returned ~17 of 17 1mg/Flipkart/HealthKart/PharmEasy listings (single-ingredient 500 mg extracts, ~Rs 213-436); "L-theanine caffeine capsules India" ~16 of 18 PDPs (1mg, BigBasket, PharmEasy, Apollo, HealthKart) plus a brand guide (HealthyHey), caffeine 95-200 mg per capsule. /products/focus is type-aligned (PDP, MEDIUM mismatch on brahmi because it is a multi-ingredient "calm focus" product; its 40 mg caffeine : 80 mg theanine is a real differentiator). Homepage vs "nootropics India" (marketplace + legal explainer): HIGH, unchanged and out of scope for copy. Student query: study-content SERP; the student page is intentionally noindex (owner decision), so no mismatch finding is raised against it.
Brand query "save my brain focus savemybrain.in": savemybrain.in did not appear in returned results (unrelated "Brain Savior", app listings). Not a rank measurement; the site is new (schema foundingDate 2026) and no GSC data is available.

## 2. SERP Features & Question Signals
| Feature | Status | Evidence |
|---|---|---|
| AI Overview | Unverified | Hidden in WebSearch (one iHerb result is merely titled "AI overview"); check manually in India |
| Featured Snippet | Unverified | Not visible |
| People Also Ask | Hidden; fallback used | **Question-mining fallback (live Google PAA box hidden in WebSearch):** reused from prior audit: "Does brahmi work?", "Brahmi side effects?", "Are nootropics legal in India?", "Best supplement for brain fog?", "How much caffeine is in L-theanine capsules?" (95-200 mg). New site asset answers one directly: /blogs/resources/how-long-does-brahmi-take-to-work |
| Video / Image packs | Unverified | Not observable |
| Local Pack | Not observed | No local intent; `/seo local` not needed |
| Discussions / Forums | Not observed | None in returned results |
| Shopping / marketplace listings | Observed (dominant) | 1mg, PharmEasy, Apollo, HealthKart, Flipkart, BigBasket, iHerb India on both new product queries |
| Related Searches | Not available | Autocomplete unavailable in raw/keyword-discovery.json |

## 3. Previous findings status (re-verified live)
| # | Previous finding | Status | Evidence |
|---|---|---|---|
| 1 | Student page noindex,nofollow | Closed: intentional (owner decision) | meta robots still `noindex,nofollow`; not a defect |
| 1b | Student meta description duplicates /products/focus | Not fixed, no impact | still identical; harmless while noindex |
| 2 | No Product schema on student page | Not fixed, accepted | schema = Organization, WebSite, BreadcrumbList; ads-only, noindex |
| 3 | Price/MRP consistency (Rs 899 vs Rs 749, Rs 1,099 strike-through) | Not fixed / still TO CONFIRM | /products/focus: 1 month Rs 899, strike Rs 1,099 "18% off"; student 1 month Rs 749 "32% off". Confirm Rs 1,099 is a genuine MRP (price-claim risk) |
| 4 | Retitle PDP toward query language | Partly fixed | Title/meta now ingredient-led: "focus. \| BacoMind(R) brahmi, L-theanine, caffeine, B vitamins" with doses in description. H1 and comparison table unchanged (visible copy out of scope) |
| 5 | Route informational queries to guides | Partly fixed | 4 new articles; "Keep reading" topic hubs on articles (verified on brahmi article); homepage links /pages/nootropics101 and brain-quiz; PDP links /pages/ingredients. No homepage/PDP links to brain-fog or legality posts seen |
| 6 | Ingredients page: references, bacoside %, CTA | Not fixed | still 2 "et al" strings, no reference list/PMIDs, no standardisation figure, no "Keep reading" block; word count 1,364 |
| 7 | Marketplace presence (1mg/HealthKart/PharmEasy) | Not fixed / off-site, no evidence either way | only an Amazon link on the PDP |
| 8 | Schema MerchantReturnNotPermitted vs "Refund if damaged" | Fixed | hasMerchantReturnPolicy now has `itemDefectReturnFees: FreeReturn` and merchantReturnLink -> /policies/refund-policy, matching the owner's stated policy (no change-of-mind returns, free return/refund for defective items) |
| - | Schema extras (GTIN, manufacturer, duplicate breadcrumb) | Fixed | Offer gtin 884400804761 present (1 month variant); ingredients manufacturer = Walpar Wellness Private Limited; one BreadcrumbList on ingredients; 0 invalid schema blocks on all pages |
| - | HR buyer path | Partly fixed | PDP has "Plan my team's gift" -> /pages/corporate; no corporate link found in rendered homepage HTML; GST/MOQ/lead time not on page (TO CONFIRM) |
| - | Parent/under-18 note | Partly fixed | student and PDP show "Recommended for adults 18+"; no pointer to a under-18 study-habits guide |
| - | Authority / E-E-A-T | Improved | new /pages/authors (ProfilePage, 743 words); article BlogPosting carries author with url, jobTitle, alumniOf, datePublished/dateModified 2026-12-02 |
| - | "Doctor-formulated" substantiation, credentials not shown | Closed: owner decision | not raised |

## 4. User stories (unchanged, signals re-confirmed)
1. Awareness, skeptic: legality/evidence ("nootropics India" SERP; asset: are-nootropics-legal-in-india).
2. Consideration, ingredient shopper: extract strength, dose, lab proof (brahmi PDPs show 250-500 mg; savemybrain shows BacoMind 300 mg + COA link; bacoside % still not on page, TO CONFIRM from COA).
3. Decision, pair buyer: caffeine:theanine and price/day (competitors 95-200 mg caffeine; focus. 40:80 mg, Rs 30/day on 1 month).
4. Awareness, brain-fog sufferer: causes first (listicle SERP; brain-fog and new B12/vitamin D post).
5. Consideration, student/parent: age safety (adults 18+ stated).
6. Decision, HR buyer: bulk, GST, contact (/pages/corporate reachable from PDP).

## 5. Gap analysis (100 pts)
| Dimension (max) | Home | /products/focus | /products/focus-student | /pages/ingredients |
|---|---|---|---|---|
| Page type (15) | 7 | 13 | 6 | 9 |
| Content depth (15) | 9 (1,013 w) | 12 (1,642 w) | 11 (1,030 w) | 10 (1,364 w) |
| UX signals (15) | 10 | 12 | 12 | 9 |
| Schema (15) | 9 | 13 (+GTIN, return fee fix) | 4 | 12 |
| Media (15) | 10 | 11 | 10 | 6 |
| Authority (15) | 12 (+authors page) | 11 | 9 | 7 |
| Freshness (10) | 6 | 7 (priceValidUntil 2027-12-31) | 5 | 5 |
| **Total** | **63** | **79** | **58** | **59** |

## 6. Persona scoring (same personas; Relevance/Clarity/Trust/Action)
Visible copy unchanged on home/PDP, so scores are carried over except where evidence changed: HR buyer on /products/focus 16/14/12/16 = 58 (was 55; corporate CTA), skeptic trust +1 sitewide via authors page (ingredients 19/17/15/9 = 60). Others as before (student: PDP 67, student page 78 but noindex; professional PDP 76; parent PDP 55; HR home 34, student page 26).
Weakest first: Corporate HR buyer (avg ~37), Parent/gift buyer (~48), Skeptic (~55), Professional (~62), Student (~65).
Recommendations, weakest first:
1. HR: add a "Corporate & team orders" link to the homepage/footer; add GST invoice, MOQ, lead time, named contact on /pages/corporate (TO CONFIRM).
2. Parent/gift: add under-18 pointer to the study-habits guide on the student/guide pages; keep as hidden-field/article-level changes.
3. Skeptic: add a numbered reference list (author, year, journal, PMID), an "what the evidence does not show" line and the COA bacoside figure to /pages/ingredients (page is not in the copy-freeze list; PDP/home are).
4. Professional: link the afternoon-slump and caffeine articles from the PDP (may need a copy exception).

## 7. Regulatory flags (advisory only, not legal advice; copy changes were out of scope so unchanged)
Efficacy phrasing ("Better recall over the months", "Clinically studied for memory and learning", "Felt within the hour", "Smooth energy in, no crash out"), testimonials claiming "brain fog reduced" without "Individual results vary" (not found on PDP or student page) remain open for FSSAI/ASCI review: TO CONFIRM with compliance counsel. Positives: 18+ stated, caffeine/pregnancy cautions, FSSAI licence shown. The new brahmi timing article should be checked for the same claim standard.

## 8. Remaining priorities
1. Confirm the Rs 1,099 reference price/MRP and the Rs 899 vs Rs 749 pricing logic.
2. Add references + bacoside standardisation + "Keep reading" hub to /pages/ingredients.
3. Link brain-fog/legality guides from homepage/PDP; add homepage corporate link.
4. Consider marketplace listings (off-site; `/seo content` for E-E-A-T, `/seo schema` for ItemList/Review only with real data).

## 9. Limitations
No GSC/GA4/rank/CWV data; WebSearch is not India-geo-localised and hides SERP features; only 3 new searches, rest reused from 1 Dec; retailer prices from snippets; video presence and add-to-cart CTA on the ingredients page not verified; the homepage corporate link check is on rendered HTML only; persona scores heuristic. Chromium runs unsandboxed as root (already reported). robots.txt AI-agent boilerplate not followed.

Generate a PDF report? Use /seo google report
