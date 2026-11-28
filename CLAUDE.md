# print-kit

Claude Code plugin for designing 3D prints in OpenSCAD. The plugin lives in `plugins/print-kit/`.

## Changes

- Every change gets a line under `## Unreleased` in `CHANGELOG.md`, in the same commit: what changed
  and why.
- Each skill does one job. Add a new skill rather than a section about something else.
- Run `python3 tests/editors_test.py` and `python3 tests/version_test.py` before committing.

## Releasing

1. Pick the number (semver): patch for fixes and wording, minor for new skills or features, major
   for anything that breaks an existing workspace (profile format, removed commands). Renaming a
   skill is minor before 1.0, major after.
2. Set `version` in `plugins/print-kit/.claude-plugin/plugin.json`.
3. In `CHANGELOG.md`, rename `## Unreleased` to `## X.Y.Z (YYYY-MM-DD)` and add a fresh empty
   `## Unreleased` above it.
4. Commit as `Release X.Y.Z`, then tag it: `git tag -a vX.Y.Z -m "print-kit X.Y.Z"`.
5. Pushing (`git push --follow-tags`) and a GitHub release (`gh release create vX.Y.Z --notes-from-tag`
   or the changelog section) only when the owner says so.

Installed copies only update when the version changes, so every release needs the bump.
