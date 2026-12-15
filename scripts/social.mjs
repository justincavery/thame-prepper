// Rebuild the static sharing image only when the illustration or type changes.
import { chromium } from '@playwright/test'
import { fileURLToPath } from 'node:url'

const thame = await chromium.launch({ channel: process.env.BROWSER_CHANNEL || 'chrome', headless: true })
try {
  const page = await thame.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' })
  await page.goto(new URL('../illustration/social.html', import.meta.url).href)
  await page.evaluate(() => Promise.all([document.fonts.ready, ...Array.from(document.images, image => image.decode())]))
  await page.screenshot({
    path: fileURLToPath(new URL('../public/society.jpg', import.meta.url)),
    type: 'jpeg', quality: 91,
  })
} finally {
  await thame.close()
}
