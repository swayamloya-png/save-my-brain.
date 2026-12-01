# Performance findings: savemybrain.in

**All values below are LAB data** (single-run Playwright/Chromium via the claude-seo guarded launcher, cloud sandbox, egress through a proxy; not a real device). They are NOT field Core Web Vitals and must not be reported as pass/fail CWV. Chromium ran without its sandbox (root; already reported). PageSpeed Insights (pagespeed_check.py, no key) returned 429: **unavailable**. CrUX / lcp_subparts.py needs a Google API key: **unavailable**. No field LCP/INP/CLS exist in this audit. INP cannot be measured in an unattended lab run (no real interactions).

Method: custom script (scratchpad perf_lab.py) using the plugin's guarded Chromium; mobile = 390x844 DPR2 touch, desktop = 1350x940; no CPU/network throttling; page loaded, 4s idle, then scrolled the full page (CLS capture). preload_check.py run per URL. Limitation: sandbox allowlist blocks third-party hosts (HubSpot, Clarity, GTM, Meta, Appointo, YouTube), so their requests were issued but NOT fetched; third-party weight is unmeasured (listed by presence only). Latency was not obviously inflated (TTFB 230-350 ms).

## Lab results
| Page | Form | TTFB | FCP | LCP (lab) | LCP element | CLS (lab) | Long tasks (>50ms) | DOM nodes | Transfer (incl. post-load prefetch) |
|---|---|---|---|---|---|---|---|---|---|
| / | mobile | 230 ms | 516 | 516 ms | img.hm-hd hero (webp 25.6 KB, eager, fetchpriority=high) | 0 | 1 (139 ms) | 828 | 1.6 MB |
| / | desktop | 269 | 592 | 636 | same hero (webp 38 KB @1500) | 0.0002 | 1 (144) | 827 | 1.65 MB |
| /products/focus | mobile | 230 | 576 | 964 | gallery img ads_2.0 1400x1400 png->webp 77 KB (fetchpriority=high, loading auto) | 0.0001 | 2 (max 118) | 1273 | 1.77 MB |
| /products/focus | desktop | 270 | 624 | 624 | same gallery image | 0.0154 | 2 (max 133) | 1282 | 2.0 MB |
| blog post | mobile | 346 | 732 | 732 ms | H1 text (article title) | 0.0029 | 1 (134) | 708 | 1.59 MB |
| blog post | desktop | 258 | 508 | 656 | cover img smb-cover...jpg (webp 65 KB, eager, high) | 0 | 2 (max 136) | 690 | 1.58 MB |

All lab LCP < 1 s, all lab CLS < 0.02 (would sit in "good" bands if replicated in the field; unverified). preload_check.py: score 100 on all three URLs (LCP preload + fetchpriority high present; speculation rules header present; no bfcache blockers).

## CLS sources (lab)
- /products/focus desktop: 0.0149 at ~715 ms from FORM.shopify-product-form / FIGURE.fb-proof / LABEL.fb-pk (product form content settling). Only meaningful shift found.
- Blog mobile: 0.0029 at ~8.9 s (during scroll) from DIV.w-card (a late-rendered card).
- Home: sub-0.001 (header utility row). Gallery thumbnails on /products/focus have width/height attrs (64/86/120/78).

## Render-blocking and scripts
- Exactly one render-blocking resource per page: base.css (~11 KB br, 150-170 ms). Remaining theme CSS (component-*.css) loads non-blocking. All theme JS is defer/async (non-blocking). Fonts CSS from fonts.googleapis.com not flagged blocking.
- First-party/Shopify script weight: 27-28 script requests, ~192 KB transferred (~645 KB decoded): largest wpm (Shopify web pixels manager) 122 KB transferred / 414 KB decoded, perf-kit 30 KB, global.js 8 KB. 2 web-pixel sandbox iframes ~108 KB.
- Post-load prefetch: ~100 requests / ~927 KB of Shopify checkout-web JS (e.g. 6ec9a0fa-legacy 428 KB, polyfills-legacy 130 KB) fetched at ~1.5-3 s via checkouts/internal/preloads.js. Shopify platform behaviour; inflates page "transfer" but is low-priority.
- Third-party scripts present in head/body (weight unmeasured, blocked in sandbox): Meta Pixel fbevents.js, Microsoft Clarity (y9zjugiwni), HubSpot js-na2.hs-scripts.com/245955588.js, Google tag gtag x3 IDs (G-8EDDS39D1S, AW-18604087598, GT-PJNQ8CVP), Appointo app bundle (cdn.shopify.com extension appointo-114), Shopify Shop pay cart-sync loader. Home also has a muted autoplay YouTube-nocookie iframe (TO CONFIRM it is lazy/facade-loaded).
- Long tasks: 1-2 per page, 118-144 ms max (lab, unthrottled; would be larger on real mid-range Android). Third-party tag load is the likely contributor (TO CONFIRM with throttled trace on a non-sandboxed host).

## Images
- Shopify CDN serves modern formats by content negotiation: webp (heroes/gallery), avif (thumbnails), JXL (some thumbs). Cache-Control public, max-age 1 year. HTML br-compressed. Good.
- Above-the-fold: hero/cover/gallery LCP images have eager/high priority and are preloaded. Good.
- Below-the-fold images lazy-loaded; width/height attributes present on all images inspected.
- Weak points: /products/focus mobile pulls two 114-123 KB webp images (20240419_170111.jpg, My_Study_Space.jpg @640w) for 212x262 slots (about 3x oversized); home 13.png 96 KB @900w for a 350 px slot; home hero mobile uses width=1100 for 390 CSS px (fine at DPR2). Source assets are PNG/JPG with filenames like "ads_2.0_23rd_Nov._1400_x_1400_px_2.png" (ok but heavy originals).
- Home 11.png and Minimal_Smartphone_Flat_Lay_*.png are referenced via raw cdn.shopify.com/s/files URLs (different host than savemybrain.in/cdn): extra connection, and blocked in this sandbox so not measured.

## Fonts
- Mixed font stack: Shopify-hosted IBM Plex Serif (n4 preloaded, immutable) + Inter (blog) + a separate Google Fonts stylesheet (IBM Plex Serif 300/400/600/700 + italics, IBM Plex Mono 400/500, Public Sans) with preconnect to fonts.googleapis.com / fonts.gstatic.com / fonts.shopifycdn.com. Result: IBM Plex Serif delivered twice (Shopify + Google), 5-8 woff2 files (~15-39 KB each, ~100+ KB total) on product and blog pages, and a third-party round trip (googleapis CSS then gstatic) before text finalises. All @font-face use font-display: swap (no FOIT; CLS risk from swap is low in lab).

## Not measured
Field CWV (CrUX), INP, PSI/Lighthouse score, throttled mobile (4x CPU, slow 4G) behaviour, third-party weights, India-region TTFB/CDN edge.

## Score
Heuristic lab-based estimate **88/100** (no Lighthouse score available; do not quote as a Lighthouse number). Strong base (Shopify CDN, preloaded LCP, 1 blocking CSS, deferred JS, small DOM); deductions for duplicated font delivery, tag/app bloat, oversized gallery images, and unverified INP.

## Recommendations (priority)
1. Run a real throttled test: add a Google API key for PSI/CrUX and confirm field LCP/INP/CLS (Medium effort, unlocks verdict).
2. Audit third-party tags (Clarity + HubSpot + 3 gtag IDs + Meta + Appointo): remove unused, load Appointo only on consultation/booking pages, delay HubSpot/Clarity until interaction or consent. (Medium; check consent requirements)
3. Consolidate fonts: drop the Google Fonts stylesheet and use Shopify-hosted fonts (or self-host), de-duplicate IBM Plex Serif, trim unused weights/italics, remove unused preconnects. (Low-Medium)
4. Right-size product/home images: set correct `sizes` for 212 px and 350 px slots, compress source PNG/JPG before upload, replace raw cdn.shopify.com/s/files references with theme image_url. (Low)
5. Product form shift (0.015): reserve height for form/proof block. (Low)
6. Keep: preload + fetchpriority on LCP, defer scripts, br compression, long cache.
