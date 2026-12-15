// Render light JPEGs for crawlers and lossless PNGs for sharing directly.
import { chromium } from '@playwright/test'
import { mkdir } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { cards, square } from './cards.mjs'

const file = path => fileURLToPath(new URL('../' + path, import.meta.url))
await mkdir(file('sharing'), { recursive: true })
const thame = await chromium.launch({ channel: process.env.BROWSER_CHANNEL || 'chrome', headless: true })
try {
  const page = await thame.newPage({ reducedMotion: 'reduce', deviceScaleFactor: 1 })
  for (const card of [...cards, square]) {
    const { id } = card
    await page.setViewportSize({ width: 1200, height: card === square ? 1200 : 630 })
    await page.goto(new URL('../illustration/social.html#' + id, import.meta.url).href)
    await page.locator('#' + id).waitFor()
    await page.evaluate(() => Promise.all([
      document.fonts.ready,
      ...Array.from(document.querySelectorAll(':target img'), image => image.decode()),
    ]))
    await page.screenshot({ path: file('public/' + id + '.jpg'), type: 'jpeg', quality: 91 })
    await page.screenshot({ path: file('sharing/' + id + '.png') })
  }
} finally {
  await thame.close()
}
