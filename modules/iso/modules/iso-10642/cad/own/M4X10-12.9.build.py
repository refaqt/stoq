"""Our own ISO 10642 hexagon socket countersunk head screw, M4 x 10, 12.9.

A standard part has no brand model, so this model is ours. The sizes are in
`M4X10-12.9.params.csv`. Change a value there and rebuild headless from the
library root:

    FreeCADCmd modules/iso/modules/iso-10642/cad/own/M4X10-12.9.build.py

The head is a 90 degree cone. It starts at the shank diameter d at the head
bottom (k under the head top) and stops at the real head diameter dk; a short
cylinder of dk reaches the head top. This is the theoretical cone, so a
countersink drawn for k and d fits it. The thread and the hexagon socket are
not modelled (see `M4X10-12.9.features.csv`).

Axes: Z along the screw axis, pointing from the end to the head. The origin is
on the axis in the plane of the head top, so the screw runs from Z = -l to 0.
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
AXES = (
    "Z along the screw axis, pointing from the end to the head; origin on the "
    "axis in the plane of the head top. The screw runs from Z = -l to Z = 0."
)

DERIVED = [
    ("shank_r", "=screw_d / 2", "Radius of the shank"),
    ("head_r", "=head_dk / 2", "Radius of the real head"),
    ("cone_h", "=(head_dk - screw_d) / 2", "Height of the 90 degree cone from d to dk"),
    ("rim_h", "=head_k - (head_dk - screw_d) / 2", "Height of the short cylinder of dk at the head top"),
    ("z_end", "=-screw_l", "Position of the end of the screw on the axis"),
    ("z_head", "=-head_k", "Position of the head bottom: the cone reaches d here"),
    ("z_rim", "=-(head_k - (head_dk - screw_d) / 2)", "Position where the cone reaches dk"),
]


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
    sheet.set(f"A{row + 1}", "Source: ISO 10642, designation ISO 10642 - M4 x 10 - 12.9. "
              "Change values in M4X10-12.9.params.csv and rebuild.")
    return sheet


def build(doc, params):
    _clear(doc)
    _params_sheet(doc, params)
    doc.recompute()

    screw = body(doc, "Screw")
    shank = screw.newObject("PartDesign::AdditiveCylinder", "Shank")
    bind(shank, "Radius", "Params.shank_r")
    bind(shank, "Height", "Params.screw_l")
    bind(shank, ".Placement.Base.z", "Params.z_end")
    cone = screw.newObject("PartDesign::AdditiveCone", "HeadCone")
    bind(cone, "Radius1", "Params.shank_r")
    bind(cone, "Radius2", "Params.head_r")
    bind(cone, "Height", "Params.cone_h")
    bind(cone, ".Placement.Base.z", "Params.z_head")
    rim = screw.newObject("PartDesign::AdditiveCylinder", "HeadRim")
    bind(rim, "Radius", "Params.head_r")
    bind(rim, "Height", "Params.rim_h")
    bind(rim, ".Placement.Base.z", "Params.z_rim")

    # Joints attach to this frame: on the axis, in the plane of the head top,
    # with Z out of the head.
    frame(doc, "IF_head_top", x="0", y="0", z="0")


# Keep this line as it is. FreeCADCmd 1.1 sets __name__ to the file name,
# so a test on "__main__" would skip the build without a word.
main(build, globals(), cad_dir=_HERE)
