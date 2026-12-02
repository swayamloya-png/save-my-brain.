# Keyword, PAA, Competitor and Gap Re-audit (2 Dec 2026)

Score: 64 (provisional; v1 was unscored). v1 score was null (no numeric score). Provisional qualitative score: strong topical architecture and gap coverage (+), no measurable search presence, student/memory gaps, no volume data (-). Not comparable to a prior number.

Data: live fetches + 5 WebSearch queries; volume, difficulty and position fields are null.

## Previous findings status

- No observed top-10 presence for any tracked India nootropic/ingredient query: **Not fixed (cannot be re-measured yet)**. 5 new WebSearch queries (4 on new-article topics + 1 site probe): savemybrain.in absent from all. Changes are 1 day old; no GSC.
- Overlapping best-nootropics listicles risk cannibalization: **Partly fixed**. Distinct title tags verified on 6 listicles; Keep reading hub blocks verified; in-body overlap not re-measured.
- Transactional ingredient SERPs are marketplace-dominated: **Not fixed (off-site, owner decision)**. No marketplace change observed; Info only.
- Missing answer-format sections (brahmi timeline, Centella naming, natural vs synthetic caffeine, students): **Partly fixed**. 3 of 4 named gaps plus B12/D gap closed by 4 new articles (200, self-canonical, indexable, FAQ sections, author person schema). Students/minors still missing. No FAQPage JSON-LD.
- Autocomplete data unavailable: **Not fixed**. v2 keyword-discovery.json autocomplete_status=unavailable (empty error); question list remains inferred/SERP-derived.
- Claim compliance review needed for efficacy language (FSSAI/ASCI): **Not fixed / not assessable here (TO CONFIRM by counsel)**. New articles use cautious test-first framing, include medical-advice notes; no "clinically", "boost", "guarantee" wording found. Product copy out of scope.

## Findings

- [Info] Four new spoke articles close 4 of 5 v1 content gaps: how-long-does-brahmi-take-to-work (1499 words), brahmi-vs-gotu-kola (1286), natural-vs-synthetic-caffeine (1305), vitamin-b12-vitamin-d-and-brain-fog (1404): all HTTP 200, self-canonical, no robots meta restriction, BlogPosting+BreadcrumbList+Person schema, FAQ section, references, Keep reading block. Word counts are coverage indicators, not targets. Fix: Monitor in GSC after indexing; request indexing manually only via owner account.
- [High] Search presence still unmeasured; no top-10 sighting: 0 of 5 re-run WebSearch queries returned savemybrain.in. SERPs for the new topics are held by Livestrong, Healthline, Well+Good, Mind Lab Pro, Apollo247, Practo, AIIMS-linked PMC study, Business Standard. Rank movement was not expected after one day. Fix: Re-check at 4-6 weeks using GSC; keep numeric fields null until data exists.
- [Medium] Cannibalization risk reduced but new overlaps to watch: Listicle titles now distinct. New adjacencies: how-long vs bacopa-101 (dose), b12-d vs guide-to-b-vitamins vs brain-fog. Fix: Single owner per query; short dose section in how-long; distinct anchors.
- [Medium] Student/minor safety content and memory-supplement guide still missing: Neither addressed by new articles (0 student/exam mentions). Both need regulatory/medical review (ASCI/FSSAI, minors and caffeine). Fix: Add cautious FAQ section; decide whether to fold memory-supplement guide into most-effective post.
- [Low] FAQ sections lack FAQPage markup: Visible FAQ on all 4 new posts, no FAQPage JSON-LD (checked all four). Fix: Optional; low rich-result value for non-gov/health sites, useful for structured clarity.
- [Info] Autocomplete still unavailable: autocomplete_status=unavailable even with consent. Fix: Retry later or treat as limitation.

## Keyword Opportunity Table (24 rows)

| keyword | cluster | intent | difficulty | opp | current_ranking | target_url | v2 status |
|---|---|---|---|---|---|---|---|
| nootropics India | Category: nootropics India | Commercial/Informational | High | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/pages/nootropics101 | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| best nootropics India | Category: nootropics India | Commercial | High | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/best-nootropics-for-focus | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| nootropics for students India | Students/exam | Commercial | Medium | High | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/best-nootropics-for-students-exam-prep | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| focus supplement for students India | Students/exam | Commercial | Low (supplement SERP); query ambiguous | High | Not in top 10 (WebSearch) (SERP dominated by exam-coaching/UPSC pages, no supplement results) | https://savemybrain.in/products/focus-student | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| brahmi supplement India / buy bacopa capsules | Brahmi/Bacopa | Transactional | High | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/bacopa-monnieri-101 | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| bacopa monnieri capsules India | Brahmi/Bacopa | Transactional | High | Low-Medium | Not in top 10 (WebSearch) | https://savemybrain.in/products/focus | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| bacopa monnieri benefits dose side effects | Brahmi/Bacopa | Informational | High | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/bacopa-monnieri-101 | Page now links to the two new brahmi spokes (how-long, gotu kola) via Keep reading; still owner of this query |
| how long does brahmi take to work | Brahmi/Bacopa | Informational | Medium | High | Not in top 10 for "how long does brahmi take to work 12 weeks" (WebSearch 2 Dec 2026; page only 1 day old) | https://savemybrain.in/blogs/resources/how-long-does-brahmi-take-to-work | Gap closed on site (new article, 200, self-canonical, indexable). Ranking not re-measurable yet. |
| brahmi for brain fog and memory | Brahmi/Bacopa | Informational | Medium | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/brain-fog-what-causes-it-and-what-actually-helps | Unchanged; brain-fog post now links to the B12/vitamin D article, bacopa link not verified |
| BacoMind | BacoMind (branded ingredient) | Informational/Navigational | Medium | High | Not in top 10 (WebSearch) | https://savemybrain.in/pages/bacomind | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| BacoMind India | BacoMind (branded ingredient) | Commercial | Medium | High | Not in top 10 (WebSearch) | https://savemybrain.in/pages/bacomind | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| BacoMind vs generic bacopa extract | BacoMind (branded ingredient) | Informational | Low | High | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/generic-plant-extract-vs-standardized-extract-whats-the-real-difference | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| L-theanine India (buy capsules) | L-theanine / caffeine | Transactional | High | Low-Medium | Not in top 10 (WebSearch) | https://savemybrain.in/products/focus | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| L-theanine benefits dose side effects India | L-theanine / caffeine | Informational | Medium-High | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/l-theanine-benefits-dose-and-safety | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| natural caffeine L-theanine capsule | L-theanine / caffeine | Transactional | Medium-High | Medium | Not in top 10 (WebSearch) | https://savemybrain.in/products/focus | Supporting content now exists: natural-vs-synthetic-caffeine (secondary link target); PDP remains primary |
| L-theanine and caffeine together dose ratio | L-theanine / caffeine | Informational | Medium | High | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/the-calm-focus-combo-why-l-theanine-caffeine-works-better-together | Unchanged owner; now links to natural-vs-synthetic-caffeine (verified link). Ratio table not re-checked |
| brain fog supplement India | Brain fog | Commercial/Informational | Medium-High | Medium-High | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/brain-fog-what-causes-it-and-what-actually-helps | Unchanged; b12-d article supports "test first" framing. Memory/brain-fog supplement section on brain-fog post not re-verified |
| brain fog causes and treatment India | Brain fog | Informational | High | Medium | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/brain-fog-what-causes-it-and-what-actually-helps | Gap partly closed: new vitamin-b12-vitamin-d-and-brain-fog article covers Indian B12/D test-first angle; brain-fog post links to it |
| memory supplement India / memory booster capsules | Memory | Commercial | High | Medium | Not in top 10 (WebSearch) | NEW | Still open: no memory-supplement page created |
| are nootropics legal in India | Regulatory/trust | Informational | Medium | High | Not in top 10 (WebSearch) | https://savemybrain.in/blogs/resources/are-nootropics-legal-in-india | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| do nootropics actually work | Evidence | Informational | High | Low-Medium | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/do-nootropics-actually-work-what-science-says | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| brahmi vs lion's mane | Comparison | Informational | Low-Medium | Medium | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/brahmi-vs-lions-mane | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| medhya rasayana herbs | Ayurveda | Informational | Low-Medium | Medium | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/what-are-medhya-rasayana | Unchanged (no new evidence; rank change not expected 1 day after changes) |
| B vitamins for brain health India | Brain fog / nutrition | Informational | Medium | Medium | Not checked (no rank claim) | https://savemybrain.in/blogs/resources/guide-to-b-vitamins-for-brain-health | Supporting content added: vitamin-b12-vitamin-d-and-brain-fog (B12 India angle). Overlap risk with guide-to-b-vitamins, see cannibalization |

## PAA / Questions

Source: Question-mining fallback: WebSearch result titles/snippets + on-site headings; live Google PAA boxes not visible via WebSearch; autocomplete_status=unavailable in v2 keyword-discovery.json (even with consent)

| question | source_type | answered_on_site | target_url | v2 |
|---|---|---|---|---|
| Are nootropics legal in India? | inferred_question | Yes (title match; body not verified) | https://savemybrain.in/blogs/resources/are-nootropics-legal-in-india | Unchanged (not re-verified) |
| What are the best nootropic supplements available in India? | autocomplete_or_forum | Yes | https://savemybrain.in/blogs/resources/best-nootropics-for-focus | Unchanged (not re-verified) |
| Do nootropics actually work? | inferred_question | Yes | https://savemybrain.in/blogs/resources/do-nootropics-actually-work-what-science-says | Unchanged (not re-verified) |
| How long does brahmi take to work for memory? | inferred_question | Yes (dedicated article; H2s "What the Trials Measured, Week by Week", "Why Brahmi Is Slow", FAQ section verified) | https://savemybrain.in/blogs/resources/how-long-does-brahmi-take-to-work | Fixed (was Partial) |
| What are the side effects of brahmi/bacopa and its drug interactions? | inferred_question | Partial | https://savemybrain.in/blogs/resources/bacopa-monnieri-101 | Unchanged (Partial); gotu kola article adds some safety contrast, bacopa post not re-read |
| Is Brahmi the same as Centella asiatica (gotu kola)? | inferred_question | Yes (dedicated article; H1 "Why Bacopa monnieri and Centella asiatica Are Not the Same", comparison, label-check, FAQ verified) | https://savemybrain.in/blogs/resources/brahmi-vs-gotu-kola | Fixed (was No). Live WebSearch shows the question is real: Livestrong, Ayurveda Experience and BAPP mislabeling bulletin rank |
| What is BacoMind and is it clinically tested? | inferred_question | Yes (page exists; claims need verification) | https://savemybrain.in/pages/bacomind | Unchanged (not re-verified) |
| What is the best L-theanine to caffeine ratio? | inferred_question | Yes | https://savemybrain.in/blogs/resources/the-calm-focus-combo-why-l-theanine-caffeine-works-better-together | Unchanged (not re-verified) |
| Is natural caffeine different from synthetic caffeine? | inferred_question | Yes (dedicated article; H2s "Same Molecule, Different Origin", "The Labelling Problem", FAQ verified) | https://savemybrain.in/blogs/resources/natural-vs-synthetic-caffeine | Fixed (was No). SERP consensus: same molecule, differences are sourcing/co-ingredients; page framing is consistent |
| Is L-theanine safe to take daily and what is the dose? | inferred_question | Yes | https://savemybrain.in/blogs/resources/l-theanine-benefits-dose-and-safety | Unchanged (not re-verified) |
| What vitamin deficiencies cause brain fog (B12, vitamin D)? | inferred_question | Yes (dedicated article covering B12 and vitamin D, "B12 and D at a Glance", "Test First", FAQ verified) | https://savemybrain.in/blogs/resources/vitamin-b12-vitamin-d-and-brain-fog | Fixed (was Partial). Live SERP: B12 link to brain fog stronger than vitamin D; article should keep vitamin D wording cautious |
| Are Indian L-theanine/nootropic supplements genuine; how do I check quality? | autocomplete_or_forum | Yes (title match) | https://savemybrain.in/blogs/resources/what-to-look-for-when-buying-supplements-india-specific-checklist | Unchanged (not re-verified) |
| Can students or teenagers take nootropics before exams? | inferred_question | No | NEW (needs regulatory/medical review) | Not fixed: no student/minor safety content found on the 4 new articles (0 mentions of student/exam) |
| Brahmi vs lion's mane: which is better for memory? | inferred_question | Yes | https://savemybrain.in/blogs/resources/brahmi-vs-lions-mane | Unchanged (not re-verified) |
| Is vitamin D deficiency a cause of brain fog, and should I test before taking B12? | inferred_question | Yes | https://savemybrain.in/blogs/resources/vitamin-b12-vitamin-d-and-brain-fog | New row |

## Competitor snapshot

Recurring Indian organic results across the 11 WebSearch queries (BacoMind, brahmi/bacopa, L-theanine, brain fog, nootropics India); chosen as brands publishing editorial content next to products. Observations come from search snippets/titles only; no page fetches, so depth/schema/proof cells are TO CONFIRM.

Competitor set kept from v1 (no fresh competitor fetches; 5-query budget spent on the 4 new topics + a site probe). New observed SERP players: Livestrong, Ayurveda Experience, BAPP/NutraIngredients (gotu kola/bacopa mislabeling); Healthline, Well+Good, IFIC (natural vs synthetic caffeine); Mind Lab Pro, Apollo247, Practo (brahmi timeline); AIIMS Raebareli PMC study, Business Standard, Metropolis (B12/D India). Savemybrain.in appeared in none of 5 results.

- Wellbeing Nutrition (wellbeingnutrition.com): smb has /pages/bacomind, ~39 posts (4 new) with topic-hub "Keep reading" blocks and /pages/authors; still no observed top-10 presence for BacoMind query (not re-run)
- Pure Nutrition (purenutrition.in): Ranks for student/brain-fog commercial-informational queries where smb has matching posts but no observed top-10 presence
- HealthyHey Nutrition (healthyhey.com): Wide marketplace distribution; smb differentiates with BacoMind + B-vitamin combination and evidence content, but lacks marketplace presence in SERPs

## Content gap matrix

| topic | status | priority | effort | target |
|---|---|---|---|---|
| Memory supplements in India (evidence-led) | Open | High | Medium |  |
| Brahmi vs Centella asiatica naming confusion | Closed | Done | Low | https://savemybrain.in/blogs/resources/brahmi-vs-gotu-kola |
| How long does brahmi take to work | Closed | Done | Low | https://savemybrain.in/blogs/resources/how-long-does-brahmi-take-to-work |
| Natural vs synthetic caffeine | Closed | Done | Low | https://savemybrain.in/blogs/resources/natural-vs-synthetic-caffeine |
| Vitamin D / B12 deficiency and brain fog in India | Closed | Done | Low | https://savemybrain.in/blogs/resources/vitamin-b12-vitamin-d-and-brain-fog |
| Students/minors and nootropics safety | Open | High | Low |  |
| BacoMind vs regular brahmi powder/extract | Open (not re-verified) | Medium | Low |  |
| Drug interactions for bacopa and L-theanine | Open (not re-verified) | Medium | Low |  |
| Quality/authenticity of L-theanine in India | Partly addressed | Low | Low |  |
| Marketplace presence (1mg, Amazon, Flipkart) | Open (owner decision) | Low | High |  |
| FAQPage structured data on new/older FAQ sections | New | Low | Low |  |
| Topic-hub link depth on listicles | New | Medium | Low |  |

## Cannibalization

- Listicle overlap: best-nootropics-for-focus / -students-exam-prep / -calmness / -sleep / most-effective-nootropics / do-nootropics-actually-work (risk Medium (down from Medium; titles now differentiated)): Partly mitigated Hub links help consolidate authority to nootropics101. Still: assign one primary query each, trim duplicated ingredient rankings, confirm with GSC.
- L-theanine+caffeine vs L-theanine vs citicoline comparison (risk Low-Medium): Adjusted: natural-vs-synthetic-caffeine now sits next to calm-focus combo and l-theanine posts (both link to it). Distinct intent (origin/labelling vs ratio vs dose). Risk Low-Medium unchanged Keep distinct; ensure titles/H1s do not repeat 'dose'; bidirectional links.
- Brahmi cluster (risk Low-Medium): New overlap watch: bacopa-monnieri-101 (benefits/dose/side effects) vs how-long (timeline, dose section "The Dose Behind the Timeline") vs gotu-kola Keep bacopa-101 as owner for dose; in how-long keep dose section short and link to owner; unique title tags (done).
- nootropics101 ?goal= parameter URLs (risk Low): Unchanged (not re-verified) Canonicals correct; no cannibalization. Exclude from internal link graph/sitemaps if present (TO CONFIRM).
- Brain fog vs mental fatigue vs afternoon slump (risk Low-Medium): New overlap watch: b12-d article vs guide-to-b-vitamins vs brain-fog post ("B12", "brain fog") Brain-fog post owns "brain fog"; b12-d owns "B12/vitamin D brain fog India"; guide-to-b-vitamins owns generic B-vitamin brain health. Link all three with distinct anchors (brain-fog -> b12-d verified).
- Famous-people posts (risk Info): Unchanged (not re-verified) Review for any implied efficacy endorsement; consider noindex/merge if no traffic (GSC needed).

## Hub and spoke

Hub-and-spoke now implemented in the UI via "Keep reading" blocks on every article checked (11 of 11 sampled; headings: "ingredients, on the evidence", "nootropics and focus", "brain fog, fatigue, stress and sleep"), each ~15 links incl. /pages/nootropics101. Spoke inbound/outbound: bacopa-101, calm-focus, l-theanine, brain-fog reciprocally link to the new spokes (verified).

## Limitations

- No GSC/GA4/DataForSEO: numeric fields null.
- 5 WebSearch queries (cap); WebSearch is not a geo-located Google SERP; absence means not in returned list.
- Autocomplete unavailable.
- Competitor data carried over from v1 snippets.
- Sitemap inclusion and crawl inlink counts for new articles not verified.
- Word counts from raw HTML text, approximate.