# 2026-12-14 — The NBK SLEC-B eccentric clamping screw

**Role(s):** mechanical engineering, purchasing

## What changed

- New brand `nbk` (NABEYA BI-TECH KAISHA) and new family `nbk/slec-b`. It holds the five sizes of
  the NBK catalogue, page 696: SLEC-M3-B, -M4-B, -M5-B, -M6-B and -M8-B.
- Our own model of the **SLEC-M4-B**: a round head Ø7 × 3 mm that sits 0.4 mm off the screw axis,
  a guide Ø4.5 × 5 mm under the head, and an M4 thread 7 mm long.
- One frame, `IF_head_bottom`: on the screw axis, in the plane of the head underside. Z points out
  of the head. X points to the side where the head stands out most (the eccentric mark).
- The other sizes are `fetch-only`: NBK offers their CAD files on its own website.

## Why it matters

When you turn the screw, the side of the head moves by up to 2 × 0.4 = 0.8 mm and pushes a part
sideways. The guide under the head takes that side load, not the thread. AQTUATOR uses the M4
size to pull the seal strip of the compact stage tight before the strip is clamped.

## What you need to do

- Find the NBK terms for CAD downloads and record the link in `modules/nbk/okh.toml`. The NBK site
  refused automated reads on 2026-12-14, so only the company site is recorded now.
- When a real screw is here, measure it and fill in the check list.

## How it was checked

- NBK catalogue page 696, dimension table and installation table, read on 2026-12-14 from the
  catalogue page that Niels Bosmans sent. The page is not committed.
- The model is our own (route C). No NBK CAD file was opened.
- The model was built with its build script and measured: bounding box 7.8 × 7 × 15 mm, mass
  2.22 g at 7.85 g/cm³ (the catalogue gives 1.9 g; the model has no socket and a full-diameter
  thread). It is symmetric about the XZ plane.
- `bash doqs.sh check` passed.
- Only D1, L1, L2, d, L3 and e are catalogue values. The socket and the eccentric mark are not
  drawn. Every row of the check list is `not-confirmed`.
