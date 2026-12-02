# E-commerce SEO re-audit: savemybrain.in (2 Dec 2026)

Score: 79/100 (previous 70). Sub-scores: schema 88 (was 78), images 68 (60), content 82 (80), internal linking 78 (75), merchant readiness 78 (65), marketplace not assessed. Source: On-page analysis (static; raw fetch via render_page.py --mode never, Shopify public JSON). DataForSEO Merchant and WebSearch not available. Owner decisions applied: /products/focus-student is intentionally noindex and hidden from the grid; "doctor-made" wording and undisclosed qualifications are accepted; returns = no change-of-mind, free return + refund for damaged/defective/wrong within 10 days.

## What works now
- Product JSON-LD (server-rendered, identical raw vs rendered) now has gtin 884400804761 on the 1-month Offer and itemDefectReturnFees FreeReturn on all 3 Offers; schema_ecommerce_validate.py: ok=true, no issues.
- 'Scientifically proven' is gone from body_html of both products (Shopify feed/UCP source).
- Compare-at price now populated in Shopify for all three focus variants (1099 / 2198 / 3297), matching the visible strikethrough.
- /collections/all has a meta description (141 chars), 'shop focus.' H1, intro copy and a one-card grid (student pack hidden). Student pack still noindex.
- og:image is now https. Main Shopify image has descriptive alt.
- Refund policy (13 Nov 2026) and schema still consistent on shipping and the 10-day defect window.
- UCP profile still valid (ucp_check: 200, version 2026-08-25, no issues on shopping service).

## Previous findings status
| # | Previous finding | Status | Evidence |
|---|---|---|---|
| 1 | 'Scientifically proven' in body_html (Critical) | Fixed | /products/focus.json and /products/focus-student.json: 0 matches for 'proven' |
| 2 | Efficacy claims need FSSAI/ASCI review (High) | Not fixed (copy out of scope) | Still visible: 'Clinically studied ingredients', 'without the jitters or the crash', 'Smooth energy in, no crash out', 'exact dose used in 12-week human trials', 'Long-term cognitive wellness'; body_html adds 'among the most human-clinically-studied forms of Bacopa monnieri' (comparative, needs substantiation) and 'For focus, attention, and working memory'. 'Doctor-formulated' excluded per owner. |
| 3 | Exam marketing vs 18+ (Medium) | Fixed on /products/focus; student page unchanged | 'Recommended for adults 18+' sits under Add to cart on /products/focus; student page keeps 18+ line and under-18 FAQ |
| 4 | GTIN and unique MPN (High) | Partly fixed | gtin on FOCUS-1M Offer; FOCUS-2M/3M have no barcode (do not invent); mpn still 'FOCUS' on all offers; no ProductGroup |
| 5 | Return policy NotPermitted vs real policy (Medium) | Partly fixed | itemDefectReturnFees=FreeReturn added; returnPolicyCategory still MerchantReturnNotPermitted. A fee field beside 'NotPermitted' is internally contradictory; best Google modelling for defect-only returns is TO CONFIRM; Merchant Center returns setting is authoritative |
| 6 | Student pack noindex/schema/duplicate meta/SKUs (High) | Accepted per owner; residual Low | Noindex kept and hidden from grid (intended). Still: same meta description as /products/focus (harmless under noindex), variants reuse SKUs FOCUS-1M/2M/3M, no barcodes, still in /products.json, /collections/all/products.json and the collection facet counts ('2 products', 'In stock (2)') while one card shows |
| 7 | Compare-at empty on 1M (Medium) | Fixed | focus.json FOCUS-1M compare_at_price 1099.00. Genuine-MRP confirmation TO CONFIRM (owner) |
| 8 | One Shopify image vs six theme images (Medium) | Partly fixed | Still 1 image in focus.json (1080x1080, alt ok); JSON-LD lists 6 PNG theme images (Untitled_Design_9.png etc.); og:image now https; 25 of 35 img tags have alt="" but are decorative thumbnails/duplicates, main gallery and facts image have alt |
| 9 | /collections/all thin (High) | Mostly fixed | Title 'shop focus. capsules - save my brain.' (37 chars), meta description present, H1 'shop focus.', ~45-word intro, ~396 words total. No CollectionPage/ItemList/BreadcrumbList JSON-LD (only Organization/WebSite) |
| 10 | No reviews/ratings (Medium) | Not fixed | No review widget or AggregateRating/Review markup (correctly not fabricated). One named testimonial (Akansh Jain, startup founder) shown under 'Early testers'; HTML ingredient table not added (facts image only on page) |
| 11 | Blog-to-product linking (Medium) | Partly fixed / not fully re-verified | New article how-long-does-brahmi-take-to-work has an in-body 'Explore focus.' link plus sticky/share CTA; 'Keep reading' hub (topic posts + /pages/nootropics101, /pages/resources, /pages/authors) present. /products/focus still links to 0 blog posts (only /pages/ hubs). Full 39-post recount blocked: Cloudflare returned 'Verifying your connection' after ~45 requests; not bypassed. 6 previously unlinked posts not re-checked; header/footer 'Shop focus.' links exist on all |
| 12 | Merchant Center readiness (Medium) | Partly fixed | See below |
| 13 | Marketplace presence (Info) | Not checked | No WebSearch/DataForSEO |
| 14 | UCP profile (Info) | Still valid | ucp_check re-run |
| 15 | Title/H1 length (Low) | Fixed for title; H1 unchanged | Title 'focus. | BacoMind(R) brahmi, L-theanine, caffeine, B vitamins' (about 52 chars, store name dropped by rule); description 148 chars; H1 'Calm focus today. Sharper every week.' (design-scoped, no product keyword; schema name carries it) |

## Merchant Center readiness (Source: On-page analysis, static)
| Requirement | State |
|---|---|
| Price/currency/availability in markup | Yes (INR, InStock, 3 Offers) |
| GTIN | 1M only (884400804761); 2M/3M none |
| Brand, MPN | Brand yes; MPN shared across variants |
| Images in feed | Shopify media = 1 image (1080px, alt ok) |
| Shipping and returns in markup | Yes; return category still NotPermitted |
| Policy pages | Refund/shipping/privacy/terms present, refund dated 13 Nov 2026 |
| Sale price consistency | compare_at now consistent |
| Risky text in feed | 'Scientifically proven' removed; 'Clinically studied' and comparative 'most human-clinically-studied' remain in body_html |
| Duplicate SKUs across products | Student pack reuses FOCUS-1M/2M/3M; matters only if both products enter the feed |
| Account status, supplement-policy review | Cannot verify (TO CONFIRM in Merchant Center Diagnostics) |

## Current findings
| # | Severity | Finding | Effort |
|---|---|---|---|
| 1 | Medium | Remaining efficacy/comparative claims in body_html and page copy need FSSAI/ASCI review ('human-clinically-studied', 'no crash', 'without the jitters') | Medium |
| 2 | Medium | Return-policy schema: NotPermitted plus itemDefectReturnFees is contradictory; align with Merchant Center returns | Low |
| 3 | Medium | Variant identifiers: shared mpn 'FOCUS', GTIN only on 1M, no ProductGroup | Medium |
| 4 | Medium | Single Shopify product image; schema images are theme PNGs with generic file names | Low |
| 5 | Medium | No customer reviews/ratings; one named testimonial only | Medium |
| 6 | Low | /collections/all lacks CollectionPage/ItemList/BreadcrumbList JSON-LD; facet says '2 products' with one card | Low |
| 7 | Low | Product page links to no blog posts; contextual CTA coverage of 38 older posts not re-verified | Low |
| 8 | Low | Student pack: reused SKUs, duplicate meta description, in public product JSON (owner-accepted noindex) | Low |
| 9 | Info | Marketplace presence unverified | Low |

Recommendations:
1. Claims: have counsel review the flagged strings; reword 'among the most human-clinically-studied forms' to a substantiated ingredient-level statement (Fixed 'proven' already removed). Expected impact: lower feed-disapproval and ASCI risk.
2. Returns: set JSON-LD to match the Merchant Center return setting, or drop itemDefectReturnFees if category stays NotPermitted. Verify in Rich Results Test.
3. Identifiers: unique mpn per variant (FOCUS-1M/2M/3M); add GTINs for 2M/3M only if barcodes exist.
4. Upload facts image and 2-3 lifestyle shots to Shopify product media with alt and descriptive file names.
5. Reviews: add a verified-review app, then Review/AggregateRating from real data only.
6. Add 3-4 descriptive blog links on /products/focus (bacopa-monnieri-101, l-theanine-benefits-dose-and-safety, the-calm-focus-combo..., what-to-look-for-when-buying-supplements...).
7. Give the student pack unique SKUs (e.g. FOCUS-STU-1M) to prevent feed collisions.

## Limitations
- Cloudflare challenge on blog pages after ~45 fetches; 38 older posts not re-counted. Not bypassed.
- DataForSEO, WebSearch, Merchant Center, GSC unavailable; marketplace, price parity not assessed.
- Pages fetched in raw mode (no Chromium used this run; no sandbox concern).
