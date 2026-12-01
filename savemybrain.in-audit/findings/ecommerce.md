# E-commerce SEO findings: savemybrain.in

Score: 70/100 (schema 78, images 60, content 80, internal linking 75, merchant readiness 65, marketplace not assessed). Source: On-page analysis (static) + Shopify public JSON; DataForSEO Merchant not available; WebSearch not available.

Pages: /products/focus (indexable, Product+FAQ+Breadcrumb schema), /products/focus-student (noindex, no Product schema), /collections/all.

## What works

- Server-rendered Product JSON-LD with INR prices, availability, brand, manufacturer, 3 Offers, OfferShippingDetails and MerchantReturnPolicy; schema_ecommerce_validate.py reports 0 critical/high issues
- No raw-versus-rendered gap (schema, H1, canonical identical)
- Exact per-capsule doses on page, supplement-facts image with descriptive alt, usage and who-should-not-take FAQ, FSSAI licence numbers, 'not a medicine' disclaimer
- Shipping and refund policies are written, dated and consistent with schema shipping data
- Shopify UCP profile valid (13 capabilities, 0 issues)
- 29 of 35 blog posts link to /products/focus; breadcrumb schema on the product page

## Dose disclosure (as displayed per capsule)

| Active | Dose |
|---|---|
| BacoMind(R) Bacopa monnieri extract | 300 mg |
| L-theanine | 80 mg |
| Natural caffeine | 40 mg |
| Vitamin B6 | 2 mg (83.33% RDA per product description) |
| Folate | 300 mcg DFE (176.47 mcg folic acid) |
| Vitamin B12 | 2.2 mcg |

## Offers (JSON-LD vs Shopify)

| Pack | /products/focus | Student pack |
|---|---|---|
| 1 month | 899.00 INR (GTIN 884400804761 in Shopify only) | 749 (compare-at 1099) |
| 2 months | 1618.20 | 1398 |
| 3 months | 2292.45 | 1947 |

## Findings

| # | Severity | Finding |
|---|---|---|
| 1 | Critical | Unqualified 'Scientifically proven' claim in Shopify product descriptions (flows to Merchant Center feed and UCP catalog) |
| 2 | High | Storefront efficacy claims need FSSAI / ASCI review |
| 3 | Medium | Exam-prep marketing to students while product is 18+ only |
| 4 | High | Product JSON-LD is strong but lacks variant GTIN and unique MPN |
| 5 | Medium | Return-policy schema says NotPermitted while the refund policy allows returns for damaged/defective items |
| 6 | High | Student pack: noindex, no Product schema, duplicate meta description, SKUs reused from main product |
| 7 | Medium | Compare-at price on 1-month variant shown on page but empty in Shopify data |
| 8 | Medium | Only one image in Shopify product media; schema lists six theme-sourced images |
| 9 | High | /collections/all is thin: no meta description, no intro copy, weak H1/title, no collection schema |
| 10 | Medium | Product content depth is good, but no customer reviews or ratings exist |
| 11 | Medium | Blog-to-product linking: good to /products/focus, none to student pack, product page links to no blog posts |
| 12 | Medium | Google Merchant Center / free listings: close, pending account-side checks |
| 13 | Info | Marketplace presence (Amazon.in, Flipkart, Nykaa, 1mg) not verified |
| 14 | Info | Shopify UCP profile present and valid |
| 15 | Low | Product page title length and H1 |

### 1. Unqualified 'Scientifically proven' claim in Shopify product descriptions (flows to Merchant Center feed and UCP catalog) (Critical, effort Low, Codebase/CMS)

/products/focus.json and /products/focus-student.json body_html contain the heading 'Doctor-made. Scientifically proven.' and 'For focus, attention, and working memory'. body_html is what Shopify syndicates to Google & YouTube feeds and to Shopify catalog/UCP agent lookups (/.well-known/ucp declares catalog.search and catalog.lookup). An absolute efficacy claim on a food-category supplement is high risk under ASCI (substantiation), FSSAI claims regulations and Google Shopping misrepresentation policy. It is not in the rendered storefront text, so it is easy to miss. Source: On-page analysis (static).

Recommendation: Remove 'Scientifically proven' from both products' descriptions in Shopify admin. Use ingredient-scoped wording backed by the substantiation file (e.g. 'BacoMind(R) has been studied in human trials') only if the dossier supports it. Have regulatory counsel confirm 'attention' / 'working memory' wording against FSSAI-permitted claims.

Verify: curl /products/focus.json and /products/focus-student.json: body_html no longer contains 'proven'.

### 2. Storefront efficacy claims need FSSAI / ASCI review (High, effort Medium, Codebase/CMS)

Seen on /products/focus and /products/focus-student: 'Clinically studied ingredients'; 'The exact dose used in 12-week human trials on memory and learning'; 'Long-term cognitive wellness'; 'Better recall over the months'; 'Memory support builds over weeks 4 to 12'; 'without the jitters or the crash'; 'Smooth energy in, no crash out'; 'Doctor-formulated / Made by doctors'; 'Tested by a lab' (student page); 'Early testers: Less brain fog / Fewer crashes / Longer focus' (no sample size or attribution); 'still sharp at the last chapter'. /pages/ingredients says BacoMind showed 'improvements in memory, verbal learning, visual processing'. Positives: 'A nutraceutical supplement, not a medicine' disclaimer, 18+ label, caffeine disclosure, FSSAI licence numbers shown, student page notes 'An illustration of how the formula is designed to feel, not measured data'.

Recommendation: Regulatory review of each claim: (1) trial evidence is for BacoMind at 300 mg/day (ingredient-level), not the finished six-active capsule, so word it as ingredient evidence; (2) soften absolutes ('no crash', 'no jitters'); (3) substantiate or remove the 'Early testers' list (ASCI: genuine, verifiable testimonials, sample size, 'results vary'); (4) state basis/qualifications for 'doctor-formulated'; (5) confirm Bacopa extract and caffeine levels and label statements against FSSAI Nutraceutical Regulations 2022 schedules (TO CONFIRM, not verified here).

Verify: Claims register signed off by counsel; page copy diff reviewed.

### 3. Exam-prep marketing to students while product is 18+ only (Medium, effort Low, Codebase/CMS)

/products/focus-student targets exam preparation ('Prep is won on ordinary days'); many Indian exam candidates are under 18. The page does state 'Recommended for adults 18+' and has the FAQ 'I'm under 18. focus. is made for adults 18 and over.'

Recommendation: Keep the 18+ statement next to price/CTA, avoid imagery or copy aimed at school-age children, and include in the claims review.

Verify: 18+ statement visible above the fold beside Add to cart.

### 4. Product JSON-LD is strong but lacks variant GTIN and unique MPN (High, effort Medium, Codebase/CMS)

/products/focus Product JSON-LD is server-rendered (identical in raw and rendered HTML, no JS gap): name, description, sku, mpn, brand, manufacturer, category, 6 images (width 1200), 3 Offers with price 899.00 / 1618.20 / 2292.45 INR, InStock, NewCondition, priceValidUntil 2027-12-31, seller, OfferShippingDetails (free, IN, handling 1-2d, transit 2-7d) and hasMerchantReturnPolicy. schema_ecommerce_validate.py: ok=true, 0 critical/high; only 'missing-member-program' (Medium, not applicable: no loyalty programme) and 'no-product-group' (Info). No gtin* in markup, although Shopify variant FOCUS-1M has barcode 884400804761 (12 digits, valid UPC check digit); FOCUS-2M and FOCUS-3M have no barcode. mpn 'FOCUS' is the same for all offers.

Recommendation: Output gtin12 on the 1-month Offer from variant.barcode. Obtain GTINs for the 2M/3M bundles or leave them unset (never invent). Use unique MPNs per variant (FOCUS-1M/2M/3M). Consider ProductGroup + hasVariant.

Verify: Rich Results Test and Merchant Center show no missing-identifier warning; validator re-run.

### 5. Return-policy schema says NotPermitted while the refund policy allows returns for damaged/defective items (Medium, effort Low, Codebase/CMS)

Offers use returnPolicyCategory MerchantReturnNotPermitted with merchantReturnLink /policies/refund-policy. The policy (13 Nov 2026) refuses change-of-mind returns but gives a free return and full refund for damaged, defective, leaking, expired or wrong product reported within 10 days, refund in 5-7 business days. The page chip says 'Refund if damaged'.

Recommendation: Make JSON-LD and Merchant Center return settings match the written policy (TO CONFIRM best Google modelling for defect-only returns). Keep all three consistent.

Verify: Merchant Center returns, JSON-LD and /policies/refund-policy agree.

### 6. Student pack: noindex, no Product schema, duplicate meta description, SKUs reused from main product (High, effort Low, Codebase/CMS)

/products/focus-student has meta robots noindex,nofollow, is absent from sitemap_products_1.xml (only /products/focus listed), has only Organization/WebSite/BreadcrumbList JSON-LD, and shares the exact meta description of /products/focus (crawl duplicate_descriptions). Variants reuse SKUs FOCUS-1M/2M/3M at 749 / 1398 / 1947 (compare-at 1099 / 2198 / 3297) vs 899 / 1618.20 / 2292.45 on the main product. It has 1 internal inlink (/collections/all) and 0 from blog posts. It is live and purchasable and linked from the collection.

Recommendation: Confirm intent. If it is a segment/campaign price page: keep noindex, assign unique SKUs (e.g. FOCUS-STU-1M), unique description, exclude from Merchant Center feed to avoid two prices for one product. If it should rank: remove noindex, add Product JSON-LD, and differentiate content.

Verify: Unique SKUs in Shopify; one price per product in feed; indexation decision documented.

### 7. Compare-at price on 1-month variant shown on page but empty in Shopify data (Medium, effort Low, Codebase/CMS)

The page shows 'Rs 899 / Rs 1,099 / 18% off' for 1 month, but /products/focus.json has compare_at_price '' for FOCUS-1M (2M: 2198.00, 3M: 3297.00). The source of the reference price is unclear (theme hardcode or metafield). JSON-LD price 899.00 matches the visible sale price. A struck-through price that was never charged risks misleading-price challenges (CCPA guidelines on misleading ads, ASCI) and feed sale-price mismatch.

Recommendation: Set compare_at_price in Shopify if Rs 1,099 is a genuine MRP/previous price; otherwise remove the strikethrough. Confirm MRP matches the label (TO CONFIRM).

Verify: Variant compare_at_price populated or strikethrough removed; page and feed agree.

### 8. Only one image in Shopify product media; schema lists six theme-sourced images (Medium, effort Low, Codebase/CMS)

/products/focus.json returns 1 image (1080x1080, descriptive alt). JSON-LD lists 6 images at width=1200 (PNG, names like Untitled_Design_9.png, 18.png). Feeds built from Shopify media carry one image. /products/focus has 35 img tags, 22 with empty alt per crawl (many duplicate thumbnails); student page 25. og:image uses http://. Source assets are PNG (Shopify CDN auto-serves WebP to supporting browsers).

Recommendation: Upload the lifestyle, supplement-facts and box shots to product media (>= 800px, ideally 1200+), descriptive alt and file names; give informative images alt text; keep a clean main image for Shopping.

Verify: /products/focus.json shows 4+ images with non-empty alt.

### 9. /collections/all is thin: no meta description, no intro copy, weak H1/title, no collection schema (High, effort Low, Codebase/CMS)

Crawl: 299 words (mostly nav/footer; about 24 words of main content, two product cards), meta description missing, title 'Products - save my brain.', H1 'Collection: Products' (visually-hidden prefix included), empty collection-hero__description block, JSON-LD only Organization/WebSite (no CollectionPage/ItemList/BreadcrumbList). Lists focus. and the noindex student pack. og:description is populated but meta description is not.

Recommendation: Add a meta description (under 155 chars: product, key actives, free shipping India; wording subject to claims review), 80-150 words of intro copy, an H1 like 'focus. nootropic capsules', plus BreadcrumbList and ItemList JSON-LD. With two SKUs, decide whether the page earns its place versus /products/focus.

Verify: Meta description present; main content over 100 words; ItemList validates.

### 10. Product content depth is good, but no customer reviews or ratings exist (Medium, effort Medium, Codebase/CMS)

/products/focus is about 1,645 words (crawl). Doses displayed: BacoMind 300 mg, L-theanine 80 mg, caffeine 40 mg, B6 2 mg, folate 300 mcg DFE (176.47 mcg folic acid), B12 2.2 mcg per capsule. Also: supplement-facts image with alt, usage (one capsule daily, morning, with breakfast), who-should-not-take FAQ, 7-question FAQ with FAQPage JSON-LD, FSSAI licence numbers, manufacturer. No review app, no star rating, no Review/AggregateRating markup (correctly not fabricated). 'Early testers' list is unattributed. FAQPage rich results are limited to authoritative government/health sites, so the markup will not yield a rich result (harmless). Detail pages /pages/ingredients and /pages/bacomind are linked (BacoMind batch COA FBD2608057, 27.4% total bacosides).

Recommendation: Collect verified post-purchase reviews (Judge.me/Loox/Shopify), then add AggregateRating/Review markup from real data only. Replace the unattributed testers list with attributed, consented quotes. Add an HTML ingredient table (not just an image).

Verify: Review widget live; Rich Results Test recognises Review snippets after reviews exist.

### 11. Blog-to-product linking: good to /products/focus, none to student pack, product page links to no blog posts (Medium, effort Low, Codebase/CMS)

All 35 /blogs/resources/ posts fetched (static HTML): 29 link to /products/focus; 6 do not (ashwagandha-101, best-nootropics-for-sleep, dopamine-and-social-media, gut-brain-axis, what-are-capsules-made-of-a-guide-to-capsule-materials, what-is-neuroplasticity-can-adults-actually-improve-it). 0 link to /products/focus-student. /products/focus links only to /pages/* hubs, no individual posts. Product inlinks (crawl): focus 61, student 1. BreadcrumbList present on the product page.

Recommendation: Add contextual product CTAs to the 6 posts (mind claims on the sleep post). Add 3-4 'Learn more' links on /products/focus to the L-theanine + caffeine, bacopa-monnieri-101, B-vitamins and buying-checklist posts, with descriptive anchors.

Verify: 35/35 posts link to the product; product page links 3+ posts.

### 12. Google Merchant Center / free listings: close, pending account-side checks (Medium, effort Medium, Off-Site Accounts)

On-site prerequisites mostly met: INR price, availability, brand, image, shipping and return policies, refund/shipping/privacy/terms pages, legal entity (Anitya Mind Private Limited, Thane address, phone, email), HTTPS, product sitemap. Gaps: GTIN only on 1M and not in markup; one Shopify image; 'Scientifically proven' in descriptions; duplicate student SKUs; compare-at mismatch; /policies/contact-information is thin (123 words, no meta description). Merchant Center account status, feed approval and app connection cannot be verified from outside. Google supplement-policy review is TO CONFIRM in Diagnostics.

Recommendation: Connect Merchant Center via the Shopify Google & YouTube app, claim/verify the site, set shipping (free, India, 1-2d handling, 2-7d transit) and returns to match policies, enable free listings, fix items above, check Diagnostics before ads.

Verify: Products Approved in Merchant Center; no misrepresentation or identifier issues.

### 13. Marketplace presence (Amazon.in, Flipkart, Nykaa, 1mg) not verified (Info, effort Low, Off-Site Accounts)

WebSearch was not available to this run and DataForSEO is not configured, so presence, price parity and competing sellers were not checked. Image file names such as 'assets_for_site_amazon_6.png' hint that Amazon listing assets exist (inference only, not evidence of a live listing).

Recommendation: Manually search Amazon.in, Flipkart, Nykaa and 1mg for 'save my brain focus' and 'BacoMind brahmi capsules'; check price parity and that marketplace copy carries the same reviewed claims; consider Brand Registry.

Verify: Listing/price/claims comparison sheet completed.

### 14. Shopify UCP profile present and valid (Info, effort Low, Codebase/CMS)

ucp_check.py: /.well-known/ucp 200, version 2026-08-25, 13 capabilities (checkout, cart, fulfillment, discount, order, catalog.search, catalog.lookup, identity_linking and others), 0 structural issues, 5 vendor/unknown capabilities; MCP endpoint on zc7dys-y5.myshopify.com (not probed: outside allowed hosts). sitemap_agentic_discovery.xml exists. robots.txt has Shopify boilerplate addressed to AI agents (observed, not followed). Implication: product titles, descriptions and prices are consumed by agents, so claim hygiene and unique SKUs matter.

Recommendation: Keep UCP enabled; fix claims and SKUs so agents read accurate data.

Verify: Re-run ucp_check.py after catalog edits.

### 15. Product page title length and H1 (Low, effort Low, Codebase/CMS)

/products/focus title is 'focus. | BacoMind(R) brahmi, L-theanine, caffeine + B vitamins - save my brain.' (about 85 characters, likely truncated); meta description 148 chars; canonical self; H1 'Calm focus today. Sharper every week.' has no product-type keyword. Student page title 'focus. student pack | save my brain.' with duplicated description.

Recommendation: Shorten the title to about 60 characters (e.g. 'focus. Brahmi + L-Theanine Nootropic Capsules | save my brain.', matching schema name); unique description for the student page.

Verify: Titles under 60 chars; no duplicate descriptions in crawl.

## Claims for FSSAI / ASCI review (summary)

Critical: 'Scientifically proven' (product body_html). High/Medium: 'Clinically studied', 12-week trial dose language, 'Long-term cognitive wellness', 'Better recall', 'no jitters / no crash', 'Doctor-formulated', 'Tested by a lab', unattributed 'Early testers' outcomes, student/exam targeting with 18+ restriction. This is a flag list for qualified regulatory review, not legal advice.

## Limitations

- Marketplace presence, price parity: not checked (no WebSearch, no DataForSEO).
- Merchant Center account state, GSC rich-result reports: not accessible.
- UCP endpoint probe skipped (host not allowed).
- Chromium rendered unsandboxed as root (known).
