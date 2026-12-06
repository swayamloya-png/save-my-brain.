# Blog covers: save my brain. library

Every cover uses one template (1200 × 630): cream panel on the left with a small category label, the title in IBM Plex Serif, "save my brain." and, only when the article has been reviewed, "reviewed by Dr. Annie Jain". The right half is a photo.

## Photo rules (owner decision, 2 Dec 2026)

- Stock photos only (Pexels or Unsplash, free licence). **No Pinterest** (not licensed for reuse).
- **No brand or product images**: no focus. jars, capsules, boxes, founder or team photos.
- **Adults only** in any photo with people.
- Prefer real, natural scenes over AI images; portrait or square photos crop best.

## Covers still needed

Upload each photo to Shopify admin → Content → Files, named `cover-photo-<handle>.jpg`, and the cover can be generated and attached.

| Article (handle) | Why | Suggested Pexels search |
|---|---|---|
| how-long-does-brahmi-take-to-work | no cover yet | "calendar planner desk", "hourglass" |
| brahmi-vs-gotu-kola | no cover yet | "gotu kola leaves", "green herb leaves close up" |
| natural-vs-synthetic-caffeine | no cover yet | "coffee beans close up", "espresso cup" |
| how-to-increase-concentration-while-studying | no cover yet | "adult student studying library", "woman studying laptop notes" |
| creatine-for-brain | no cover yet | "white powder scoop", "adult man gym water bottle" |
| simple-habits-to-get-your-focus-back | founder photo (brand) | "woman phone face down desk", "adult working focus desk" |
| why-is-your-brain-exhausted-after-a-day-at-your-desk | founder photo (brand) | "tired office worker laptop evening" |
| most-effective-nootropics-what-the-research-actually-shows | founder photo (brand) | "scientist reading research paper", "lab glassware" |
| best-nootropics-for-students-exam-prep | founder photo (brand) | "university student exam revision" |
| afternoon-slump-why-your-focus-crashes-after-lunch | founder photo (brand) | "tired employee afternoon office" |
| what-form-of-supplements-is-cleanest-to-take | brand capsules photo | "assorted vitamin pills gummies" |
| famous-people-who-take-nootropics | brand capsules photo | "podcast microphone studio" |
| the-calm-focus-combo-why-l-theanine-caffeine-works-better-together | chart, not a photo | "green tea cup and coffee cup" |
| omega-3-for-brain | no cover yet (new, 6 Dec) | "flaxseed walnuts", "fish oil capsules close up" |
| brain-foods-for-indian-vegetarians | no cover yet (new, 6 Dec) | "indian thali dal vegetables", "spinach lentils bowl" |
| how-to-stop-overthinking | no cover yet (new, 6 Dec) | "man thinking window", "woman journaling notebook" |
| do-brain-games-work | no cover yet (new, 6 Dec) | "crossword puzzle pencil", "older adult learning guitar" |
| supplements-for-memory | no cover yet (new, 6 Dec) | "herbal supplements assorted", "pills on white background" (no brand labels) |

## Generate a cover

```bash
SMB_FONTS=path/to/woff/ python3 cover.py out.jpg photo.jpg "study · focus" "how to concentrate while studying: 5 steps" 0.5 0.45 0
```

The last argument is `1` when the article has been reviewed (adds "reviewed by Dr. Annie Jain"), `0` when it has not.
