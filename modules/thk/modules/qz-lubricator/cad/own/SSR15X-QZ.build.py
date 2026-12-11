"""Our own model of the THK QZ Lubricator on one end of an SSR15X LM block.

THK fits the QZ to the end of the block. One QZ adds 9.5 mm to the block
length: catalogue 515-3E gives L = 40.3 mm with UU seals (A1-114) and 59.3 mm
with a QZ on both ends (A1-592). The catalogue has no drawing of the QZ
outline, so the outline is an estimate. It is drawn by us and is not taken
from the THK model. All values are in `SSR15X-QZ.params.csv`. Rebuild headless
from the library root with

    FreeCADCmd modules/thk/modules/qz-lubricator/cad/own/SSR15X-QZ.build.py

Axes: the same as the block frame IF_lube_port of thk/ssr-xv-block. The origin
is on the grease nipple axis, on the face that sits against the block. Z points
out of the block, X points up, Y across the rail.
"""

import sys
from pathlib import Path

try:
    _HERE = Path(__file__).resolve().parent
except NameError:  # exec()'d from the FreeCAD console
    _HERE = Path.cwd()


def _doqs_scripts(start):
    for base in [start, *start.parents]:
        candidate = base / "doqs" / "scripts"
        if (candidate / "cad_build.py").is_file():
            return candidate
    raise RuntimeError(f"doqs/scripts/cad_build.py not found above {start}")


sys.path.insert(0, str(_doqs_scripts(_HERE)))

from cad_build import bind, body, frame, main  # noqa: E402

#: The axes and origin of this model.
AXES = "Z out of the block from the block end face (Z = 0) to the outer face of the QZ; X up; origin on the grease nipple axis."

DERIVED = [('axis_h', '=blk_m - nip_n', 'Height of the nipple axis above the rail foot'),
    ('x_top', '=nip_n - qz_top_gap', 'Top of the QZ, above the nipple axis'),
    ('x_bottom', '=blk_h3 + qz_bottom_gap - axis_h', 'Bottom of the QZ, under the nipple axis (negative)'),
    ('qz_h', '=x_top - x_bottom', 'Height of the QZ'),
    ('x_rail_top', '=rail_m1 - axis_h', 'Top of the rail channel (negative)'),
    ('channel_h', '=x_rail_top - x_bottom', 'Height of the rail channel'),
    ('r_hole', '=qz_hole_d / 2', 'Radius of the grease hole')]


def _clear(doc):
    """The .FCStd is generated output: rebuild it from nothing every time."""
    while doc.Objects:
        top = [o for o in doc.Objects if not o.InList] or doc.Objects
        for obj in top:
            if hasattr(obj, "removeObjectsFromDocument"):
                obj.removeObjectsFromDocument()
            if obj.isValid() and doc.getObject(obj.Name):
                doc.removeObject(obj.Name)


def _params_sheet(doc, params):
    sheet = doc.addObject("Spreadsheet::Sheet", "Params")
    sheet.set("A1", "alias")
    sheet.set("B1", "value")
    sheet.set("C1", "note")
    row = 2
    for alias, value in params.items():
        sheet.set(f"A{row}", alias)
        sheet.set(f"B{row}", str(value))
        sheet.setAlias(f"B{row}", alias)
        row += 1
    for alias, expr, note in DERIVED:
        sheet.set(f"A{row}", alias)
        sheet.set(f"B{row}", expr)
        sheet.set(f"C{row}", note)
        sheet.setAlias(f"B{row}", alias)
        row += 1
    sheet.set(f"A{row + 1}", "Change values in SSR15X-QZ.params.csv and rebuild.")
    return sheet


def build(doc, params):
    _clear(doc)
    _params_sheet(doc, params)
    doc.recompute()

    qz = body(doc, "QZ")
    case = qz.newObject("PartDesign::AdditiveBox", "Case")
    bind(case, "Length", "Params.qz_h")
    bind(case, "Width", "Params.qz_w")
    bind(case, "Height", "Params.qz_l")
    bind(case, "Placement.Base.x", "Params.x_bottom")
    bind(case, "Placement.Base.y", "-Params.qz_w / 2")
    channel = qz.newObject("PartDesign::SubtractiveBox", "RailChannel")
    bind(channel, "Length", "Params.channel_h")
    bind(channel, "Width", "Params.rail_w1")
    bind(channel, "Height", "Params.qz_l")
    bind(channel, "Placement.Base.x", "Params.x_bottom")
    bind(channel, "Placement.Base.y", "-Params.rail_w1 / 2")
    hole = qz.newObject("PartDesign::SubtractiveCylinder", "GreaseHole")
    bind(hole, "Radius", "Params.r_hole")
    bind(hole, "Height", "Params.qz_l")

    # Sits against the block: on the nipple axis, on the block end face.
    # The same axes as the block frame IF_lube_port.
    frame(doc, "IF_block", x="0", y="0", z="0")
    # The grease port, passed through: on the nipple axis, on the outer face.
    frame(doc, "IF_lube_port", x="0", y="0", z="Params.qz_l")


# Keep this line as it is. FreeCADCmd 1.1 sets __name__ to the file name,
# so a test on "__main__" would skip the build without a word.
main(build, globals(), cad_dir=_HERE)
