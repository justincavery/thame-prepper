// Render the site's own scroll effect frame by frame, without a web server.
import { chromium } from '@playwright/test'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { fileURLToPath } from 'node:url'
import { mkdir, rename, writeFile } from 'node:fs/promises'
import { pipeline } from 'node:stream/promises'

const file = path => fileURLToPath(new URL('../' + path, import.meta.url))
const proof = process.argv.includes('--proof')
const fps = 30
const seconds = 15
const thame = await chromium.launch({ channel: process.env.BROWSER_CHANNEL || 'chrome', headless: true })
try {
  const page = await thame.newPage({
    viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1,
    reducedMotion: 'no-preference', offline: true,
  })
  await page.goto(new URL('../photography/work/below-stairs.html', import.meta.url).href)
  await page.addStyleTag({ path: file('photography/film.css') })
  await page.evaluate(async () => {
    const crest = document.querySelector('.brand img').cloneNode()
    crest.id = 'imprint'
    document.body.append(crest)
    for (const [name, selector] of [['vault', '.reserve-room img'], ['supper', '.ration img']]) {
      const plate = document.createElement('div')
      plate.className = 'plate ' + name
      plate.append(document.querySelector(selector).cloneNode())
      document.body.append(plate)
    }
    document.body.insertAdjacentHTML('beforeend', `
      <p class="line" id="price">Private bunkers <em>from £350,000.</em></p>
      <p class="line" id="bottles">1,200 bottles. <em>Just in case.</em></p>
      <p class="line" id="expiry">Six months’ supplies. <em>Eat by Thursday.</em>
        <small>thameprepperssociety.co.uk</small></p>`)
    await Promise.all([...document.images].map(img => {
      img.loading = 'eager'
      return img.decode()
    }))
    await document.fonts.ready
    const depth = document.querySelector('#bunker').getBoundingClientRect().top
    window.pose = async time => {
      const ease = (start, end) => {
        const x = Math.max(0, Math.min(1, (time - start) / (end - start)))
        return x * x * (3 - 2 * x)
      }
      const show = (selector, opacity, rise = 0) => {
        const element = document.querySelector(selector)
        element.style.opacity = opacity
        element.style.translate = '0 ' + rise + 'px'
      }
      const words = (id, start, end) => {
        const opacity = ease(start, start + .52)
        show(id, opacity * (1 - ease(end - .42, end)), 36 * (1 - opacity))
      }
      window.scrollTo(0, depth * ease(.95, 6.4))
      show('#imprint', 1 - ease(1.05, 2.1))
      words('#price', 4.65, 7.35)
      show('.vault', ease(7, 7.9))
      document.querySelector('.vault img').style.scale = 1.05 - .05 * ease(7, 11.25)
      words('#bottles', 7.65, 10.65)
      show('.supper', ease(10.3, 11.25))
      document.querySelector('.supper img').style.scale = 1 + .04 * ease(10.3, 14.5)
      words('#expiry', 10.95, 16)
      await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)))
    }
  })

  async function frame(time) {
    await page.evaluate(time => window.pose(time), time)
    return page.screenshot()
  }

  if (proof) {
    for (const time of [0, 2.4, 3.3, 4, 5.5, 8.5, 12]) {
      await writeFile(file('photography/work/film-' + time + '.png'), await frame(time))
    }
  } else {
    await mkdir(file('sharing'), { recursive: true })
    const output = file('photography/work/film.mp4')
    const encoder = spawn(process.env.FFMPEG || 'ffmpeg', [
      '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-i', 'pipe:0',
      '-an', '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-g', '60',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
      '-colorspace', 'bt709', '-color_trc', 'bt709', '-color_primaries', 'bt709',
      '-movflags', '+faststart', '-metadata', 'title=Thame Preppers Society', output,
    ], { stdio: ['pipe', 'ignore', 'inherit'] })
    async function* frames() {
      let still
      for (let i = 0; i < fps * seconds; i++) {
        const time = i / fps
        if (!still || (time >= .95 && time <= 14.5)) still = await frame(time)
        yield still
      }
    }
    const [[code]] = await Promise.all([once(encoder, 'close'), pipeline(frames(), encoder.stdin)])
    if (code !== 0) throw new Error('Film export failed')
    await rename(output, file('sharing/below-stairs.mp4'))
    console.log('Wrote sharing/below-stairs.mp4')
  }
} finally {
  await thame.close()
}
