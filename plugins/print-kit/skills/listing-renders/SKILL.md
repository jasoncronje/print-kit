---
name: listing-renders
description: Product renders of a model for a MakerWorld listing or marketing: props placed from the model, render.json shots, the three.js renderer, JPEG export and an image check. Use when the user asks for listing images, product shots, marketing renders or a hero image of a model.
---

The tools live in `${CLAUDE_PLUGIN_ROOT}/tools/` (below, `T`).

# Listing renders (MakerWorld, marketing)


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
