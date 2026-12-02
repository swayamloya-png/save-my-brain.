# Schema / Structured Data re-audit (savemybrain.in, 2 Dec 2026)

Method: 11 live URLs fetched with render_page.py --mode never (Shopify emits JSON-LD server-side). All blocks valid JSON, @context https://schema.org, 0 Microdata, 0 RDFa. Prices and barcodes checked against /products/focus.js and /products/focus-student.js. Refund text checked against /policies/refund-policy.

## Detection
| URL | Types |
|---|---|
| / | Graph (Organization, WebSite); FAQPage 5Q; MobileApplication |
| /products/focus | Graph (Org, WebSite); BreadcrumbList; FAQPage 6Q; Product with 3 Offers (shipping, return policy, GTIN on 1M) |
| /pages/ingredients | Graph; single BreadcrumbList; WebPage; DietarySupplement; FAQPage 6Q |
| /pages/about-us | Graph; BreadcrumbList; AboutPage; 3 Person |
| /pages/authors (new) | Graph; BreadcrumbList; ProfilePage with hasPart Person (Swayam Loya, Mihika Degwekar, Dr. Annie Jain, more) |
| /collections/all | Graph (Org, WebSite) only |
| 3 posts (bacopa-monnieri-101, natural-vs-synthetic-caffeine, how-long-does-brahmi-take-to-work) + best-nootropics-for-focus | BreadcrumbList (3 levels), BlogPosting, WebPage |

## Previous findings status
1. Student pack no Product schema: Not fixed, but now an owner decision (page deliberately noindex, ads-only). Accepted; no action.
2. Manufacturer inconsistent: Fixed. Product and DietarySupplement both say Walpar Wellness Private Limited; Organization legalName is Anitya Mind Private Limited (brand owner), as per owner decisions.
3. Swayam Loya jobTitle conflict: Fixed. "Entrepreneur in Residence" on about-us, authors and all BlogPosting nodes.
4. Return policy markup: Fixed. MerchantReturnNotPermitted plus itemDefectReturnFees FreeReturn plus merchantReturnLink matches policy (no change-of-mind returns; free return and refund for damaged/defective/wrong items within 10 days). Optional: Google's merchantReturnDays has no effect with NotPermitted, so the 10-day defect window cannot be expressed; fine.
5. GTIN / duplicate SKUs: Partly fixed. GTIN 884400804761 now on the 1M offer. 2M and 3M have no barcode in Shopify. Student pack SKUs still duplicate FOCUS-1M/2M/3M in Shopify (not in markup as the page has no Product).
6. Homepage founder @id undefined: Fixed in effect. Homepage founder is a Person node with @id, name (inline); the same @id is fully defined on /pages/about-us. Minor: inline stub on the homepage has no jobTitle/url.
7. Duplicate BreadcrumbList on ingredients: Fixed (one remains).
8. MobileApplication weak: Not fixed. url is still a Play Store search URL, publisher is a non-@id Organization, no rating.
9. /collections/all no CollectionPage/ItemList: Not fixed (Low).
10. FAQPage x4: Unchanged, Info only (no Google SERP feature since 7 May 2026; AI/GEO benefit unconfirmed).
11. foundingDate "2026": Still present, unverified (TO CONFIRM).

## Validation
- Organization: PASS. One @id everywhere, legalName, address, contactPoint, sameAs x4, taxID (GSTIN; public business registration, confirm it is intended to be published).
- Product /products/focus: PASS. INR prices 899.00 / 1618.20 / 2292.45 match Shopify, InStock matches, sku/mpn/brand/manufacturer/images/shipping/returns present. priceValidUntil 2027-12-31 is a fixed date that will lapse (calendar a refresh). No aggregateRating or review: correct, none shown on page.
- BlogPosting x4: PASS. Author url now points to /pages/authors#slug; reviewedBy on WebPage with lastReviewed on reviewed posts. New post how-long-does-brahmi-take-to-work and natural-vs-synthetic-caffeine have no reviewedBy/lastReviewed (consistent only if they are unreviewed; confirm reviewer status matches visible byline). Their image is the logo PNG (no cover image); better to use the article cover (Low).
- ProfilePage /pages/authors: PASS syntactically. Uses hasPart; Google's ProfilePage guidance prefers mainEntity (single Person) so this is not rich-result eligible; harmless. Person @ids live under /pages/about-us# but the url property differs between pages (about-us#ab-team vs authors#slug): an entity with two urls, Low.
- BreadcrumbList: present on all non-home pages checked except /collections/all.
- Student pack: no Product (intentional).

## Findings summary (see schema.json)
No Critical/High. Medium: none. Low: GTIN gaps/duplicate student SKUs, MobileApplication, collection markup, foundingDate, new-post images, Person url divergence, priceValidUntil. Info: FAQPage x4.

## TO CONFIRM
- foundingDate (incorporation vs brand launch).
- Google Play listing URL for the app.
- GTINs for 2M/3M/student variants; unique student SKUs.
- Reviewer status of the two new posts.
- Whether taxID (GSTIN) should be public in markup.
- FSSAI/ASCI legal review of claims repeated in Product and FAQ JSON-LD text ("calm steady focus", etc.).

No fix files written (per instruction). Browser sandbox note: Chromium not used for this run.
