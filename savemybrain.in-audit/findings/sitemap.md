# Sitemap audit: savemybrain.in (2026-12-01)

Shopify auto-generated sitemap. Index at /sitemap.xml (HTTP 200, valid, declared in robots.txt, 6 children, 51 unique URLs, 0 duplicates, 0 invalid locs, all same host).

## Validation table
| Child | Status | URLs | lastmod | Images |
|---|---|---|---|---|
| sitemap_agentic_discovery.xml | 200 | 1 (/agents.md) | none | none |
| sitemap_products_1.xml?from..to.. | 200 | 2 (/ and /products/focus) | 1 of 2 (homepage has none) | 1 |
| sitemap_pages_1.xml?from..to.. | 200 | 12 | 12; 10 identical (2026-11-14T11:47:33) | none |
| sitemap_collections_1.xml?from=452198498521&to=452198498521 | **404** | 0 | n/a | n/a |
| sitemap_blogs_1.xml | 200 | 1 (/blogs/resources) | 1 | none |
| sitemap_articles_1.xml | 200 | 35 | 35, valid, varied (6 share 2026-11-15T00:00:26) | 35 (one per article, titles all, captions on some) |

Note: the discovery tool reported the collections child 404 and redacted query strings; I re-fetched all children with the exact query strings. Products and pages load fine; collections still returns 404.

## Coverage vs crawl (62 crawled, 51 in sitemap)
Crawled but not in sitemap (14, all HTTP 200):
- /cart (should be excluded; robots disallows /cart/ only; canonical self)
- /policies/privacy-policy, refund-policy, shipping-policy, terms-of-service, contact-information (Shopify legal pages; not normally in Shopify sitemaps; fine to omit)
- /collections/all (200, 299 words, self-canonical; no collection is published in the sitemap)
- /pages/nootropics101?goal=calm|energy|focus|memory|mood|sleep (6 parameter URLs; canonical to /pages/nootropics101; correctly omitted)
- /products/focus-student: meta robots noindex,nofollow, only 1 inlink. Correctly excluded, but is a hidden/test-style page still linked from the site. Confirm intent (TO CONFIRM).

In sitemap but not reached by the crawl (3):
- /agents.md: 200, text/markdown, not HTML. Shopify "agentic discovery" file. Not a search page; adds noise.
- /blogs/resources: 200 but canonical points to /pages/resources. Non-canonical URL in sitemap.
- /pages/events: 200, self-canonical; effectively an orphan (not discovered by the crawler's link graph; appears only in the sitemap/own page).

Non-200 among sitemap URLs: none for the 51 listed locs by crawl (48 verified 200 in crawl; the 3 above fetched 200). The only failure is the declared collections child file (404).

## Other checks
- priority: absent. changefreq present on every URL (daily/weekly): ignored by Google, harmless; Shopify-generated, cannot be edited.
- lastmod: valid W3C datetimes. /products/focus lastmod is 2026-12-01 (today, product edited). 10 of 12 page entries share one timestamp (11-14), almost certainly a bulk theme/page publish, so weak signal; /blogs/resources and articles look genuine.
- Homepage listed in the products sitemap: standard Shopify behaviour.
- Images: 36 image entries (35 articles + 1 product), all on cdn.shopify.com (allowed). Only 1 product image; page/collection images not listed.
- Size: far below 50,000 URL / 50 MB limits (largest file 21 KB).
- Location page gate: no location pages. Not triggered.

## Shopify limits / control
Sitemap is auto-generated and cannot be hand-edited. Control via: product/page/collection/blog "Search engine listing" visibility, noindex in theme (`<meta name="robots" content="noindex">`, as already done on /products/focus-student), or hiding a resource from the Online Store sales channel. Child file names and from/to ranges change automatically; the stale collections range (a single id) suggests a collection that is unpublished or deleted yet still listed in the index.

## Findings
See sitemap.json. Estimated score 72/100.
