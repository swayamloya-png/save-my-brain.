# focus. — "fog to focus" 3D scroll prototype

Standalone prototype of a scroll-driven 3D hero for savemybrain.in. **Not connected to the live Shopify theme.**

## View it
```bash
cd focus-3d && python3 -m http.server 8000
```
Then open http://localhost:8000. Opening `index.html` directly also works in most browsers.

## The story (7 scroll stages)
| # | Particles become | Copy |
|---|---|---|
| 1 | Drifting fog (cursor parts it) | From scattered to focused. |
| 2 | Fast streaks, red "notification" flecks | Scroll. Ping. Switch. Repeat. |
| 3 | Bacopa sprig | BacoMind® 300 mg |
| 4 | Tea leaf + coffee bean | L-theanine 80 mg, caffeine 40 mg |
| 5 | Three orbiting spheres | B6 2 mg, folate 300 mcg DFE, B12 2.2 mcg |
| 6 | Two-tone capsule | One capsule. One a day. |
| 7 | Target + arrow from the focus. label, perfectly still | Timeline + Shop focus. · Rs. 899 |

Doses, timeline and warnings are copied from the live product page (savemybrain.in/products/focus).

## Tech
- `three.min.js` r149 (MIT), vendored so it can ship as a Shopify theme asset.
- One `THREE.Points` cloud; morphing between stages happens in the vertex shader, so only two shapes are in GPU memory at a time.
- Particle count adapts: 14k desktop, 9k on 4-core machines, 5–7k on phones.
- `prefers-reduced-motion`: shapes still change with scroll, without drift or auto-turn.
- No WebGL: falls back to a static gradient; all copy stays readable.

## Claims to sign off before going live
- "Calm, clear focus within the hour" (live-site claim, needs substantiation under ASCI).
- "Memory and recall" chip on BacoMind®: keep as support wording.
- "B6, B9 and B12 ... support normal nervous system function".

## Path to Shopify (only after approval)
Duplicate the live theme → add this as a custom section on the **unpublished copy** → preview link for review → owner publishes manually.
