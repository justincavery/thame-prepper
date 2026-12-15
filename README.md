# Thame Preppers Society

*The end of the world, in good taste.*

![The Society’s Oxfordshire residence and underground drawing room](public/society.jpg)

A fictional private members’ society in Thame, Oxfordshire. This is a [Simple Things](https://simplethin.gs/) experiment in illustration, web design and interaction. The running joke is how long any of us could survive without Waitrose.

## Take the tour

- Open the house illustration to look around. Swipe the picture, use the arrows or press the left and right arrow keys.
- Scroll through the Chiltern to separate the orangery, drawing room and reserve cellar. Use the numbered markers, range control or floor plans to inspect the details. Reduced motion starts with the floors apart.
- Make an itemised quotation, organise a fictional food delivery or answer the membership question. The quote and personalised membership card download as PNGs.

All three activities run in the browser. Refreshing clears the page’s in-memory records. There are no accounts, analytics, payments, scheduled jobs or connections to retailers. Names entered for membership cards stay on the device. The drawings are fictional and have no construction use.

## Local development

Use Node.js 22.12 or newer and npm. From the project root run

```sh
npm ci
npm run dev
```

The browser runs plain HTML, CSS and JavaScript. Vite handles local development and produces the static site. All fonts and illustrations are included in the repository.

| To edit | Start with |
| --- | --- |
| Copy, navigation, plans and quote options | [index.html](index.html) |
| Typography, breakpoints, print textures and motion | [styles.css](styles.css) |
| Room captions, scroll behaviour, delivery pricing and membership titles | [main.js](main.js) |
| Downloadable stationery | [stationery.js](stationery.js) |
| Scaled drawing-room and cellar illustrations | [assets/floor-plans.svg](assets/floor-plans.svg) |

## Production and Facebook sharing

```sh
npm run build
npm run preview
```

Publish only the contents of `dist/` at the root of a static site. No application server or Python installation is needed for the build. There is no automatic publishing workflow in this repository.

For the public build, set `SITE_URL` to the final HTTPS origin, with no path or query. Replace the reserved example below with the chosen domain.

```sh
SITE_URL=https://thame.example npm run build
```

The [build script](scripts/build.mjs) writes the canonical link, Open Graph URL and absolute URL for the included 1200 × 630 JPEG. It uses `CF_PAGES_URL` as a fallback for Cloudflare Pages previews. Without either variable the image path remains root-relative for local testing. Before sharing, check the deployed page and `/society.jpg` over HTTPS, then check the link in the [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/).

See the [running cost and transfer checks](RUNNING-COST.md) for sizing and hosting assumptions.

## Tests

```sh
npm test
npm run test:cost
```

Playwright builds and serves the production output locally on port 4189. Tests run headlessly with one worker. The default engine uses installed Google Chrome. To use Playwright’s own Chromium build, run `npx playwright install chromium` and set `BROWSER_CHANNEL=chromium`.

To also run the functional suite in Firefox and WebKit, install the browser binaries and any required system libraries, then run

```sh
npx playwright install firefox webkit
CROSS_BROWSER=1 npm test -- tests/society.spec.js
```

The suite checks layouts from 320 to 1920 CSS pixels, keyboard and touch input, the animated and reduced-motion views, floor selection and zoom, quotes, delivery arithmetic, local card generation, the image metadata and axe accessibility rules for the page and its dialogues. Resource Timing checks use Chrome for comparable readings. Browser emulation and automated checks complement testing on physical phones and with assistive technology.

## Artwork

The finished files live in [assets/art](assets/art). The [illustration sources](illustration) draw the grounds, furnished rooms, architectural layers, skyline and provisions using Cairo paths, seeded textures and washes. The crest, plans and membership illustrations are editable SVGs. Newsreader and DM Sans are served locally with their [Newsreader](assets/fonts/newsreader-OFL.txt) and [DM Sans](assets/fonts/dmsans-OFL.txt) Open Font Licences.

Only rebuild the illustrations when changing them. The optional renderer needs Python 3.12 or newer, the Cairo library and Liberation Serif for the tiny labels. It writes over the generated files in `assets/art/`. On a fresh checkout with the npm packages installed, run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r illustration/requirements.txt
.venv/bin/python illustration/render.py
npm run social
```

The last command alone rebuilds [the sharing image](public/society.jpg) from [its layout](illustration/social.html) in headless Chrome. Check the generated images and rerun the tests before committing changes to them.
