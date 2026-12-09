
# Perspective Typography — design reference (MrLarus, 2026-09-05)

Source: x.com/MrLarus/status/2096442563385290804 — 4 techniques giving oversized type depth/motion:
1. **DROP** — vertical fall
2. **PASSAGE** — deep occlusion (type threading through structures)
3. **BEND** — S-curve motion
4. **RISE/FALL** — opposing directions

Example images saved in this folder.

## House applications
- **Machine Room thumbnails**: perspective-drop numbers ("$8,000,000,000" falling off a cliff edge) = stronger than flat bold text; PIL can fake DROP (per-line vertical offsets + skew) and RISE/FALL cheaply
- **7 Sins-style IG slides**: BEND/PASSAGE for cover slides — breaks the flat-grid look
- **localbiz2pitch / offer pages**: DROP for hero prices, PASSAGE for section headers
- Note: full 3D perspective type = image-gen territory (garbles text — known issue). Use image-gen only for the BACKGROUND structure, overlay PIL text for legibility.
