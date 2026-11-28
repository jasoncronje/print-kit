"""plugin.json's version must match the newest release in CHANGELOG.md."""

import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
version = json.loads((ROOT / "plugins/print-kit/.claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")

assert re.fullmatch(r"\d+\.\d+\.\d+", version), f"plugin.json version {version!r} is not X.Y.Z"
assert "\n## Unreleased\n" in changelog, "CHANGELOG.md has no '## Unreleased' section"
releases = re.findall(r"(?m)^## (\d+\.\d+\.\d+) \(\d{4}-\d{2}-\d{2}\)$", changelog)
assert releases, "CHANGELOG.md has no '## X.Y.Z (YYYY-MM-DD)' release headings"
assert releases[0] == version, f"plugin.json is {version}, newest CHANGELOG release is {releases[0]}"
print(f"ok  version {version} matches CHANGELOG.md")
