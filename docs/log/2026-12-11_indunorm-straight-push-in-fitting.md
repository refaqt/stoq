# 2026-12-11 — The Indunorm straight push-in fitting for 4 mm lube tube

**Role(s):** mechanical engineering, purchasing

## What changed

- New family `indunorm/push-in-lube-fitting`. It holds the five straight push-in fittings of the
  Indunorm catalogue, page 11: Schmieranschluss-M3-G, -M5-G, -M6x0,75-G, -M6x1-G and -PT1/8-G.
- Our own model of the **Schmieranschluss-M5-G**: M5 thread 3.5 mm, hex 8 mm, body Ø8 mm,
  overall length 16 mm, for 4 mm plastic tube. It has two frames: `IF_port` on the seat face at
  the root of the thread, and `IF_tube` at the tube end.
- The THK lubrication guide links to the model. It also says that a machine may use its own angled
  part in the nipple hole when the Indunorm adapter is too long. That part is not in STOQ, because
  STOQ holds only bought parts.

## Why it matters

The compact stage has no room in front of the guide blocks for the Indunorm adapter with a
fitting. It will use its own angled part with this straight fitting on top. The CAD now shows the
real size of the fitting.

## What you need to do

Nothing now. When a real fitting is here, measure it and fill in the check list. The lengths of
the hex, the flange and the release collar are estimates from the drawing.

## How it was checked

- Indunorm Zubehör catalogue 2014, page 11, table and drawing, read again on 2026-12-11.
- The model was built with its build script and measured: bounding box 9.24 × 8 × 16 mm (the hex
  over its corners × over its flats × the length), thread 3.5 mm below the seat face. No free
  sketches, no typed sizes. Every row of the check list is `not-confirmed`.
- `bash doqs.sh check`: all gates pass.
