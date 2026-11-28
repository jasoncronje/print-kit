---
name: print-viewer
description: Build, update or publish a project's interactive 3D viewer (assembled view, pull-apart, split view, measure, X-ray, colour and opacity per part, print plates on the user's bed with overhangs, Open in the user's slicer), and say which nozzle each plate needs. Use whenever the user asks to see a model in 3D, wants a viewer for a new project, or after a model change that the viewer should show. Also product renders and MakerWorld listings: use it for listing renders, marketing images of a model, or posting a model on MakerWorld.
---

# 3D print viewer

One shared page serves every project. The tools live in `${CLAUDE_PLUGIN_ROOT}/tools/` (below, `T`).

- `T/viewer/template.html`: the page. `T/viewer_server.py` serves it **live** to every local viewer,
  so a plugin update shows on reload, with nothing to rebuild.
- `<project>/viewer/config.json`: hand-written, per project.
- `T/make_viewer.py <project>`: exports the meshes into `viewer/data.json` (built; never hand-edit) and
  writes `viewer/index.html`, a static copy with the data inline (gitignore it). It opens straight from
  disk with no server; there the slicer button saves the `.3mf` instead.
- The bed size, printer and slicer name come from the user's `print-kit.json` (`kit_profile.py`);
  `config.json` can override them with `bed`, `printer`, `slicer`.

## Steps

1. Write or update `<project>/viewer/config.json` (format below).
2. Build after a model or config change: `python3 T/make_viewer.py <project>` (sandbox off when
   sandboxed: it runs OpenSCAD). It prints each mesh and the data size. `make_viewer.py --page
   <project>` refreshes the static `index.html` without re-exporting meshes.
3. Serve it and show the URL:
   - Profile launcher `plain`: run `python3 T/viewer_server.py <project>/viewer` in the background;
     it prints `http://127.0.0.1:<port>/`. Set `PORT=<n>` for a fixed port.
   - Launcher `portless`: `portless <project>-viewer sh -c 'python3 T/viewer_server.py <project>/viewer'`,
     URL `https://<project>-viewer.localhost`.
   - Open it in the app's browser if there is one (T3 Code `preview_open`, Claude desktop
     `preview_start` with a `.claude/launch.json` entry, or the Chrome tools); otherwise give the URL.
   The server exits about 5 minutes after the last viewer tab closes (each open tab pings it every
   minute). Never a plain `python3 -m http.server`: the served page needs the helper.
   The helper backs the slicer button: it saves the plate's `.3mf` and runs the profile's
   `slicer.open_command`. The button is the user's to press; agents don't click it.
4. Publish a claude.ai Artifact **only when the user asks** (a link, a share, "publish"). Artifacts cap
   at 16 MB and big meshes overrun it; the build warns when data.json is too big. Publish the static
   `viewer/index.html` with the Artifact tool; it carries its data, so no `files` are needed. If the
   project already has an artifact, pass its `url` so the link stays the same. Declare
   `capabilities: {"downloads": true}` so the plate button works (it saves a `.zip` there).
5. Commit the config and `data.json` if the workspace is a git repo.

## config.json

Coordinates are the model's own millimetres, as in the `.scad` file.

```json
{
  "title": "Power Strip Pod",
  "scad": "power_strip_box.scad",
  "up": "y",                     // which model axis points up when assembled: "z" (default) or "y"
  "explode_mm": 120,             // default pull-apart distance when a part has no "explode"
  "print_color": "#1d8a93",      // default colour for print parts
  "bed_color": "#ab8846",        // optional: build plate colour (default textured-PEI brass)
  "facts": [["Outside", "124.8 × 143.8 × 116.7 mm"]],   // shown when nothing is selected
  "assembly": [ /* parts as assembled */ ],
  "plates": [ { "id": "cover", "name": "Cover", "note": "0.4 nozzle. Front face down, no supports" } ],
  "print": [ /* parts in print orientation, one plate each */ ]
}
```

Each assembly or print part needs exactly one mesh source:

- `"scad": {"part": "cover_in_place", "define": {"upright": true}}` runs OpenSCAD on the project's `.scad`.
  Add a `part` to the model when a placed assembly copy is missing (e.g. `asm_hook`).
- `"stl": "stl/cover.stl"` uses an existing file (ASCII or binary).
- `"shape": {...}` draws context: `box {size}` (centred), `cylinder {r, h, axis, center}`,
  `tube {ro, ri, h, axis, center}`, `lathe {points: [[r, h], ...], axis}`.

Optional part fields:

- `id`, `name`, `color`, `qty`, `material`, `facts: [[k, v]]`.
- `context: true` marks things that aren't printed (wall, tool, spools). Framing and the split view ignore them.
- `hidden: true` starts the part switched off. `opacity` fades it.
- `explode: [x, y, z]` is the pull-apart offset in mm at 100%.
- `instances: [{pos, rot, color}]` places copies. `rot` is in degrees.
- `repeat: {count, start, step, rot, colors}` places evenly spaced copies.
- Print parts: `plate` (a plate id), `count` (copies on the plate), `settings` (one line), `check`
  (what to look for on a test print; shown highlighted).

Keep the copy short: labels and values, no paragraphs.

## Nozzle

Every plate uses the profile's `printer.nozzle_mm` unless the user asks otherwise. Fits are tuned on
that nozzle and don't carry to another.

- Plate `settings` starts with the nozzle and the slicer preset, e.g.
  `"0.4 nozzle, 0.20mm Standard, no supports"`. Gridfinity bins use the profile's `gridfinity` preset
  if it has one.
- Plate `note` starts with it too (`"0.4 nozzle. Flat, no supports."`), so the plate list shows it.
- The project README's print settings name the nozzle.
- A plate for another nozzle is labelled "0.6 nozzle (prototype)" (or whichever) and kept separate.

## Notes

- Look: one sans font (Geist), ink on neutral grey chrome, flat panels, 1px borders, no shadows, blur
  or gradients. Colour belongs to the parts, the bed and overhang red. UI strings are labels and
  values ("Point 1", "Overruns the 256 × 256 bed"). `settings` renders as tags split on commas.
- Controls: scroll or pinch zooms toward the cursor, `+`/`−` step 10%. Colour and opacity per part in
  the part's card, or "All parts" in the parts panel; Reset returns to the config. View-only.
- The viewer lays each plate out on the bed and warns when parts overrun it.
- Overhangs: faces pointing down past 45° and above the bed, shown red, with the area in cm².
- Slicer button: served by the helper it reads "Open in <slicer>" and opens the plate there. The
  slicer is `VIEWER_SLICER` (`bambu`, `orca`, `prusa`, `cura`, `none`, or a command), else the
  profile's `slicer.open_command`, else the first of those four found installed. With none, or from
  disk, it reads "Download plate" and saves the `.3mf`.
  In claude.ai the downloads capability only accepts `.zip`, so it saves the `.3mf` inside a `.zip`.
- "Copy load request" copies a prompt for loading that plate into the slicer with its settings. Hidden
  unless the server runs with `VIEWER_LOAD_REQUEST=1`.
- Assembled view: floor grid (G, 10 mm squares), crease lines on parts, an "Overall" size row. The
  address keeps the mode and plate (`#print/<plate id>`).
- three.js is bundled in `T/viewer/vendor/`, so the viewer needs no network, served or from disk.

## Slicer settings in a 3MF (Bambu Studio / OrcaSlicer)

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

## Listing renders (MakerWorld, marketing)

Don't use OpenSCAD's own renderer for listing images: flat colours and no shadows look cheap next to
other listings. Use `T/render/render.html`, a three.js product renderer: matte PLA with faint layer
lines, soft shadows, ambient occlusion, a radial backdrop and 2x supersampling.

1. **Props as STLs in world coordinates.** Write `<project>/makerworld/props.scad`. It includes the
   model and exports each prop (the device the part holds, its screen, a charger, a cable) as its own
   STL in `makerworld/props/`, placed with the model's own frame functions so it lands exactly where
   the part expects it. Give a device a body, a black glass layer (inset 0.8 mm) and a screen
   (inset 4 mm) so it reads as a real device. For a cable, sample a Bezier finely and hull spheres along
   it; a few straight hulls look kinked.
2. **`<project>/makerworld/render.json`:**
   - `parts`: name → `stl` (relative to `makerworld/`), `material` (`pla`, `plastic`, `metal`, `glass`,
     or `screen` with `gradient` [two colours] and `glow`), `color`, optional `roughness`.
   - `backdrop` [inner, outer] and `dark`: light warm (`#efebe4`, `#cfc8bd`) for dark filament; slate
     (`#3a4452`, `#1c222b`, `"dark": true`) for light filament.
   - `shots`: `name`, `w`/`h` (default 1600 × 1200), `cam` and `target` (world mm, z up, front is −y),
     `fov`, `show` (part names); optional `key` light position, `rim`, `"floor": false` for an underside.
3. **Shots.** Hero in use (4:3, front-left, from above); the same as a 3:4 portrait for the app cover;
   each use mode; empty with the accessory; side profile; rear (cable exit); underside (feet).
   Keep the subject at about half the frame, nothing cropped.
4. **Render.** From the workspace root, start `python3 T/render/serve.py` in the background (through
   Portless when it's installed), open `<url>/render.html?project=<project>&all=1` in a browser tab.
   The tab title becomes `done` and the PNGs land in `<project>/makerworld/renders/`. One shot:
   `&shot=<name>&save=1`; quick preview: `&ss=1`. The page loads three.js from jsDelivr, so it
   needs a network connection. Look at every image, fix framing, render again.
5. **Upload as JPEG** (quality 92) into `makerworld/upload/`: the PNGs are large.
6. **Check every image** at full size before upload: the phone on the correct half, nothing cut off
   by the frame, the cable smooth, the accessory visible in at least one shot without the device.
   A flat, over-saturated screen gradient looks like a tablet; keep it dark (`#1b2a55`→`#7a4a8a`,
   glow about 0.85) behind a black glass bezel.

## Posting on MakerWorld

- **Listing folder** `<project>/makerworld/`: `listing.md` (title, tags, description, what you need,
  assembly, print settings, image order), `images/` (the user's photos), `renders/`, `upload/`, `files/`.
- **Photos:** MakerWorld requires at least 3 real print photos. Re-encode them (e.g. PIL) before upload
  so EXIF, including GPS, is stripped. Covers: a 4:3 web cover and a 3:4 app cover, both real photos.
- **Renders** go under "Model Pictures": hero, use modes, side, empty, rear, underside.
- **System presets only in the upload 3MF.** MakerWorld rejects the profile after Publish with
  "Uploading a 3mf file that contains custom printer types or filament types is not allowed" when
  the printer or filament is a user preset (a branded filament saved in the slicer). Build the
  upload 3MF with system presets (e.g. "Bambu PLA Basic @BBL P2S"); process overrides are fine.
  Then the "Detected Modifications … G-code stripped" banner goes away too.
- **Files:** the slicer 3MF under "Bambu Studio file" (an OrcaSlicer 3MF is accepted, but custom
  filament start/end G-code is stripped), plus the STL and the `.scad` as raw files.
- **Title** at most 50 characters. Stands and holders fit Tools › Gadgets. Tags: type each, press Enter.
- **Description:** set it in one go through the editor
  (`document.querySelector('.ck-editor__editable').ckeditorInstance.setData(html)`), with short headings
  and lists: why it exists, fit and use modes, details, what you need, assembly, print settings.
  Plain and factual. End with a credit line linking print-kit (https://github.com/jasoncronje/print-kit).
- **Original or remix, and the licence, are the user's call.** If the design reuses dimensions
  measured from someone else's model, mention it once.
- **Upload by file input**, never the picker: find each hidden `file-input` (covers 4:3 and 3:4,
  real photos, model pictures, raw files, the 3MF) and set the files on it. Covers open a crop
  dialog; confirm it. Keep one upload call under about 10 MB (JPEG, not PNG).
- Removing a picture asks "Delete image?"; confirm each. They shift left after each delete.
- **Print profile step:** a name that says what differs ("0.2mm layer, 2 walls, 15% infill"), at least
  one real print photo, a short description (nozzle, material, layers, walls, infill, supports, plate,
  post-print steps such as inserts or feet), and Print Plates must read 1 or more (see the 3MF
  thumbnails note above). Printer compatibility is checked automatically. A "Detected
  Modifications: filament start/end G-code … stripped" banner means a user preset is still in the
  3MF (see system presets above); rebuild it before Publish.
- "Save to draft" shows a toast that says "Submitted"; it is still a private draft.
- Fill in everything and **Save to draft**. Ticking the guidelines box and Publish are the user's
  clicks.
