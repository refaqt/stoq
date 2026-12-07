# 2026-12-03 — Akribis answered the open questions on the Agito drives

**Role(s):** electrical engineering, purchasing

## What changed

The AGD155 and AGD156 records now hold the answers Akribis sent on
2026-12-03:

- The BiSS C encoder clock is 2 MHz, not 1 MHz as in the manuals. It cannot be
  changed.
- The temperature input reads about 1000 to 1460 ohm, with 3.3 V on the sensor.
  Akribis cannot say whether the PTC chain of the MAXWELL MK21 motor works in
  thermostat mode. It may trip too early.
- Both drives use the same EtherCAT ESI file. It is on the AGD155-EC page of
  the Agito web site.
- The connector kits are AGD155-AF-CKS2 and AGD156-EC-CKS2. They hold the signal
  connectors. The STO bypass plug and the power connectors come with each
  drive.

## Why it matters

The motor temperature is still an open risk for the linear motor stage. With
the ESI file we can check the EtherCAT set-up for the IgH EtherLab master
before we order.

## Next Steps

- Test the MK21 PTC chain on the temperature input, or plan a separate
  temperature relay.
- Load the ESI file into IgH EtherLab and check the PDO mapping and the
  distributed clock settings.
- Akribis says PT1000 is only on the AGD155, but the AGD156 manual lists it.
  Ask when it matters.

## Related

- [2026-11-20_agito-drive-records.md](2026-11-20_agito-drive-records.md)
