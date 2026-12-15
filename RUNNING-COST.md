# Running cost

Reviewed on 15 December 2026 for the illustrated and photographic editions. The owner registered thameprepperssociety.co.uk and uses a free Cloudflare zone with a static Pages Direct Upload project. The estimates cover the site owner’s hosting costs in GBP.

## Estimated monthly bill

Cloudflare’s [pricing for static asset requests](https://developers.cloudflare.com/pages/functions/pricing/) makes them free and unlimited on both free and paid plans where the requests do not invoke Functions. All five pages consist entirely of static files. Gross site hosting and additional hosting for Below stairs are estimated at **£0 per month** for each scenario. Other services on the account and actual bills are unknown.

| Scenario | Complete cold visits per month | Illustrated only | Below stairs only | Hosting for either workload |
| --- | ---: | ---: | ---: | ---: |
| Idle | 0 | 0 GB | 0 GB | £0 |
| Example ordinary month | 1,000 | 1.6 GB | 1.5 GB | £0 |
| Example Facebook surge | 100,000 | 160 GB | 150 GB | £0 |

The visitor counts are planning assumptions. Each transfer column prices the same set of visits through one edition. For a mixed audience, add the respective shares. A surge of 10,000 complete photographic visits in an hour would transfer about 15 GB in that hour. The main multiplier is uncached image loads. We round the largest measured complete tour to 1.6 MB for the illustrated edition and 1.5 MB for Below stairs, using decimal units.

A social crawler can also request HTML and a 117–212 kB landscape JPEG. The photographic landscape JPEG is 192 kB and the optional square is 333 kB. Fetching both on each of 1,000 scrapes would add roughly 0.53 GB of images. The lossless PNGs and optional MP4 stay in GitHub, outside the Pages deployment. Bots, retries, device sizes, browsers without AVIF and caching affect transfer.

The quoted .co.uk registration was £5.50. The receipt and renewal price are unverified. The optional art build downloads public-domain assets and uses CPU time locally. Its electricity and development-machine charges are unknown. Neither a visit nor a routine site build renders a scene. There is no visitor-triggered compute, database, mail, payment, scheduled restock, image generation or external font request.

## Measured locally

Run `npm run test:cost` from the checkout. The [Playwright checks](tests/transfer.spec.js) use the local production build in headless Chrome with Resource Timing. This measurement used `index-Y1vGZOB6.js`, `below-stairs-sr-nWG9n.js` and `society-CcrjLbye.js`. The table uses `transferSize` in bytes including Chrome’s allowance for headers. The full tour already includes the first page.

| Edition | Viewport and pixel ratio | Cold entry | Cold full tour | Same-browser repeat | Full resource entries |
| --- | --- | ---: | ---: | ---: | ---: |
| Illustrated | 390 × 844 at 3× | 803,273 | 1,596,618 | 6,300 | 21 |
| Below stairs | 390 × 844 at 3× | 748,544 | 1,001,631 | 6,000 | 20 |
| Illustrated | 1440 × 900 at 1× | 503,432 | 1,111,789 | 6,300 | 21 |
| Below stairs | 1440 × 900 at 1× | 702,466 | 888,765 | 6,000 | 20 |
| Illustrated | 1440 × 900 at 2× | 1,035,394 | 1,352,721 | 6,000 | 20 |
| Below stairs | 1440 × 900 at 2× | 1,244,551 | 1,497,638 | 6,000 | 20 |

The tour loads the illustrated close-up where present, both storeys of the plan and all sections, including the lazy-loaded images. The original edition downloads none of the new photos. In both editions three rounds of quote changes, standing orders and personalised cards made **zero additional requests**. Advancing the page clock by 24 hours also made **zero additional requests**. All observed page requests were local GETs. A social share, cache eviction or reload can bring a new request. The test does not measure concurrent hosting capacity, CDN cache behaviour, supplier counters or an invoice.

## Live deployment check

On 15 December 2026, a headless Chrome visit to [Below stairs](https://thameprepperssociety.co.uk/below-stairs) on Cloudflare Pages measured 1,002,006 transferred bytes at 390 × 844 and 3× pixel density, and 889,138 bytes at 1440 × 900 and 1×. Each fresh browser context recorded 22 same-origin entries. The visit included the scroll reveal, both rooms, the cellar plan, a quotation, a change to the delivery interval and a membership card. Readings were taken before returning to the illustrated site.

The five live pages and 66 other static files matched the production build at `59d84e5`. These browser and file checks do not measure total account traffic or billing.

## Limits and checks after launch

- The build has 71 files. Its largest asset is 732,264 bytes. The [Pages Free limits](https://developers.cloudflare.com/pages/platform/limits/) are 20,000 files, 25 MiB per file, one concurrent build and 500 builds per month. The site builds locally and uploads the output. Visits and pushes trigger no cloud builds.
- The tests flag a full tour above 24 resource entries, a body of 1.8 MB or more, a file of 1 MiB or more, or a package above 72 paths including the assets directory. They also flag any non-local requests, additional idle traffic or repeated-interaction traffic. These regression checks do not impose a live traffic cap.
- To keep the hosting budget at £0, retain a free static plan, leave Functions and paid extras disabled and review any provider change first. If deployments reach the account limit, keep the last static version live until the allowance resets.
- The site owner should check the provider’s request, transfer, deployment and billing counters after the first reporting interval and day, after a large share, and whenever pricing or the site changes. No live counters or billing alerts are connected here. Investigate any non-zero projected site charge and disable the chargeable feature or revert the deployment before sending more traffic.
