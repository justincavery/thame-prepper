"""Filesystem layout for the optional, offline artwork tools."""

from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
WORK = PROJECT / "photography" / "work"
PLATES = WORK / "media"
PHOTOS = WORK / "photos"
OUTPUT = PROJECT / "assets" / "estate"
for folder in [PLATES, PHOTOS, WORK / "fonts", OUTPUT]:
    folder.mkdir(parents=True, exist_ok=True)
