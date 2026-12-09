# 2026-12-09 — The axes and planes of every mounting frame are hidden

**Role(s):** mechanical engineering

## What changed

In all 31 parts with mounting frames, the axes, planes and point of each frame are now saved
hidden. In 6 parts the frame itself was still visible too; it is hidden now. The shapes did not
change. CI now fails a pull request that saves a frame, its axes or a joint visible.

## Why it matters

The frames were hidden on 2026-10-28, but each frame owns seven more objects, and those stayed
visible. They still covered the parts in the aqtuator compact stage, where they had to be
hidden by hand.

## What you need to do

- Before you open a changed part in FreeCAD: reload it if it was open. FreeCAD does not see a
  change on disk, and its next save writes the old state back.
- After you add or change a frame: run `python doqs/doqs.py hide-frames`, or hide it in FreeCAD
  before you save.

## How it was checked

- `doqs check --strict-visibility` failed before the change (48 frames in 31 parts) and passes
  after it, with every other check unchanged.
- Each fingerprint changed in one line: the checksum of its model.
- The supplier file `WJM050-3.FCStd` has a checksum in `vendor-index.csv` and was not changed.
- The aqtuator compact-stage assembly, which links these parts, is opened in FreeCAD in the
  aqtuator pull request.

<details>
<summary>Technical notes</summary>

- Done with `python doqs/doqs.py hide-frames` (doqs [ADR-026](../../doqs/docs/decisions/2026-12-09_frames-and-joints-saved-hidden.md)).
  It changes only the `Visibility` flags of the frames and their `OriginFeatures`, in
  Document.xml and GuiDocument.xml.
- doqs moved from `f448620` to `4dd38d9`, the head of the doqs pull request that adds the
  command and the check.
- Correction added to [ADR-005](../decisions/2026-10-28_mounting-frames-hidden.md).

</details>
