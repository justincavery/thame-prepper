import { build } from 'vite'
import { copyFile, readFile, writeFile } from 'node:fs/promises'
import { cards, square } from './cards.mjs'

// A link from a Pages preview or www should point at the public address.
const site = new URL(process.env.SITE_URL || 'https://thameprepperssociety.co.uk')
if (!['https:', 'http:'].includes(site.protocol) || site.username || site.password || site.pathname !== '/' || site.search || site.hash) {
  throw new Error('SITE_URL must be the public origin of the site, including https://')
}

await build({ build: { assetsInlineLimit: 0 } })
for (const font of ['dmsans', 'newsreader']) {
  await copyFile('assets/fonts/' + font + '-OFL.txt', 'dist/assets/' + font + '-OFL.txt')
}

const escape = text => text.replaceAll('&', '&amp;').replaceAll('"', '&quot;').replaceAll('<', '&lt;')
const imageURL = card => new URL('/' + card.id + '.jpg', site).href
function imageTags(card) {
  return [
    '<meta property="og:image" content="' + imageURL(card) + '">',
    '<meta property="og:image:type" content="image/jpeg">',
    '<meta property="og:image:width" content="1200">',
    '<meta property="og:image:height" content="' + (card === square ? 1200 : 630) + '">',
    '<meta property="og:image:alt" content="' + escape(card.alt) + '">',
  ]
}

// Emit complete HTML before the first request. The browser and crawlers receive
// the same document, with a different title, picture and starting section.
const template = await readFile('dist/index.html', 'utf8')
const marker = '<!-- Sharing metadata -->'
if (!template.includes(marker)) throw new Error('The sharing metadata placeholder is missing.')
for (const card of cards) {
  const home = card.path === '/'
  const url = new URL(card.path, site).href
  const title = escape(card.title)
  const description = escape(card.description)
  const tags = [
    '<link rel="canonical" href="' + url + '">',
    '<meta property="og:url" content="' + url + '">',
    '<meta property="og:title" content="' + title + '">',
    '<meta property="og:description" content="' + description + '">',
    ...imageTags(card),
    ...(home ? imageTags(square) : []),
    '<meta name="twitter:title" content="' + title + '">',
    '<meta name="twitter:description" content="' + description + '">',
    '<meta name="twitter:image" content="' + imageURL(card) + '">',
    '<meta name="twitter:image:alt" content="' + escape(card.alt) + '">',
  ]
  let html = template.replace(marker, tags.join('\n  '))
  if (!home) {
    html = html.replace(/<title>.*?<\/title>/, '<title>' + title + '</title>')
      .replace(/<meta name="description" content="[^"]*">/, '<meta name="description" content="' + description + '">')
      .replace('<body id="top">', '<body id="top" data-start="' + card.id + '">')
  }
  await writeFile('dist/' + (home ? 'index' : card.id) + '.html', html)
}
