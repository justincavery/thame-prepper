# Running cost

Reviewed on 15 December 2026 for the illustrated launch build. The site owner would pay the hosting provider and domain registrar. No hosting or registration has been ordered.

## Estimated monthly bill

The forecast assumes **Cloudflare Pages Free**, serving only the built files. Cloudflare’s [pricing for static asset requests](https://developers.cloudflare.com/pages/functions/pricing/) makes those requests free and unlimited when they don’t invoke Functions. The estimated gross and additional charges for this site are both **£0 per month** on that plan at all three traffic levels below. Existing account use and the final provider are unknown.

| Scenario | Complete cold visits per month | Approximate transfer | Incremental hosting |
| --- | ---: | ---: | ---: |
| Idle | 0 | 0 GB | £0 |
| Example ordinary month | 1,000 | 1.6 GB | £0 |
| Example Facebook surge | 100,000 | 160 GB | £0 |

The visitor counts are assumptions for planning. A surge of 10,000 complete visits in an hour would transfer about 16 GB in that hour. The main multiplier is the number of uncached image loads. We use 1.6 MB per visit from the largest measured full tour below, in decimal units. A social crawler can also request the HTML and the 211 kB sharing image. Bots, retries, device sizes and caches will affect the actual totals. There is no per-visit compute, database, mail, payment, scheduled restock, image generation or external font request.

Domain purchase and renewal prices are unknown until a domain and registrar are chosen. On a host that bills for transfer, requests or build minutes, check the account’s existing usage and price the difference with this traffic included before launch.

## Measured locally

Run `npm run test:cost` from the checkout. The [Playwright checks](tests/transfer.spec.js) use the local production build in headless Chrome with Resource Timing. This measurement used the build containing `index-Kv67rsRj.js` and `index-Bl61kdYy.css`. The table uses `transferSize` in bytes, including Chrome’s allowance for headers. The full tour already includes the first page.

| Viewport and pixel ratio | Cold entry | Cold full tour | Same-browser repeat | Cold full resource entries |
| --- | ---: | ---: | ---: | ---: |
| 390 × 844 at 3× | 800,996 | 1,594,341 | 6,000 | 20 |
| 1440 × 900 at 1× | 501,155 | 1,109,512 | 6,000 | 20 |
| 1440 × 900 at 2× | 1,033,117 | 1,350,444 | 5,700 | 19 |

The tour loads the close-up picture, both storeys of the plan and all four sections. Three rounds of quote changes, standing orders and personalised cards made **zero additional requests**. Advancing the page clock by 24 hours also made **zero additional requests**. All observed page requests were local GETs. Local cache behaviour can differ from a deployed CDN. This test does not measure concurrent hosting capacity or a supplier invoice.

## Limits and checks after launch

- The build has 31 files. Its largest asset is 732,264 bytes. The [Pages Free limits](https://developers.cloudflare.com/pages/platform/limits/) are 20,000 files, 25 MiB per file, one concurrent build and 500 builds per month. Build frequency and shared account usage are the likely constraints. Visitors cannot trigger builds.
- The tests flag a full tour above 24 resource entries, a body of 1.8 MB or more, a file of 1 MiB or more, or a package above 40 paths. They also flag additional idle or repeated-interaction requests. These are regression checks. They do not impose a live traffic cap.
- To keep the hosting budget at £0, use a free static plan, leave Functions and paid extras disabled and review any provider change first. If builds approach the account limit, pause automatic deployments and keep the last static version live.
- The site owner should check the provider’s request, transfer, build and billing counters after the first reporting interval and day, after a large share, and whenever pricing or the site changes. No live counters or billing alerts are connected here. Investigate any non-zero projected site charge and disable the chargeable feature or revert the deployment before sending more traffic.
