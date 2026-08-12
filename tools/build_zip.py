#!/usr/bin/env python3
"""Build a deterministic Kodi-installable Find It skin archive."""

import os
import zipfile
from pathlib import Path
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
PACKAGE_NAME = "skin.findit"
EXCLUDED_PARTS = {".git", ".github", ".venv", "__pycache__", "build", "dist", "tests", "tools"}
EXCLUDED_NAMES = {".gitignore"}


def validate() -> str:
    addon = ElementTree.parse(ROOT / "addon.xml").getroot()
    if addon.attrib.get("id") != PACKAGE_NAME:
        raise SystemExit("addon.xml ID does not match package name")
    version = addon.attrib.get("version", "")
    if not version:
        raise SystemExit("addon.xml has no version")
    for relative in (
        "xml/Home.xml",
        "xml/MyVideoNav.xml",
        "xml/View_500_Wall.xml",
        "media/Textures.xbt",
        "media/findit-mark-v2.png",
        "media/findit-hero-v2.png",
        "fonts/NotoSans-Regular.ttf",
        "fonts/NotoSans-Bold.ttf",
        "fonts/NotoMono-Regular.ttf",
        "fonts/Roboto-Thin.ttf",
    ):
        if not (ROOT / relative).is_file():
            raise SystemExit("Missing required skin file: {}".format(relative))
    for path in sorted((ROOT / "xml").glob("*.xml")):
        ElementTree.parse(path)
    return version


def package_files():
    for path in sorted(ROOT.rglob("*")):
        relative = path.relative_to(ROOT)
        if not path.is_file() or any(part in EXCLUDED_PARTS for part in relative.parts):
            continue
        if relative.parts[:2] == ("docs", "screenshots"):
            continue
        if path.name in EXCLUDED_NAMES or path.suffix in {".pyc", ".zip"}:
            continue
        yield path, relative


def build(output_dir: Path = ROOT / "dist") -> Path:
    version = validate()
    output_dir.mkdir(parents=True, exist_ok=True)
    output = output_dir / "{}-{}.zip".format(PACKAGE_NAME, version)
    timestamp = (2026, 1, 1, 0, 0, 0)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for source, relative in package_files():
            info = zipfile.ZipInfo(str(Path(PACKAGE_NAME) / relative), timestamp)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = (0o755 if os.access(source, os.X_OK) else 0o644) << 16
            archive.writestr(info, source.read_bytes())
    return output


if __name__ == "__main__":
    print(build())
