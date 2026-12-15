import { test, expect } from '@playwright/test'
import { readdir, stat } from 'node:fs/promises'

// The browser's encoded body bytes exclude HTTP headers. transferSize includes
// Chrome's allowance for headers. Both report this local server, not a CDN bill.
async function measure(page) {
  await page.waitForLoadState('networkidle')
  return page.evaluate(() => {
    const resources = [
      ...performance.getEntriesByType('navigation'),
      ...performance.getEntriesByType('resource'),
    ].filter(entry => entry.name.startsWith(location.origin))
    return {
      entries: resources.length,
      bodyBytes: resources.reduce((sum, item) => sum + item.encodedBodySize, 0),
      transferredBytes: resources.reduce((sum, item) => sum + item.transferSize, 0),
    }
  })
}

async function tour(page, edition) {
  if (edition === '/') {
    await page.locator('[data-dialog="rooms"]').click()
    await page.locator('#rooms img').evaluate(image => image.decode())
    await page.keyboard.press('Escape')
  }
  await page.locator('[data-dialog="plans"]').first().click()
  await page.locator('#plans img').evaluate(image => image.decode())
  await page.keyboard.press('Escape')
  for (const id of ['society','bunker','provisions','membership']) {
    await page.locator('#' + id).evaluate(section => section.scrollIntoView())
  }
  await page.locator('main img').evaluateAll(images => Promise.all(images.map(image => image.decode())))
}

for (const [label, width, height, dpr] of [
  ['phone', 390, 844, 3], ['desktop', 1440, 900, 1], ['retina', 1440, 900, 2],
]) {
  test.describe(label + ' transfer', () => {
    test.use({ viewport: { width, height }, deviceScaleFactor: dpr })
    for (const edition of ['/', '/below-stairs']) {
      test(edition + ' cold and warm tour, interactive burst and idle', async ({ page, baseURL, browserName }) => {
        test.skip(browserName !== 'chromium', 'Compare Resource Timing counters in one engine')
        const requests = []
        page.on('request', request => requests.push({
          url: request.url(), method: request.method(), type: request.resourceType(),
        }))
        await page.goto(edition)
        await page.evaluate(() => document.fonts.ready)
        const entry = await measure(page)
        await tour(page, edition)
        const full = await measure(page)
        const loaded = requests.length
        // Exercise UI actions that could otherwise trigger an API or a delivery.
        for (let i = 0; i < 3; i++) {
          await page.locator('[data-dialog="quote"]').click()
          await page.locator('#extras input').nth(i).click()
          await page.keyboard.press('Escape')
          await page.locator('.standing-order .segments label').nth(i).click()
          await page.locator('[data-dialog="manifest"]').click()
          await page.locator('#confirm-order').click()
          await page.keyboard.press('Escape')
          await page.locator('[data-dialog="admission"]').nth(i).click()
          await page.locator('#member-name').fill('Anonymous member')
          await page.keyboard.press('Escape')
        }
        const burstRequests = requests.length - loaded
        // Navigate with the same cache, including the optional close-up again.
        await page.goto(edition)
        await tour(page, edition)
        const warm = await measure(page)
        // A virtual clock replaces the timing API, so install it only after
        // recording the warm navigation and checking that it reported entries.
        expect(warm.entries).toBeGreaterThan(10)
        const inactive = requests.length
        await page.clock.install()
        await page.clock.fastForward('24:00:00')
        const idleRequests = requests.length - inactive
        console.log(JSON.stringify({ edition, label, width, height, dpr, entry, full, warm, burstRequests, idleRequests }))
        expect(burstRequests).toBe(0)
        expect(idleRequests).toBe(0)
        expect(requests.filter(r => !r.url.startsWith(baseURL + '/') || r.method !== 'GET' ||
          ['fetch','xhr','websocket','eventsource'].includes(r.type))).toEqual([])
        // These are regression ceilings for static files, not a spending budget.
        const photos = requests.filter(r => /\/assets\/(?:hill|drawing|cellar|supper|evening|roots|chairman)-/.test(r.url))
        expect(photos.length > 0).toBe(edition === '/below-stairs')
        expect(full.entries).toBeLessThanOrEqual(24)
        expect(full.bodyBytes).toBeGreaterThan(300000)
        expect(full.bodyBytes).toBeLessThan(1800000)
        expect(warm.transferredBytes).toBeLessThanOrEqual(full.transferredBytes)
      })
    }
  })
}

test('the published package contains only the intended types of static file', async () => {
  const files = await readdir('dist', { recursive: true })
  expect(files.length).toBeLessThanOrEqual(72)
  for (const file of files) {
    expect(file).toMatch(/^(?:(?:index|below-stairs|bunker|provisions|membership)\.html|robots\.txt|(?:society|square|below-stairs(?:-square)?|bunker|provisions|membership)\.jpg|assets(?:[/\\][\w.-]+\.(?:webp|avif|svg|woff2|js|css|txt))?)$/)
    expect((await stat('dist/' + file)).size).toBeLessThan(1024 * 1024)
  }
})
