# 2026-12-02 — The Leadshine EL8-EC and Inovance SV680N-INT drives and their documents are in the library

**Role(s):** electrical engineering, purchasing, legal

## What changed

The library now has two more brands of servo drive:

- **Leadshine**, family **EL8-EC** (EtherCAT): five parts, EL8-EC400F to EL8-EC2000F (400 W to
  2 kW). Two documents: the EL8-EC user manual V2.01 and the EL8 brochure.
- **Inovance**, family **SV680N** (SV680N-INT, global version, EtherCAT): eight parts, the 200 V
  standard models SV680NS1R6I-GINT to SV680NS027I-GINT (0.2 kW to 5 kW). Six documents: the
  Selection, Hardware and Function Guides of the SV680N-INT, the SV680 flyer, the older SV680N
  Function Guide A00 (2021), and the User Guide B00.

Each parts table lists power, continuous and peak current, supply, braking resistor, size and
the page it came from. The table comments explain the part number codes, so another rating can
be added as a row.

The Inovance User Guide B00 is 143 MB. GitHub refuses files over 100 MB, so it is recorded with
its checksum as fetch-only and is in `.gitignore`. Later the same day it was committed in two
parts, cut before chapter 14 (Safety Functions): 62 MB and 86 MB, pages unchanged.

## Decisions

Inovance's guides forbid copying without written consent. Leadshine's documents say nothing,
and silence is not permission. Both are shared under ADR-004 (share until the brand objects),
like Copley and Kollmorgen. Niels Bosmans approved this on 2026-12-02.

## Open

- Save the dated copies of the terms in `stoq-private/evidence/leadshine/` and
  `stoq-private/evidence/inovance/`, and our copy of every file in `stoq-private` at the same path.
- The download addresses were not kept. Add them when the files are fetched again.
- Leadshine gives two rated currents for the EL8-EC1500F: 9.1 A (manual) and 9.5 A (brochure).
