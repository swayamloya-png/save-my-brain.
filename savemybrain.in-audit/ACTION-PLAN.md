# SEO Action Plan: savemybrain.in

Audit date 2026-12-01 · Health score **73/100** · Recheck **2026-12-31**

Tags: **Priority** (Critical/High/Medium/Low) · **Surface** (Codebase/CMS = Shopify admin or theme · Off-Site Accounts · Hosting/DNS = Cloudflare) · **Effort** (Low/Medium/High)

---

## Quick Wins (Days 1–7)

| # | Task | Priority | Surface | Effort | Unblocks / Depends on | Verify / Falsify | Leading indicator |
|---|---|---|---|---|---|---|---|
| 1 | Remove "Doctor-made. Scientifically proven." from the focus. and student-pack product descriptions; park the other time-bound claims ("felt within the hour, from day one", "3-month course gives you the full benefit") until counsel reviews them | Critical | Codebase/CMS | Low | Unblocks Merchant Center + ads; depends on nothing | `curl https://savemybrain.in/products/focus.json` body_html has no "proven" | Merchant Center approves with no policy flags |
| 2 | Decide the student pack's fate. **If live:** remove noindex, unique SKUs (e.g. FOCUS-S-1M), unique meta, Product JSON-LD (fixes/02). **If not:** unpublish and 301 to /products/focus | Critical | Codebase/CMS | Low | Depends on pricing decision (₹749 vs ₹899) | View source shows no `noindex`; Rich Results Test detects Product | GSC: page "Indexed" within 2–3 weeks |
| 3 | Verify savemybrain.in in **Google Search Console** (Domain property via Cloudflare DNS TXT) and **Bing Webmaster Tools**; submit `/sitemap.xml` | High | Hosting/DNS | Low | Unblocks real rankings, links and indexing data for every later task | Both consoles show sitemap "Success" | First impressions in GSC within 7 days |
| 4 | Fix the collections child sitemap 404: publish or delete the hidden collection (id 452198498521) | High | Codebase/CMS | Low | Depends on #3 to confirm | `sitemap.xml` children all return 200 | GSC Sitemaps report: no errors |
| 5 | `noindex,follow` on `/cart`; redirect `/pages/privacy-policy` → `/policies/privacy-policy`; hide `/blogs/resources` index (canonical already points to /pages/resources) | Medium | Codebase/CMS | Low | — | View source on /cart; 301 check | GSC "Excluded by noindex" includes /cart |
| 6 | Upload the 55 titles + descriptions from `fixes/04-titles-and-descriptions.csv` | High | Codebase/CMS | Low | Depends on claim-review wording (#1) for product rows | Re-crawl: all titles ≤ 60, descriptions 140–160 | GSC CTR on blog pages rises over 4 weeks |
| 7 | Homepage popup → exit-intent or 15 s / 50 % scroll; corner slide-in on mobile; fix broken image | High | Codebase/CMS | Low | — | Fresh mobile visit: H1 visible, no overlay on load | Lower homepage bounce in GA4/Clarity |
| 8 | Fix fact contradictions: one manufacturer entity; accurate titles (Swayam: not "Pharmacist" unless registered); Dr. Kruti = counsellor; "doctor(s)" wording matches actual qualifications; "same 2:1 ratio studied" instead of "studied doses" | High | Codebase/CMS | Medium | Depends on confirming facts (fixes/README TO CONFIRM 1–4) | grep site for "Pharmacist", "Made by doctors" | — (trust/compliance) |
| 9 | Unify social handles (target `savemybrain` everywhere, or the closest available); vanity Facebook URL; link each profile back to the site; paste bios from fixes/05 | Medium | Off-Site Accounts | Low | Feeds Organization `sameAs` (fixes/01) | Each profile links to savemybrain.in | Branded queries start returning your profiles |
| 10 | Add descriptive alt text to the 22/25 product gallery images; upload the gallery to Shopify product media | Medium | Codebase/CMS | Low | Feeds Merchant Center | `page_checks.py` empty-alt count ≈ 0 on PDPs | Google Images impressions in GSC |

---

## Strategic Investments (Weeks 2–8)

| # | Task | Priority | Surface | Effort | Unblocks / Depends on | Verify / Falsify | Leading indicator |
|---|---|---|---|---|---|---|---|
| 11 | **Full FSSAI/ASCI claims review** of every flagged statement (`findings/content.md`, `findings/ecommerce.md`), plus an 18+ statement on student marketing and disclosure for connected testimonials | Critical | Codebase/CMS | Medium | Unblocks paid ads, marketplace listings, PR | Counsel sign-off doc | — |
| 12 | **E-E-A-T build-out:** author pages for Swayam, Mihika and Dr. Annie Jain (qualification + registration); add one independent MBBS/MD or PhD pharmacology reviewer; visible "Last reviewed" dates; Person `sameAs` | High | Codebase/CMS | Medium | Depends on #8 | Author URLs live; BlogPosting `author.url` resolves | AI-assistant grounding queries start citing the domain |
| 13 | Deploy Organization + Product JSON-LD (fixes/01, 02) with confirmed facts; add GTINs for 2M/3M; fix the return-policy markup; set compare-at ₹1,099 or remove the strike-through | High | Codebase/CMS | Low | Depends on #8, #2 | Rich Results Test: Product valid, merchant listing eligible | Merchant listing / product snippets in GSC Enhancements |
| 14 | **Hub-and-spoke restructure:** pillars nootropics101 (India hub), bacopa-101, l-theanine, brain fog, screens/attention; one primary query per post; de-duplicate focus vs most-effective; link every post to its pillar and pillar → product | High | Codebase/CMS | Medium | Depends on #3 for query data | Every post has ≥ 3 contextual inlinks | Impressions for "nootropics India", "BacoMind" in GSC |
| 15 | Publish 5 gap pieces: how long brahmi takes to work; brahmi vs Centella; natural vs synthetic caffeine; vitamin D/B12 and brain fog in India; memory supplements in India (evidence-led). Students/minors safety only with medical review | High | Codebase/CMS | High | Depends on #11 for safe framing | Live URLs in sitemap | New query impressions within 4–6 weeks |
| 16 | Rebuild `/collections/all` as "Shop": proper title/H1, 150-word intro, comparison of packs, link to the evidence pages | Medium | Codebase/CMS | Low | — | Word count > 300; meta present | — |
| 17 | **Link earning:** pitch the nootropics101 database, brain quiz and FSSAI explainer to Indian health/education journalists, student communities and pharmacy colleges; founder commentary for press | High | Off-Site Accounts | High | Depends on #12 (credibility) | Bing WMT / GSC Links: first referring domains | 5–10 relevant referring domains by week 8 |
| 18 | Entity footprint: Google Business Profile (only if eligible: needs a real address/service area), LinkedIn company page completed, Crunchbase, Wikidata (only once notable), and a marketplace decision (Amazon.in / 1mg / Flipkart) | Medium | Off-Site Accounts | Medium | Depends on #9 | Profiles indexed, consistent NAP | Brand query returns ≥ 3 own properties |
| 19 | Performance hygiene: remove unused tags (audit 3 gtag IDs, HubSpot, Clarity), load Appointo only on the consultation page, single font source, srcset for product images, click-to-load YouTube | Medium | Codebase/CMS | Medium | Add a Google API key first to measure | PSI mobile ≥ 90; CrUX "Good" | INP stays < 200 ms in CrUX |
| 20 | Corporate & parent paths: homepage link to /pages/corporate; explicit 18+ note and a parent FAQ on the student pack | Medium | Codebase/CMS | Low | Depends on #11 | — | Corporate enquiries |
| 21 | robots.txt Content-Signal: decide whether to allow AI training (search and answers stay allowed); fix llms.txt format warnings (fixes/03); check Cloudflare AI-bot settings aren't blocking OAI-SearchBot / PerplexityBot / Claude-SearchBot | Low | Codebase/CMS + Hosting/DNS | Low | Owner decision | `curl /robots.txt` shows the signal | — |
| 22 | Security headers via Cloudflare: HSTS 12 months + includeSubDomains, Referrer-Policy, Permissions-Policy; og:image to https | Low | Hosting/DNS | Low | — | `curl -I` shows headers | — |

---

## 30-Day Recheck Protocol (target: **31 December 2026**)

1. **AI grounding queries** (re-run exactly, same method):
   - `save my brain nootropics`
   - `save my brain focus review`
   - `best nootropics India`
   - `bacopa supplement India`
   - `supplement for brain fog India`
   - `L-theanine caffeine India`

   **Success:** the brand appears for both brand queries.
2. **Search Console:** Pages report shows `/products/focus-student` (if kept) indexed and `/cart` excluded; Sitemaps show no errors; first queries/impressions recorded. **Success:** ≥ 40 of 51 sitemap URLs indexed.
3. **Rich Results Test** on `/`, `/products/focus`, `/products/focus-student`: Product + Organization valid, 0 errors.
4. **Re-crawl:** `crawl_site.py`. **Success:** 0 titles > 60 chars on commercial pages, 0 missing meta descriptions on indexable pages.
5. **Claims:** grep the live site and `products/*.json` for "proven", "within the hour", "full benefit", "Made by doctors". **Success:** 0 unreviewed hits.
6. **Performance** (once the API key is in): PSI mobile for home / focus / one blog post. **Success:** LCP < 2.5 s, INP < 200 ms, CLS < 0.1 in field data, or lab if field is unavailable.
7. **Links:** Bing WMT / GSC Links. **Success:** ≥ 3 referring domains outside your own social profiles.
