# NetNex — Logo handover notes

Reference: NetNex Logo Design Brief — netnex.cloud. Direction 1 (Solid Cloud N), all section numbers below
refer to that brief.

## §4 — Approval

Approved on both themes (dark and light). No colour, name or tagline changed from the brief.

## §10 — Deliverables checklist

| Deliverable | Status | Files |
|---|---|---|
| Primary logo + wordmark, horizontal, with tagline, dark + light | ✅ | `dark/netnex-logo-primary-dark.svg`+`.png`, `light/netnex-logo-primary-light.svg`+`.png` |
| Primary logo, stacked, dark + light | ✅ | `dark/netnex-logo-stacked-dark.*`, `light/netnex-logo-stacked-light.*` |
| Standalone icon/symbol, no text, dark + light | ✅ | `dark/netnex-icon-dark.*`, `light/netnex-icon-light.*` |
| Favicon, SVG + PNG, 16×16 and 32×32, simplified small-size cut | ✅ | `dark/netnex-favicon-dark.svg` + `-16/-32/-48.png`, same under `light/` |
| App icon, rounded-square, safe padding, dark + light | ✅ | `dark/netnex-app-icon-dark.*`, `light/netnex-app-icon-light.*` |
| File formats — SVG master + transparent PNG, no JPG | ✅ | all of the above |
| One-page brand sheet | ✅ | `netnex-brand-sheet.png` |

### Bonus — web / PWA icon set
Not in the original checklist, included because the brand lives on a website: `web-icons/dark/` and
`web-icons/light/` each contain `favicon.ico` (16/32/48 multi-size), `apple-touch-icon.png` (180),
`icon-192.png`, `icon-512.png`, `maskable-512.png`, a `site.webmanifest`, and a ready-to-paste
`<head>` snippet. These use a simplified single-colour cut of the mark (no green accent) — standard
practice for very small system icons, consistent with the brief's own favicon-simplification allowance (§8).

## Construction notes

- Symbol built as true vector geometry (circles + rounded rect, boolean union/difference — not hand-traced
  clip art), with the N as clean negative space. No live `<text>`, no gradients, no filters, no rasters.
- Wordmark "NetNex" and the tagline are real vector letterforms (Poppins SemiBold / Regular, converted to
  paths) — not live text, so they render identically everywhere without the font installed. If this needs
  to be edited later, the font licence (Poppins, SIL Open Font License) permits this logo use.
- Colour rule honoured throughout: Neon Green appears only as the N's diagonal stroke, never as the whole
  mark and never as text (§5 hard rule).
- Audited with the logo-design skill's `svg_audit.py`: no near-miss angles, no gradients, 2-colour max per
  file, clean fill-rule="evenodd" holes.

## Minimum sizes & clear space (also on the brand sheet)

- Full horizontal logo: minimum width **120 px**.
- Stacked lockup: minimum width **96 px**.
- Icon/symbol alone: minimum **20 px**; below that, use the favicon-simple cut (good down to 16 px).
- Clear space: equal to the height of the N inside the symbol, free on all sides.

## Known limitations

- Trademark clearance was not checked — recommend a professional trademark/reverse-image search before
  wide release.
- The font outlines were constructed from Poppins (OFL-licensed); no separate logo-use licence is needed,
  but keep the attribution if redistributing the raw font files.
