import { expect, test } from '@playwright/test'
import { readFile } from 'node:fs/promises'

const edition = '/below-stairs'
const phone = { width: 390, height: 844 }
const browserErrors = new WeakMap()

async function expectDownload(page, button) {
  const saved = page.waitForEvent('download')
  await page.locator(button).tap()
  const file = await saved
  const png = await readFile(await file.path())
  expect(png.toString('hex', 0, 8)).toBe('89504e470d0a1a0a')
  expect(png.length).toBeGreaterThan(30000)
}

test.beforeEach(async ({ page }) => {
  const errors = []
  browserErrors.set(page, errors)
  page.on('pageerror', error => errors.push(error.message))
  page.on('response', response => {
    if (response.status() >= 400) errors.push([response.status(), response.url()])
  })
  await page.goto(edition)
  await page.evaluate(() => document.fonts.ready)
})

test.afterEach(async ({ page }) => {
  expect(browserErrors.get(page)).toEqual([])
})

test('the name, house, invitation and room descriptions fit phones, tablets and wide screens', async ({ page }) => {
  await expect(page.getByRole('heading', { level: 1 })).toHaveAccessibleName('Thame Preppers Society')
  for (const [width, height] of [
    [320, 320], [320, 457], [320, 568], [360, 390], [360, 520], [390, 500], [600, 550],
    [375, 667], [390, 844], [430, 932], [490, 700], [533, 800], [540, 800],
    [568, 320], [667, 375], [844, 390], [768, 1024], [950, 950], [1080, 950], [1366, 768],
    [1440, 900], [1920, 1080], [2560, 1080],
  ]) {
    await page.setViewportSize({ width, height })
    // A previous source can still be decoded while a portrait crop loads.
    await expect.poll(() => page.locator('.terrace img').evaluate(image =>
      image.currentSrc.includes('hill-narrow-'))).toBe(width <= height)
    const layout = await page.evaluate(async () => {
      const area = selector => document.querySelector(selector).getBoundingClientRect()
      const house = document.querySelector('.terrace img')
      await new Promise(resolve => requestAnimationFrame(resolve))
      await house.decode()
      const terrace = area('.terrace')
      const cropHeight = innerWidth <= innerHeight ? 720 : 528
      const title = area('h1')
      const invitation = area('.invitation')
      const lawn = area('.lawn')
      // Temporarily include the non-interactive landscape in hit-testing to
      // catch stacking regressions that would hide the invitation under it.
      const surface = document.querySelector('.surface')
      surface.style.pointerEvents = 'auto'
      const owner = document.elementFromPoint(innerWidth / 2, invitation.y + 10)
      surface.style.removeProperty('pointer-events')
      return {
        scrollWidth: document.documentElement.scrollWidth,
        clearOfMenu: title.top >= area('.masthead').bottom - 2,
        clearOfRoof: title.bottom < terrace.y + terrace.height * 75 / cropHeight,
        clearOfDoor: invitation.top > terrace.y + terrace.height * 220 / cropHeight + 8,
        titleFits: document.querySelector('h1').scrollWidth <= innerWidth + 1,
        fullBleed: terrace.left <= 1 && terrace.right >= lawn.right - 1 && terrace.bottom >= lawn.bottom - 1,
        invitation: !!owner.closest('.invitation') && invitation.bottom <= innerHeight,
        readable: ['#bunker', '.reserve-room .floor-copy'].every(selector => {
          const frame = area(selector)
          const words = area(selector + ' > div')
          const link = area(selector + ' .descend')
          return words.top >= frame.top && words.right < frame.right &&
            link.right <= frame.right && link.bottom <= frame.bottom
        }),
      }
    })
    expect(layout, width + ' × ' + height).toEqual({
      scrollWidth: width, clearOfMenu: true, clearOfRoof: true, clearOfDoor: true, titleFits: true,
      fullBleed: true, invitation: true, readable: true,
    })
  }
})

test('the name sinks behind the roof, the lawn lifts away and scrolling back restores the cover', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'no-preference' })
  await expect(page.locator('.surface')).toHaveCSS('position', 'sticky')
  for (const viewport of [{ width: 1440, height: 900 }, phone]) {
    const { height } = viewport
    await page.setViewportSize(viewport)
    const scene = progress => page.evaluate(async progress => {
      const rect = selector => document.querySelector(selector).getBoundingClientRect()
      const travel = rect('#bunker').top + scrollY
      window.scrollTo({ top: travel * progress, behavior: 'instant' })
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))
      const title = rect('h1')
      const cutout = rect('.terrace')
      return {
        titleY: title.y + title.height / 2,
        roofY: cutout.y + cutout.height * (innerWidth <= innerHeight ? 75 / 720 : 75 / 528),
        grassY: rect('.soil').y,
        roomY: rect('.salon-view').y,
        fold: getComputedStyle(document.querySelector('.lawn')).clipPath,
        opacity: getComputedStyle(document.querySelector('h1')).opacity,
      }
    }, progress)
    const start = await scene(0)
    expect(start.titleY).toBeLessThan(start.roofY)
    expect(start.grassY).toBeGreaterThan(height - 3)
    const behind = await scene(.25)
    expect(behind.titleY).toBeGreaterThan(behind.roofY)
    expect(behind.roofY).toBeLessThan(start.roofY)
    expect(behind.opacity).toBe('1')
    const opening = await scene(.46)
    expect(opening.fold).not.toBe(start.fold)
    expect(opening.grassY).toBeLessThan(height * .53)
    expect(opening.grassY).toBeGreaterThan(height * .25)
    expect(opening.roomY).toBeLessThan(opening.grassY)
    await expect(page.locator('.invitation')).toBeHidden()
    const end = await scene(1)
    expect(end.grassY).toBeLessThan(0)
    expect(Math.abs(end.roomY)).toBeLessThan(2)
    await expect(page.locator('#bunker h2')).toBeInViewport({ ratio: 1 })
    expect(await scene(0)).toEqual(start)
    await expect(page.locator('.invitation')).toBeVisible()
  }
})

test('turning a phone sideways during the descent clears and restores the moving layers', async ({ page }) => {
  await page.setViewportSize(phone)
  await page.emulateMedia({ reducedMotion: 'no-preference' })
  const hill = page.locator('.grounds')
  await expect(page.locator('.surface')).toHaveCSS('position', 'sticky')
  await page.evaluate(() => window.scrollTo({ top: 560, behavior: 'instant' }))
  await expect(page.locator('.invitation')).toBeHidden()
  await page.setViewportSize({ width: 667, height: 375 })
  await expect(hill).toHaveCSS('transform', 'none')
  await expect(page.locator('.invitation')).toBeVisible()
  await page.setViewportSize(phone)
  await expect(page.locator('.surface')).toHaveCSS('position', 'sticky')
  await expect(hill).not.toHaveCSS('transform', 'none')
  await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'instant' }))
  await expect(page.locator('.invitation')).toBeInViewport()
})

test('direct links and changes to reduced motion keep the rooms accessible', async ({ page }) => {
  await page.setViewportSize(phone)
  await expect(page.locator('.surface')).toHaveCSS('position', 'relative')
  await expect(page.locator('.soil')).toBeHidden()
  expect((await page.locator('.salon').boundingBox()).y).toBe(phone.height)
  await page.getByText('Explore below').click()
  await expect(page.locator('#bunker h2')).toBeInViewport()
  await page.getByText('Down to the cellar').click()
  await expect(page.locator('#cellar-title')).toBeInViewport()
  await page.emulateMedia({ reducedMotion: 'no-preference' })
  await page.goto(edition + '#bunker')
  await expect(page.locator('#bunker h2')).toBeInViewport()
  await expect(page.locator('.invitation')).toBeHidden()
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await expect(page.locator('.salon-view')).toHaveCSS('transform', 'none')
  await expect(page.locator('h1')).toHaveCSS('translate', 'none')
  await page.getByText('Back to top').click()
  await expect(page.locator('h1')).toBeInViewport()
  const missing = await page.locator('a[href^="#"]').evaluateAll(links =>
    links.map(link => link.hash.slice(1)).filter(id => !document.getElementById(id)))
  expect(missing).toEqual([])
  await expect(page.getByRole('link', { name: 'Simple Things' })).toHaveAttribute('href', 'https://simplethin.gs/')
  await page.getByText('Visit the illustrated edition').click()
  await expect(page.locator('.house')).toBeVisible()
})

test.describe('phone tour', () => {
  test.use({ hasTouch: true, viewport: phone })

  test('a native swipe moves the lawn and the jump links reach both rooms', async ({ page, browserName }) => {
    await page.emulateMedia({ reducedMotion: 'no-preference' })
    await expect(page.locator('.surface')).toHaveCSS('position', 'sticky')
    if (browserName === 'chromium') {
      const session = await page.context().newCDPSession(page)
      try {
        for (let i = 0; i <= 8; i++) {
          await session.send('Input.dispatchTouchEvent', {
            type: i === 0 ? 'touchStart' : 'touchMove',
            touchPoints: [{ x: 180, y: 680 - i * 57 }],
          })
        }
        await session.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] })
        await expect(page.locator('.invitation')).toBeHidden()
        expect(await page.evaluate(() => scrollY)).toBeGreaterThan(215)
      } finally {
        await session.detach()
      }
      await page.goto(edition)
    }
    await page.getByText('Explore below').tap()
    await expect(page.locator('#bunker h2')).toBeInViewport({ ratio: 1 })
    await page.getByText('Down to the cellar').tap()
    await expect(page.locator('#cellar-title')).toBeInViewport({ ratio: 1 })
  })

  test('both plan buttons select the right level and a fully fitted Chiltern costs £750,000', async ({ page }) => {
    for (const [section, label] of [['.reserve-room', 'Reserve cellar'], ['.commissioning', 'Drawing room']]) {
      await page.locator(section + ' [data-dialog=plans]').tap()
      await expect(page.getByRole('radio', { name: label })).toBeChecked()
      await page.getByRole('button', { name: 'Close floor plans' }).tap()
    }
    await page.locator('[data-dialog=quote]').tap()
    await expect(page.locator('#quote-price')).toHaveText('£350,000')
    for (const extra of await page.getByRole('checkbox').all()) await extra.check()
    await expect(page.locator('#quote-price')).toHaveText('£750,000')
    await expectDownload(page, '#save-quote')
  })

  test('the menu, Waitrose order and charter stay in this edition and a card downloads locally', async ({ page }) => {
    await page.getByText('Menu', { exact: true }).tap()
    await page.getByRole('navigation').getByText('Provisions').tap()
    await expect(page).toHaveURL(/below-stairs#provisions$/)
    await page.locator('.segments').getByText('Fortnightly').tap()
    await page.getByText('Review Standing Order').tap()
    await expect(page.locator('#manifest-total')).toHaveText('£587')
    await page.locator('#confirm-order').tap()
    await page.getByLabel('Close standing order').tap()
    await expect(page.locator('.order-status')).toContainText('Fortnightly')
    await page.getByText('Read the Society Charter').tap()
    await page.getByText('Apply for Membership').tap()
    await expect(page).toHaveURL(/below-stairs#membership$/)
    await page.locator('[data-choice=dog]').tap()
    await page.locator('#member-name').fill('Monty')
    await expect(page.locator('#club-card')).toHaveAccessibleName(/Monty.*Minister for Labradors/)
    await expectDownload(page, '#save-card')
    expect(await page.evaluate(() => [document.cookie, localStorage.length, sessionStorage.length])).toEqual(['', 0, 0])
  })
})

test('the photographic page passes axe with the mobile menu collapsed and expanded', async ({ page }) => {
  await page.setViewportSize(phone)
  await page.addScriptTag({ path: './node_modules/axe-core/axe.min.js' })
  for (const open of [false, true]) {
    if (open) await page.locator('.menu-toggle').click()
    const errors = await page.evaluate(async () => {
      const { violations } = await window.axe.run(document, {
        runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] },
      })
      return violations.map(v => [v.id, v.nodes.map(n => [n.target, n.failureSummary])])
    })
    expect(errors).toEqual([])
  }
})

test('both the modern and fallback photographs decode, with a portrait crop on mobile', async ({ page }) => {
  await page.setViewportSize(phone)
  const pictures = page.locator('main picture img')
  await expect(pictures).toHaveCount(4)
  for (const format of ['avif', 'webp']) {
    if (format === 'webp') {
      await page.locator('source[type="image/avif"]').evaluateAll(sources =>
        sources.forEach(source => source.media = 'not all'))
    }
    await pictures.evaluateAll(images => images.forEach(image => image.loading = 'eager'))
    await expect.poll(() => pictures.evaluateAll(images => images.map(image =>
      image.complete && image.naturalWidth > 0 && image.currentSrc.split('.').pop()))).toEqual(Array(4).fill(format))
    await pictures.evaluateAll(images => Promise.all(images.map(image => image.decode())))
    expect(await pictures.first().evaluate(image => image.currentSrc)).toContain('hill-narrow-')
  }
})
