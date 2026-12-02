# Visual / Mobile findings: savemybrain.in (score 72/100)

Screenshots: ../screenshots/homepage-desktop.png, homepage-mobile.png, product-desktop.png, product-mobile.png (above the fold only; mobile at 2x DPR).

## What works
- Viewport meta present, no horizontal scroll, no overlaps or text overflow on / and /products/focus.
- Product page desktop fold is strong: H1, three INR price tiers (899/809/764 per month, per-day price), gallery, full-width Add to cart.
- Hamburger menu + cart on mobile; base font ~20px.
- No cookie banner obstructing content.

## Issues
1. HIGH: 10% welcome popup shows immediately on homepage and covers the H1/hero (desktop modal, ~55% of mobile viewport). Delay or make non-blocking.
2. MEDIUM: Popup image broken (alt text shown, empty panel). Re-check after wait (TO CONFIRM lazy-load).
3. MEDIUM: Homepage hero: tall wrapped H1, no price on fold, CTA below fold on mobile; empty navy band under marquee.
4. MEDIUM: Product page mobile: Add to cart sits at the fold edge; add sticky ATC.
5. MEDIUM: Claims to review (FSSAI/ASCI): 'deal with brain fog', 'Clinically studied ingredients', 'Doctor-formulated', testimonial from 'Akansh Jain' (relationship TO CONFIRM).
6. LOW: Touch targets: 'No thanks' link and carousel dots appear under 24px (verify via DOM); automated check passed.
7. INFO: No cookie banner (DPDP consent TO CONFIRM). Initial loads exceeded 30s timeout; 90s worked. Chromium ran unsandboxed (already reported).

See visual.json for structured data.
