"""Our own model of the Indunorm Schmieranschluss-M5-G.

A straight push-in fitting for 4 mm plastic lubrication tube, with an M5 male
thread. Sizes from the Indunorm "Zubehör" catalogue 2014, page 11. The table
gives only the overall length, the thread, the diameters and the hex: the
lengths of the flange, the hex and the release collar are estimates scaled from
the drawing. All values are in `Schmieranschluss-M5-G.params.csv`. Rebuild
headless from the library root with

    FreeCADCmd modules/indunorm/modules/push-in-lube-fitting/cad/own/Schmieranschluss-M5-G.build.py

Axes: Z along the fitting. The origin is on the axis, on the seat face at the
root of the thread. The thread points to -Z, the hex, the body and the tube
end to +Z.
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
AXES = "Z along the fitting from the seat face (Z = 0) towards the tube end; the M5 thread points to -Z; origin on the axis on the seat face."

DERIVED = [('top_z', '=fit_l - fit_l1', 'Height of the tube end above the seat face'),
    ('body_l', '=fit_l - fit_l1 - fit_flange_l - fit_hex_l - fit_collar_l', 'Length of the round body'),
    ('r_thread', '=fit_d / 2', 'Radius of the thread'),
    ('r_flange', '=fit_flange_d / 2', 'Radius of the flange'),
    ('r_hex', '=fit_sw / sqrt(3)', 'Radius of the hex over its corners'),
    ('r_body', '=fit_d2 / 2', 'Radius of the round body'),
    ('r_collar', '=fit_collar_d / 2', 'Radius of the release collar'),
    ('r_tube', '=fit_d1 / 2', 'Radius of the tube hole'),
    ('r_bore', '=fit_dn / 2', 'Radius of the nominal bore')]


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
    sheet.set(f"A{row + 1}", "Change values in Schmieranschluss-M5-G.params.csv and rebuild.")
    return sheet


def build(doc, params):
    _clear(doc)
    _params_sheet(doc, params)
    doc.recompute()

    fit = body(doc, "Fitting")
    thread = fit.newObject("PartDesign::AdditiveCylinder", "Thread")
    bind(thread, "Radius", "Params.r_thread")
    bind(thread, "Height", "Params.fit_l1")
    bind(thread, "Placement.Base.z", "-Params.fit_l1")
    flange = fit.newObject("PartDesign::AdditiveCylinder", "Flange")
    bind(flange, "Radius", "Params.r_flange")
    bind(flange, "Height", "Params.fit_flange_l")
    hexa = fit.newObject("PartDesign::AdditivePrism", "Hex")
    hexa.Polygon = 6
    bind(hexa, "Circumradius", "Params.r_hex")
    bind(hexa, "Height", "Params.fit_hex_l")
    bind(hexa, "Placement.Base.z", "Params.fit_flange_l")
    shell = fit.newObject("PartDesign::AdditiveCylinder", "RoundBody")
    bind(shell, "Radius", "Params.r_body")
    bind(shell, "Height", "Params.body_l")
    bind(shell, "Placement.Base.z", "Params.fit_flange_l + Params.fit_hex_l")
    collar = fit.newObject("PartDesign::AdditiveCylinder", "Collar")
    bind(collar, "Radius", "Params.r_collar")
    bind(collar, "Height", "Params.fit_collar_l")
    bind(collar, "Placement.Base.z", "Params.top_z - Params.fit_collar_l")
    tube = fit.newObject("PartDesign::SubtractiveCylinder", "TubeHole")
    bind(tube, "Radius", "Params.r_tube")
    bind(tube, "Height", "Params.fit_tube_depth")
    bind(tube, "Placement.Base.z", "Params.top_z - Params.fit_tube_depth")
    bore = fit.newObject("PartDesign::SubtractiveCylinder", "Bore")
    bind(bore, "Radius", "Params.r_bore")
    bind(bore, "Height", "Params.fit_l")
    bind(bore, "Placement.Base.z", "-Params.fit_l1")

    # Goes into the M5 lube port: on the axis, on the seat face at the root of
    # the thread. Z points away from the thread, out of the port.
    frame(doc, "IF_port", x="0", y="0", z="0")
    # Takes the 4 mm tube: on the axis, on the end face of the release collar.
    # Z points out of the fitting, the way the tube leaves.
    frame(doc, "IF_tube", x="0", y="0", z="Params.top_z")


# Keep this line as it is. FreeCADCmd 1.1 sets __name__ to the file name,
# so a test on "__main__" would skip the build without a word.
main(build, globals(), cad_dir=_HERE)
