// An optional single-file proof for reviewing the photographic edition offline.
// Keep it out of dist so the site still serves cacheable, responsive images.
import { mkdir, readFile, writeFile } from 'node:fs/promises'
import { build } from 'vite'
import config from '../vite.config.js'

const { output } = await build({
  configFile: false,
  plugins: config.plugins,
  build: {
    write: false,
    modulePreload: false,
    assetsInlineLimit: 10_000_000,
    rolldownOptions: { input: 'below-stairs.html' },
  },
})

const asset = path => output.find(file => '/' + file.fileName === path)
const notices = await Promise.all(['bodoni-moda', 'newsreader', 'dmsans'].map(name =>
  readFile('assets/fonts/' + name + '-OFL.txt', 'utf8')))
let html = asset('/below-stairs.html').source
  .replace(/<link rel="(?:preload|icon)"[^>]*>/g, '')
  .replace(/<script [^>]*src="([^"]+)"><\/script>/, (_, path) =>
    '<script type="module">' + asset(path).code + '</script>')
  .replace(/<link rel="stylesheet" [^>]*href="([^"]+)">/, (_, path) =>
    '<style>' + asset(path).source + '</style>')
  .replace(/url\((\/assets\/[^)]+\.woff2)\)/g, (_, path) =>
    'url(data:font/woff2;base64,' + Buffer.from(asset(path).source).toString('base64') + ')')
  .replace('href="/"', 'href="https://thameprepperssociety.co.uk/"')
  .replace('<!-- Sharing metadata -->', '<script type="text/plain">' + notices.join('\n') + '</script>')

// Keep the large WebP of each crop. An offline reader already has the whole
// file, so there is no benefit in bundling alternate sizes and formats.
html = html.replace(/<source type="image\/avif"[^>]*>/g, '')
  .replace(/<(?:img|source)\s[^>]*srcset="([^"]+)"[^>]*>/g, (tag, variants) => {
    const largest = variants.split(/,\s+/).at(-1).split(' ')[0]
    if (tag.startsWith('<source')) return tag.replace(variants, largest)
    return tag.replace(/\s+srcset="[^"]+"/, '').replace(/src="[^"]+"/, () => 'src="' + largest + '"')
  })
if (html.includes('/assets/') || !html.includes('<script type="module">') || !html.includes('<style>')) {
  throw new Error('Review the single-file export after changes to the build output.')
}
const directory = 'photography/work'
await mkdir(directory, { recursive: true })
const file = directory + '/below-stairs.html'
await writeFile(file, html)
console.log('Wrote ' + file)
