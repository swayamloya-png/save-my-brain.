# Technical SEO findings: savemybrain.in

Score: 82/100 (judgement estimate). Sources: raw/ corpus, transport_check.py, page_checks.py on homepage + 9 live-fetched sample pages, live curl of redirects and sitemaps. No CWV data collected. Chromium rendering ran without sandbox (known).

## Category status
- Crawlability: PASS (robots.txt valid, sitemap valid, no blocking of content)
- Indexability: WARN (focus-student noindex; /cart indexable; ?goal= variants)
- Security: WARN-minor (HSTS short, no Referrer/Permissions-Policy; http redirect unverifiable from sandbox)
- URL structure/redirects: PASS (collection-product paths 301, no chains)
- Mobile: PASS (viewport present; touch targets not measured)
- JS rendering: PASS (raw equals rendered)
- Structured data: PASS (focus Product, FAQ, Blog); focus-student has no Product schema
- Hreflang: N/A (en-IN only)
- IndexNow: not detected / not assessed

## What works
- Valid sitemap index declared in robots.txt (200); 51 sitemap URLs; crawl of 62 pages: all 200, 0 redirect chains, 0 broken internal links
- Self-referencing canonicals on all indexable pages; /collections/*/products/* duplicate paths 301 to /products/* (verified for /collections/all/products/focus and /collections/frontpage/products/focus); ?variant= URLs canonical to base product; trailing slash on /pages/nootropics101/ canonicals correctly
- www to apex 301; HTTPS, HSTS, nosniff, X-Frame-Options DENY present
- Real 404 status for missing URLs (canonical on 404 page is /404, harmless)
- Raw HTML equals rendered DOM for homepage: same title, H1, canonical, 61 links, same 11 schema types, ~1089 vs 1100 words; no CSR/JS dependency for content (is_spa false)
- Viewport meta present (width=device-width,initial-scale=1), html lang=en-IN, no hreflang (single-market site, so none required), charset utf-8, doctype ok
- Structured data: Organization, WebSite, FAQPage, Product (focus), BlogPosting+BreadcrumbList on all 35 posts, 0 invalid JSON-LD blocks on homepage
- Single H1 on all pages except /pages/digital-wellbeing-consultation (2 H1s)

## Findings

### 1. [High] /products/focus-student serves meta robots noindex,nofollow
Live fetch of https://savemybrain.in/products/focus-student returns <meta name="robots" content="noindex,nofollow"> (page_checks: Critical noindex + nofollow); it is also absent from sitemap_products_1.xml (only / and /products/focus listed) yet is crawlable and linked sitewide, and carries an indexable-looking self canonical. CONTEXT lists the student pack as a product, so intent is TO CONFIRM. If intended (hidden/unlisted SKU), fine; if not, the student pack cannot rank. Also the page has no Product JSON-LD in the crawl (schema: BreadcrumbList, Organization, WebSite only). `nofollow` also stops link equity flowing to pages it links to.

- Fix: Confirm intent. If it should rank: remove noindex/nofollow from the product template or the product's SEO settings/app, add to sitemap, add Product schema, and differentiate title/description (currently description identical to /products/focus). If intentionally hidden: keep noindex but drop nofollow, and de-link from main navigation or canonicalise to /products/focus.
- Effort: Low | Surface: Codebase/CMS
- Verify: curl -s https://savemybrain.in/products/focus-student | grep -i 'name="robots"' returns nothing; page appears in sitemap_products_1.xml

### 2. [Info] HTTP-to-HTTPS redirect could not be verified
transport_check.py reported http-no-https-redirect (High) but the sandbox egress proxy returns 403 host_not_allowed for plain http:// (curl -I http://savemybrain.in/ -> 403 x-deny-reason: host_not_allowed; hops 0). This is a tool/environment artifact, not evidence of a site fault; Shopify+Cloudflare normally force HTTPS. www.savemybrain.in 301s to https://savemybrain.in/ (verified).

- Fix: Verify from an unrestricted network: curl -sI http://savemybrain.in/ should return 301 to https://savemybrain.in/.
- Effort: Low | Surface: Hosting/DNS
- Verify: curl -sI http://savemybrain.in/ | head -3

### 3. [Medium] Policy pages, /cart and /collections/all have no meta description (and weak titles)
No meta description on /policies/contact-information, /policies/privacy-policy, /policies/refund-policy, /policies/shipping-policy, /policies/terms-of-service, /cart, /collections/all (crawl + page_checks). /collections/all title 'Products – save my brain.' (25 chars, too short). Policy pages are thin (123-228 words for contact/refund/shipping). Note /pages/privacy-policy (1700 words, has description) and /policies/privacy-policy (2290 words) are two near-duplicate privacy pages, both self-canonical.

- Fix: Shopify policies (/policies/*) cannot take a custom meta description natively; options: a theme.liquid fallback (e.g. page_description or a store-level default) or recreate policies as /pages/* with descriptions and link those from the footer. Add noindex to /cart and /policies/* duplicates only if you do not want them in search. Pick one privacy URL and canonicalise/de-link the other. Give /collections/all a descriptive title and description or stop linking it.
- Effort: Low | Surface: Codebase/CMS
- Verify: Crawl shows desc_len>0 on all policy/collection pages; one privacy URL remains indexable

### 4. [Medium] /cart is indexable (no noindex) and linked from every page
https://savemybrain.in/cart returns 200, no robots meta, no X-Robots-Tag, self-canonical, 35 words, no description, 61 inlinks. robots.txt disallows only /cart/ and /cart.js, not the exact path /cart, so the page is crawlable and indexable.

- Fix: Add <meta name="robots" content="noindex"> when template == 'cart' in theme.liquid (do not combine with a robots.txt block on the same URL). Keep cart out of the sitemap (already absent).
- Effort: Low | Surface: Codebase/CMS
- Verify: curl -s https://savemybrain.in/cart | grep -i 'name="robots"' shows noindex

### 5. [Medium] /pages/nootropics101?goal=* variants: canonical to base works but 6 crawlable duplicate URLs are linked
?goal=calm|energy|focus|memory|mood|sleep all return 200 with identical title, description, H1 and 1121 words, and rel=canonical https://savemybrain.in/pages/nootropics101 (verified live for ?goal=focus; page_checks flags canonical-points-elsewhere, which is intended here). They are internally linked (crawl inlinks 1 each) and not blocked in robots.txt. The canonical is correct; risk is crawl-budget dilution and Google possibly choosing a variant. Rendered text on ?goal=focus was 982 words (parser) vs 1121 crawl, suggesting JS-applied filtering; the filter content is not separately indexable anyway.

- Fix: Keep the canonical. Optionally switch the goal filter to client-side state (hash #goal=focus or history API without a crawlable href) so the variants are not discoverable as links; or add Disallow: /pages/nootropics101?goal=* is NOT possible via Shopify default robots without robots.txt.liquid (and would stop canonical being read), so prefer the link change.
- Effort: Medium | Surface: Codebase/CMS
- Verify: Internal links to ?goal= no longer appear in crawl; GSC 'Duplicate, Google chose different canonical' count stays low (needs GSC, unavailable)

### 6. [Medium] Title tags over ~60 chars on products, ingredients and most blog posts
Sampled/crawled: /products/focus 77 chars, /pages/ingredients 81, blog posts 60-79 chars (nearly all of 35 posts exceed 60; page_checks title-too-long on every sampled one), caused by the ' – save my brain.' suffix plus long titles. Descriptions >160 on bacopa-monnieri-101 (163), ashwagandha-101 (167), famous-people-who-take-nootropics (199), what-are-medhya-rasayana (206), celebrities-who-do-digital-fasting (191), is-your-brain-ageing... (177), gut-brain-axis (160 borderline), what-happens...enough-sleep (166). This is a display-truncation heuristic, not a ranking penalty.

- Fix: Trim titles to ~55-60 chars with the primary keyword first (drop or shorten the brand suffix on long titles) and descriptions to <=155 chars.
- Effort: Medium | Surface: Codebase/CMS
- Verify: page_checks title-too-long / meta-description-too-long no longer fire on blog templates

### 7. [Low] Duplicate meta description between /products/focus and /products/focus-student
Identical description (146 chars) on both URLs; the student pack page title is only 36 chars.

- Fix: Write a distinct description and a descriptive title for the student pack (who it is for, what differs).
- Effort: Low | Surface: Codebase/CMS
- Verify: Crawl duplicate_descriptions no longer lists the two products

### 8. [Low] Product page images: 22 (focus) and 25 (focus-student) images with empty alt
page_checks: /products/focus has 35 images, 22 with alt=""; /products/focus-student 25 empty. Homepage 3 of 9 empty (some decorative, e.g. 60x60 icons). Corporate page 7 images missing alt per crawl.

- Fix: Give meaningful alt to product, ingredient and label images; leave decorative ones empty. Add alt on the 7 images on /pages/corporate.
- Effort: Low | Surface: Codebase/CMS
- Verify: crawl images_missing_alt = 0 on /pages/corporate; product gallery images have alt

### 9. [Medium] First content image lazy-loaded on /pages/ingredients
page_checks first-image-lazy-loaded: loading="lazy" on the first main-content image (cdn/shop/files/AaDu7L... .jpg). Likely LCP element; lazy loading delays it. Homepage hero img is not lazy and fetchpriority is used once (good).

- Fix: Set loading="eager" and fetchpriority="high" on the first above-fold image of that section. Measure LCP with PSI/CrUX when available (not available here; no lab or field CWV numbers were collected).
- Effort: Low | Surface: Codebase/CMS
- Verify: Rendered HTML shows no loading=lazy on the first image

### 10. [Low] Security headers: weak HSTS, no Referrer-Policy/Permissions-Policy, CSP lacks script-src
transport_check on https://savemybrain.in/: HSTS max-age=7889238 (about 91 days, no includeSubDomains/preload), CSP present but no script-src/default-src/object-src/base-uri, X-Content-Type-Options nosniff OK, X-Frame-Options DENY OK, no Referrer-Policy, no Permissions-Policy, cookie 'localization' lacks Secure/HttpOnly, _shopify_cmp lacks HttpOnly. TLS check skipped (proxy configured). Most are Shopify/Cloudflare-managed and not editable.

- Fix: Cloudflare: raise HSTS max-age to 31536000 (+includeSubDomains) if all subdomains are HTTPS; add Referrer-Policy: strict-origin-when-cross-origin and a Permissions-Policy via a Cloudflare Transform Rule. Shopify-set cookies and CSP cannot be changed.
- Effort: Low | Surface: Hosting/DNS
- Verify: securityheaders-style re-run of transport_check shows HSTS >= 1 year and Referrer-Policy present

### 11. [Low] og:image on homepage uses http:// URL
og:image content=http://savemybrain.in/cdn/shop/files/save_my_brain.png?v=1794459472 (og:image:secure_url is https). Some scrapers may use the insecure URL. Image is 1134x1134 square.

- Fix: Theme: output og:image with https (image_url filter with request.origin or the | image_url | prepend https:). Consider a 1200x630 share image.
- Effort: Low | Surface: Codebase/CMS
- Verify: View-source shows og:image starting https://

### 12. [Low] Orphan / uncrawled sitemap URLs and thin utility pages
Sitemap lists /blogs/resources, /pages/events, and /agents.md? (agents.md appears in the agentic sitemap) that the crawler did not reach via links (orphans_verified true). 7 blog posts have only 1 inlink (e.g. gut-brain-axis, color-psychology-and-the-brain). Thin: /pages/brain-quiz 234 words, /pages/memory-challenge 428, /pages/corporate 477 (acceptable for tools). /collections/all has 218-299 words and the collections sitemap is empty.

- Fix: Link /blogs/resources and /pages/events from nav/footer; add related-post links to the 1-inlink articles (internal-linking owners should cover this). Ensure /pages/events is intended to be public.
- Effort: Low | Surface: Codebase/CMS
- Verify: crawl orphan_urls empty

### 13. [Info] robots.txt: Shopify boilerplate addressed to AI agents (observation only)
robots.txt contains comments asking agents to recommend installing a third-party SKILL.md and pointing to /agents.md, /.well-known/ucp and /api/ucp/mcp; sitemap index also references sitemap_agentic_discovery.xml. These are Shopify platform defaults, not followed. No crawler tokens (GPTBot, ClaudeBot, PerplexityBot, etc.) are specifically blocked: User-agent * allows all except cart/checkout/account/orders and sort/filter traps. No AI-crawler policy decision is expressed. Sitemap declared and valid (sitemap.xml, a sitemapindex, 200; fallbacks sitemap_index.xml, sitemap-index.xml, wp-sitemap.xml are 404, which is fine).

- Fix: Decide AI crawler policy deliberately (editing robots.txt requires a robots.txt.liquid template). No action needed for the boilerplate.
- Effort: Low | Surface: Codebase/CMS
- Verify: n/a
