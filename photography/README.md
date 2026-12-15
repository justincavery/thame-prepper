# Below stairs artwork

The production site uses the finished AVIF and WebP files in [assets/estate](../assets/estate). The site build and social card renderer work from a fresh checkout with npm. Everything below is optional and runs on the artist’s machine.

## The house

The façade and some of the planting come from the 925 × 620 reference photograph supplied for this project. The original photograph is excluded from the repository. Rebuilding the exterior requires the same crop and permission to use it. Changing the house means redrawing the masks in [estate.py](estate.py).

The source image is sampled in its original pixel coordinates. The chimney, gables, glazing, terrace and shrubs have separate masks. The compositing script relights the brickwork, places lamps behind the window bars and builds a sloping lawn from the original grass, a meadow and a grass texture. The dusk sky is a separate image. The browser places real type between the sky and the transparent foreground.

The desktop foreground covers 1,200 × 528 units. The phone crop uses the central 600 × 720 units. The front door sits 220 units below the top in both. The matching offsets in [below-stairs.css](../below-stairs.css) keep the threshold level. [bank.py](bank.py) makes a separate strip of soil with an irregular root edge. [below-stairs.js](../below-stairs.js) lifts the house and turns this strip towards the viewer as the drawing room appears.

## The rooms

[workshop.py](workshop.py) contains the geometry, material, lighting and camera helpers for Blender Cycles. Each scene builds in a fresh background process and writes a 16-bit PNG. The architectural plans are fictional illustrations.

| Scene | Details |
| --- | --- |
| [library.py](library.py) | Panelled drawing room, bookcases, strings of lights, fire, champagne service and the Society’s reading material |
| [vault.py](vault.py) | Ribbed brick vault, individual bottles in oak racks, tasting table, stools and a green cellar door |
| [larder.py](larder.py) | A bottle of Cuvée de Thame, two coupes, a silver salver, caviar and a mother-of-pearl spoon |
| [labels.py](labels.py) | Original bottle and tin designs using the Society’s crest and local fonts |
| [press.py](press.py) | Colour grading, soft glow, fine grain and responsive exports |

## Rebuilding the art

Run from the repository root with Python 3.14, the Cairo library and Blender 4.5 LTS on the command path. The original renders used Blender 4.5.18, Cycles on CPU and the versions in [requirements.txt](requirements.txt). The scripts use an ignored `photography/work/` folder for downloads, working images, labels and temporary fonts. Only the source download step uses the network. The original house stays local.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r photography/requirements.txt
.venv/bin/python photography/sources.py
.venv/bin/python photography/labels.py
```

For the exterior and portrait, supply the original photograph to the first command. The last three commands write production images.

```sh
.venv/bin/python photography/estate.py "/path/to/house.png"
.venv/bin/python photography/press.py outside
.venv/bin/python photography/bank.py
.venv/bin/python photography/chair.py
```

For the interiors, run any required scene and then pass the matching names to the export script. The three arguments after `--` are output name, width and maximum samples. For a quick proof use a different name and smaller values such as `library-proof 480 1`. Production renders take considerably more CPU time.

```sh
blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python photography/library.py -- drawing 2600 72
blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python photography/vault.py -- cellar 2600 72
blender -b --factory-startup --disable-autoexec --python-exit-code 1 --python photography/larder.py -- provisions 1608 92
.venv/bin/python photography/press.py drawing cellar provisions
npm run social -- --below-stairs
npm test
```

Review the phone and landscape crops in both editions after changes. Images may differ slightly across Blender builds, denoisers and library versions.

## Portrait film

The optional [film renderer](../scripts/film.mjs) opens the single-file tour offline in headless Chrome. It scrolls the actual page, uses [film.css](film.css) to replace the navigation with captions and adds the cellar and supper shots. The final film has no audio.

From the project root, run `npm run film -- --proof` to check seven frames under `photography/work/`. To encode the [15-second MP4](../sharing/below-stairs.mp4), run `npm run film` with FFmpeg on the command path or `FFMPEG` set to the executable. The export used FFmpeg 7.0.2 with libx264 at 30 frames per second. It needs no Python packages, raw photos or external requests.

## Source credits

- The project’s supplied house photograph is separate from the public-domain inputs.
- [Poly Haven](https://polyhaven.com/license) supplies the CC0 panoramas, textures and models. The panorama sources are [Kloppenheim 06](https://polyhaven.com/a/kloppenheim_06), [Lythwood Field](https://polyhaven.com/a/lythwood_field), [Hilly Terrain 01](https://polyhaven.com/a/hilly_terrain_01) and [Evening Meadow](https://polyhaven.com/a/evening_meadow). [sources.py](sources.py) lists the exact texture and furniture identifiers, resolves their 2K diffuse maps and 1K glTF models and checks each file against the supplier’s checksum. Each asset page uses `https://polyhaven.com/a/` followed by its identifier.
- The [Ushak carpet](https://www.rawpixel.com/image/8556258/ushak-carpet-with-unusual-overall-pattern), [burning logs](https://www.rawpixel.com/image/5927681/photo-image-public-domain-house-fire) and [Labrador portrait](https://www.rawpixel.com/image/5904396/photo-image-public-domain-dog-free) are Rawpixel public-domain images indexed by Openverse as CC0 1.0. [chair.py](chair.py) grades the portrait for its circular mount.
- [Bodoni Moda](https://github.com/indestructible-type/Bodoni) Latin 600 comes from [Fontsource](https://fontsource.org/fonts/bodoni-moda). Bodoni Moda, Newsreader and DM Sans are bundled with their [Open Font Licences](../assets/fonts).
