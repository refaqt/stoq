# 2026-12-08 — LAMOTION answered on the supply current of the ABS read head

**Role(s):** electrical engineering, purchasing

## What changed

The parts row of the LAMOTION ABS read head (`AL32B050-30MUL`) now holds the maker's answer on its
supply current. LAMOTION's engineering team wrote:

- The supply is 5 V ± 10 %. The head needs at least 4.5 V at its connector.
- At power-up the head draws more current. The **peak is below 350 mA**.
- LAMOTION advises a drive with an encoder supply of **about 500 mA**, for margin. A drive with a
  200 mA encoder supply may not be enough. Check each drive.
- An extension cable causes a voltage drop. Check it from the cable length, the conductor
  material and the cross-section.

For one drive with an encoder supply below 200 mA, and a 3 to 5 m extension cable with 0.25 mm²
copper wires (two wires each for 5 V and 0 V), LAMOTION confirmed on 2026-12-08 that the head
works.

## Why it matters

The data sheet gives only "below 350 mA". Many servo drives give 200 mA or less on the encoder
port. The answer says what to check before a drive is chosen for this head.

## Next Steps

- LAMOTION has not yet given the running current after start-up, how long the start-up peak
  lasts, or the conductor size and resistance of the head cable. Add them to the row when they
  come.
- The confirmation for the 200 mA drive is a short written answer without numbers. Measure the
  voltage at the head at the first power-up.

<details>
<summary>Sources</summary>

- Written answers from LAMOTION's engineering team, received by 2026-12-08, and a chat on
  2026-12-08 that confirmed the case above.
- LAMOTION ABS data sheet V1.44 (already in the library): supply 5 V ± 10 %, below 350 mA.

</details>
