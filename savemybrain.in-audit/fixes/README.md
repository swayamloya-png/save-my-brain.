# Ready-to-Paste Fix Kit: savemybrain.in

Audit date: 2026-12-01. Every file uses facts observed on the live site only. **Nothing here is `ready_to_paste` until the TO CONFIRM items below are settled** (they affect legal entity names, credentials and returns).

| # | File | Where it goes (Shopify) | Impact | Effort |
|---|------|-------------------------|--------|--------|
| 01 | `01-organization-schema.jsonld` | Online Store → Themes → Edit code → `layout/theme.liquid`, inside `<head>` in a `<script type="application/ld+json">` tag. **Replace** the theme's existing Organization block rather than adding a second one. | Medium | Low |
| 02 | `02-product-schema.jsonld` | Only needed for `/products/focus-student` (no Product schema today). Prefer fixing the template so the theme outputs Product JSON-LD for every product, or paste into a product-specific section. | High | Low |
| 03 | `03-robots-or-llms.txt` | `templates/robots.txt.liquid` (Content-Signal line, **owner decision required**) and the existing `/llms.txt` source (format fixes). | Low | Low |
| 04 | `04-titles-and-descriptions.csv` | Shopify admin → each product / page / blog post → *Search engine listing* → Page title + Meta description. 55 rows; titles ≤60 chars, descriptions 140–155 chars. Bulk option: Matrixify or Shopify bulk editor. | High | Low |
| 05 | `05-copy-and-offsite.md` | About page, founder bio, Instagram/LinkedIn/YouTube/X bios, Google Business Profile (if created). | Medium | Medium |

## TO CONFIRM (before deploying)

1. **Legal manufacturer vs marketer**: Product schema says *Walpar Wellness Private Limited*; `/pages/ingredients` says *Anitya Mind Pvt Ltd*. Must also match the FSSAI label.
2. **Dr. Annie Jain**: exact qualification (site says "Homeopathic doctor") and registration number. **Dr. Shuchi Arora**: qualification.
3. **Swayam Loya**: public title. Use "Pharmacy student, BITS Pilani / Entrepreneur in Residence", **not "Pharmacist"**, unless registered with a State Pharmacy Council.
4. **Mihika Degwekar**: role/credentials; she authors 8 posts but has no About entry.
5. `foundingDate`, Google Play app listing URL, and the **official** social handles (4 different handles found).
6. GTINs for the 2-month and 3-month variants (only the 1-month variant has barcode 884400804761); unique SKUs for the student pack.
7. Return policy: schema says `MerchantReturnNotPermitted`; refund policy allows refunds for damaged items.
8. Student pack: intended status (live or retired), pricing (₹749 vs ₹899 for 1 month) and pack size.
9. 1-month compare-at price ₹1,099: set it in Shopify or remove the strike-through.
10. `ai-train` preference for the Content-Signal line in robots.txt (today all AI training is allowed by default).
11. **FSSAI / ASCI legal review** of every claim quoted in `../findings/content.md` and `../findings/ecommerce.md`.

## Verify after deploying

- Google Rich Results Test and validator.schema.org on `/`, `/products/focus`, `/products/focus-student`.
- Search Console → URL Inspection → *Test live URL* for the same three pages.
- Re-crawl: `claude-seo run crawl_site.py https://savemybrain.in/` and check `title_len` ≤ 60 and `desc_len` 140–160.
