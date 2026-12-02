# Technical SEO re-audit: savemybrain.in (2 Dec 2026)

Score: 90/100 (judgement estimate, same rubric as the 1 Dec audit, which scored 82). Sources: raw/ corpus (66-page crawl, robots.txt, sitemap-discovery), transport_check.py, page_checks.py (45 checks) on homepage + 10 live pages (/products/focus, /products/focus-student, /pages/ingredients, /collections/all, /cart, /pages/authors, 4 new articles), live curl of sitemaps, redirects, policy pages. No CWV data (no CrUX/PSI). Chromium rendering in the shared corpus ran without sandbox (known, already reported).

## Category status
- Crawlability: PASS (robots valid; sitemap index valid, 200; 66 crawled pages all 200, 0 chains, 0 broken links)
- Indexability: PASS (cart + /policies/privacy-policy noindex,follow; focus-student noindex by owner decision; ?goal= variants canonical to base)
- Security: WARN-minor (unchanged, platform-managed; http redirect unverifiable from sandbox)
- URL structure/redirects: PASS (/collections/all/products/focus 301 to /products/focus; www 301 to apex; real 404s)
- Mobile: PASS (viewport, lang en-IN)
- JS rendering: PASS (unchanged)
- Structured data: PASS (focus: Product + Offer/OfferShippingDetails/MerchantReturnPolicy + FAQPage + Brand, gtin present; blog posts: BlogPosting + Person + BreadcrumbList; no duplicate BreadcrumbList on sampled pages)
- Hreflang: N/A. IndexNow: not assessed.

## Previous findings status
1. focus-student noindex,nofollow: Partly fixed / now intentional. Noindex is an owner decision. Still serves noindex,nofollow (page_checks Medium "nofollow"); it is still absent from the sitemap (correct). Recommend noindex,follow so its links still pass equity (Low).
2. HTTP-to-HTTPS unverifiable: Not verifiable (same sandbox 403 artifact; www 301 verified).
3. Policies/cart/collections descriptions: Fixed. Descriptions now on refund, shipping, terms, contact, privacy policies and /collections/all (title "shop focus. capsules – save my brain.", 141-char description). Only /cart lacks one (noindexed, irrelevant). Duplicate privacy page: /policies/privacy-policy is noindex,follow; /pages/privacy-policy remains the indexable one (but has just 1 inlink while the footer links the noindexed URL; see finding 4 below).
4. /cart indexable: Fixed (meta robots noindex, follow).
5. ?goal= variants: Not fixed. Homepage/nootropics101 still output the 6 ?goal= links (crawl: 6 variants, 1 inlink each, duplicate title/desc/H1). Canonical to base still correct (verified ?goal=focus), so Low-Medium.
6. Long titles/descriptions: Fixed. Of 39 blog posts, 0 titles >60 chars and 0 descriptions >160 (crawl). Sampled: focus 59, ingredients 60, new posts 51-60.
7. Duplicate description focus vs focus-student: Not fixed (identical 146 chars; page is noindex so low impact). Title now "focus. student pack | save my brain." (36 chars).
8. Empty alt on product images: Not fixed. /products/focus 22 of 35 images alt=""; focus-student 25 of 35; /pages/corporate 5 missing alt (was 7: partly). Homepage 3 empty (decorative). Article cover alts reported fixed by owner; page_checks shows 0 missing alt on authors, ingredients, articles.
9. First image lazy-loaded on /pages/ingredients: Not fixed (first-image-lazy-loaded still fires; img for L-theanine, loading=lazy).
10. Security headers: Not fixed (HSTS max-age 7889238, no includeSubDomains; no Referrer-Policy/Permissions-Policy; CSP without script-src; localization cookie lacks Secure/HttpOnly). Mostly Shopify/Cloudflare-managed.
11. og:image http://: Fixed (https on og:image and secure_url).
12. Orphans/thin: Partly fixed. Posts with 1 inlink resolved (lowest article now 5 inlinks via topic hubs). Still orphans: /blogs/resources, /pages/events (in sitemap, not linked), /agents.md. Remaining low-inlink: /pages/corporate (1), /pages/privacy-policy (1), /policies/contact-information (1).
13. robots.txt AI boilerplate: Unchanged (observation only; not followed). Sitemap declaration valid.

## What works
- Self-canonical on all indexable pages; ?variant and case variants (/products/Focus returns 200 with canonical /products/focus) are safe; trailing slash on nootropics101 ok.
- Title rule works: 0 of 39 posts over 60 chars. Homepage 49 chars, description 153.
- Sitemap: 39 articles incl. all 4 new ones; 12 pages, /products/focus listed; focus-student excluded.
- New pages clean: /pages/authors (title 42, description 72, 663 words, 39 inlinks, 1 H1); new articles 1064-1278 words, single H1, self-canonical, only Low wide-dom-node flag.
- Keep reading topic-hub links present (e.g. brahmi-vs-gotu-kola links /pages/authors).

## New / remaining findings

### A. [Low] /pages/authors missing from sitemap
Live sitemap_pages_1.xml lists 12 pages, not /pages/authors (200, indexable, self-canonical, 39 inlinks). Shopify sitemaps can lag; recheck in 24-48h. If still absent, check page visibility/template.
- Effort: Low | Surface: Codebase/CMS | Verify: grep authors in sitemap_pages_1.xml

### B. [Low] Privacy page linking: footer links noindexed /policies/privacy-policy, indexable duplicate /pages/privacy-policy has 1 inlink
Fine for indexing (one noindexed, one indexable), just confirm that is the intended pair; consider canonical choice.
- Effort: Low | Surface: Codebase/CMS

### C. [Low] focus-student uses nofollow in addition to noindex
Change to noindex,follow; keep out of sitemap.
- Effort: Low | Surface: Codebase/CMS | Verify: curl page | grep robots

### D. [Low] ?goal= links, orphans (/blogs/resources, /pages/events), empty product alts, lazy first image on /pages/ingredients, security headers
See status items 5, 8, 9, 10, 12. Priority order: lazy image fix (Medium for LCP, 1-line change), then ?goal= links to hash/JS state, then alts.
- Effort: Low-Medium | Surface: Codebase/CMS; headers Hosting/DNS

## Not collected
CWV field/lab data, TLS details (proxy), http-to-https hop, GSC indexation.
