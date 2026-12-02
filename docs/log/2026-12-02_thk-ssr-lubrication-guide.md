# 2026-12-02 — A guide to greasing the THK SSR15XV block through tubes

**Role(s):** mechanical engineering, purchasing

## What changed

- New page `modules/thk/docs/lubrication.md`. It answers how to grease the `SSR15XV1UU` block by
  hand through tubes: which grease, which fitting, which pump, how to connect it, and how to know
  the block has enough grease. It links to brand pages, THK sheets and videos.
- Three page images cut from THK catalogue 515-3E (pages A1-114, A1-578, A1-635), in
  `modules/thk/docs/datasheets/lubrication/`, each with a row in `modules/thk/vendor-index.csv`.
  The catalogue is already recorded as redistributable.

## What we found

- The `SSR15XV` block has grease nipple **PB1021B**, not PB107 (catalogue page A1-114). PB107 is
  only used when the LaCS scraper is fitted (page A1-578).
- THK prints no thread for PB1021B. THK's nipple sheet offers M5×0.8 nipples as its replacement,
  so the port is most likely M5×0.8. This is not confirmed.
- THK sells no tube fitting smaller than M6. HIWIN sells push-in fittings M5×0.8 to 4 mm tube,
  straight and 90°.
- THK gives no grease amount per block for the SSR15.

## What was not added

- Shops and distributors. Rule 4 of this repository keeps them out. They were given to Niels Bosmans
  in the conversation.
- No part rows for fittings, pumps or grease. Add them when a set-up is chosen.

## Open questions for THK

The port thread, the grease amount per block, mixing a soft line grease with AFB-LF, and a factory-
fitted side port. The list is at the end of the guide.

<details>
<summary>Sources</summary>

- THK catalogue 515-3E, pages A1-14, A1-114, A1-578, A1-633, A1-635.
- THK catalogue chapter A24 sheets at `https://tech.thk.com/en/products/pdf/`, read on 2026-12-02.
- `bash doqs.sh check`: all gates passed.

</details>
