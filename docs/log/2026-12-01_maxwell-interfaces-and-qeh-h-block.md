# 2026-12-01 — Maxwell motor interfaces, and the HIWIN class H block

**Role(s):** mechanical engineering, purchasing

## What changed

- **Maxwell MK2 linear motor.** The mover family and the magnet track family now say which
  mounting interface they provide, like the guides and encoders since 2026-11-30:
  - `LinearMotorMover86MountInterface`: M4 threads, 4 mm deep, in two rows 50 mm apart, at a
    35 mm pitch. All four movers (MK21 to MK24) share it; only the number of holes changes
    (3, 6, 9 or 12 per row).
  - `MagnetTrack86MountInterface`: 5.5 mm through holes in two rows 74 mm apart, at a 60 mm
    pitch, the first one 30.6 mm from the end.
  - Both name the 0.6 mm air gap and the 34 mm height of mover, gap and track together.
  The part rows now hold the full hole data, with the data sheet page.
- **HIWIN QEH15SAZAH+E2.** The class H block that the AQTUATOR stage uses has its own row now.
  Its size is the same as the class P block QEH15SAZAP+E2. Only the tolerances differ.

## Why it matters

A design can now check any motor or guide block against the interface it needs, without opening
a data sheet. Before, the library had only the class P block, so the stage pointed at a part it
does not use.

Earlier notes said the motor interface waited for hole data. The data was in the data sheet all
along, in the drawings, which are images: a text search could not find it. The STEP files agree
with the drawings on every hole position.

## What you need to do

- Download the HIWIN STEP file for QEH15SAZAH+E2 from the HIWIN product configurator. Until it is
  in `cad/original/`, the row has no CAD file.
- Design the mover screws for 4 mm of thread. The STEP file shows a 6 mm deep hole: that is the
  drilled hole, not the thread.

## How it was checked

`bash doqs.sh check` passes. The hole positions were measured on the STEP files MK2-120, MK2-300
and MK21 with FreeCAD and compared with the drawings.

<details>
<summary>Sources</summary>

- Maxwell data sheet `modules/maxwell/docs/datasheets/maxwell-mk2-iron-core-linear-motor.pdf`:
  stator size page 009, mover drawings pages 011 (MK21, MK22) and 012 (MK23, MK24).
- HIWIN catalogue GW-13-1-EN-2606-K: order code of a single block page 71, QEH15SA sizes page 75,
  accuracy classes pages 81 and 82.
- The WJM050 forcer gets no interface: it has no data sheet.

</details>
