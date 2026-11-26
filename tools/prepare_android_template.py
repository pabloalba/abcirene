#!/usr/bin/env python3
"""Prepare Godot's generated Android template for API 36 and large screens."""

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
ANDROID_DIR = ROOT / "android"
VERSION_FILE = ANDROID_DIR / ".build_version"
CONFIG_FILE = ANDROID_DIR / "build" / "config.gradle"
MANIFEST_FILE = ANDROID_DIR / "build" / "AndroidManifest.xml"
EXPECTED_TEMPLATE = "3.6.3.stable"
AGP_VERSION = "8.9.1"


def main() -> int:
    if not VERSION_FILE.is_file() or VERSION_FILE.read_text().strip() != EXPECTED_TEMPLATE:
        print(
            "Install the Godot 3.6.3 Android Build Template first "
            "(Project → Install Android Build Template).",
            file=sys.stderr,
        )
        return 1

    if not CONFIG_FILE.is_file() or not MANIFEST_FILE.is_file():
        print("Android template config or manifest is missing.", file=sys.stderr)
        return 1

    config = CONFIG_FILE.read_text()
    updated, count = re.subn(
        r"(?m)^(\s*androidGradlePlugin:\s*)'[^']+'(,?)$",
        rf"\g<1>'{AGP_VERSION}'\g<2>",
        config,
    )
    if count != 1:
        print(
            "Expected one androidGradlePlugin setting in config.gradle; "
            "left the template unchanged.",
            file=sys.stderr,
        )
        return 1

    manifest = MANIFEST_FILE.read_text()
    manifest, _ = re.subn(
        r'(?m)^\s*android:screenOrientation="[^"]+"\s*\n',
        "",
        manifest,
    )
    manifest, _ = re.subn(
        r'(?m)^\s*android:resizeableActivity="[^"]+"\s*\n',
        "",
        manifest,
    )

    if updated != config:
        CONFIG_FILE.write_text(updated)
    if manifest != MANIFEST_FILE.read_text():
        MANIFEST_FILE.write_text(manifest)
    print(
        f"Android template is ready for API 36 (AGP {AGP_VERSION}) "
        "with unrestricted orientation and resizing."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
