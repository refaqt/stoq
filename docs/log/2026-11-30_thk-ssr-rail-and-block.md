# 2026-11-30 — A THK SSR15X rail and SSR15XV block, with assembly frames

**Role(s):** mechanical engineering, purchasing, legal

## What changed

THK is a new brand in the library, with two families:

- `ssr-rail`: the SSR15X-418LY rail, 418 mm long, with holes for M4 bolts.
- `ssr-xv-block`: the SSR15XV1UU block, the short SSR block with end seals.

Both have the STEP file from the CADENAS portal and a FreeCAD part with hidden mounting frames.
The THK LM Guide catalogue (515-3E) is in `modules/thk/docs/datasheets/`.

| Part | Frame | Where | For |
| --- | --- | --- | --- |
| Rail | `IF_mount_bottom` | Bottom face, on the first hole | Fixing the rail to the base |
| Rail | `IF_block` | Bottom centre line, at the rail start | The block |
| Block | `IF_rail` | Bottom of the rail, centre line, under the start of the block body | Joins `IF_block` |
| Block | `IF_mount_top` | Top face, centre of the hole pattern | Fixing the carriage to the block |

The frames follow the HIWIN EG rail and QE block: X along the rail, Z up, except on `IF_mount_top`,
where Z points down into the block. So a THK block can take the place of a HIWIN block in an assembly
with the same joints.

## Why it matters

The compact stage can use the THK guide. Nothing in the compact stage was changed yet.

The THK CAD files carry an open licence (CC BY-ND 4.0), so we may share them unchanged. That is a
stronger basis than for the other brands, where we share until the brand objects.

## Next Steps

- Niels Bosmans approves the two terms reviews in the pull request, including the reading that a
  FreeCAD part with added frames is not an adaptation under CC BY-ND 4.0.
- The private copies are in `stoq-private`, at the same paths, with the evidence in
  `evidence/thk/`: CADENAS terms page, CC BY-ND 4.0 legal code, the two download notes, THK terms
  of use and catalogue page, all printed on 2026-11-30. The catalogue row there is `internal`.
- THK sells rail and block only as one set: `SSR15XV1UU+418LY` (confirmed by Niels Bosmans). The
  rows use the names of the separate CAD files, so the library has no row yet for the thing we
  order. How to record a set in doqs, the compact stage bill of materials and maqers is still open.
  The catalogue does not explain `(GK)` in the CADENAS file names.
- The LM Systems SSR brochure was not added. It is a distributor's copy of the SSR pages of an older
  catalogue edition, and the full THK catalogue is in the library.

<details>
<summary>Technical notes</summary>

- Files: `modules/thk/modules/ssr-rail/cad/parts/SSR15X-418LY.FCStd` and
  `modules/thk/modules/ssr-xv-block/cad/parts/SSR15XV1UU.FCStd`. Each holds an `App::Part` labelled
  with the part number (its `License` field names CC BY-ND 4.0), the imported shape `THK_<pn>` and
  the frames as `Part::LocalCoordinateSystem`, attached `FlatFace` to the part's `XY_Plane`.
- The shapes keep the CADENAS axes: X along the rail, Y up, Z across. Rail bottom at y = 0.
  Rail: x = -29 … 389, holes at x = 0 + 60·k (7 holes). Block body: x = ±20.15, y = 4.5 … 24,
  z = ±17; the grease nipple reaches x = -25.65. Block holes: 2 × M4 at x = 0, z = ±13.
- Frame offsets: rotation -90° around X (frame Z = part +Y); `IF_mount_top` +90° around X.
- Checked against catalogue 515-3E, A1-113 to A1-120: rail W1 15, M1 12.5, pitch 60, holes
  4.5 × 7.5 × 5.3, G = 29; block W 34, M 24, L 40.3, B 26, 2 holes. All match the models.
- Test fit: block `IF_rail` on rail `IF_block` puts the block body at the rail start, at 24 mm
  installation height.
- Built in the FreeCAD 1.1 window and saved there, so the files have view data. The frames are
  hidden in `Document.xml` and in `GuiDocument.xml`.
- Mass: rail 1.2 kg/m × 0.418 m = 502 g; block 0.08 kg (A1-115).
- `doqs add-part` was not used. The files and rows were written by hand in both libraries.
- `bash doqs.sh check` passes.

</details>
