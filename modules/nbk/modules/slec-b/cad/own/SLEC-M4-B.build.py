"""Our own model of the NBK SLEC-M4-B clamping screw with eccentric head with guide.

The head is a cylinder of D1 whose centre sits e off the screw axis. Under it, on
the screw axis, a ground guide of d over L3 and then the M4 thread over L2. All
values are in `SLEC-M4-B.params.csv`, read from the NBK catalogue page 696. The
model is drawn by us; no NBK CAD file was used. The thread, the hexalobular
socket and the eccentric mark are not modelled (see `SLEC-M4-B.features.csv`).
Rebuild headless from the library root with

    FreeCADCmd modules/nbk/modules/slec-b/cad/own/SLEC-M4-B.build.py

Axes: Z along the screw axis, out of the head. The origin is on the screw axis in
the plane of the head underside. X points to the side of the largest offset of
the head (where the eccentric mark is).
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
    "Z along the screw axis, out of the head; origin on the screw axis in the plane "
    "of the head underside; X towards the largest offset of the head."
)

DERIVED = [
    ("head_r", "=head_d1 / 2", "Radius of the head"),
    ("guide_r", "=guide_d / 2", "Radius of the guide"),
    ("thread_r", "=thread_d / 2", "Radius of the thread, drawn as a plain cylinder"),
    ("z_guide", "=-guide_l3", "Bottom of the guide"),
    ("z_end", "=-(guide_l3 + thread_l2)", "End of the screw"),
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
    sheet.set(f"A{row + 1}", "Source: NBK catalogue page 696, SLEC-M4-B. "
              "Change values in SLEC-M4-B.params.csv and rebuild.")
    return sheet


def build(doc, params):
    _clear(doc)
    _params_sheet(doc, params)
    doc.recompute()

    screw = body(doc, "Screw")
    head = screw.newObject("PartDesign::AdditiveCylinder", "EccentricHead")
    bind(head, "Radius", "Params.head_r")
    bind(head, "Height", "Params.head_l1")
    bind(head, ".Placement.Base.x", "Params.head_e")
    guide = screw.newObject("PartDesign::AdditiveCylinder", "Guide")
    bind(guide, "Radius", "Params.guide_r")
    bind(guide, "Height", "Params.guide_l3")
    bind(guide, ".Placement.Base.z", "Params.z_guide")
    thread = screw.newObject("PartDesign::AdditiveCylinder", "Thread")
    bind(thread, "Radius", "Params.thread_r")
    bind(thread, "Height", "Params.thread_l2")
    bind(thread, ".Placement.Base.z", "Params.z_end")

    # Joints attach to this frame: on the screw axis, in the plane of the head
    # underside, Z out of the head, X towards the largest offset of the head.
    frame(doc, "IF_head_bottom", x="0", y="0", z="0")


# Keep this line as it is. FreeCADCmd 1.1 sets __name__ to the file name,
# so a test on "__main__" would skip the build without a word.
main(build, globals(), cad_dir=_HERE)
