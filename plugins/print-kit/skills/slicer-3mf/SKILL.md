---
name: slicer-3mf
description: Build a slicer project 3MF (Bambu Studio or OrcaSlicer) that carries per-object settings: supports, enforcers, build-plate-only, brim, preset overrides, several parts on one plate, plate thumbnails. Use whenever the user asks for supports, painting, plates or any slicer setting on a part, or a 3MF to load or upload.
---

# Slicer settings in a 3MF


For supports or any per-object setting on a plate, build a 3MF rather than clicking in the slicer.

- Per-object keys go in `Metadata/model_settings.config`: `<metadata key="enable_support" value="1"/>`,
  `support_type` = `tree(manual)`, `support_on_build_plate_only` = `1` or `0`. An enforcer is a
  `<part subtype="support_enforcer">`. Per-object brim: `brim_type` = `outer_only`, `brim_width`.
- Stamp the installed slicer version into `3D/3dmodel.model` `Application` (macOS:
  `CFBundleShortVersionString` in the app's `Contents/Info.plist`). An older stamp makes Bambu load the
  geometry and drop the settings.
- Also write `Metadata/project_settings.config`. Without it Bambu says "old version, loading geometry
  data only" and drops the supports even with the right stamp.
- Overriding presets in a project: keep every list at the base project's length, set `inherits_group`
  and `print_compatible_printers` to match, and list every override in `different_settings_to_system`,
  or Bambu resets it.
- Check by slicing it in the app: no "floating cantilever" warning where supports were meant.
- Opening a 3MF with File > Open Project replaces the user's current plate: say so.
- OrcaSlicer runs single-instance: opening a 3MF from the command line replaces the open project
  without asking. Check the window title for a `*` (unsaved) first. When a project is already open
  it shows a "Drop project file" dialog whose buttons aren't in the accessibility tree; tell the user
  to pick "Open as project". Orca's CLI (`--slice 0 --export-3mf`) failed with only "run found
  error"; don't sink time into it.
- A scripted 3MF slices fine but has no plate thumbnails. MakerWorld then shows "Print Plates (0)"
  and can't publish the profile. Add `Metadata/plate_1.png`, `plate_no_light_1.png`, `top_1.png`,
  `pick_1.png` (512 × 512 PNGs; a render works), `Metadata/plate_1.json` (bed-space `bbox_all`,
  `bbox_objects`, `nozzle_diameter`, `version: 2`), the matching `thumbnail_file`,
  `thumbnail_no_light_file`, `top_file` and `pick_file` keys in the plate block of
  `model_settings.config`, and `png`/`json` defaults in `[Content_Types].xml`.
