# 2026-12-02 — A guide to greasing the THK SSR15XV block through tubes

**Role(s):** mechanical engineering, purchasing

## What changed

- New page `modules/thk/docs/lubrication.md`. It answers how to grease the `SSR15XV1UU` block by
  hand through tubes: which grease, which fitting, which pump, how to connect it, and how to know
  the block has enough grease. It links to brand pages, THK sheets and videos.
- Four page images cut from THK catalogue 515-3E (pages A1-114, A1-578, A1-635) and THK sheet
  A24-36, in `modules/thk/docs/datasheets/lubrication/`, each with a row in
  `modules/thk/vendor-index.csv`. THK's catalogues are already recorded as redistributable.

## What we found

- The `SSR15XV` block has grease nipple **PB1021B**, not PB107 (catalogue page A1-114). PB107 is
  only used when the LaCS scraper is fitted (page A1-578).
- PB1021B has no thread. It is a drive-in nipple: a smooth Ø4 mm pin in a Ø4 mm hole (THK sheet
  A24-36). A first version of the guide said M5×0.8; that was wrong. See the mistake note
  [2026-12-02_grease-nipple-code-read-as-thread.md](../mistakes/2026-12-02_grease-nipple-code-read-as-thread.md).
- Indunorm, a THK distributor, sells tube fittings for blocks with PB1021B: Schmieranschluss-M5-W
  (90°) and -M5-G (straight), for 4 mm plastic tube. How the M5 thread goes into the Ø4 hole (tap
  it, or use Indunorm's Adapter-PB1021-M5) is still open.
- THK sells no tube fitting smaller than M6.
- An Indunorm manual for THK guides (2017) gives 0.25 g of grease per refill for an SSR15V block,
  in at least four portions, and 2–3 times that for the first fill.
- UU in a THK part number means end seals on both ends. They are not lubrication units.

## What was not added

- Shops and distributors. Rule 4 of this repository keeps them out. They were given to Niels Bosmans
  in the conversation.
- No part rows for fittings, pumps or grease. Add them when a set-up is chosen.

## Open questions for THK

How to fit the M5 fitting in the Ø4 hole, whether 0.25 g holds for the SSR15XV, the pressure the
fitting holds, mixing a soft line grease with AFB-LF, and a factory-fitted side port. The list is at the end of the guide.

<details>
<summary>Sources</summary>

- THK catalogue 515-3E, pages A1-14, A1-114, A1-578, A1-633, A1-635.
- THK catalogue chapter A24 sheets at `https://tech.thk.com/en/products/pdf/`, read on 2026-12-02.
- Indunorm Zubehör catalogue 2014 (pages 6–13, sent by Niels Bosmans) and Indunorm installation and
  maintenance manual for THK guides, 06/2017, pages 9–10.
- `bash doqs.sh check`: all gates passed.

</details>
