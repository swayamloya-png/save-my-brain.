# Sitemap re-audit: savemybrain.in (2026-12-02)

Shopify auto-generated sitemap. Index /sitemap.xml: HTTP 200, valid, declared in robots.txt, 6 children, 55 URLs (55 unique), 0 duplicates, 0 invalid locs, 0 cross-host. Limits are nowhere near reached.

## Validation table
| Child | Status | URLs | lastmod |
|---|---|---|---|
| sitemap_agentic_discovery.xml | 200 | 1 (/agents.md) | none |
| sitemap_products_1.xml | 200 | 2 (/ and /products/focus) | 1 of 2 (homepage none); 2026-12-02 |
| sitemap_pages_1.xml | 200 | 12 | 12/12 valid; 7 still share 2026-11-14T11:47:33, newest 2026-12-02T01:14:59 |
| sitemap_collections_1.xml?from=452198498521&to=452198498521 | **404** (re-fetched with exact query) | 0 | n/a |
| sitemap_blogs_1.xml | 200 | 1 (/blogs/resources) | 2026-12-02 |
| sitemap_articles_1.xml | 200 | 39 (was 35; +4 new articles) | 39/39 valid; 26 share three timestamps on 2026-12-02 01:12-01:13 (bulk "Keep reading" edit) |

## Previous findings status
See sitemap.json `previous_findings_status`. Summary: collections child 404 Not fixed; /blogs/resources non-canonical in sitemap Not fixed; /agents.md in sitemap Not fixed (Shopify-generated); /pages/events orphan Not fixed; /cart in crawl Fixed (now noindex, follow); duplicate /policies/privacy-policy Fixed (noindex, follow); /products/focus-student Fixed/closed (owner decision: intentional noindex; absent from this crawl and sitemap); changefreq/lastmod bulk Partly (Info, Shopify-controlled); new articles now included.

## Coverage vs crawl (66 crawled, 55 in sitemap)
Crawled, not in sitemap (14):
- /pages/authors (200, self-canonical, indexable) is NEW and MISSING from the pages sitemap. Pages child lists 12 pages, authors is not one. Cause unconfirmed (TO CONFIRM: sales-channel/Search engine listing visibility, or sitemap caching). Re-check after a few hours.
- /cart and /policies/privacy-policy: now noindex, follow. Correctly omitted.
- /policies/refund-policy, shipping-policy, terms-of-service, contact-information: standard Shopify, fine to omit.
- /collections/all (200, self-canonical, indexable) and no collection in sitemap, consistent with the 404 child.
- 6 x /pages/nootropics101?goal=* (canonical to base): correctly omitted.
In sitemap, not reached by crawl (3): /agents.md (200, markdown, not a search page), /blogs/resources (200, canonical points to /pages/resources, so non-canonical URL listed), /pages/events (200, self-canonical, still unlinked from the crawl graph).
Non-200 sitemap URLs: none among the 53 crawled/verified listed URLs (all crawled sitemap URLs 200, canonical = self, none canonicalised elsewhere). Limitation: a live re-fetch of article pages returned Cloudflare HTTP 429 (rate limit from my requests), so article status relies on today's crawl (all 200). The 4 new articles are listed but not in that crawl's status data only if absent; treat as TO CONFIRM by a slow re-check.

## Other checks
- priority absent; changefreq on every URL (ignored by Google, Shopify-generated, not editable).
- lastmod: valid W3C. Bulk identical stamps (pages 7 of 12, articles 26 of 39) are weak signals, but the 12-02 article stamps correspond to a real change (topic-hub links). Not editable in Shopify.
- Images: 35 image entries for 39 articles (4 articles lack an image entry, likely the new ones; TO CONFIRM) plus 1 product image. All cdn.shopify.com.
- Location page gate: none, not triggered.
- Size: all files tiny.

## Score
72/100 (unchanged): the same structural issues (collections 404 child, non-canonical blogs URL, agents.md noise) remain; offset by cart/privacy noindex fixes and fuller article coverage, minus authors page not in sitemap.
