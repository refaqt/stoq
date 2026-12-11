# 2026-12-10 — The Indunorm adapter for the THK grease nipple hole

**Role(s):** mechanical engineering, purchasing

## What changed

- The THK lubrication guide had an open question: how does an M5 tube fitting go into the plain
  Ø4 mm nipple hole of the SSR15XV block? Indunorm's own catalogue answers it. On page 10 the
  **Adapter-PB1021-M5** carries a star, and the footnote says it is for the tube fittings on pages
  11 and 12. So the guide now says: adapter in the nipple hole, fitting in the adapter.
- New brand `indunorm`, with the family `grease-nipple-adapter`. It holds the rows
  Adapter-PB1021-M5 and Adapter-PB1021-M5-E, and our own model of Adapter-PB1021-M5, drawn from
  page 10.
- The THK SSR15XV1UU block model has a new hidden frame `IF_lube_port` at the nipple hole. An
  adapter or a fitting joins to it.
- The guide said the PB1021B pin is 5.5 mm long. THK's drawing shows 4.5 mm: 5.5 mm is the part
  that sticks out of the block. This is corrected.

## Why it matters

The CAD can now show what we will buy: the adapter with the fitting, not a fitting in a thread
that the block does not have. The adapter puts the fitting 11 mm out from the end face of the
block, where the THK nipple sticks out 5.5 mm.

## What you need to do

Ask Indunorm the open questions at the end of the guide. The most important one: does the 7 mm pin
of the adapter go fully into the hole of the SSR15XV, and is it pressed in or glued? The THK
nipple pin is 4.5 mm long.

## How it was checked

- Indunorm Zubehör catalogue 2014, pages 10 to 13, read again on 2026-12-10. THK sheet A24-36 and
  catalogue 515-3E, pages A1-114 and A1-115.
- The model was built with its build script and measured: bounding box 8 × 8 × 18 mm, pin Ø4 ×
  7 mm, body Ø8 × 11 mm, bore Ø2 mm, M5 hole drilled 7 mm deep. No free sketches, no typed sizes.
  It is not compared with a real adapter yet: every row of the check list is `not-confirmed`.
- In the THK model, the nipple axis is 4.5 mm under the block top and the nipple sticks out 5.5 mm.
  This matches N and E in the catalogue. The new frame sits on that axis, on the end face.
- `bash doqs.sh check`: see the pull request.

<details>
<summary>Technical notes</summary>

- Files: `modules/indunorm/modules/grease-nipple-adapter/cad/own/Adapter-PB1021-M5.*`. Axes: Z
  along the adapter, origin on the shoulder face, pin to −Z. Frames `IF_block` (shoulder face, Z
  away from the pin) and `IF_port` (outer end face, Z out of the M5 hole).
- `IF_lube_port` on the SSR15XV1UU: at x = −20.15 mm, y = 19.5 mm, z = 0 in the CADENAS axes. Frame
  Z = −X of the part (out of the block), frame X = +Y (up). Added and saved in FreeCAD 26.3 with a
  window (on a virtual screen), so the file keeps its view data; the frame is hidden.
- The THK model keeps its own nipple: it is a separate solid inside the CC BY-ND shape, and we do
  not change that shape. In an assembly the nipple and the adapter overlap.
- The Indunorm catalogue is `fetch-only`: Indunorm's imprint says copying its pages needs express
  permission. Its address and checksum are in `modules/indunorm/vendor-index.csv`; the path is in
  `.gitignore`. No `[[terms-review]]` was added, because no Indunorm file is stored. This follows
  the Festo brand.
- Whether Indunorm makes the adapter or only sells it is not confirmed (see the aqtuator log of
  2026-12-01 on these catalogue pages).
- The thread depth L1 = 5 mm and the drilled depth L4 = 7 mm are read from the drawing on page 10.
  The tap drill Ø4.2 mm for M5 is from ISO 2306.

</details>
