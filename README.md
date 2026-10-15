# Luna: Shopify OS 2.0 theme (2.5D activewear / leggings)

Built from the Canva site `2-5d-leggings-shopify-homepage` (home, `/page-2` product page, `/page-3` collection page). The Canva source and extracted copy are in `_design-source/`.

**The look is 2.5D activewear:**
- cloud, stone, blush, sage, deep plum (#351329) and graphite
- Raleway ExtraBold titles with tight tracking, DM Sans body
- tracked uppercase eyebrows
- rounded 24–40px cards and pill buttons
- layered plum-tinted shadows, offset slabs and floating pieces

The wordmark is your shop name, spaced in capitals (LUNA FLEX in the design). The collection page used Fraunces and the product page a $100 threshold. The theme unifies these on Raleway + DM Sans and $75.

## Two Canva bugs, fixed
1. **Product page hero.** In Canva the gradient frame stretched to the height of the long info column while the photo stayed fixed. That left an empty gradient area under the photo, with "Tap to zoom" stranded at the bottom. In Luna:
   - The frame wraps the photo exactly (4:5, `align-self: start`).
   - The gradient border, plum slab and offset shadow stay hugging the image.
   - "Tap to zoom" sits inside the photo's corner.
   - The gallery stays in view while you scroll.
2. **Home hero animation.** Canva floated the photos with an infinite `transform` animation. Its reduced-motion rule only shortened that loop to 0.01ms, so for anyone with reduced motion turned on (common on Windows and macOS) the photos flickered non-stop. In Luna:
   - The floats use the `translate`/`rotate` properties, never `transform`, so they can't fight hover effects.
   - They run only when motion is allowed and stand still otherwise.
   - Every piece starts from its resting position, so nothing jumps on load.
   - *Theme settings › Animations* can turn motion off entirely.

## 1. Install
1. *Online Store › Themes › Add theme › Upload zip*, then choose `leggings-theme.zip`.
2. Create the menus `main-menu` and `footer`.
3. Pick collections in these sections:
   - Movement tabs (Everyday / Training / Studio / Lounge)
   - the collection page's category pills
   - Fit compare
4. Pick a product in **Spotlight panel**. Its real sizes appear as pills, sold-out sizes struck through.
5. Install a **reviews app**. Star ratings and the product reviews section come only from the app; the theme never shows invented ratings, counts or rating bars. The home "What the community says" cards contain placeholder text; paste real quotes.
6. **Bundle builder:** "15% off for 2+" is *not* promised by the theme. If you want a bundle discount:
   - Create a matching automatic discount in Shopify admin.
   - Set *Bundle discount %* in the section; it then shows an estimate.
   - The cart always shows the real price.
7. Replace the placeholder illustrations with your photography.

## 2. Colour schemes
| Scheme | Use |
|---|---|
| 1 Cloud #f6f4ef | Page background |
| 2 Stone #efece7 | Product grid band, tech cards |
| 3 Sage #dce4d6 | Fit finder, community wall, product features/reviews |
| 4 Blush #eadfe1 | Hero, home newsletter, shade panel |
| 5 Plum #351329 | Spotlight, fit chart, result box, product newsletter, collection signup |
| 6 Graphite #232427 | Benefits strip, editorial card, bundle builder, footer |
| 7 Sage strong #b8c8ad | Accent panels |
| 8 White | Cards |

## 3. Pages (Canva order)
**Home:**
- **Luna hero:** blush band with orbs. A 2.5D stack: plum slab, main photo, bordered side photo, floating "The Forma" card, "New season" chip.
- **Benefits strip:** graphite.
- **Movement tabs:** pill tabs swap a rounded image-and-text card.
- **Leggings that hold their own:** product grid with plum "Add to cart" pills.
- **Spotlight panel:** plum, with a glow, tilted photo, "4-way stretch" chip, ✓ list and size pills.
- **Fit finder:** three pill questions, then a plum result box.
- **Editorial card:** graphite, "From studio to street".
- **Fabric tech cards:** 4 icons.
- **Shade picker:** big swatches swap the featured shade card, which links to the collection filtered by that colour.
- **Fit chart:** plum band with a size table, plus a "how to measure" dialog.
- **Community reviews.**
- **Community wall:** staggered photos.
- **Bundle builder:** graphite.
- **Blush newsletter.**

**Product:**
- **Gallery:** 76×92 thumbs beside the fixed 2.5D frame.
- **Info column:**
  - eyebrow, title, rating (app), price, description
  - round colour swatches with the colour name
  - 52×42 size boxes with "Find my size"; sold out is struck through
  - rust low-stock note
  - qty and plum Add to cart, outline Buy it now
  - four assurance icons (selectable)
  - "Delivery & returns" card: real delivery estimate and returns, with a "Shipping details" disclosure
  - +/– accordions
- **Below the info column:**
  - "Quiet details. Serious performance." (3 image cards)
  - **Fit story:** sage offset slab and the model note from metafield `custom.model_info`
  - Reviews (app)
  - Complete the look (bought together)
  - "You may also like" rail
  - Recently viewed
  - Plum newsletter

The Canva postcode checker was dropped, because a theme can't check delivery by postcode; the delivery card shows honest estimates instead.

**Collection:**
- Breadcrumb.
- **Banner:** gradient panel with an orchid blob, arch photo and tilted tag.
- **Category pills.**
- **Toolbar:** "N pieces", white Filter button and sort.
- **Grid:** rounded sticky "Filter by" sidebar, 4-column grid, and a full-width plum gradient feature tile.
- **Load more:** outline pill.
- **Fit compare:** 3 spec cards.
- Recently viewed.
- **Signup:** plum split.

## 4. New sections
`luna-hero` · `movement-tabs` · `spotlight-panel` · `fit-finder` · `shade-picker` · `fit-chart` · `community-wall` · `bundle-builder` · `fit-compare` · `fit-story`, plus the rebuilt `collection-banner`.

- Styles: `assets/section-luna.css`. Skin: `assets/luna.css`. Product: `assets/component-product.css`.
- JavaScript (fit finder, bundle builder, set builder): `assets/luna-sections.js`.

From the Sunkissed base you also get:
- set builder (bra + legging), care ritual, material story, image accordion, image marquee
- video reviews (TikTok style), multirow, multicolumn
- and the rest of the general sections, all restyled by `assets/luna-harmony.css`

## 5. Metafields (optional)
| Metafield | Purpose |
|---|---|
| `custom.model_info` | Model note (fit story, product) |
| `custom.fit_note` | Line under the size boxes (Fit note block) |
| `custom.gallery_caption` | Caption chip on the product photo |
| `custom.frequently_bought_together` | "Complete the look" products |
| `custom.material`, `custom.care_instructions` | Fabric & care accordions |

## 6. Development
- `_design-source/tools/gen_templates.py` rebuilds every JSON template and the header and footer groups, with validation. QA demo pages `index.sections-demo*.json` are git-ignored and left out of the zip.
- `validate.py` checks select and range defaults.
- `foundation.py` holds the colour schemes and settings.
- `active_copy.py` is the copy pass.
- `make_zip.py` builds the zip.

## Profit Pages add-ons
Quantity breaks, bundle, reviews and cart upsells come from the store-builder kit (`scripts/theme-addons`). After regenerating templates with `gen_templates.py`, re-run `node store-builder/scripts/theme-addons/apply.cjs <this folder> <key>` so `templates/product.json` gets its quantity-breaks and bundle blocks back.

## Keeping in step with the store builder

The store builder's copy (`store-builder/themes/luna/src`) is the live version. It has these, applied there:
- the hardening passes
- the theme editor in nine languages (`t:` keys, `locales/*.schema.json`)
- the add-ons kits in `scripts/theme-addons`, including the product-information blocks: Emoji benefits, Urgency text, Clickable discount, Shipping checkpoints and Quantity selector

This repo was synced from that copy on 2026-10-15.

After changing files here:
1. Commit, then import the theme: `node scripts/import-theme.mjs luna ../leggings-theme`
2. Key and translate any new editor labels:
   - `node scripts/theme-schema-i18n.mjs luna`
   - `railway run node scripts/i18n-translate.mjs schema`
3. Copy `themes/luna/src` back here, so the two stay identical.

Never import an older checkout of this repo: it would undo the fixes made in the app.
