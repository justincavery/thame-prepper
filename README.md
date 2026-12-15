# Thame Preppers Society

*The end of the world, in good taste.*

![The Society’s Oxfordshire residence and underground drawing room](public/society.jpg)

A fictional private members’ society in Thame, Oxfordshire. This is a [Simple Things](https://simplethin.gs/) experiment in illustration, web design and interaction. The running joke is how long any of us could survive without Waitrose.

![Below stairs, with the drawing room and wine cellar hidden under the lawn](public/below-stairs.jpg)

## Take the tour

- **The illustrated edition** at `/` opens with a house you can inspect. Swipe the picture or use the arrow keys to visit each room. Scroll through the Chiltern to separate the orangery, drawing room and reserve cellar. Use the numbered markers, range control or floor plans to inspect the details. Reduced motion starts with the floors apart.
- **Below stairs** at `/below-stairs` opens at dusk. Scroll to tuck the name behind the roof, peel the garden up and step into the drawing room. Use the links to jump straight to the rooms. With reduced motion or a very short viewport, the pictures follow one another in normal page order.
- Make an itemised quotation, organise a fictional food delivery or answer the membership question. The quote and personalised membership card download as PNGs.

All three activities run in the browser. Refreshing clears the page’s in-memory records. There are no accounts, analytics, payments, scheduled jobs or connections to retailers. Names entered for membership cards stay on the device. The drawings are fictional and have no construction use.

## Local development

Use Node.js 22.12 or newer and npm. From the project root run

```sh
npm ci
npm run dev
```

The browser runs plain HTML, CSS and JavaScript. Vite handles local development and produces the static site. All fonts and finished images are included in the repository. Open `/below-stairs` on the same development origin to try the photographic version.

For an offline proof, run `npm run standalone` and open `photography/work/below-stairs.html` in a browser. This file bundles the interactive photographic edition, fonts and large WebP crops. The footer links to Simple Things and the illustrated site still need internet access. Deploy the ordinary production build to Pages.

| To edit | Start with |
| --- | --- |
| Illustrated page and house tour | [index.html](index.html) and [main.js](main.js) |
| Photographic page, responsive crops and scroll reveal | [below-stairs.html](below-stairs.html), [below-stairs.css](below-stairs.css) and [below-stairs.js](below-stairs.js) |
| Typography, breakpoints, print textures and motion | [styles.css](styles.css) |
| Shared forms, plans, quotation and delivery pricing, membership titles | [includes](includes), [society.js](society.js) and the [Vite include plugin](vite.config.js) |
| Downloadable stationery | [stationery.js](stationery.js) |
| Scaled drawing-room and cellar illustrations | [assets/floor-plans.svg](assets/floor-plans.svg) |

## Live site and sharing

These public links each have a separate Open Graph and X card in the initial HTML. Share the short paths below for section previews. A fragment such as `/#bunker` goes to the same part of the site in the browser, but Facebook ignores the fragment when looking up the picture.

| Share link | 1200 × 630 image for a post |
| --- | --- |
| [thameprepperssociety.co.uk](https://thameprepperssociety.co.uk/) | [The residence](sharing/society.png) |
| [The Chiltern](https://thameprepperssociety.co.uk/bunker) | [The exploded bunker](sharing/bunker.png) |
| [Provisions](https://thameprepperssociety.co.uk/provisions) | [Eat by Thursday](sharing/provisions.png) |
| [Membership](https://thameprepperssociety.co.uk/membership) | [What would you save first?](sharing/membership.png) |
| [Below stairs](https://thameprepperssociety.co.uk/below-stairs) | [The secret under the lawn](sharing/below-stairs.png) |

The [Facebook draft](sharing/facebook.txt) links to the live illustrated homepage. To share the photographic edition, swap the last line for `https://thameprepperssociety.co.uk/below-stairs` once a Direct Upload has been verified. Check that the link’s preview shows the house at dusk.

The [illustrated](sharing/square.png) and [photographic](sharing/below-stairs-square.png) square cards measure 1200 × 1200. Both pages advertise the landscape picture first and the square as an alternative. Each app determines its own crop. The static site serves smaller JPEGs from `public/` for link previews. The lossless PNGs in `sharing/` are for posting directly.

The [15-second portrait film](sharing/below-stairs.mp4) is a silent 1080 × 1920 MP4 for a Facebook Story or Reel. It shows the name slipping behind the roof, the drawing room, the cellar and the Thursday deadline. Its closing frame uses the Society’s main domain. The film stays out of the web build.

## Cloudflare Pages

The production project is `thame-preppers-society`, with `main` as its production branch. It uses Direct Upload. A GitHub push alone does not publish changes. To prepare and check the production build locally, run

```sh
npm run build
npm run preview
```

The [build script](scripts/build.mjs) generates a static site in `dist/` with absolute HTTPS URLs on `thameprepperssociety.co.uk`. Set `SITE_URL` only to override the public origin for a different deployment. It needs no path or query. No application server or Python installation is needed for the build.

To update production, use an authenticated Wrangler session with Cloudflare Pages edit access to the hosting account. From a clean, pushed `main`, run

```sh
npm ci
npm test
npm run build
npx wrangler@4 pages deploy dist --project-name thame-preppers-society --branch main --commit-hash "$(git rev-parse HEAD)"
```

Verify all five public links, their canonical URLs and their `og:image` files. An unknown path can return the homepage with a 200 response on Pages. For a cached preview, use the [Facebook Sharing Debugger](https://developers.facebook.com/tools/debug/) to request a fresh scrape. See the [running cost and transfer checks](RUNNING-COST.md) for sizing and hosting assumptions.

## Tests

```sh
npm test
npm run test:cost
```

Playwright builds and serves the production output locally on port 4189. Tests run headlessly with one worker. The default engine uses installed Google Chrome. To use Playwright’s own Chromium build, run `npx playwright install chromium` and set `BROWSER_CHANNEL=chromium`.

To also run the functional suite in Firefox and WebKit, install the browser binaries and any required system libraries, then run

```sh
npx playwright install firefox webkit
CROSS_BROWSER=1 npm test -- tests/society.spec.js tests/below-stairs.spec.js
```

The suite checks layouts from 320 to 2560 CSS pixels, keyboard and touch input, phone rotation, the animated and reduced-motion views, image formats, floor selection and zoom, quotes, delivery arithmetic, local card generation, social metadata and axe accessibility rules. Resource Timing checks use Chrome for comparable readings. Browser emulation and automated checks complement testing on physical phones and with assistive technology.

## Artwork

The [photographic sources and credits](photography/README.md) cover the house composite, three Blender scenes, custom packaging and chairman’s portrait. The finished files live in [assets/estate](assets/estate). The masthead uses [Bodoni Moda](assets/fonts/bodoni-moda-OFL.txt).

The [illustration sources](illustration) draw the grounds, furnished rooms, architectural layers, skyline and provisions using Cairo paths, seeded textures and washes. The finished illustrations live in [assets/art](assets/art). The crest, plans and membership illustrations are editable SVGs. Newsreader and DM Sans are served locally with their [Newsreader](assets/fonts/newsreader-OFL.txt) and [DM Sans](assets/fonts/dmsans-OFL.txt) Open Font Licences.

Only rebuild the illustrations when changing them. The optional renderer needs Python 3.12 or newer, the Cairo library and Liberation Serif for the tiny labels. It writes over the generated files in `assets/art/`. On a fresh checkout with the npm packages installed, run

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r illustration/requirements.txt
.venv/bin/python illustration/render.py
npm run social
```

The last command alone rebuilds all sharing JPEGs and PNGs from the [illustrated](illustration/social.html) and [photographic](photography/social.html) layouts and [card definitions](scripts/cards.mjs) in headless Chrome. Use `npm run social -- --below-stairs` for just the photographic pair. Check the generated images and rerun the tests before committing changes to them.

To rebuild the portrait film, see the [optional film instructions](photography/README.md#portrait-film). Ordinary site builds need neither Blender nor FFmpeg.
