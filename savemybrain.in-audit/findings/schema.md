# Schema / Structured Data findings (savemybrain.in)

Method: homepage from raw/homepage.json + rendered; 9 other URLs fetched with render_page.py --mode never (Shopify theme emits JSON-LD server-side; rendered homepage shows the same 3 blocks). Chromium sandbox note already reported by orchestrator; not used for the 9 pages.

## Detection (all JSON-LD, 0 Microdata, 0 RDFa, all valid JSON, @context https://schema.org)
| URL | Blocks / types |
|---|---|
| / | Graph (Organization, WebSite); FAQPage (5 Q); MobileApplication+Offer+nested Organization |
| /products/focus | Graph (Org, WebSite, BreadcrumbList); FAQPage (6 Q); Product with 3 Offers (+shipping, return policy) |
| /products/focus-student | Graph (Org, WebSite, BreadcrumbList) ONLY. No Product |
| /pages/ingredients | Graph; WebPage, DietarySupplement, FAQPage (6 Q), 2nd BreadcrumbList |
| /pages/bacomind | Graph; FAQPage (8 Q) |
| /pages/about-us | Graph; AboutPage + 3 Person (Annie Jain, Shuchi Arora, Swayam Loya) |
| /collections/all | Graph (Org, WebSite) only |
| 3 blog posts (bacopa-monnieri-101, are-nootropics-legal-in-india, best-nootropics-for-focus) | Graph (+BreadcrumbList 3 levels); BlogPosting (author Person, publisher Org @id, dates ISO 8601 +05:30); WebPage with reviewedBy Annie Jain + lastReviewed |

## Validation
- Organization: PASS. Same @id on every page (one theme-generated copy per page, no duplicate from apps, no second Organization with different data). Only extra Organization entity is the un-@id'd nested publisher inside the homepage MobileApplication block (minor entity duplication).
- Product /products/focus: PASS with caveats. INR prices match live Shopify (899.00 / 1618.20 / 2292.45, verified against /products/focus.js), availability InStock matches, brand, sku, mpn, images, shipping, return policy present. No gtin (see below), no aggregateRating/review: CORRECT, since no reviews are displayed (Judge.me appears only as an analytics web pixel; no rating markup or review text on page).
- Product /products/focus-student: FAIL, no Product/Offer markup despite live prices 749 / 1398 / 1947 INR.
- BlogPosting: PASS (headline, image, datePublished, dateModified, author Person, publisher). reviewedBy is correctly on WebPage (not valid on BlogPosting). Author url points to #ab-team anchor, not a per-person page.
- BreadcrumbList: present on products, pages, posts; absent on / (fine) and /collections/all.
- FAQPage: present on 4 pages (home, focus, ingredients, bacomind), syntactically valid. Google retired FAQ rich results for all sites on 7 May 2026 (this supersedes the earlier gov/health-only restriction), so there is no SERP benefit anywhere; Info priority, not an error.
- MobileApplication (homepage): honest, a real Android app is described in on-page FAQ ("free on Android through Google Play"). But url points to a Play Store SEARCH URL, not the app listing; no aggregateRating/review so it cannot qualify for software-app rich results; publisher is an un-@id'd Organization. Legitimate but low value as is.

## Findings (see schema.json for severity)
1. Student pack has no Product schema (fix: fixes/02-product-schema.jsonld).
2. Inconsistent manufacturer: Product says "Walpar Wellness Private Limited", ingredients DietarySupplement says "Anitya Mind Pvt Ltd" (Organization legalName "Anitya Mind Private Limited").
3. Inconsistent author jobTitle: Swayam Loya = "Entrepreneur in Residence" on about-us vs "Pharmacist" in every BlogPosting author node.
4. Return policy markup says MerchantReturnNotPermitted while linking refund-policy; verify it matches the policy text (a mismatch can trigger Merchant Center / rich-result policy issues).
5. Offers lack gtin though Shopify holds barcode 884400804761 on the focus. 1-month variant (valid GTIN-12 check digit); 2M/3M variants have no barcode. Student pack SKUs (FOCUS-1M/2M/3M) duplicate the main product's SKUs in Shopify.
6. Homepage references founder @id not defined in that document (Person defined only on /pages/about-us); fix file 01 defines it locally.
7. Ingredients page has two BreadcrumbList nodes (one without @id).
8. foundingDate "2026" in Organization: unverified, omitted from fix.
9. /collections/all has no CollectionPage/ItemList (Low).
10. FAQPage x4: Info only.

## Fix files
- fixes/01-organization-schema.jsonld: homepage @graph = Organization, WebSite, Person (founder, defined locally), MobileApplication with @id and publisher by reference. Only facts observed on live site. Removed foundingDate (TO CONFIRM). MobileApplication url omitted (TO CONFIRM). schema_generate.py was not used: its profile/discussion/reservation/order templates do not fit these types.
- fixes/02-product-schema.jsonld: Product for /products/focus-student (name, description and image from page meta/Shopify JSON; prices, variant URLs, availability from /products/focus-student.js). Omitted: sku (collision), gtin, shippingDetails, return policy, priceValidUntil, ratings.

## TO CONFIRM
- Correct manufacturer legal entity (Walpar Wellness vs Anitya Mind) for Product.manufacturer.
- Swayam Loya's actual job title; Dr. Annie Jain's qualification (what "Dr." refers to) before adding credentials/hasCredential.
- foundingDate (company incorporation vs brand launch).
- Exact Google Play listing URL for the save my focus. app (and iOS status).
- Whether student pack ships/returns under the same terms as focus. (to add shippingDetails and hasMerchantReturnPolicy).
- Unique SKUs for student pack; GTINs for 2M/3M and student variants.
- Return policy: is MerchantReturnNotPermitted accurate.
- Real review count/rating once Judge.me (or other) reviews exist; do not add aggregateRating before.
- Regulatory (FSSAI/ASCI): Product description and FAQ answers embedded in JSON-LD repeat on-page claims ("calm energy", "builds with daily use", "not habit-forming"); legal review needed since schema text is also machine-read.
