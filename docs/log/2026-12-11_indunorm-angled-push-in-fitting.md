# 2026-12-11 — The Indunorm angled push-in fitting for 4 mm lube tube

**Role(s):** mechanical engineering, purchasing

## What changed

- New family `indunorm/angled-push-in-lube-fitting`. It holds the five angled (90°) fittings of the
  Indunorm catalogue, page 12: Schmieranschluss-M3-W, -M5-W, -M6x0,75-W, -M6x1-W and -PT1/8-W.
- Our own model of the **Schmieranschluss-M5-W**: M5 thread 3.5 mm, hex 8 mm, round body Ø8.5 mm,
  for 4 mm plastic tube. The tube leaves at 90° to the thread.
- **The tube axis is 10 mm above the seat face.** In the drawing, H (13.5 mm) runs from the thread
  end to the tube axis, and the thread is 3.5 mm long. L (15.5 mm) runs from the thread axis to the
  end of the release ring.
- Two frames: `IF_port` on the seat face at the root of the thread, and `IF_tube` at the end of
  the release ring, with Z in the direction the tube leaves.
- The THK lubrication guide links to the model.

## Why it matters

With this fitting, a 4 mm lube tube can leave a guide block sideways, close to the block. It was
drawn for the compact stage in AQTUATOR. On 2026-12-12 the compact stage left all lube fittings
out until its guide type is revised, so no machine uses this fitting now. The model stays in the
library.

## What you need to do

Nothing now. When a real fitting is here, measure it and fill in the check list. Ask Indunorm
whether the bent body turns on the hex after the fitting is screwed in. The catalogue does not say.

## How it was checked

- Indunorm Zubehör catalogue 2014, page 12, table and drawing. Read on 2026-12-11 from a copy of
  catalogue pages 6 to 13 that Niels Bosmans sent. The pages match the catalogue that the brand's
  `vendor-index.csv` lists. The copy is not committed: the catalogue is fetch-only.
- The model was built with its build script and measured: bounding box 20.12 × 9.8 × 18.4 mm (hex
  corner to release ring × release ring × thread end to the top of the release ring). It is
  symmetric about the XZ plane. The grease path is open from the thread end to the tube hole.
- Only the thread, H, H1, L, D1, D2, the hex and the nominal bore are catalogue values. The other
  sizes are estimates scaled from the drawing. Every row of the check list is `not-confirmed`.
