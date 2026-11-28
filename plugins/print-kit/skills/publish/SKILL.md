---
name: publish
description: Post a model on MakerWorld: listing folder, photos, covers, renders, upload 3MF with system presets and plate thumbnails, files, title, tags, description, print profile, save to draft. Publishing is the user's click. Use when the user says publish, post or list a model on MakerWorld, or runs /print-kit:publish.
---

Renders come from the `listing-renders` skill; the upload 3MF from `slicer-3mf`.

# Posting on MakerWorld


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
  thumbnails in the `slicer-3mf` skill). Printer compatibility is checked automatically. A "Detected
  Modifications: filament start/end G-code … stripped" banner means a user preset is still in the
  3MF (see system presets above); rebuild it before Publish.
- "Save to draft" shows a toast that says "Submitted"; it is still a private draft.
- Fill in everything and **Save to draft**. Ticking the guidelines box and Publish are the user's
  clicks.
