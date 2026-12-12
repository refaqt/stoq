"""Our own model of the Indunorm Schmieranschluss-M5-W.

An angled (90 degree) push-in fitting for 4 mm plastic lubrication tube, with an
M5 male thread. Sizes from the Indunorm "Zubehör" catalogue 2014, page 12. The
table gives the thread, the heights H and H1, the length L, the diameters and
the hex. In the drawing H runs from the thread end to the tube axis, so the tube
axis is H - H1 = 10 mm above the seat face. The flange, hex, elbow, cone and
release ring sizes are estimates scaled from the drawing. All values are in
`Schmieranschluss-M5-W.params.csv`. Rebuild headless from the library root with

    FreeCADCmd modules/indunorm/modules/angled-push-in-lube-fitting/cad/own/Schmieranschluss-M5-W.build.py

Axes: Z along the thread. The origin is on the thread axis, on the seat face at
the root of the thread. The thread points to -Z. The tube leaves along +X, at
H - H1 above the seat face.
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
AXES = "Z along the thread from the seat face (Z = 0) up; the M5 thread points to -Z; the tube leaves along +X at the tube axis height; origin on the thread axis on the seat face."

DERIVED = [('axis_z', '=fit_h - fit_h1', 'Height of the tube axis above the seat face'),
    ('hex_top', '=fit_flange_l + fit_hex_l', 'Height of the top of the hex above the seat face'),
    ('body_l', '=fit_l - fit_collar_l - fit_neck_l - fit_cone_l - fit_body_x0', 'Length of the round body'),
    ('cone_x0', '=fit_body_x0 + body_l', 'Distance from the thread axis to the start of the cone'),
    ('neck_x0', '=cone_x0 + fit_cone_l', 'Distance from the thread axis to the start of the neck'),
    ('collar_x0', '=fit_l - fit_collar_l', 'Distance from the thread axis to the start of the release ring'),
    ('r_thread', '=fit_d / 2', 'Radius of the thread'),
    ('r_flange', '=fit_flange_d / 2', 'Radius of the flange'),
    ('r_hex', '=fit_sw / sqrt(3)', 'Radius of the hex over its corners'),
    ('r_elbow', '=fit_elbow_d / 2', 'Radius of the bent part'),
    ('r_body', '=fit_d2 / 2', 'Radius of the round body'),
    ('r_cone', '=fit_cone_d / 2', 'Radius of the small end of the cone'),
    ('r_neck', '=fit_neck_d / 2', 'Radius of the neck'),
    ('r_collar', '=fit_collar_d / 2', 'Radius of the release ring'),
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
    sheet.set(f"A{row + 1}", "Change values in Schmieranschluss-M5-W.params.csv and rebuild.")
    return sheet


def _along_x(feature):
    """Turn a PartDesign primitive so that its own Z (its height) points along +X."""
    import FreeCAD

    placement = feature.Placement
    placement.Rotation = FreeCAD.Rotation(FreeCAD.Vector(0, 1, 0), 90)
    feature.Placement = placement


def build(doc, params):
    _clear(doc)
    _params_sheet(doc, params)
    doc.recompute()

    fit = body(doc, "Fitting")
    thread = fit.newObject("PartDesign::AdditiveCylinder", "Thread")
    bind(thread, "Radius", "Params.r_thread")
    bind(thread, "Height", "Params.fit_h1")
    bind(thread, "Placement.Base.z", "-Params.fit_h1")
    flange = fit.newObject("PartDesign::AdditiveCylinder", "Flange")
    bind(flange, "Radius", "Params.r_flange")
    bind(flange, "Height", "Params.fit_flange_l")
    hexa = fit.newObject("PartDesign::AdditivePrism", "Hex")
    hexa.Polygon = 6
    bind(hexa, "Circumradius", "Params.r_hex")
    bind(hexa, "Height", "Params.fit_hex_l")
    bind(hexa, "Placement.Base.z", "Params.fit_flange_l")
    # The bent part: up from the hex to the tube axis, a ball at the corner, and
    # along +X to the round body.
    riser = fit.newObject("PartDesign::AdditiveCylinder", "ElbowUp")
    bind(riser, "Radius", "Params.r_elbow")
    bind(riser, "Height", "Params.axis_z - Params.hex_top")
    bind(riser, "Placement.Base.z", "Params.hex_top")
    corner = fit.newObject("PartDesign::AdditiveSphere", "ElbowCorner")
    bind(corner, "Radius", "Params.r_elbow")
    bind(corner, "Placement.Base.z", "Params.axis_z")
    arm = fit.newObject("PartDesign::AdditiveCylinder", "ElbowArm")
    bind(arm, "Radius", "Params.r_elbow")
    bind(arm, "Height", "Params.fit_body_x0")
    _along_x(arm)
    bind(arm, "Placement.Base.z", "Params.axis_z")
    shell = fit.newObject("PartDesign::AdditiveCylinder", "RoundBody")
    bind(shell, "Radius", "Params.r_body")
    bind(shell, "Height", "Params.body_l")
    _along_x(shell)
    bind(shell, "Placement.Base.x", "Params.fit_body_x0")
    bind(shell, "Placement.Base.z", "Params.axis_z")
    cone = fit.newObject("PartDesign::AdditiveCone", "Cone")
    bind(cone, "Radius1", "Params.r_body")
    bind(cone, "Radius2", "Params.r_cone")
    bind(cone, "Height", "Params.fit_cone_l")
    _along_x(cone)
    bind(cone, "Placement.Base.x", "Params.cone_x0")
    bind(cone, "Placement.Base.z", "Params.axis_z")
    neck = fit.newObject("PartDesign::AdditiveCylinder", "Neck")
    bind(neck, "Radius", "Params.r_neck")
    bind(neck, "Height", "Params.fit_neck_l")
    _along_x(neck)
    bind(neck, "Placement.Base.x", "Params.neck_x0")
    bind(neck, "Placement.Base.z", "Params.axis_z")
    collar = fit.newObject("PartDesign::AdditiveCylinder", "Collar")
    bind(collar, "Radius", "Params.r_collar")
    bind(collar, "Height", "Params.fit_collar_l")
    _along_x(collar)
    bind(collar, "Placement.Base.x", "Params.collar_x0")
    bind(collar, "Placement.Base.z", "Params.axis_z")
    tube = fit.newObject("PartDesign::SubtractiveCylinder", "TubeHole")
    bind(tube, "Radius", "Params.r_tube")
    bind(tube, "Height", "Params.fit_tube_depth")
    _along_x(tube)
    bind(tube, "Placement.Base.x", "Params.fit_l - Params.fit_tube_depth")
    bind(tube, "Placement.Base.z", "Params.axis_z")
    bore_up = fit.newObject("PartDesign::SubtractiveCylinder", "BoreUp")
    bind(bore_up, "Radius", "Params.r_bore")
    bind(bore_up, "Height", "Params.fit_h")
    bind(bore_up, "Placement.Base.z", "-Params.fit_h1")
    bore_out = fit.newObject("PartDesign::SubtractiveCylinder", "BoreOut")
    bind(bore_out, "Radius", "Params.r_bore")
    bind(bore_out, "Height", "Params.fit_l - Params.fit_tube_depth")
    _along_x(bore_out)
    bind(bore_out, "Placement.Base.z", "Params.axis_z")

    # Goes into the M5 lube port: on the thread axis, on the seat face at the
    # root of the thread. Z points away from the thread, out of the port.
    frame(doc, "IF_port", x="0", y="0", z="0")
    # Takes the 4 mm tube: on the tube axis, on the end face of the release
    # ring. Z points out of the fitting, the way the tube leaves (+X).
    frame(doc, "IF_tube", x="Params.fit_l", y="0", z="Params.axis_z",
          angle="90", axis=(0, 1, 0))


# Keep this line as it is. FreeCADCmd 1.1 sets __name__ to the file name,
# so a test on "__main__" would skip the build without a word.
main(build, globals(), cad_dir=_HERE)
