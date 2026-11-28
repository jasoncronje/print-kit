---
name: measure
description: Get the real sizes of an object to print for: data/objects first, then specs and maker drawings online, then caliper requests on a local page with one drawing per measurement, recorded in data/objects. Use when a design needs dimensions of a real object or the user gives measurements.
---

# Measuring

The user's numbers live in the workspace data folder (`data/` unless the profile says otherwise;
format in its `README.md`). Calipers beat a trace, which beats a spec sheet. Spec sheets are often
wrong: in the author's projects a laser measure was 4 mm taller than listed, a PCB 1.2 not 1.6 thick,
a standoff 11.75 not 11.5.

## Getting sizes

1. **Check `data/objects/`** for the object.
2. **Look online first.** Find specs, drawings, a vendor STEP/STL or a teardown. Note the source
   (`"source": "spec", "ref": "<url>"`). Phones and tablets: the maker's accessory dimensional
   drawings (Apple publishes PDFs for every iPhone, iPad and Watch under the Accessory Design
   Guidelines on developer.apple.com) give outline, thickness, corner radius, camera plateau and
   MagSafe coil centre. Render the PDF pages to images to read them. Do this before asking the user
   to measure anything a drawing already gives.
3. **Don't block.** Model with `// GUESS` values and keep a list of what's still needed.
4. **Ask for calipers only on the sizes that decide the fit**: pocket width and height, plug heads,
   board thickness, anything a spec might get wrong. Always measure the object's height before setting
   pocket depth.
5. **Make the ask a page**, not a wall of text: `<project>/measurements/index.html`, served with
   `python3 ${CLAUDE_PLUGIN_ROOT}/tools/viewer_server.py <project>/measurements`. For saves, load
   `<script src="/api/local-db.js"></script>` and use
   `db = window.claude ? await window.claude.use("db") : window.localDb ? await window.localDb() : null;`
   so a doc named `measure/watch` lands in `measurements/saved/measure-watch.json`. Read that file
   back; no download step. The same page still works as a claude.ai Artifact if the user asks for one.
   - one picture per measurement, with the dimension drawn on it where it applies;
   - plain words, no jargon;
   - tie each number to a named feature ("width at the **grip** end", "front = the side with the
     screen"), so ends can't get swapped;
   - measure practically: total height from the bare PCB back to the component top, not from a tiny part.
   - Saves must be reliable: save each field with `update()`, not a whole-form `set()` (that can wipe
     values), confirm the save on screen, and test it before handing it over.
6. **Record the answers** in `data/objects/<slug>.json` with `source` and `date`, then cite the file in
   the `.scad` comment.

Outline-shaped objects (tools in Gridfinity bins): the photo-trace editor, in the `gridfinity-bin` skill.
Side profiles and inner contours (between handles) can be traced the same way.
