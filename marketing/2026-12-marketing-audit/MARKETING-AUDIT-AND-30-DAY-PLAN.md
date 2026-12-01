# save my brain. — full marketing audit + 30-day plan

**Prepared:** 1 Dec 2026 · **By:** smb-marketing agent for Swayam Loya · **Status: DRAFT. Nothing below has been published, sent, spent or changed.**
**Approval path:** Loya reviews → Dr. Annie Jain co-approves → a human executes.
**Data used:** Shopify analytics (last 60 days, read-only, pulled 1 Dec 2026), Shopify products and discounts, a live mobile test of savemybrain.in as the Instagram in-app browser would load it, `.agents/product-marketing.md` v2.1, `.agents/compliance-india.md`, `.agents/ads-history.md`, `savemybrain.in-audit/`.
**Not available:** Meta Ads Manager / Events Manager, Instagram Insights, HubSpot, Shopify Email reports. HubSpot and Klaviyo connectors failed to connect in this session. I could not reach facebook.com from the sandbox, so **Meta pixel event firing is unverified**. Anything that depends on those is marked **TO VERIFY**.

---

## 0. The answer in one page

**The problem isn't traffic. It's what happens after the click.** Over 60 days the store had 4,647 sessions and 21 orders: about 19 real paid orders, since one was a ₹1 internal test and one shows ₹0. Almost all of those orders came from people who already knew us.

| Source (60 days) | Sessions | Reached checkout | Orders | Conversion |
|---|---|---|---|---|
| Direct (friends, family, word of mouth) | 2,454 | 56 | 15 | 0.61% |
| Social (mostly Meta ads) | 1,874 | 8 | 3 | 0.16% |
| Search | 268 | 4 | 1 | 0.37% |
| **Meta-tagged ad sessions** (utm ig / meta / facebook) | **≈1,570** | **≈2** | **0** | **0%** |

### Five findings that matter most
1. **Meta ad traffic is junk-quality, not just low-converting.** About 1,085 sessions tagged with Campaign 1 ad IDs produced **0 add-to-carts**. Even a weak page gets a few. Traffic cost about ₹4–5 a session, so ₹7,000 bought cheap, low-intent clicks: placement spill (Reels, Audience Network), curiosity hooks and aspirants. The page itself loads in about 2 s on mobile, and price, H1 and a sticky add-to-cart sit above the fold.
2. **Checkout leaks 75%.** 80 sessions reached checkout and 20 completed. Checkout is prepaid only (Razorpay; no COD). For an unknown ₹899 brand, that is the second-biggest leak after the ad click.
3. **No proof at the moment of decision.** There are 0 buyer reviews. Judge.me is installed but shows no widget on `/products/focus`, and Instagram has about 230 followers. Refunds cover only "damaged or wrong". Nothing takes the risk off the buyer.
4. **The offer pushes the wrong pack.** 1-month (₹899) is the default selection. Only 1 of 21 orders was a 3-month pack, which is the only order type that comfortably clears break-even CPA. The 10% code sits behind an email unlock, and a second 5% "welcome popup" code (WELCOME5) is live at the same time.
5. **Retention is unbuilt.** 173 customer records, no review engine and no replenishment flow. The 1-month buyers from mid-November run out between about 10 and 25 December. That repeat order is the cheapest sale we'll get this month.

### What I'd do (the 30-day plan in §6)
- **Days 1–7: fix the bucket before pouring.** Verify the pixel and CAPI, make the PDP fixes, make 3-month the default, add risk reversal, get reviews from the 19 buyers, and switch on abandoned-checkout and post-purchase flows. **No new Meta spend until the Week 1 gate passes.**
- **Days 8–30: Campaign 2.** About ₹1,000/day: professionals first, plus retargeting, plus a small aspirant ad set. Lead with Dr. Annie's founder video and the ritual reel. Optimise for Initiate Checkout and judge on cost per purchase. Kill rules are hard-coded.
- **In parallel:** Instagram to 1,000 through founder reels, Collab posts with 10–15 micro-creators and Cognitive Challenge loops (no giveaways), plus a December replenishment push on email and WhatsApp.

---

## 1. CRO and conversion tracking

### 1.1 What the data says
| Page / segment (60 days) | Sessions | Bounce | Add-to-cart | Orders |
|---|---|---|---|---|
| `/products/focus`, mobile | 1,656 | 63% | 16 | 7 |
| `/products/focus`, desktop | 165 | 77% | 6 | 0 |
| `/` desktop | 1,048 | 84% | 5 | 1 |
| `/pages/waitlist` (mobile + desktop) | 589 | 66–70% | 1 | 1 |
| `/products/focus-student`, mobile | 76 | 46% | 1 | 0 |
| `/password` | 154 | 97% | — | — |

- **382 ad sessions landed on `/pages/waitlist`** (251 tagged `ig`, 131 tagged `meta`). The Oct 7 waitlist test explains some of them, but the `ig`-tagged ones carry Campaign 1 ad IDs. **TO VERIFY:** no live ad, link-in-bio or story highlight still points to the waitlist page.
- **Desktop homepage: 1,048 sessions at 84% bounce, mostly direct.** That looks like bots or preview crawlers, not people. Exclude it when judging conversion.
- **Funnel note:** "Add to cart" goes straight to checkout, so Shopify's cart-addition count understates intent. Use *sessions that reached checkout* as the main mid-funnel metric.

### 1.2 Live page test (iPhone 13 viewport, Instagram in-app user agent)
**Working:** about 2 s load. Above the fold there are the H1 "Calm focus today. Sharper every week.", the price ₹899 with ₹1,099 struck through and ₹30/day, a sticky "Add to cart" bar, a testimonial labelled "Early testers", and trust ticks. No popup covers the PDP on load. The student page is clean and on-message ("Prep is won on ordinary days.").

**Problems (priority order):**
| # | Issue | Why it hurts | Fix (draft, needs approval) |
|---|---|---|---|
| C1 | No buyer reviews or star widget on `/products/focus`; Judge.me installed but not displayed | The trust gap is hypothesis #2 in ads-history; cold traffic has nothing to lean on | Show the Judge.me widget plus "Reviews from verified buyers" once there are ≥5; until then, show the "Early testers" block with *"Received free product as early testers. Individual experiences vary."* |
| C2 | 1-month is the default variant; the sticky bar shows ₹899 | Anchors buyers on the pack that barely breaks even | Make **3 months the default** and lead with "₹25/day · the full 12-week course". Keep 1-month one tap away. A/B if the theme allows; otherwise switch and compare 14 days before and after. |
| C3 | Hero image 1 is text-heavy: "THINK CLEAR, THINK FOCUS.", a woman with a stack of books, and the typo "focus ," | Breaks the brand rule (caps "FOCUS"), reads like a student page on the professional PDP, and hides the product | Swap for the box-on-desk / phone-dock ritual image in an office setting; fix the typo and the casing |
| C4 | "Without the jitters or the crash" (PDP, "how it works") is an absolute | Amber per the compliance file; also a Meta ad-policy risk because ads and LP must match | → "Calm and switched on, without the jittery edge of strong coffee." |
| C5 | "Individual experiences vary" is missing on `/products/focus` (present on the student page) | Required next to "felt within the hour" and testimonials | Add it under the testimonial block and next to "Felt within the hour, from day one." |
| C6 | 10% off is email-gated ("Pay ₹809 instead — Unlock") | Adds a step and a form for cold mobile traffic | For **ad traffic only**, use the Shopify discount link `savemybrain.in/discount/focus2026?redirect=/products/focus` so the code auto-applies and matches the ad. Keep the popup for organic visitors. |
| C7 | Only risk reversal is "refund if damaged or wrong" | Doesn't answer "what if it doesn't work for me?" | See offer O2 (3-month course promise) |
| C8 | Prepaid only, no COD | Likely a big share of the 75% checkout drop for a new brand | See offer O5 (COD test with a fee, after tracking is clean) |
| C9 | Student variants reuse the main SKUs (FOCUS-1M/2M/3M) | Breaks SKU-level reporting and inventory, and mixes up Merchant Center | Give them unique SKUs (FOCUS-S-1M, etc.); already in SEO action plan #2 |

**Use what's already installed:** Microsoft Clarity is live. Filter recordings by `utm_source=ig` and by "reached checkout, no purchase", then watch 30 of each. It's free, takes 2 hours and will confirm or kill the hypotheses above faster than any test.

### 1.3 Tracking audit
| Item | Found | Status |
|---|---|---|
| Meta pixel | ID 2198607840873033 via Shopify's Facebook & Instagram app (sandboxed web pixel). The theme also loads `fbevents.js` on the page and fires `fbq('track','Lead')` on popup signup. | **TO VERIFY.** Events Manager must show PageView, ViewContent, AddToCart, InitiateCheckout and Purchase, with Purchase count ≈ Shopify orders since connection, and no doubled PageViews from the second `fbevents` load. |
| Conversions API | Unknown | **TO VERIFY:** FB & IG app → Settings → Data sharing = **Maximum** (pixel + CAPI, deduplicated). Event Match Quality ≥ 6 on Purchase. |
| Google tags | G-8EDDS39D1S (GA4), AW-18604087598 (Ads), GT-PJNQ8CVP (Google tag) | Three tags. The SEO audit flagged them; confirm GA4 isn't double-counting. Low priority until Google Ads starts. |
| Consent | `Shopify.customerPrivacy`: analytics and marketing allowed, no banner | Fine for India; note the DPDP Act consent obligations for marketing messages (see §5). |
| Clarity, HubSpot, Judge.me pixels | Present | OK |
| UTMs | Campaign 1 used numeric IDs (`utm_campaign=1202501…`) mixed with named ones (`focus_nov24`) | Standardise for Campaign 2: `utm_source=meta&utm_medium=paid_social&utm_campaign=c2_{{campaign.name}}&utm_content={{ad.name}}&utm_term={{adset.name}}` |

**Tracking acceptance test (Loya, about 45 min, before any spend):**
1. In Events Manager → Test Events, open the PDP on a phone, add the 3-month pack, reach checkout, and pay with a ₹1 test code on a draft order, or use the next real order. Confirm all 5 events with value and currency INR, each received from **both** browser and server, then deduplicated.
2. Diagnostics tab: no "duplicate pixel" or "missing parameters" warnings.
3. Compare the last 7 days of Purchase events with Shopify orders. A gap of more than 20% is a fail.
4. Expire SMBTEST1 if anyone can still use it. It's already expired, so just confirm.

---

## 2. Offers and pricing

### 2.1 What's live
- **Prices:** ₹899 / ₹809 per month / ₹764 per month (1/2/3 months) on the main page, ₹749 / ₹699 / ₹649 on the student page, all against a ₹1,099 MRP. The discounts are honest because they're computed from the printed MRP.
- **What sold (60 days):** 19 of 21 orders were 1-month; one 2-month order shows a ₹0 total (**TO VERIFY:** gifted or manual?); one 3-month order used focus2026. Codes used: FOCUS549 ×4, WELCOME5 ×4, none ×4, SCAN10 ×2, focus2026 ×2 (+1 on the 3-month), FOCUS649 ×1, SCAN5 ×1.
- **Codes live on Shopify:** focus2026 (10%), WELCOME5 (5%, titled "Welcome popup"), SCAN10, SCAN5, FOCUS549, FOCUS599, FOCUS649, FOCUS764, FOCUS799, plus 16 corporate bulk automatic discounts.

### 2.2 Problems
| # | Issue | Risk |
|---|---|---|
| P1 | **Two first-order offers.** The site popup says 10% (focus2026) but WELCOME5 is titled "Welcome popup 5%" and was used 4 times. The brand file says WELCOME5 is offline-only. | Confused buyers, inconsistent messaging, and possible stacking or confusion at checkout. **Decide one.** |
| P2 | **Corporate bulk discount doesn't match its label.** "₹699 a bottle (5+ bottles)" gives ₹150 off. ₹899 − ₹150 = **₹749**, not ₹699 (the same ₹50 gap runs through every tier). | If the corporate page promises ₹699 and checkout charges ₹749, that's a CCPA misleading-price risk and a lost B2B deal. **TO VERIFY** with a 5-unit test cart. |
| P3 | 3 unused direct-link codes are active (FOCUS599, FOCUS764, FOCUS799) | Leakage if shared. Expire them or keep them deliberately for named offline uses. |
| P4 | FOCUS549 (₹549) leaves about ₹115 contribution (₹465 net of GST − ₹350 cost) | Fine for offline sampling, but it must never reach public coupon sites. Monitor it. |
| P5 | No reason to buy 3 months beyond a lower per-day price | 1 of 21. The 12-week story ("BacoMind® was studied over 12 weeks") is the real reason, and it isn't being sold as a course. |

### 2.3 Recommended offer stack (drafts; founder decisions)
| # | Offer | Mechanics | Cost / risk | My call |
|---|---|---|---|---|
| O1 | **"The 12-week course"** framing for the 3-month pack | Default-selected; "₹25/day · the 12 weeks BacoMind® was studied over · 3 jars, one a month"; with focus2026: ₹2,063 (₹23/day) | None | **Do now** |
| O2 | **Course promise** on the 3-month pack | "Try the first jar. If focus. isn't for you, send back the unopened jars 2 and 3 within 30 days of delivery for a refund of what you paid for them." | Max loss ≈ one jar (₹250) + return shipping per claim. Needs a policy page update and clear terms (no dark patterns). | **Do, with Dr. Annie's approval**: it's the strongest answer to "does it actually work?" without making a health claim |
| O3 | **Value-add, not discount**, on the 3-month pack | Free 15-min digital-wellbeing call with Dr. Kruti Abhyankar, or a free spot in the next no-screen session | Dr. Kruti's time. **TO CONFIRM** capacity (e.g. max 20 calls in December). | Test in Campaign 2 ads as the "why now" |
| O4 | **One first-order code** | Keep **focus2026 (10%)** as the single public code; retire WELCOME5 from the site (keep it for offline if needed); auto-apply via discount link for ad traffic | Already priced in | **Do now** |
| O5 | **COD test** | Enable COD for 1-month only, with a ₹49 COD fee shown upfront (or partial-prepaid via a COD app), for 2 weeks | RTO (returned COD parcels) cost ≈ ₹50 shipping each way plus a stuck jar. **Only start after the pixel is verified** so the effect can be read. | Test in Week 3. Kill if RTO > 25% of COD orders. |
| O6 | **Replenishment offer** for existing 1-month buyers | "Complete your 12 weeks: 2 more months at ₹764/mo" (the 3-month rate on a 2-jar order, via a private code) | ≈ ₹45/jar less than list | **Do in Week 2** (§5) |
| O7 | Subscription | Not now: Shopify Basic needs an app, and we don't yet know repeat behaviour | — | Revisit in February with repeat data |

**Don't:** run "flash sale" countdowns, use "only X left" (inventory is 878 jars), or stack codes. Those are CCPA dark-pattern risks and they cheapen a premium, doctor-led brand.

---

## 3. Meta Campaign 2

### 3.1 Pre-flight gate (all must be true before ₹1 is spent)
- [ ] Tracking acceptance test passed (§1.3)
- [ ] PDP fixes C1–C6 live (3-month default, reviews or tester block with disclosure, copy fixes)
- [ ] Course promise (O2) approved, or explicitly declined
- [ ] At least 2 videos ready: Dr. Annie founder video + ritual reel
- [ ] Ad copy and creatives passed the claims check below and were approved by Loya and Dr. Annie

### 3.2 Structure (draft)
| Ad set | Audience | Landing page | Share of budget | Optimisation |
|---|---|---|---|---|
| A. Professionals, prospecting | Ages 24–45 · Mumbai, Pune, Delhi NCR, Bengaluru, Hyderabad, Chennai · Advantage+ audience with suggestions (productivity, entrepreneurship, consulting, startups, coffee, LinkedIn-style interests) · exclude purchasers | `/products/focus` via focus2026 discount link | 55% | Initiate Checkout (switch to Purchase once ≥ 25 purchases/week) |
| B. Retargeting | Site visitors 30 days, IG/FB engagers 60 days, checkout-initiators without a purchase 14 days · exclude purchasers | Same | 25% | Purchase |
| C. Aspirants 18+ | Age 21–30 (keeps clear of under-18 lookalikes) · CAT/UPSC/GMAT/GRE interests · **exclude JEE, NEET, boards, school interests** | `/products/focus-student` | 20% | Initiate Checkout |

- **Placements:** Instagram Feed, Stories, Reels and Facebook Feed only. **Exclude Audience Network and Messenger.** This is my main suspect for Campaign 1's ₹4/session, zero-intent clicks.
- **Budget proposal:** ₹1,000/day × 21 days ≈ **₹21,000** (Days 8–28). This is a test budget, not a scale budget. **Loya to approve the amount.**
- **Realistic expectation:** at a break-even CPA of about ₹800 on 3-month orders, ₹21,000 buys at most about 25 purchases if everything works. Meta won't exit the learning phase on Purchase at this spend, which is why prospecting optimises for Initiate Checkout.

### 3.3 KPIs and kill rules
| Metric | Healthy | Action if missed |
|---|---|---|
| Link CTR (prospecting) | ≥ 1.0% | Replace the hook after ₹1,500 per ad |
| Landing-page view → reached checkout | ≥ 2% | Problem is the page or offer, not the ad. Stop scaling and check Clarity. |
| Cost per Initiate Checkout | ≤ ₹300 | — |
| Cost per purchase (blended, 7-day click) | ≤ ₹800 (3-month-heavy mix) / ≤ ₹400 (1-month) | — |
| **Kill:** ad set spends ₹800 with 0 checkouts | — | Pause the ad set |
| **Kill:** ad set spends ₹1,600 with 0 purchases | — | Pause the ad set |
| **Scale:** ad set at CPA ≤ ₹600 for 3 days | — | +20% budget every 3 days (Loya approves each change) |

### 3.4 Creative plan (6 concepts; 4:5 and 9:16)
Every ad follows the ads-history formula: **one pain → mechanism → proof → price/offer → CTA**, with lowercase brand names, no absolutes and sampler disclosure.

**V1 — Dr. Annie founder video (30–45 s, ad set A + B)** — script draft:
> [On camera, desk, focus. box beside laptop]
> "3:30 pm. Your fourth coffee isn't working anymore.
> I'm Dr. Annie Jain, and I made focus. for exactly this.
> One capsule does three jobs. 40 mg of natural caffeine with 80 mg L-theanine, for calm focus you feel within the hour. 300 mg BacoMind® brahmi, the dose used in 12-week human trials on memory and learning. And B6, B9, B12 for everyday brain nutrition.
> Every dose is on the label. No proprietary blend.
> Take it after breakfast. Put your phone in the box. Start your focus block.
> The 12-week course works out to ₹25 a day."
> On-screen footer: *Nutraceutical, not a medicine. Adults 18+. Contains 40 mg caffeine. Individual experiences vary.*

- **Primary text:** "Calm focus today. Sharper every week. One capsule, three jobs: natural caffeine + L-theanine for smooth focus within the hour, BacoMind® brahmi studied over 12 weeks, and B vitamins. Doctor-formulated. Every dose on the label. ₹25/day on the 12-week course + 10% off your first order."
- **Headline:** "One capsule. Three jobs." · **CTA:** Shop now

**V2 — Phone-in-the-box ritual reel (15 s, A + B):** a hand opens the box, takes a capsule and docks the phone in the foam insert; a timer starts; cut to deep work. Text: "Capsule in. Phone in. Focus block on." Primary text: "The box doubles as a phone dock. Take your capsule, put your phone in the box, start your focus block. focus. by save my brain. ₹25/day on the 12-week course."

**V3 — "Your 4th cup of coffee" v2 static (A):** keeps Campaign 1's best comparison and fixes it.
| Your 4th coffee | one focus. capsule |
|---|---|
| ~95 mg caffeine a cup (typical brewed) | 40 mg natural caffeine + 80 mg L-theanine |
| Jittery edge, afternoon dip | Smooth, calm energy · felt within the hour |
| Nothing for the long term | BacoMind® brahmi, studied for memory and learning over 12 weeks |
| 3–4 a day | 1 a day |
Headline: "Swap the 4th coffee." · Footer: "Individual experiences vary. Contains 40 mg caffeine." *(The ~95 mg figure is a commonly cited typical value for an 8 oz brewed cup; **TO CONFIRM** the source before use, or drop the number and say "strong coffee".)*

**V4 — "One capsule, three jobs" carousel (A + C):** Card 1 "Today: calm focus within the hour" → Card 2 "Weeks 4–12: BacoMind®, studied for memory & learning" → Card 3 "Every day: B6, B9, B12" → Card 4 "Every dose on the label + lab report" → Card 5 "₹25/day · 12-week course · free shipping".

**V5 — Early-tester testimonial (B):** Akansh's quote, but with a real photo (with consent), no star graphic, and the disclosure line **"Received free product as an early tester. Individual experiences vary."** plus the price and offer.

**V6 — Aspirant "Same page. Third read." (C only):** "10:40 am. Same page. Third read. Still blank. → focus. for aspirants 18+ on long revision days: calm focus today, BacoMind® brahmi studied for memory and learning over 12 weeks. ₹22/day on the 12-week course." Imagery: a graduate-age desk (CAT/UPSC books), no school uniforms, no JEE/NEET material.

**Retire:** Campaign 1 creatives 2, 3 and 5 (trade-dress risk, typos, under-18 risk, no product shown).

### 3.5 Claims check — Campaign 2 drafts
| Claim | Basis | Risk | Action |
|---|---|---|---|
| "Calm focus within the hour" / "felt within the hour" | Founder-approved wording; caffeine + L-theanine onset (ingredient-level) | Amber | Keep; always pair with "Individual experiences vary" |
| "BacoMind® … dose used in 12-week human trials on memory and learning" | Approved evidence wording (ingredient-level) | Green | Never say focus. itself is proven |
| "Doctor-formulated", "Every dose on the label" | Approved; label | Green | — |
| "Without the jittery edge of strong coffee" | Approved amber-safe rewrite | Green | Don't revert to "no jitters / no crash" |
| "₹25/day", "10% off your first order" | ₹2,292 ÷ 90 days ≈ ₹25; focus2026 is the public code | Green | Show final price incl. GST and free shipping on the LP |
| ~95 mg caffeine per coffee cup | General reference value | Amber | Confirm the source, or replace with "strong coffee" |
| Akansh testimonial | Genuine sampler, same formula | Amber | Must carry "Received free product as an early tester"; disclose any personal relationship |
| Course promise (O2) | Not yet a policy | Red until approved | Don't run until the refund policy is updated |
| Aspirant targeting | Brand rule: 18+ only | Amber | Age 21+, exclude JEE/NEET/school interests, no school imagery |

---

## 4. Instagram growth and influencers

**Goal:** @savingmybrain from about 230 to **1,000 followers in 30 days**, as social proof for ad clicks. I can't see Instagram Insights, so the baseline reach and engagement are **TO VERIFY**.

### 4.1 What will and won't work
- **Won't:** giveaways ("follow + tag 3 friends") bring followers who never buy, and they skew to students. Follow-for-follow and bought followers wreck reach and credibility.
- **Will:** (1) Dr. Annie on camera, consistently; (2) **Collab posts** with micro-creators, which appear on both profiles and are the fastest legitimate follower lever; (3) interactive loops that give people a reason to follow (the Cognitive Challenge retake at 30/60/90 days, the Brain Quiz); (4) one small, targeted boost on the best-performing founder reel.

### 4.2 Content system (Dr. Annie films, Loya edits and schedules; about 4 hours a week)
| Pillar | Format | Per week | Example |
|---|---|---|---|
| Myth-busting with a doctor | Reel, 30–45 s, Dr. Annie | 2 | "Is brahmi just placebo? What the 12-week studies actually measured." · "Caffeine + L-theanine: why 1:2?" · "Does a 4th coffee help? (No.)" |
| Relatable desk / office life | Reel or meme carousel | 1 | "3:30 pm. Post-lunch fog. Third chai." POV |
| Ritual and product | Reel or story | 1 | Phone-in-the-box focus block, 25-minute timer |
| Interactive | Stories daily | 5–7 | Quiz stickers ("How many tabs do you have open?"), a "Take the 4-minute Cognitive Challenge" link sticker, polls |
| Proof | Story highlight + post | As it comes | Buyer reviews (screenshots with permission), COA, WHO-GMP facility, "every dose on the label" |

**Profile fixes (Day 1):** a bio that states the benefit and the ask: *"Calm focus today. Sharper every week. Doctor-formulated nootropics. Every dose on the label. ↓ Take the free 4-min Cognitive Challenge"*. Highlights: Start here · How it works · Lab report · Reviews · App · FAQ. Pin 3 posts: founder intro, how it works, the ritual. Confirm the link-in-bio doesn't point to `/pages/waitlist`.

**Comment-to-DM loop:** a reel CTA such as "Comment FOCUS and we'll DM you the free 8-habit guide" (the "Use it, or lose it" PDF). DMs are manual for now, about 20 minutes a day. This drives comments and saves, which feed reach.

**Small boost (optional, Loya approves):** ₹3,000 over 10 days on the best founder reel, Profile-visit objective, ages 24–40, top metros. Treat it as an experiment; stop if cost per follower exceeds ₹15 (**my threshold, not a benchmark**).

### 4.3 Influencer programme: "focus. founding creators" (draft)
- **Who:** 10–15 micro-creators (about 10k–100k followers) in productivity, deep work, corporate life, startup and founder life, CAT/UPSC/GMAT prep (graduate-level only), and evidence-led wellness or pharmacy. Audience mostly 21–40, India and metro-heavy. **Creator must be 18+ and the audience 18+.** No JEE, NEET or school creators.
- **Vetting:** engagement that looks real (comments with substance, not emoji spam), no history of miracle-claim promos, and consistent audience geography (ask for an Insights screenshot).
- **Deal:** start with **barter (product + Dr. Kruti consultation) + a performance fee** on a unique code (e.g. NAME10 = 10% off). Get paid quotes for the top 3 only. I have no verified Indian rate card, so **budget is TO CONFIRM from quotes**.
- **Ask:** one **Collab post** (reel) after 14 days of use, plus 3 stories, plus whitelisting rights so we can run the reel as a **Partnership ad** in Campaign 2.
- **Measurement:** code redemptions, UTM link (`utm_source=ig&utm_medium=creator&utm_campaign=c2_creators&utm_content={handle}`), follower delta during the collab week.

**Creator brief — must say / must not say (shared with every creator):**
| Do say (your own words) | Never say |
|---|---|
| How it felt for you, with "for me" framing | "Proven", "guaranteed", "cures", "no side effects", "100% safe" |
| "Doctor-formulated", "every dose on the label", "BacoMind® brahmi, studied over 12 weeks" | "Boosts IQ", "become a topper", "crack UPSC/CAT with this", "smart drug" |
| "Contains 40 mg caffeine. Not for under-18s, pregnancy or caffeine sensitivity." | Any disease or condition (ADHD, anxiety, insomnia, memory loss) |
| **#ad / Paid partnership label at the start of the caption and on the video** (ASCI; required even for barter) | Before/after or marks/rank claims |
| Health creators: state your qualification (ASCI rule for health influencers) | Showing or naming competitor products |

**Outreach DM draft:**
> Hi {name}, I'm Swayam from save my brain. We make focus., a doctor-formulated capsule (BacoMind® brahmi + L-theanine + natural caffeine + B vitamins, every dose on the label). Your posts on {specific topic} are exactly the long-focus-day life we built it for. We're picking 15 founding creators to try it for 2 weeks and, if you genuinely like it, make one Collab reel. Product + a session with our digital-wellbeing consultant, plus a commission on your code. No script; we'd only share a short do/don't list for Indian ad rules. Interested?

### 4.4 Claims check — social and influencer
| Claim | Basis | Risk | Action |
|---|---|---|---|
| Myth-busting reels on studies | Must cite the specific BacoMind® trial | Amber | Loya to attach the PubMed reference to each script before filming; ingredient-level only |
| Creator experience posts | Genuine use + material connection | Amber | #ad / Paid partnership mandatory; review every post before it goes live (contract clause) |
| "Comment FOCUS for the free guide" | Real lead magnet | Green | — |

---

## 5. Email and WhatsApp retention

### 5.1 State
- 173 customer records in Shopify (buyers + popup/waitlist leads). The subscription-status filter returned the same count, so **true opt-in numbers are TO VERIFY** in Shopify Customers → Email subscription. HubSpot holds the form leads (connector unavailable today).
- 60 checkouts started without completing in the last 60 days. **TO VERIFY:** Shopify's abandoned-checkout automation is ON.
- WhatsApp is manual (+91 98238 32205). At about 20 customers, personal messages are a strength, not a limitation.

### 5.2 Flows to build (Shopify Email automations + manual WhatsApp)
| Flow | Trigger | Messages | Goal |
|---|---|---|---|
| F1 Abandoned checkout | Checkout started, no order | Email 1 h ("Your 12-week course is waiting") · email 24 h (answer objections: caffeine, how it works, course promise) · **WhatsApp at 24 h only if the customer opted in** | Recover 10–15% of abandons |
| F2 Welcome (popup / quiz / challenge leads) | Subscribed | D0 code + "how focus. works" · D2 Dr. Annie's story · D5 "one capsule, three jobs" vs coffee · D9 reminder that focus2026 is still valid | First purchase |
| F3 Post-purchase onboarding | Order fulfilled | D0 how to take it (after breakfast, before 2 pm) + phone-dock ritual · D3 app + Cognitive Challenge baseline · D7 **WhatsApp check-in from Dr. Annie/team** · D12 Judge.me review request · D21 replenishment (1-month buyers) · D28 last-call reorder | Reviews + 2nd order |
| F4 Win-back | No order 45 days after a 1-month purchase | One email + one WhatsApp | Reactivate |
| B1 December broadcast | One-time | "Complete your 12 weeks" (offer O6) to all 1-month buyers; founder note to leads | Repeat revenue in December |

**Review engine (the #1 trust lever):** personally message all ~19 buyers in Week 1 (Dr. Annie or Loya), then the Judge.me request on D12. **No incentive for reviews.** If one is ever offered, the review must disclose it (CCPA/ASCI). Publish all reviews, including critical ones; filtering only positives is a misleading practice.

### 5.3 Drafts

**F1 email 1 (1 h): abandoned checkout**
- Subject options: "Your focus. is still in the cart" · "Still deciding? Here's the dose, every milligram" · "One capsule. Three jobs. Still yours."
- Preview: "Free shipping, and your 10% code still works."
> Hi {first_name},
> You left focus. at checkout. No pressure, but here's what's in each capsule, so you can decide with the facts:
> • 40 mg natural caffeine + 80 mg L-theanine: calm, smooth focus within the hour
> • 300 mg BacoMind® brahmi: the dose used in 12-week human trials on memory and learning
> • B6, B9, B12: everyday brain nutrition
> Every dose on the label. Lab report public. Made in a WHO-GMP certified, FSSAI-licensed facility.
> Most people start with the 12-week course (₹25/day). Code **focus2026** takes 10% off your first order.
> [Complete my order]
> Questions? Reply here or WhatsApp us on +91 98238 32205. We'd rather you ask than guess.
> — team save my brain.
> *Nutraceutical, not a medicine. Adults 18+. Contains 40 mg caffeine. Not for pregnancy, breastfeeding or caffeine sensitivity. Individual experiences vary.*

**F3 D7 WhatsApp check-in (manual, to buyers who gave their number at checkout; first message is service, not promotion):**
> Hi {first_name}, Dr. Annie's team at save my brain. here. You've been on focus. for about a week. How's it going? Any questions on timing (after breakfast, before 2 pm) or how it fits with your coffee? Just reply here.

If they reply positively:
> That's lovely to hear, thank you. Would you mind leaving a quick, honest review? It really helps a new brand: {judge.me link}. Good or bad, we read every one.

**F3 D21 replenishment email (1-month buyers):**
- Subject: "Week 3 of 12: your jar runs out in about a week"
> Hi {first_name},
> You're about three weeks in. The caffeine + L-theanine side of focus. works day to day. The BacoMind® side is the slow one: its human trials ran for 12 weeks, which is why we suggest a full course.
> To finish your 12 weeks: **2 more jars at ₹764 each** (our 3-month rate), free shipping. Use code {PRIVATE_CODE} by {date}.
> [Complete my 12 weeks]
> Not feeling it? Reply and tell us. We'd genuinely like to know.
> *Individual experiences vary. Nutraceutical, not a medicine.*

### 5.4 Compliance notes for email and WhatsApp
- **DPDP Act 2023:** marketing messages need consent that is clear and easy to withdraw. Every email has an unsubscribe link (Shopify adds it); every WhatsApp promo carries "Reply STOP to opt out".
- **WhatsApp Business policy:** only message people who opted in to WhatsApp. A checkout phone number alone covers order and service messages. Add a WhatsApp opt-in checkbox at checkout or in the popup **before** sending promotional WhatsApps.
- Don't send WhatsApp marketing late at night: 10 am – 8 pm IST.

### 5.5 Claims check — retention drafts
| Claim | Basis | Risk | Action |
|---|---|---|---|
| "Calm, smooth focus within the hour" | Approved wording | Amber | "Individual experiences vary" is included |
| "BacoMind® … 12-week human trials" | Approved | Green | — |
| "₹764 each (our 3-month rate)" | Live 3-month price per jar | Green | Create a private code; set expiry; a real deadline only |
| "Most people start with the 12-week course" | **Not true yet** (1 of 21) | **Red** | **Replace with "We recommend the 12-week course"** before sending |
| "WHO-GMP, FSSAI-licensed" | Verified trust assets | Green | — |

---

## 6. The 30-day plan (2 – 31 Dec 2026)

**North-star metric:** genuine (non-F&F) purchases per week. **Guardrail:** blended Meta CPA ≤ break-even (§1 of the brand file).

### Week 1 (2–8 Dec): fix the bucket. No new paid spend.
| Day | Task | Owner | Approval |
|---|---|---|---|
| 2 Dec | Tracking acceptance test: Events Manager, CAPI = Maximum, dedup, duplicate-pixel check (§1.3) | Loya | — |
| 2 Dec | Decide: single first-order code (O4), course promise (O2), consultation value-add capacity (O3) | Loya + Dr. Annie | **Decision** |
| 3 Dec | PDP fixes C1–C6: 3-month default, copy fixes, "Individual experiences vary", tester disclosure, new hero image | Loya (theme) | Loya + Dr. Annie sign off the copy |
| 3 Dec | Verify the corporate bulk-price mismatch (₹699 vs ₹749) with a test cart; fix the label or the discount | Loya | Loya |
| 3 Dec | Expire unused codes FOCUS599/764/799 (or document their use); give student SKUs their own codes | Loya | Loya |
| 4 Dec | Clarity review: 30 ad sessions + 30 abandoned checkouts; write 5 findings | Loya (agent can summarise if notes are shared) | — |
| 4–5 Dec | Personal WhatsApp/email to all ~19 buyers (F3 D7 script) → review requests | Dr. Annie / Loya | Approve the script |
| 5 Dec | Switch on F1 abandoned checkout + F3 onboarding in Shopify Email | Loya | Approve the copy |
| 5–7 Dec | Film: Dr. Annie founder video (V1), ritual reel (V2), 2 myth-busting reels | Dr. Annie | Script approval |
| 6 Dec | IG profile fixes: bio, highlights, pinned posts, link-in-bio check | Loya | — |
| 7 Dec | Shortlist 30 creators → DM 20 (outreach draft) | Loya | Approve the list |
| **8 Dec** | **Gate review:** pixel ✔, PDP ✔, ≥2 videos ✔, ≥3 buyer reviews (target) → go / no-go for Campaign 2 | Loya + Dr. Annie | **Go / no-go** |

### Week 2 (9–15 Dec): launch Campaign 2 and the December replenishment push
| Task | Owner | Approval |
|---|---|---|
| Build Campaign 2 in Ads Manager as a **draft** (ad sets A/B/C, placements, UTMs, discount link); agent reviews the setup before publish | Loya | **Spend approval (₹1,000/day)** |
| Launch V1, V2, V3, V4 (A + B) and V6 (C) | Loya | Creative approval |
| B1 broadcast: "Complete your 12 weeks" to 1-month buyers (O6) | Loya | Copy + code approval |
| F2 welcome flow live | Loya | Copy approval |
| IG: 4 reels + daily stories; first 3–5 creator products shipped | Dr. Annie / Loya | — |
| Daily 10-min ads check against the kill rules; agent does a written review on 12 Dec and 15 Dec | Loya + agent | Pausing per kill rules is pre-approved by this plan; any scaling needs Loya |

### Week 3 (16–22 Dec): optimise and add proof
| Task | Owner | Approval |
|---|---|---|
| Kill losers, keep winners; add V5 (tester testimonial with disclosure) or the first buyer-review creative | Loya | Creative approval |
| Add the Judge.me widget to the PDP once ≥5 reviews exist | Loya | — |
| COD test (O5) on 1-month with a ₹49 fee, **only if** tracking is clean | Loya | **Decision** |
| First creator Collab posts go live; review each before posting (#ad check) | Creators / Loya | Per-post approval |
| Optional ₹3,000 boost on the best founder reel (profile visits) | Loya | **Spend approval** |

### Week 4 (23–31 Dec): scale what works, plan January
| Task | Owner | Approval |
|---|---|---|
| Move the best creator reel into Campaign 2 as a Partnership ad | Loya | Creator consent + approval |
| Scale any ad set at CPA ≤ ₹600 by +20% every 3 days | Loya | Each change |
| New Year "fresh start" angle (no "resolution miracle" claims): "12 weeks from 1 Jan = end of March" | Agent drafts | Copy approval |
| 31 Dec: performance report: purchases, CPA, CVR, reviews, followers, repeat orders; add a dated entry to `ads-history.md` and the Learnings section | Agent drafts, Loya confirms the numbers | — |
| SEO recheck (from `savemybrain.in-audit/ACTION-PLAN.md`) on the same day | Loya | — |

### 30-day targets (my estimates, not forecasts; reset after Week 2 data)
| Metric | Now (60 days) | 31 Dec target |
|---|---|---|
| Genuine (non-F&F) purchases | ~3–5 | 25–40 |
| Share of orders that are 3-month | 1 of 21 (5%) | ≥ 30% |
| PDP mobile → reached checkout | ~1% | ≥ 2.5% |
| Checkout completion | 25% | ≥ 40% |
| Buyer reviews | 0 | ≥ 10 |
| Instagram followers | ~230 | 1,000 |
| Repeat orders from Nov buyers | 0 | ≥ 5 |
| Meta blended CPA | n/a (0 purchases) | ≤ ₹800 |

---

## 7. Risks and assumptions (one line each)
- Meta pixel and CAPI health is unverified. If it's broken, Campaign 1's "0 purchases" may partly be a measurement failure, so fix that first.
- Budget numbers (₹21,000 Meta, ₹3,000 boost, creator fees) are proposals; Loya sets the real ones.
- "Genuine vs F&F" split for the 60 days is an estimate (direct traffic ≈ F&F); confirm from order names.
- GST rate (18%) is still TO CONFIRM; contribution maths shifts if it's 12%.
- Course promise (O2) needs a refund-policy update and Dr. Annie's sign-off before any ad mentions it.
- Instagram baseline (reach, engagement) is unknown; the 1,000-follower target may need the paid boost.
- December has holiday slowdowns (Christmas, New Year); CPMs may rise in the last week.

## 8. TO CONFIRM / TO VERIFY list
1. Meta Events Manager: all 5 events firing, CAPI on, no duplicate pixel.
2. Which popup gives WELCOME5 vs focus2026, and why both are live.
3. Corporate bulk price at checkout (₹699 promised vs ₹749 computed).
4. The ₹0 2-month order: gift, replacement or manual?
5. Whether any live link (ads, bio, highlights) still points to `/pages/waitlist`.
6. Shopify Email: abandoned-checkout automation on/off; true email opt-in count.
7. Dr. Kruti's December capacity for value-add calls.
8. Source for coffee caffeine content (V3), or drop the number.
9. Campaign 1 landing pages and placements (from Ads Manager), to confirm the placement-spill hypothesis.

## 9. Next 3 actions for Loya
1. **Today:** run the tracking acceptance test (45 min) and answer TO VERIFY items 2–5.
2. **By 3 Dec:** decide O2 (course promise) and O4 (single code) with Dr. Annie, then approve the PDP copy fixes C1–C6.
3. **By 5 Dec:** book Dr. Annie's filming slot for V1, V2 and two myth-busting reels; send the buyer check-in messages.
