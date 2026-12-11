# 2026-12-11 — A QZ lubricator on one end of the THK SSR15X block

**Role(s):** mechanical engineering, purchasing

## What changed

- New family `thk/qz-lubricator` with our own model of **one QZ lubricator for the SSR15X**. It
  is 9.5 mm long, with an outline around the rail and a Ø4 hole on the grease nipple axis.
- It has two frames. `IF_block` mates the block frame `IF_lube_port`. `IF_lube_port` on the outer
  face takes the part that went into the nipple hole.
- The THK lubrication guide has a new section 9, "A QZ lubricator on one end", and a new
  question for THK.

## Why it matters

The compact stage will use SSR15XV blocks with a QZ on the end that faces the middle of the
carriage. The CAD must show the longer block. The THK block model is CC BY-ND 4.0, so we may not
share a stretched copy of it. The QZ is therefore our own separate part, fixed to the end of the
unchanged THK block.

## What you need to do

- Ask THK for the order code of an SSR15XV block with a QZ on one end only.
- Ask THK to confirm in writing what they said by phone: the grease port may go through the QZ
  into the nipple hole. Ask for the hole size.
- When a real block with QZ is here, measure the QZ and fill in the check list.

## How it was checked

- THK catalogue 515-3E: L = 40.3 mm with UU (A1-114), 59.3 mm with QZUU (A1-592), so one QZ adds
  (59.3 − 40.3) / 2 = 9.5 mm. A1-589 and A1-637 for what the QZ does.
- The model was built with its build script and measured: bounding box 18.6 × 32.8 × 9.5 mm
  (height × width × length), volume 4607.63 mm³. No free sketches, no typed sizes. The outline is
  an estimate and every row of the check list is `not-confirmed`.
- `bash doqs.sh check`: all gates pass.
