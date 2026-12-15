import { expect, test } from '@playwright/test'
import { readFile } from 'node:fs/promises'

const phone = { width: 390, height: 844 }
const browserErrors = new WeakMap()

test.beforeEach(async ({ page }) => {
  const errors = []
  browserErrors.set(page, errors)
  page.on('pageerror', error => errors.push(error.message))
  page.on('response', response => {
    if (response.status() >= 400) errors.push([response.status(), response.url()])
  })
  await page.goto('/')
  await page.evaluate(() => document.fonts.ready)
})

test.afterEach(async ({ page }) => {
  expect(browserErrors.get(page)).toEqual([])
})

async function expectPicture(download, width, height) {
  const png = await readFile(await download.path())
  expect(png.toString('hex', 0, 8)).toBe('89504e470d0a1a0a')
  expect(png.readUInt32BE(16)).toBe(width)
  expect(png.readUInt32BE(20)).toBe(height)
  expect(png.length).toBeGreaterThan(30000)
}

async function save(page, button) {
  const download = page.waitForEvent('download')
  await page.locator(button).click()
  return download
}

test('the mobile composition, desktop type and navigation fit down to 320px', async ({ page }) => {
  for (const width of [320, 360, 390, 430, 600, 760, 761, 820, 930, 931, 1024, 1280, 1440, 1920]) {
    await page.setViewportSize({ width, height: 844 })
    const dimensions = await page.evaluate(() => {
      const area = selector => document.querySelector(selector).getBoundingClientRect()
      const heading = area('#headline')
      const house = area('.house')
      const nav = area('.masthead')
      const caption = area('.residence .caption')
      return {
        scrollWidth: document.documentElement.scrollWidth,
        headingLines: Math.round(heading.height / parseFloat(getComputedStyle(document.querySelector('h1')).lineHeight)),
        clearOfMenu: heading.top > nav.bottom,
        alongside: heading.right <= house.left + 1,
        below: house.top > heading.bottom,
        captionWidth: caption.width,
      }
    })
    expect(dimensions.scrollWidth, 'viewport ' + width).toBe(width)
    expect(dimensions.headingLines).toBe(3)
    expect(dimensions.clearOfMenu).toBeTruthy()
    expect(width <= 760 ? dimensions.below : dimensions.alongside).toBeTruthy()
    expect(dimensions.captionWidth).toBeLessThan(width)
    if (width <= 430) expect((await page.locator('.house').boundingBox()).y).toBeLessThan(430)
  }
  await expect(page.getByText('Thame Preppers Society is fictional.', { exact: false })).toBeVisible()
  await expect(page.getByRole('link', { name: 'Simple Things' })).toHaveAttribute('href', 'https://simplethin.gs/')
})

test('mobile menu is dismissible and the charter leads to membership', async ({ page }) => {
  await page.setViewportSize(phone)
  const menu = page.locator('.menu-toggle')
  const navigation = page.getByRole('navigation', { name: 'Main' })
  await expect(navigation).toBeHidden()
  await menu.focus()
  await page.keyboard.press('Enter')
  await expect(menu).toHaveAttribute('aria-expanded', 'true')
  await page.keyboard.press('Escape')
  await expect(menu).toBeFocused()
  await expect(navigation).toBeHidden()
  await menu.click()
  await navigation.getByText('The Society').click()
  await expect(page).toHaveURL(/#society$/)
  await expect(navigation).toBeHidden()
  await page.getByRole('button', { name: 'Read the Society Charter' }).click()
  const charter = page.getByRole('dialog')
  await expect(charter.getByRole('listitem')).toHaveCount(4)
  await charter.getByText('Apply for Membership').click()
  await expect(charter).toBeHidden()
  await expect(page).toHaveURL(/\/membership$/)
  await expect(page.getByRole('button', { name: 'The Labrador' })).toBeInViewport()
  await page.getByText('Back to top').click()
  await expect(page.getByRole('heading', { level: 1 })).toBeInViewport()
})

test('the illustrated residence opens, cycles in both directions and returns focus', async ({ page }) => {
  const trigger = page.getByRole('button', { name: /Inspect the illustrated rooms/ })
  await trigger.focus()
  await page.keyboard.press('Enter')
  const dialog = page.getByRole('dialog')
  await expect(dialog).toHaveAccessibleName('The drawing room')
  await dialog.locator('img').evaluate(image => image.decode())
  await page.keyboard.press('ArrowLeft')
  await expect(dialog).toHaveAccessibleName('The wine cellar')
  await dialog.getByLabel('Next room').click()
  await expect(dialog).toHaveAccessibleName('The drawing room')
  await page.keyboard.press('ArrowRight')
  await expect(dialog).toHaveAccessibleName('The emergency larder')
  await page.keyboard.press('ArrowRight')
  await expect(dialog).toHaveAccessibleName('The grounds')
  await page.keyboard.press('Escape')
  await expect(trigger).toBeFocused()
  await page.locator('.house').click({ force: true })
  await expect(dialog).toHaveAccessibleName('The drawing room')
  await page.mouse.click(4, 4)
  await expect(dialog).toBeHidden()
})

test('reduced motion starts expanded and every floor remains selectable', async ({ page }) => {
  await page.getByText('Explore the Bunker').click()
  await expect(page).toHaveURL(/\/bunker$/)
  const slider = page.getByRole('slider')
  await expect(slider).toHaveValue('100')
  await expect(page.locator('.pinned')).toHaveCount(0)
  for (const width of [1440, 390, 320]) {
    await page.setViewportSize({ width, height: 844 })
    for (const label of ['Assembled', 'Exploded']) {
      await page.getByRole('button', { name: label, exact: true }).click()
      await expect(slider).toHaveValue(label === 'Assembled' ? '0' : '100')
      for (const marker of await page.locator('.marker').all()) {
        const id = await marker.getAttribute('aria-controls')
        await marker.click()
        await expect(marker).toHaveAttribute('aria-pressed', 'true')
        await expect(page.locator('#' + id + ' p')).toBeVisible()
        await expect(page.locator('.specifications [open]')).toHaveCount(1)
      }
    }
  }
  await slider.focus()
  await page.keyboard.press('Home')
  await page.keyboard.press('ArrowRight')
  await expect(slider).toHaveAttribute('aria-valuetext', '1% separated')
  await page.keyboard.press('End')
  await expect(slider).toHaveAttribute('aria-valuetext', 'Fully exploded')
})

test('scrolling opens the actual three floors and manual control takes priority', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'no-preference' })
  for (const viewport of [{ width: 1440, height: 950 }, phone]) {
    await page.setViewportSize(viewport)
    const track = page.locator(viewport.width === 390 ? '.plate-track' : '.desktop-track')
    await expect(track).toHaveClass(/pinned/)
    const slider = page.getByRole('slider')
    const scroll = progress => track.evaluate((track, progress) => {
      const style = getComputedStyle(track)
      const pin = parseFloat(style.getPropertyValue('--pin'))
      const travel = parseFloat(style.getPropertyValue('--travel'))
      const initial = track.getBoundingClientRect().top + scrollY - pin
      window.scrollTo({ top: initial + progress * travel, behavior: 'instant' })
    }, progress)
    await scroll(-.4)
    await expect(slider).toHaveValue('0')
    const distance = () => page.evaluate(() => {
      const measure = name => document.querySelector('.layer.' + name).getBoundingClientRect().top
      return measure('reserve') - measure('garden')
    })
    const closed = await distance()
    await scroll(.35)
    await expect.poll(async () => Number(await slider.inputValue())).toBeGreaterThan(25)
    expect(Number(await slider.inputValue())).toBeLessThan(75)
    await scroll(1.05)
    await expect(slider).toHaveValue('100')
    expect(await distance()).toBeGreaterThan(closed * 2)
    await page.locator('[data-position="0"]').click()
    await scroll(.85)
    await expect(slider).toHaveValue('0')
    await page.locator('#top').evaluate(e => e.scrollIntoView({ behavior: 'instant' }))
    await expect(track).not.toBeInViewport()
  }
  await page.emulateMedia({ reducedMotion: 'reduce' })
  await expect(page.locator('.pinned')).toHaveCount(0)
  await expect(page.getByRole('slider')).toHaveValue('100')
})

test.describe('touchscreen navigation', () => {
  test.use({ hasTouch: true, viewport: { width: 320, height: 568 } })

  test('the floor plans follow the selected floor, zoom, pan and reset', async ({ page }) => {
    const trigger = page.getByRole('button', { name: 'Floor plans', exact: true })
    await page.getByRole('button', { name: /Inspect the reserve cellar/ }).tap()
    await trigger.tap()
    const dialog = page.getByRole('dialog')
    await expect(dialog.getByRole('radio', { name: 'Reserve cellar' })).toBeChecked()
    await expect(dialog.getByRole('listitem')).toHaveCount(3)
    await expect(dialog.getByText(/Twin caviar chillers/)).toBeVisible()
    const image = dialog.locator('img')
    await image.evaluate(image => image.decode())
    const frame = dialog.locator('.plan-window')
    const plate = dialog.getByRole('button', { name: 'Enlarge floor plan' })
    const original = await plate.boundingBox()
    const initialImageY = (await image.boundingBox()).y
    await expect(plate).toHaveAttribute('aria-pressed', 'false')
    await dialog.locator('label').getByText('Drawing room').tap()
    await expect(dialog.getByText(/Private study/)).toBeVisible()
    expect((await image.boundingBox()).y - initialImageY).toBeGreaterThan(original.height * .95)
    await plate.tap()
    await expect(plate).toHaveAttribute('aria-pressed', 'true')
    expect((await plate.boundingBox()).width).toBeGreaterThan(original.width * 1.5)
    await plate.focus()
    const x = await frame.evaluate(frame => frame.scrollLeft)
    await page.keyboard.press('ArrowRight')
    expect(await frame.evaluate(frame => frame.scrollLeft)).toBeGreaterThan(x)
    await page.keyboard.press('Enter')
    await expect(plate).toHaveAttribute('aria-pressed', 'false')
    expect((await plate.boundingBox()).width).toBeCloseTo(original.width, 0)
    const sheet = dialog.locator('.sheet')
    await sheet.evaluate(el => { el.scrollTop = el.scrollHeight })
    await expect(dialog.getByLabel('Close floor plans')).toBeInViewport({ ratio: 1 })
    await dialog.getByLabel('Close floor plans').tap()
    await trigger.tap()
    await expect(dialog.getByRole('radio', { name: 'Reserve cellar' })).toBeChecked()
    expect(await sheet.evaluate(el => el.scrollTop)).toBe(0)
  })

  test('a tap on the residence opens the tour and swipes change the room', async ({ page, browserName }) => {
    const image = await page.locator('.house').boundingBox()
    await page.touchscreen.tap(image.x + image.width / 2, image.y + image.height / 2)
    const dialog = page.getByRole('dialog')
    await expect(dialog).toHaveAccessibleName('The drawing room')
    if (browserName === 'chromium') {
      // Playwright's cross-browser Touchscreen API only supports single taps.
      const session = await page.context().newCDPSession(page)
      try {
        const area = await dialog.locator('.room-window').boundingBox()
        for (let i = 0; i <= 5; i++) {
          await session.send('Input.dispatchTouchEvent', {
            type: i === 0 ? 'touchStart' : 'touchMove',
            touchPoints: [{ x: area.x + area.width * (.8 - i * .12), y: area.y + area.height * .5 }],
          })
        }
        await session.send('Input.dispatchTouchEvent', { type: 'touchEnd', touchPoints: [] })
      } finally {
        await session.detach()
      }
    } else {
      await dialog.getByLabel('Next room').tap()
    }
    await expect(dialog).toHaveAccessibleName('The emergency larder')
    await dialog.getByLabel('Close residence tour').tap()
    await expect(dialog).toBeHidden()
  })
})

test('a bespoke quote is fully itemised and downloadable', async ({ page }) => {
  await page.setViewportSize(phone)
  await page.locator('[data-dialog="quote"]').click()
  const total = page.locator('#quote-price')
  await expect(total).toHaveText('£350,000')
  const options = page.getByRole('checkbox')
  const expected = ['£385,000', '£430,000', '£550,000', '£750,000']
  for (let i = 0; i < expected.length; i++) {
    await options.nth(i).check()
    await expect(total).toHaveText(expected[i])
  }
  await expectPicture(await save(page, '#save-quote'), 1240, 1690)
  await options.last().uncheck()
  await expect(total).toHaveText('£550,000')
  await page.getByLabel('Close quotation').click()
  await expect(total).toBeHidden()
})

test('standing orders recalculate the basket, replace the previous schedule and cancel', async ({ page }) => {
  await page.setViewportSize(phone)
  for (const [frequency, price] of [['Weekly', '£385'], ['Fortnightly', '£587'], ['Monthly', '£1,043']]) {
    await page.locator('.standing-order .segments').getByText(frequency).click()
    await expect(page.getByLabel(frequency, { exact: true })).toBeChecked()
    await expect(page.locator('#delivery-total')).toHaveText(price)
    await page.getByText('Review Standing Order').click()
    await expect(page.locator('.order-lines dd')).toHaveCount(6)
    const sum = await page.locator('.order-lines dd').evaluateAll(nodes =>
      nodes.reduce((sum, node) => sum + Number(node.textContent.replace(/[^0-9]/g, '')), 0))
    expect(sum).toBe(Number(price.replace(/[^0-9]/g, '')))
    await expect(page.locator('#manifest-total')).toHaveText(price)
    await page.locator('#confirm-order').click()
    await expect(page.locator('.committee-note')).toContainText('Carried unanimously')
    await expect(page.locator('#confirm-order')).toHaveText('Cancel Standing Order')
    await page.keyboard.press('Escape')
    await expect(page.locator('.order-status')).toContainText(frequency)
  }
  await page.getByText('Review Standing Order').click()
  await page.getByText('Cancel Standing Order').click()
  await expect(page.locator('.committee-note')).toContainText('Struck from the minutes')
  await expect(page.locator('.order-status')).toBeEmpty()
})

test('each answer earns a local, personalisable membership card', async ({ page }) => {
  await page.setViewportSize(phone)
  for (const [choice, title] of [['wine', 'Keeper of the Cellar'], ['silver', 'Custodian of the Silver'], ['dog', 'Minister for Labradors']]) {
    await page.locator('[data-choice=' + choice + ']').click()
    await expect(page.locator('#club-card')).toHaveAccessibleName(new RegExp(title))
    await page.keyboard.press('Escape')
  }
  await page.locator('[data-choice=dog]').click()
  const name = 'Mrs Élodie <Tiercé> & Co.'
  await page.locator('#member-name').fill(name)
  await expect(page.locator('#club-card')).toHaveAccessibleName(new RegExp(name))
  await expectPicture(await save(page, '#save-card'), 1440, 860)
  await page.keyboard.press('Escape')
  const storage = await page.evaluate(() => [document.cookie, localStorage.length, sessionStorage.length])
  expect(storage).toEqual(['', 0, 0])
})

test('axe checks the main page and each open dialog for accessibility issues', async ({ page }) => {
  await page.setViewportSize(phone)
  await page.addScriptTag({ path: './node_modules/axe-core/axe.min.js' })
  const results = {}
  for (const id of ['page', 'rooms', 'charter', 'plans', 'quote', 'manifest', 'admission']) {
    if (id !== 'page') await page.locator('[data-dialog=' + id + ']').first().click()
    const issues = await page.evaluate(async () => {
      const { violations } = await window.axe.run(document, {
        runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] },
      })
      return violations.map(v => [v.id, v.nodes.map(n => [n.target, n.failureSummary])])
    })
    if (issues.length) results[id] = issues
    if (id !== 'page') await page.keyboard.press('Escape')
  }
  expect(results).toEqual({})
})

test('all sections have valid links', async ({ page }) => {
  const missing = await page.locator('a[href^="#"]').evaluateAll(links => links.map(a => a.hash.slice(1)).filter(id => !document.getElementById(id)))
  expect(missing).toEqual([])
})

for (const name of ['society', 'bunker', 'provisions', 'membership', 'below-stairs']) {
  test('the ' + name + ' share link has static metadata, working images and the correct landing position', async ({ page, request }) => {
    const home = name === 'society'
    const path = home ? '/' : '/' + name
    const site = process.env.SITE_URL || 'https://thameprepperssociety.co.uk'
    const canonical = new URL(path, site).href
    await page.setViewportSize(phone)
    // Fetch independently of the browser cache. A repeat navigation in
    // Firefox can yield a 304 with no readable response body.
    const response = await request.get(path, { headers: { 'User-Agent': 'facebookexternalhit/1.1' } })
    expect(response.status()).toBe(200)
    const source = await response.text()
    await page.goto(path)
    // Confirm the initial HTML includes everything a crawler needs without JS.
    expect(source).toContain('<meta property="og:url" content="' + canonical + '">')
    await expect(page.locator('link[rel=canonical]')).toHaveAttribute('href', canonical)
    for (const tag of ['title', 'description', 'image', 'image:alt']) {
      const value = await page.locator('meta[property="og:' + tag + '"]').first().getAttribute('content')
      expect(value.length).toBeGreaterThan(10)
      await expect(page.locator('meta[name="twitter:' + tag + '"]')).toHaveAttribute('content', value)
    }
    const ids = home ? ['society', 'square'] : name === 'below-stairs' ? [name, 'below-stairs-square'] : [name]
    await expect(page.locator('meta[property="og:image"]')).toHaveCount(ids.length)
    for (const [i, id] of ids.entries()) {
      const imageURL = new URL(id + '.jpg', site).href
      expect(source).toContain('<meta property="og:image" content="' + imageURL + '">')
      const tag = property => page.locator('meta[property="og:image' + property + '"]').nth(i)
      const height = id.endsWith('square') ? 1200 : 630
      await expect(tag('')).toHaveAttribute('content', imageURL)
      await expect(tag(':type')).toHaveAttribute('content', 'image/jpeg')
      await expect(tag(':height')).toHaveAttribute('content', String(height))
      await expect(tag(':width')).toHaveAttribute('content', '1200')
      const dimensions = await page.evaluate(async url => {
        const preview = new Image()
        preview.src = new URL(url).pathname // Stay on the local server.
        await preview.decode()
        return [preview.naturalWidth, preview.naturalHeight]
      }, imageURL)
      expect(dimensions).toEqual([1200, height])
    }
    await page.evaluate(() => document.fonts.ready)
    await expect(page.locator(home || name === 'below-stairs' ? '#headline' : '#' + name + '-heading')).toBeInViewport()
  })
}

test('menu links, history and copied URLs keep the correct card without resetting the basket', async ({ page }) => {
  const site = process.env.SITE_URL || 'https://thameprepperssociety.co.uk'
  const checkCard = async (path, image) => {
    const url = new URL(path, site).href
    await expect(page.locator('link[rel=canonical]')).toHaveAttribute('href', url)
    await expect(page.locator('meta[property="og:url"]')).toHaveAttribute('content', url)
    await expect(page.locator('meta[property="og:image"]').first()).toHaveAttribute('content', new URL(image, site).href)
    await expect(page.locator('meta[name="twitter:image"]')).toHaveAttribute('content', new URL(image, site).href)
    await expect(page.locator('meta[property="og:image"]')).toHaveCount(path === '/' ? 2 : 1)
  }
  await page.setViewportSize(phone)
  await page.getByText('Menu', { exact: true }).click()
  const link = page.getByRole('link', { name: 'Provisions', exact: true })
  await expect(link).toHaveAttribute('href', '/provisions')
  await link.click()
  await page.locator('.standing-order .segments').getByText('Monthly').click()
  await checkCard('/provisions', 'provisions.jpg')
  await page.getByText('Back to top').click()
  await checkCard('/', 'society.jpg')
  await page.getByText('Explore the Bunker').click()
  await checkCard('/bunker', 'bunker.jpg')
  await expect(page.locator('#bunker-heading')).toBeInViewport()
  await page.goBack()
  await checkCard('/', 'society.jpg')
  await expect(page.locator('#headline')).toBeInViewport()
  await page.goBack()
  await checkCard('/provisions', 'provisions.jpg')
  await expect(page.locator('#delivery-total')).toHaveText('£1,043')
  await page.goForward()
  await checkCard('/', 'society.jpg')
})
