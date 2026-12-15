"""Fetch the CC0 inputs for the optional artwork build into photography/work."""

import hashlib
from pathlib import Path
from urllib.parse import urlparse

import requests
from paths import PHOTOS, PLATES, WORK
from PIL import Image

PANORAMAS = ("kloppenheim_06", "lythwood_field", "hilly_terrain_01", "evening_meadow")
TEXTURES = (
    "leafy_grass",
    "excavated_soil_wall",
    "farm_soil",
    "roots",
    "walnut_veneer",
    "plastered_wall_04",
    "herringbone_parquet",
    "concrete_wall_006",
    "castle_brick_02_red",
    "marble_01",
    "brown_leather",
    "black_walnut_veneer_01",
)
MODELS = (
    "ArmChair_01",
    "Chandelier_03",
    "sofa_02",
    "gothic_coffee_table",
    "wine_bottles_01",
    "wine_barrel_01",
    "book_encyclopedia_set_01",
    "antique_ceramic_vase_01",
    "fancy_picture_frame_01",
    "fancy_picture_frame_02",
    "ornate_mirror_01",
    "mantel_clock_01",
    "horse_statue_01",
    "side_table_tall_01",
    "potted_plant_01",
    "brass_candleholders",
    "round_wooden_table_01",
    "brass_vase_02",
    "throw_pillows_01",
)
# Public domain JPEGs, indexed by Openverse. See the README for source pages.
STILLS = {
    "chairman": (
        "https://images.rawpixel.com/editor_1024/cHJpdmF0ZS9zdGF0aWMvaW1hZ2Uvd2Vic2l0ZS8yMDIyLTA0L2xyL3B4OTIzNzUxLWltYWdlLWt3dnV1NnBhLmpwZw.jpg",
        "10ad3d6ee1ce3e64ee0bd8eb68ab434992f9dd41a5846a4f2479ee93c4a10db6",
    ),
    "carpet": (
        "https://images.rawpixel.com/editor_1024/cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDIyLTEwL3NsYW02OTkyLWltYWdlLmpwZw.jpg",
        "57a956be8e47fc0f1950b290e7407d3bce78c7c2d11e6baa3940b080934b3a94",
    ),
    "ember": (
        "https://images.rawpixel.com/editor_1024/czNmcy1wcml2YXRlL3Jhd3BpeGVsX2ltYWdlcy93ZWJzaXRlX2NvbnRlbnQvbHIvZnJlZXJhbmdlcGV4ZWxzMDIyMTAtaW1hZ2Uta3d2eWlzNDAuanBn.jpg",
        "3646eadf4cc4576417486cd80f05057790bcd6e4ef9f0cb2a1b036fc9161d14f",
    ),
}


def request(url):
    response = requests.get(
        url, timeout=90, headers={"User-Agent": "ThamePreppersSociety/1.0 (artwork build)"}
    )
    response.raise_for_status()
    return response


def download(path, url, expected, algorithm="sha256"):
    if not path.resolve().is_relative_to(WORK.resolve()):
        raise ValueError(f"Unexpected output path {path}")
    if path.exists() and hashlib.new(algorithm, path.read_bytes()).hexdigest() == expected:
        return
    print("Downloading", path.relative_to(WORK), flush=True)
    data = request(url).content
    if hashlib.new(algorithm, data).hexdigest() != expected:
        raise ValueError(f"Checksum mismatch for {path.name}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def haven(asset):
    return request(f"https://api.polyhaven.com/files/{asset}").json()


def fetch(path, entry):
    parsed = urlparse(entry["url"])
    if parsed.scheme != "https" or parsed.hostname != "dl.polyhaven.org":
        raise ValueError(f"Unexpected source for {path.name}")
    # Poly Haven supplies an MD5 checksum with every file in its manifest.
    download(path, entry["url"], entry["md5"], "md5")


def prepare():
    for name in PANORAMAS:
        fetch(PHOTOS / (name + ".jpg"), haven(name)["tonemapped"])
    for name in TEXTURES:
        fetch(PHOTOS / (name + ".jpg"), haven(name)["Diffuse"]["2k"]["jpg"])
    for name in MODELS:
        entry = haven(name)["gltf"]["1k"]["gltf"]
        directory = WORK / "models" / name
        fetch(directory / (name + ".gltf"), entry)
        for file, dependency in entry["include"].items():
            if Path(file).is_absolute() or ".." in Path(file).parts:
                raise ValueError(f"Unexpected model dependency {file}")
            fetch(directory / file, dependency)
    for name, (url, checksum) in STILLS.items():
        download(PHOTOS / (name + ".jpg"), url, checksum)
    with Image.open(PHOTOS / "carpet.jpg") as carpet:
        rug = carpet.crop((56, 58, carpet.width - 51, carpet.height - 36))
        rug.transpose(Image.Transpose.ROTATE_90).convert("RGB").save(PLATES / "carpet.jpg", quality=97)
    with Image.open(PHOTOS / "ember.jpg") as fire:
        fire.convert("RGB").save(PLATES / "ember.jpg", quality=97)


if __name__ == "__main__":
    prepare()
