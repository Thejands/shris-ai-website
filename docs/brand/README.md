# Shris AI brand mark

![Shris AI](../../public/brand/svg/shris-lockup.svg)

**Symbol "Kolam".** A kolam is the line drawing made on South Indian thresholds every morning: one unbroken line looping round a grid of dots. Here there are four dots, standing for callers, languages and dialects. One line loops 270° round each dot and meets its neighbours in a cusp, so the whole mark is a single closed line with no start or end, like a *sikku* kolam. That line is the one live conversation Shris holds across every accent and language. The mark is Indian, which suits a sovereign platform, and it stands on a point (a diamond): upright, it would read as the Mac ⌘ key.

Chosen after three rounds of concepts. The finalists (Cochlea, Duplex Weave and the round-1 Shirorekha) are on the board, with the reasons each was set aside.

It replaces the earlier marks: a dark favicon tile with a gold ring, a gold arc and a blue dot, and a different indigo-arc motif in the header. The site had no single mark, and the arc-and-dot pattern was generic.

- **Design file:** Figma "Thejands Products – Logo & Brand Mark", page *Shris AI* (https://www.figma.com/design/9QkpwJWnm9cPtiezEzcuDb). The full presentation board (concepts, construction, lockups, icons and usage) is in [`shris-brand-board.svg`](shris-brand-board.svg). Drag it onto that page to get editable layers.
- **Generator:** [`generate_brand.py`](generate_brand.py) rebuilds every asset, the root icons and `src/components/brand/logo-paths.ts`. Its header lists the command.

## Geometry
- **Symbol** (32-unit grid): four dots on the axes, 7.97 units from the centre. Each loop has a centre-line radius of 5.63 and a line weight of 2.8, and leaves out the quarter facing the centre, so neighbouring loops meet on the diagonals. Dot radius 2.03. Outer reach 15 (drawn area 1–31). Circles only, built by `kolam()` in the generator.
- **Optical small variant** (`SYMBOL_SMALL_PATHS`, used from 16 to 23 px): a 16-unit grid with a heavier line (2.3 px) and slightly smaller dots, so the four holes stay open. `ShrisSymbol` switches to it automatically below 24 px.
- **16 px favicon:** a dot cannot fit inside a 3 px loop, so this one size draws the line only (pixel-checked).
- **Wordmark:** Plus Jakarta Sans by Tokotype (**SIL Open Font License 1.1**), which is the site's own display font. "Shris" is set in SemiBold 600 and "AI" in Regular 400, with −1% tracking, outlined to paths.
- **Lockup:** the cap height is 16 of the symbol's 32 units, centred on the symbol (baseline at y 24), with a 6-unit gap. The lobe is round, so 6 units reads like 7 next to a straight edge.

## Colours (from `src/styles/tokens.css`)
| Role | Token | Hex | OKLCH |
| --- | --- | --- | --- |
| Symbol on light | `--shris-indigo` | #6366F1 | oklch(0.585 0.204 277.1) |
| Symbol on dark | `--shris-indigo-light` | #818CF8 | oklch(0.680 0.158 276.9) |
| Wordmark on light | `--shris-navy-950` | #0B0E17 | oklch(0.165 0.020 269.9) |
| App tile, dark backgrounds | `--shris-navy-900` | #111625 | oklch(0.203 0.031 269.4) |

**Contrast (WCAG 2.2).**
- The wordmark is 19.3:1 on white, 18.6:1 on #FAFBFF, and 18.0:1 in white on #111625 (AA and AAA).
- The symbol is 4.47:1 on white and 6.04:1 (light indigo) on #111625. Both clear the 3:1 minimum for graphics.
- Indigo is just under AA for small text, so never set the wordmark in it.

## Usage
- **Clear space:** keep 2X on every side, where X is half the symbol's height.
- **Minimum sizes:** the lockup should be at least 24 px tall on screen (8 mm in print). The symbol should be at least 16 px, using the small variant below 24 px.
- **Don't:**
  - stand it on a side (it turns into the ⌘ key);
  - drop the dots (only the 16 px favicon may);
  - recolour single loops or dots;
  - add glows, gradients or shadows;
  - re-type the wordmark.

## Files (`public/brand/`)
- `svg/`: symbol, symbol-small, wordmark and lockup, each in colour, `-dark`, `-black` and `-white`.
- `png/`: the symbol at 64 to 1024 px, the lockup at @1x/@2x/@4x, and the wordmark at @2x.
- `icons/`:
  - `favicon.ico` (16/32/48), `favicon.svg`, `favicon-16/32/48.png`;
  - `apple-touch-icon.png` (180, full bleed);
  - `icon-192/512` (rounded r112);
  - `icon-maskable-192/512` (mark inside the 80% safe zone).
- `social/`: `og-image(-dark).png` at 1200 × 630, and `avatar-400.png`.
- At the root of `public/`: `favicon.ico`, `favicon.svg`, `apple-touch-icon.png`, `og-image.png` / `.svg` and `site.webmanifest`.

## In code
- `src/components/brand/BrandWordmark.astro` is the lockup plus the "A Thejands Company" tagline, used in the header and footer. Pass `tone="dark"` on dark backgrounds.
- `src/components/brand/ShrisSymbol.astro` is the symbol alone, drawn in `currentColor` and set through the `color` prop (a token).

## Originality
Searched logo, stock and image sources in December 2026 for quatrefoils, four-circle clovers, kolam logos and interlocking rings. There was no close match for the Kolam mark:
- the nearest stock art (Shutterstock 2853119661, a negative-space quatrefoil star; 4227711483, a four-lobed outline with lines inside) is a different shape;
- the quatrefoil itself is a centuries-old public-domain ornament, and the four dots in the lobes are the ownable part;
- a company called Kolam (kolamglobal.com) uses an unrelated looped wordmark, so don't use the word "Kolam" in Shris's own name or taglines;
- no overlap with Thejands' Yaazh AI or ConvoSphere marks.

The full notes, including why Duplex Weave was dropped, are in [`shris-originality-check.md`](shris-originality-check.md).

**This is not a trademark clearance.** Run a professional search before registering or launching: IP India classes 9, 38 and 42, USPTO and WIPO.

The voice runtime (`../Shris-ai-app`) is a JSON API with no UI or docs pages, so it has no logo assets.
