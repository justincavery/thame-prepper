import { build } from 'vite'
import { copyFile, readFile, writeFile } from 'node:fs/promises'
import { belowStairs, cards, metadata } from './cards.mjs'

// A link from a Pages preview or www should point at the public address.
const site = new URL(process.env.SITE_URL || 'https://thameprepperssociety.co.uk')
if (!['https:', 'http:'].includes(site.protocol) || site.username || site.password || site.pathname !== '/' || site.search || site.hash) {
  throw new Error('SITE_URL must be the public origin of the site, including https://')
}

await build()
for (const font of ['dmsans', 'newsreader', 'bodoni-moda']) {
  await copyFile('assets/fonts/' + font + '-OFL.txt', 'dist/assets/' + font + '-OFL.txt')
}

const escape = text => text.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;')

// Emit complete HTML before the first request. The browser and crawlers receive
// the same document, with a different title, picture and starting section.
const illustrated = await readFile('dist/index.html', 'utf8')
const photographic = await readFile('dist/below-stairs.html', 'utf8')
const marker = '<!-- Sharing metadata -->'
for (const card of [...cards, belowStairs]) {
  const template = card === belowStairs ? photographic : illustrated
  if (!template.includes(marker)) throw new Error('The sharing metadata placeholder is missing.')
  const home = card.path === '/'
  const url = new URL(card.path, site).href
  const title = escape(card.title)
  const description = escape(card.description)
  const tags = metadata(card, site).map(({ attribute, tag, value }) =>
    `<meta ${attribute}="${tag}" content="${escape(value)}">`)
  tags.unshift(`<link rel="canonical" href="${url}">`)
  let html = template.replace(marker, tags.join('\n  '))
  if (!home) {
    html = html.replace(/<title>.*?<\/title>/, '<title>' + title + '</title>')
      .replace(/<meta name="description" content="[^"]*">/, '<meta name="description" content="' + description + '">')
  }
  await writeFile('dist/' + (home ? 'index' : card.id) + '.html', html)
}
