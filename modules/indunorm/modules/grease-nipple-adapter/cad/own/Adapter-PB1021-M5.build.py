"""Our own model of the Indunorm Adapter-PB1021-M5.

The adapter takes the place of a THK drive-in grease nipple PB1021B. Its ø4 pin
goes into the nipple hole of the block, and its M5 internal thread takes a tube
fitting (Indunorm Schmieranschluss-M5-G or -M5-W). Sizes from the Indunorm
"Zubehör" catalogue 2014, page 10. The footnote there says the adapter is made
for the tube fittings on pages 11 and 12. All values are in
`Adapter-PB1021-M5.params.csv`. Rebuild headless from the library root with

    FreeCADCmd modules/indunorm/modules/grease-nipple-adapter/cad/own/Adapter-PB1021-M5.build.py

Axes: Z along the adapter. The origin is on the axis, on the shoulder face
between the body and the pin. The pin points to -Z, the body and the M5 thread
to +Z.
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
AXES = "Z along the adapter from the shoulder face (Z = 0) towards the M5 end; the pin points to -Z; origin on the axis on the shoulder face."

DERIVED = [('pin_l', '=ad_l2 - ad_l3', 'Length of the pin from its tip to the shoulder'),
    ('r_pin', '=ad_d1 / 2', 'Radius of the pin'),
    ('r_body', '=ad_d4 / 2', 'Radius of the body'),
    ('r_bore', '=ad_d3 / 2', 'Radius of the bore'),
    ('r_tap', '=ad_tap_d / 2', 'Radius of the drilled hole under the M5 thread')]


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
    sheet.set(f"A{row + 1}", "Change values in Adapter-PB1021-M5.params.csv and rebuild.")
    return sheet


def build(doc, params):
    _clear(doc)
    _params_sheet(doc, params)
    doc.recompute()

    adapter = body(doc, "Adapter")
    pin = adapter.newObject("PartDesign::AdditiveCylinder", "Pin")
    bind(pin, "Radius", "Params.r_pin")
    bind(pin, "Height", "Params.pin_l")
    bind(pin, "Placement.Base.z", "-Params.pin_l")
    shell = adapter.newObject("PartDesign::AdditiveCylinder", "Sleeve")
    bind(shell, "Radius", "Params.r_body")
    bind(shell, "Height", "Params.ad_l3")
    bore = adapter.newObject("PartDesign::SubtractiveCylinder", "Bore")
    bind(bore, "Radius", "Params.r_bore")
    bind(bore, "Height", "Params.ad_l2")
    bind(bore, "Placement.Base.z", "-Params.pin_l")
    tap = adapter.newObject("PartDesign::SubtractiveCylinder", "TapHole")
    bind(tap, "Radius", "Params.r_tap")
    bind(tap, "Height", "Params.ad_l4")
    bind(tap, "Placement.Base.z", "Params.ad_l3 - Params.ad_l4")

    # Joins the nipple port of the guide block: on the axis, on the shoulder
    # face that rests on the block. Z points away from the pin, out of the
    # block.
    frame(doc, "IF_block", x="0", y="0", z="0")
    # Takes the tube fitting: on the axis, on the outer end face. Z points out
    # of the M5 hole, like the port frames of our other parts.
    frame(doc, "IF_port", x="0", y="0", z="Params.ad_l3")


# Keep this line as it is. FreeCADCmd 1.1 sets __name__ to the file name,
# so a test on "__main__" would skip the build without a word.
main(build, globals(), cad_dir=_HERE)
