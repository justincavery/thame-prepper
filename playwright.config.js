import { defineConfig } from '@playwright/test'

const baseURL = 'http://127.0.0.1:4189'
const chrome = {
  name: 'chrome',
  use: { browserName: 'chromium', channel: process.env.BROWSER_CHANNEL || 'chrome' },
}

export default defineConfig({
  testDir: './tests',
  workers: 1,
  reporter: 'list',
  use: {
    baseURL,
    headless: true,
    viewport: { width: 1440, height: 900 },
    reducedMotion: 'reduce',
    actionTimeout: 5000,
    screenshot: 'only-on-failure',
  },
  projects: process.env.CROSS_BROWSER === '1' ? [
    chrome,
    { name: 'firefox', use: { browserName: 'firefox' } },
    { name: 'webkit', use: { browserName: 'webkit' } },
  ] : [chrome],
  webServer: {
    command: 'npm run build && npm run preview -- --host 127.0.0.1 --port 4189 --strictPort',
    url: baseURL,
    timeout: 30000,
  },
})
