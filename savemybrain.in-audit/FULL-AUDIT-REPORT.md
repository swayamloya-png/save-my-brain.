# Full SEO Audit: savemybrain.in

**Audit date:** 1 December 2026 · **Prepared for:** save my brain. (Entrepreneur-in-Residence review) · **Method:** claude-seo v2.7.1, 12 specialist passes

---

## 1. Executive Verdict

**SEO Health Score: 73 / 100.** The site is well-built (fast, server-rendered Shopify with clean redirects, canonicals and an unusually strong 35-post evidence-led library), but it is **invisible**: the domain was not observed in the top results for any of 11 Indian category queries or 6 AI-assistant grounding queries, and it does not appear in Common Crawl's link graph at all.

**Business type:** E-commerce (Shopify D2C nutraceutical, India) with publisher-grade content.

**Single biggest lever:** turn the existing library into authority: fix credentials/E-E-A-T, restructure into topic hubs, and earn the first referring domains. The content is already better than what ranks; it just has no trust or link signals yet.

**Top 3 blockers:**
1. **Claims compliance risk.** "Doctor-made. Scientifically proven." sits in the Shopify product description that feeds Google Merchant Center and Shopify's AI catalogue. On-page copy includes "Felt within the hour, from day one" and "Made by doctors". The site's own blog states *"focus. itself has not been tested in a clinical trial."* This is the most urgent fix, for legal reasons before SEO ones.
2. **`/products/focus-student` is `noindex,nofollow`**, has no Product schema, copies the main product's description and reuses its SKUs at different prices.
3. **Weak trust signals for YMYL health content.** All 35 posts are reviewed only by the founder (listed as a homeopathic doctor while the brand says "doctor-formulated"), authors have no profile pages, and job titles conflict across pages.

> Regulatory flags in this report are screening flags, not legal advice. Have counsel check them against FSSAI (Health Supplements & Nutraceuticals) Regulations 2022, the FSSAI Advertising & Claims Regulations 2018, the ASCI Code and the Drugs & Magic Remedies Act.

---

## 2. Coverage & Data Limitations

| Item | Value |
|---|---|
| Pages crawled | 62 (crawl complete, 0 errors, 0 broken links) |
| HTML pages | 62 |
| Sitemap URLs | 51 (index + 6 children; 1 child returns 404) |
| Live tools used | Site crawl, raw + Chromium rendering, sitemap discovery, transport/header check, on-page checks, content-quality and metadata scripts, Product schema validator, preload check, screenshots + visual analysis, agent-UX check, Common Crawl graph, Shopify public product JSON, WebSearch |
| Unavailable | Google Search Console, GA4, CrUX field data, PageSpeed Insights (keyless 429), Lighthouse Agentic, DataForSEO, Moz, Bing Webmaster, Ahrefs, autocomplete (returned "unavailable") |
| Caveats | Performance is lab-only from a cloud sandbox. Keyword/SERP data comes from WebSearch, not geo-located Google India. Chromium ran without its sandbox (container runs as root). |

**To unlock the missing data:** add a Google API key (PageSpeed/CrUX) as an environment network secret, verify the site in Search Console + Bing Webmaster Tools (both free), then re-run the audit.

---

## 3. Weighted Score Breakdown

| Category | Weight | Score | Weighted | Top takeaway |
|---|---:|---:|---:|---|
| Technical SEO | 22% | 80 | 17.6 | Solid foundations; `/cart` indexable, collections sitemap 404, non-canonical URL in sitemap |
| Content Quality | 23% | 70 | 16.1 | Excellent depth and citations (mean quality 86.8/100) undermined by efficacy claims and thin E-E-A-T |
| On-Page SEO | 20% | 66 | 13.2 | Student pack noindexed; 41/56 titles truncated; 7 missing descriptions; intrusive homepage popup |
| Schema / Structured Data | 10% | 74 | 7.4 | Clean JSON-LD, no fake ratings; student pack lacks Product; manufacturer/jobTitle conflicts; no GTINs |
| Performance (CWV, lab) | 10% | 85 | 8.5 | LCP ~0.5–1.0 s, CLS ≤0.016 in lab; heavy third-party tags and double font delivery |
| AI Search Readiness | 10% | 72 | 7.2 | Citable answer-first posts and a custom llms.txt; zero off-site entity footprint |
| Images | 5% | 62 | 3.1 | 22–25 empty-alt images on product pages; oversized images; broken popup image |
| **Total** | **100%** | | **73.1** | |

Specialist side scores: Sitemap 72, SXO 63, E-commerce 70, Visual/Mobile 72, GEO 71, Backlinks N/A (insufficient data).

---

## 4. Keyword Opportunities & Questions

Data source: WebSearch (zero-paid-tool fallback). **Search volume, difficulty and positions are unmeasured (`null`)**; "Not in top 10" is a WebSearch observation, not a Google India rank.

| Keyword | Intent | Est. difficulty | Opportunity | Observed | Target URL | Action |
|---|---|---|---|---|---|---|
| nootropics India | Commercial/Info | High | Medium | Not in top 10 | /pages/nootropics101 | Make it the India nootropics hub: India H1/intro, FSSAI-status table, links to every ingredient post |
| best nootropics India | Commercial | High | Medium | Not in top 10 | /blogs/resources/best-nootropics-for-focus | Consolidate around the evidence-ranked angle; add FSSAI status column |
| nootropics for students India | Commercial | Medium | **High** | Not in top 10 | /blogs/resources/best-nootropics-for-students-exam-prep | Differentiate with evidence ranking + minors/caffeine caution |
| focus supplement for students India | Commercial | Low (ambiguous SERP) | **High** | SERP is exam-coaching only | /products/focus-student | Target "brain supplement for students" variants; needs indexable page first |
| brahmi supplement India | Transactional | High | Medium | Not in top 10 | /blogs/resources/bacopa-monnieri-101 | Don't chase the marketplace head term; add a standardised-extract comparison table |
| bacopa monnieri capsules India | Transactional | High | Low-Med | Not in top 10 | /products/focus | Internal-link bacopa post → /pages/bacomind → product |
| bacopa monnieri benefits dose side effects | Informational | High | Medium | Not in top 10 | /blogs/resources/bacopa-monnieri-101 | Add dose/timing/interaction sections with citations |
| how long does brahmi take to work | Informational | Medium | **High** | Not in top 10 | /blogs/resources/bacopa-monnieri-101 | Direct-answer H2 ("8–12 weeks in studies") with citation |
| brahmi for brain fog and memory | Informational | Medium | Medium | Not in top 10 | /blogs/resources/brain-fog-what-causes-it-and-what-actually-helps | Cross-link; state evidence level |
| BacoMind | Info/Navigational | Medium | **High** | Not in top 10 | /pages/bacomind | Supplier attribution, trial citations, exact standardisation |
| BacoMind India | Commercial | Medium | **High** | Not in top 10 | /pages/bacomind | Compete on transparent 300 mg dose and an evidence page |
| BacoMind vs generic bacopa extract | Informational | Low | **High** | Not checked | /blogs/resources/generic-plant-extract-vs-standardized-extract-… | Retarget to "BacoMind vs regular brahmi powder" |
| L-theanine India (buy) | Transactional | High | Low-Med | Not in top 10 | /products/focus | Skip head term |
| L-theanine benefits dose side effects India | Informational | Med-High | Medium | Not in top 10 | /blogs/resources/l-theanine-benefits-dose-and-safety | India quality/FSSAI context, dose table, updated date |
| natural caffeine L-theanine capsule | Transactional | Med-High | Medium | Not in top 10 | /products/focus | Differentiate on BacoMind + B vitamins; avoid "natural = better" |
| L-theanine and caffeine together dose ratio | Informational | Medium | **High** | Not checked | /blogs/resources/the-calm-focus-combo-… | Single owner of the ratio query; ratio table |
| brain fog supplement India | Comm/Info | Med-High | Med-High | Not in top 10 | /blogs/resources/brain-fog-what-causes-it-… | Add "supplements for brain fog" section (test B12/D first) |
| brain fog causes and treatment India | Informational | High | Medium | Not checked | same | Indian deficiency context, avoid "treatment" claims |
| memory supplement India | Commercial | High | Medium | Not in top 10 | **NEW** | Evidence-led "memory supplements in India" guide |
| are nootropics legal in India | Informational | Medium | **High** | Not in top 10 | /blogs/resources/are-nootropics-legal-in-india | Cite FSSAI primary sources; per-ingredient status; refresh date |
| do nootropics actually work | Informational | High | Low-Med | Not checked | /blogs/resources/do-nootropics-actually-work-… | De-duplicate vs "most effective" post |
| brahmi vs lion's mane | Informational | Low-Med | Medium | Not checked | /blogs/resources/brahmi-vs-lions-mane | Keep |
| medhya rasayana herbs | Informational | Low-Med | Medium | Not checked | /blogs/resources/what-are-medhya-rasayana | Link to bacopa post and hub |
| B vitamins for brain health India | Informational | Medium | Medium | Not checked | /blogs/resources/guide-to-b-vitamins-for-brain-health | India B12 deficiency angle (vegetarian diets) |

### Questions (question-mining fallback; live Google PAA not visible through WebSearch)

| Question | Source | Answered on site? | Target |
|---|---|---|---|
| Are nootropics legal in India? | inferred | Yes | are-nootropics-legal-in-india |
| What are the best nootropic supplements in India? | autocomplete/forum | Yes | best-nootropics-for-focus |
| Do nootropics actually work? | inferred | Yes | do-nootropics-actually-work-… |
| How long does brahmi take to work for memory? | inferred | Partial | bacopa-monnieri-101 |
| What are brahmi's side effects and drug interactions? | inferred | Partial | bacopa-monnieri-101 |
| Is Brahmi the same as Centella asiatica (gotu kola)? | inferred | **No** | NEW section, bacopa-monnieri-101 |
| What is BacoMind and is it clinically tested? | inferred | Yes (claims need verification) | /pages/bacomind |
| What is the best L-theanine to caffeine ratio? | inferred | Yes | calm-focus-combo |
| Is natural caffeine different from synthetic caffeine? | inferred | **No** | NEW section, calm-focus-combo |
| Is L-theanine safe daily, and at what dose? | inferred | Yes | l-theanine-benefits-dose-and-safety |
| What deficiencies cause brain fog (B12, vitamin D)? | inferred | Partial | brain-fog post |
| How do I check if an Indian supplement is genuine? | autocomplete/forum | Yes | buying-supplements checklist |
| Can students or teenagers take nootropics before exams? | inferred | **No** | NEW (needs medical/regulatory review) |
| Brahmi vs lion's mane: which is better for memory? | inferred | Yes | brahmi-vs-lions-mane |

---

## 5. Competitor Snapshot & Content Gap Matrix

Selection: brands that recurred in Indian organic results across the 11 queries and publish editorial content next to products. Cells come from search snippets only; anything deeper is marked TO CONFIRM.

| Dimension | save my brain. | Wellbeing Nutrition | Pure Nutrition | HealthyHey |
|---|---|---|---|---|
| Seen for | No query observed | BacoMind | best nootropics India, brain fog, students | L-theanine, caffeine + L-theanine |
| Content library | ~35 evidence-led posts + 70-ingredient database + quiz tools | BacoMind page + explainer blog | Student / brain-fog posts | Product-led |
| Distribution | Own site only | Own site + marketplaces | Own site + Clinikally and other retailers | Own site + marketplaces |
| Winner on content | **save my brain.** | | | |
| Winner on visibility | | ✔ | ✔ | ✔ |

**Transactional ingredient queries are owned by marketplaces** (1mg, PharmEasy, Apollo, HealthKart, Flipkart, BigBasket), with ~65–90% of results. Win the informational and comparison layer, and decide separately whether to list on marketplaces.

| Gap | Type | Funnel | Priority | Format |
|---|---|---|---|---|
| Memory supplements in India (evidence-led) | Missing page | MOFU | High | Comparison guide, FSSAI-aware |
| How long does brahmi take to work | Answer-format gap | MOFU | High | Direct-answer H2 |
| Students/minors and nootropics safety | Missing page + compliance | MOFU | High | Medically reviewed FAQ |
| Brahmi vs Centella asiatica naming | Missing section | TOFU | Medium | Section in bacopa-101 |
| Natural vs synthetic caffeine | Missing section | MOFU | Medium | Section in calm-focus combo |
| Vitamin D / B12 deficiency and brain fog in India | Depth gap | TOFU | Medium | Section + "test first" advice |
| BacoMind vs regular brahmi powder | Comparison gap | MOFU | Medium | Retarget standardised-extract post |
| Drug interactions (bacopa, L-theanine) | Depth gap | MOFU | Medium | Cited table |
| L-theanine quality/authenticity in India | Trust content | MOFU | Low | Section + links |
| Marketplace presence | Off-site | BOFU | Low | Listing decision |

**Cannibalisation:** six posts share the "best / most effective nootropics" framing (focus, students, calmness, sleep, most-effective, do-nootropics-work). The focus and most-effective posts (3,104 and 3,790 words) rank the same ingredients. Assign one primary query per post (see `findings/cluster.md`) and adopt a hub-and-spoke structure with five pillars: nootropics101, bacopa-101, l-theanine, brain fog, and a screens/attention cluster.

---

## 6. AI Search & Agentic Readiness

### Crawler and agent access

| Item | Status |
|---|---|
| GPTBot, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, Applebot-Extended | Allowed (no AI-specific rules). Check that Cloudflare's AI-bot setting doesn't block them. |
| `/llms.txt` | **Present**: custom, 115 lines, all URLs resolve. Fix 2 format warnings and 16 link-less items. |
| `/agents.md`, `/.well-known/ucp` | Shopify defaults; valid. robots.txt and agents.md carry Shopify boilerplate addressed to AI agents (asking them to promote a third-party SKILL.md). **Treated as untrusted and not followed.** Worth knowing it ships on your domain. |
| Content-Signal (robots.txt) | Absent → **owner decision needed** on AI training (search/answers can stay allowed) |
| Agent-UX heuristic | 100/100 (755 a11y nodes, 0 unnamed controls). Lighthouse Agentic fraction unavailable (PSI 429). |
| Citability | Strong: posts open with 70–105-word answer blocks, use question headings and cite 14–27 sources. Gaps: no visible "last reviewed" date; ~7 posts have only 1 inlink. |

### Search & Entity Grounding Check (WebSearch Proxy)

Tested 2026-12-01 · Recheck **2026-12-31** · Point-in-time directional snapshot; LLM answers vary by model, session and location.

| Query | Type | Brand appeared | Domain cited | Sources cited instead |
|---|---|---|---|---|
| save my brain nootropics | Brand | No | No | healthline.com, mindbodygreen.com, thorne.com, hims.com… |
| save my brain focus review | Brand | No | No | unrelated review/blog sites |
| best nootropics India | Category | No | No | outlookindia.com, purenutrition.in, mindlabpro.com, theswaddle.com |
| bacopa supplement India | Category | No | No | 1mg.com, himalayawellness.in, healthkart.com, pharmeasy.in, WHO SEARO |
| supplement for brain fog India | Use-case | No | No | 1mg.com, apollopharmacy.in, outlookindia.com, healthline.com |
| L-theanine caffeine India | Use-case | No | No | 1mg.com, bigbasket.com, pharmeasy.in, healthyhey.com, examine.com |

Even the **brand-name queries return nothing about the brand**: search engines don't yet know "save my brain." is an entity.

### Off-site entity consistency

| Surface | Observed | Issue |
|---|---|---|
| Instagram | `savingmybrain` | Handle ≠ brand |
| LinkedIn | `savemybrain` | OK |
| YouTube | `DoctorSaveMyBrain` | "Doctor" prefix: credential framing risk |
| X | `SaveMyBrain4you` | Handle ≠ brand |
| Facebook | numeric `profile.php` URL | No vanity URL |
| Google Business Profile, Wikipedia/Wikidata, press, Amazon/Flipkart | Not found | Zero third-party corroboration |
| Founder (Dr. Annie Jain) | Person schema has no `sameAs` | No verifiable external profile linked |

**On-site fact contradictions found:** "Made by doctors" vs one listed doctor (homeopathic); Dr. Kruti called "a digital wellbeing doctor" on the homepage vs "counsellor… not medical treatment" on her own page; Swayam Loya "Pharmacist" (bylines/schema) vs "pharmacy-trained builder" (About); Mihika Degwekar authors 8 posts but is absent from About; "studied doses" vs actual 80 mg + 40 mg (the trial used 100 mg + 50 mg); "Paired 1:2" vs "2:1" ratio notation; manufacturer Walpar Wellness vs Anitya Mind. Full list (14 items) in `findings/content.json`.

---

## 7. Top Copy-Paste Fixes

Full files are in [`fixes/`](fixes/). Read [`fixes/README.md`](fixes/README.md) first for the TO CONFIRM list.

**1. Remove the absolute claim from the product feed (Shopify admin → Products → focus. → Description).**
```
Remove:  "Doctor-made. Scientifically proven."
Safer:   "Formulated with ingredients studied in published human trials."
```
Have counsel confirm the replacement wording.

**2. Student pack: either make it indexable or retire it.** If it stays live, untick *"Hide from search engines"* (or remove the `noindex` metafield / app setting), give it unique SKUs, a unique meta description, and add the Product JSON-LD from `fixes/02-product-schema.jsonld`.

**3. Titles and descriptions (55 rows), e.g.:**
```
/products/focus                       (current title: 77 chars)
Title:       focus. brahmi + L-theanine capsules – save my brain.
/collections/all                      (current title: "Products", 25 chars)
Title:       shop focus. capsules – save my brain.
/blogs/resources/are-nootropics-legal-in-india
Title:       are nootropics legal in India? FSSAI rules – save my brain.
```
→ `fixes/04-titles-and-descriptions.csv`

**4. `noindex` the cart** (`templates/cart.liquid` or theme `<head>`):
```liquid
{% if template contains 'cart' %}<meta name="robots" content="noindex,follow">{% endif %}
```

**5. Homepage popup:** in the popup app (Klaviyo/Shopify Forms/etc.), change the trigger from *on load* to *exit intent* or *after 15 s / 50 % scroll*, and use a corner slide-in on mobile instead of a bottom sheet over 55 % of the screen. Fix the broken popup image.

---

## 8. Category Findings

### 8.1 Technical SEO: 80

**What works:** robots.txt and sitemap index valid; `www` → apex 301; `/collections/*/products/*` → `/products/*` 301; `?variant=` and `?goal=` canonicalise correctly; 0 redirect chains, 0 broken internal links; no JS rendering gap (raw = rendered for title, H1, canonical, 61 links, 11 schema types); `lang="en-IN"`; unknown URLs return a real 404.

| Severity | Finding | Fix |
|---|---|---|
| Medium | `/cart` indexable (200, no noindex, 61 inlinks); robots.txt only blocks `/cart/` | noindex,follow on cart template |
| Medium | Collections child sitemap (`sitemap_collections_1.xml?from=452198498521…`) returns **404**, likely an unpublished/deleted collection | Publish or delete that collection; resubmit sitemap in GSC |
| Medium | `/blogs/resources` is in the sitemap but canonicalises to `/pages/resources` | Hide blog index from search or redirect |
| Medium | 6 `/pages/nootropics101?goal=*` URLs are internally linked duplicates (canonical works) | Link to the base URL; use JS filters without crawlable URLs |
| Low | Two privacy policies (`/pages/privacy-policy`, `/policies/privacy-policy`) both indexable | Keep `/policies/…`; 301 the page version |
| Low | `/pages/events` is in the sitemap but no page links to it | Link it or unpublish it |
| Low | Security headers: HSTS ~91 days, no `includeSubDomains`; no Referrer-Policy/Permissions-Policy | Cloudflare → SSL/TLS → HSTS 12 months; add headers via Cloudflare Transform Rules |
| Low | Homepage `og:image` uses `http://` | Use https in theme settings |
| Info | HTTP→HTTPS redirect couldn't be verified (sandbox proxy blocks plain http) | Spot-check in a browser |

### 8.2 Content Quality: 70

**What works:** mean content-quality score 86.8/100 across 35 posts (76–98), zero filler, metadata is hand-written (not templated), answer-first intros, 14–27 references per sampled post, India-specific angles (FSSAI, ashwagandha leaf ban, label checklist). Readability: Flesch 43, grade 11.9 (fine for an educated audience; simplify product pages).

| Severity | Finding | Evidence | Fix |
|---|---|---|---|
| **Critical** | "Scientifically proven" in product description feed | Shopify body_html, /products/focus and focus-student | Remove now |
| High | Time-bound / guaranteed efficacy claims | /products/focus "Felt within the hour, from day one."; homepage "After 1 day: Calm, clear focus within the hour"; focus-student "Memory support builds over weeks 4 to 12"; /pages/bacomind "A three-month course gives you the full benefit" (trial was adults 55+) | Reword to ingredient-level, qualified statements; legal review |
| High | General benefit claims | cart "think clearer, feel better and do more"; footer "Think better, feel better, do better." | Soften or remove |
| High | Credential framing exceeds listed credentials | "Made by doctors", "Doctor-formulated" on 5 pages; only listed doctor is homeopathic, no registration shown; Dr. Kruti is a counsellor | State exact qualifications; drop plural "doctors" unless true |
| High | Weak reviewer/author signals for YMYL health | All 35 posts "Reviewed by Dr. Annie Jain" (founder); no author pages; Mihika Degwekar absent from About | Author pages; add an independent MBBS/MD or pharmacology reviewer; visible "last reviewed" dates |
| Medium | "At studied doses" overstated | 80 mg L-theanine + 40 mg caffeine vs 100 + 50 mg in Owen et al. (2008) | Say "in the same 2:1 ratio studied" |
| Medium | Absolute safety / no-dependence statements | see `findings/content.md` | Qualify |
| Medium | Disparaging comparison table (coffee, energy drinks, Ayurvedic blends) | product page | ASCI comparative-advertising review |
| Medium | Exam-prep marketing to students while product is 18+ | /products/focus-student | Make the 18+ restriction explicit; avoid school-age imagery |
| Medium | Cannibalisation across 6 "best nootropics" posts | see §5 | One query per post; hubs |
| Low | Anonymous testimonials; unsourced trend chart; testimonial from "Akansh Jain" (relationship TO CONFIRM) | homepage / product | Disclose material connections (ASCI) |

### 8.3 On-Page SEO: 66

| Severity | Finding | Fix |
|---|---|---|
| **Critical** | `/products/focus-student`: `noindex,nofollow`, but linked sitewide | Decide: index it or retire it |
| High | Homepage is a brand-story page vs a marketplace/explainer SERP for "nootropics India" | Let `/pages/nootropics101` own category intent; homepage owns brand |
| High | Informational queries (brain fog, students) need guides, not product pages | Link the guides → product with descriptive anchors |
| High | Welcome popup on homepage load covers the H1/hero (55 % of the mobile screen) | Exit-intent / delayed trigger |
| High | `/collections/all`: 25-char title "Products", H1 "Collection: Products", no description, no intro | Rename "Shop focus. | nootropic capsules"; 150-word intro; meta |
| Medium | 41/56 titles > 60 chars (17-char suffix " – save my brain." gets cut) | CSV in fixes/04; shorten suffix to "– save my brain." only where it fits |
| Medium | 7 pages without meta description (cart, collections/all, 5 policies); product pages share one | CSV |
| Medium | `/products/focus` H1 "Calm focus today. Sharper every week." doesn't use query language | Add a sub-H1 line using "BacoMind brahmi + L-theanine capsules" |
| Medium | Mobile product page: Add to cart sits at the fold edge; homepage CTA/price below the fold | Sticky add-to-cart bar on mobile |

### 8.4 Schema / Structured Data: 74

**What works:** all JSON-LD, valid JSON, one consistent Organization `@id`, no microdata clutter, **no fake ratings**, Product prices/availability match Shopify, BlogPosting with author Person and `reviewedBy`.

| Severity | Finding | Fix |
|---|---|---|
| High | Student pack has no Product/Offer schema | fixes/02 |
| Medium | Manufacturer: Walpar Wellness Pvt Ltd (Product) vs Anitya Mind Pvt Ltd (DietarySupplement) | Use the FSSAI-label entity everywhere |
| Medium | Swayam Loya `jobTitle: Pharmacist` vs About page | Use the accurate title |
| Medium | `MerchantReturnNotPermitted` vs refund-if-damaged policy | Model the actual policy |
| Medium | No GTIN in markup (1M variant has barcode 884400804761); 2M/3M have none; all offers `mpn: FOCUS` | Add barcodes; unique SKUs |
| Low | MobileApplication `url` is a Play Store search URL; publisher lacks `@id` | Use the actual listing URL |
| Low | Founder Person defined only on About; duplicate BreadcrumbList on /pages/ingredients; no collection markup | Tidy up |
| Info | FAQPage on 4 pages: **Google stopped showing FAQ rich results on 7 May 2026** (per SEO industry reports). Markup is harmless and still helps machines understand Q&A | Keep; don't expect SERP features |

### 8.5 Performance: 85 (lab only)

**Lab results** (cloud sandbox, not field data): LCP 0.52–0.96 s (hero/product image, preloaded with `fetchpriority=high`), CLS ≤ 0.016, TTFB 230–346 ms, 1–2 long tasks ≤ 144 ms, only `base.css` (~11 KB) render-blocking, theme JS deferred, WebP/AVIF with 1-year cache.

| Severity | Finding | Fix |
|---|---|---|
| Medium | Field CWV unavailable | Add Google API key; check CrUX/PSI |
| Medium | Every page loads Meta Pixel, Clarity, HubSpot, 3 gtag IDs and Appointo; Shopify pixel manager 122 KB + 2 iframes ~108 KB | Remove unused tags; consolidate gtag; load Appointo only on the consultation page |
| Medium | Fonts load twice (Shopify-hosted IBM Plex Serif/Inter **and** Google Fonts IBM Plex Serif/Mono/Public Sans), 5–8 woff2 files | Pick one source and family set |
| Low | Product images 114–123 KB at 640 px for 212×262 slots | Use `image_url: width:` with srcset sizes |
| Low | Product form shifts 0.0149 on desktop | Reserve height |
| Info | Homepage autoplay YouTube iframe | Facade / click-to-load |

### 8.6 AI Search Readiness: 72

See §6. Main findings: **High**: brand absent from all 6 grounding queries and near-zero off-site footprint. **Medium**: 4 different social handles; founder Person lacks `sameAs` and a stated credential. **Low**: llms.txt format hygiene; no Content-Signal; add "last reviewed" dates.

### 8.7 Images: 62

| Severity | Finding | Fix |
|---|---|---|
| Medium | 22 (focus) and 25 (focus-student) images with empty `alt` | Descriptive alt on product/gallery images (decorative icons can stay empty) |
| Medium | Shopify product media holds 1 image while schema lists 6 theme images | Upload the gallery to product media (feeds Merchant Center) |
| Medium | Broken popup image (alt text rendered over an empty panel) | Re-upload |
| Low | First content image on /pages/ingredients is lazy-loaded | `loading="eager"` for above-fold images |
| Low | Oversized images (see Performance) | srcset |

### 8.8 Supplementary

**Backlinks (Tier 0):** domain absent from the Common Crawl 2026 Jul–Sep web graph (PageRank/harmonic centrality null), which suggests a negligible link footprint (confidence 0.5). Referring domains, anchors and toxicity are unmeasured. Link-earning assets you already own: the 70-ingredient **nootropics101** database, **brain quiz**, **memory challenge**, and the **"are nootropics legal in India"** FSSAI explainer. Seven posts and /pages/corporate have just one internal link.

**SXO (63):** persona scores show the **corporate HR buyer (~36)** and **parent/gift buyer (~48)** are weakest: no corporate path from the homepage, and no parent route for the student pack. Price inconsistency: ₹899 (focus) vs ₹749 (student pack) for what appears to be the same capsule; the ₹1,099 strike-through isn't set as a compare-at price in Shopify.

**Visual/mobile (72):** no horizontal scroll, ~20 px base font, desktop product fold is strong (H1, INR tiers, CTA). Homepage H1 wraps to 4 lines on desktop; on mobile it starts at y≈620/812 and there's a large empty navy band under the marquee. No cookie/consent banner observed (check DPDP Act consent requirements). Screenshots are in `screenshots/`.

**E-commerce (70):** Product JSON-LD validates (0 critical/high issues); UCP profile valid (13 capabilities); 29/35 posts link to /products/focus, none to the student pack; the product page links to no blog posts. Merchant Center: close to ready once claims, GTINs, images and the return policy are fixed. Marketplace presence (Amazon.in, Flipkart, Nykaa, 1mg) unverified.

---

*Specialist detail lives in `findings/*.md` / `*.json`; raw crawl corpus in `raw/`; structured envelope in `audit-data.json` (validated: PASS).*
