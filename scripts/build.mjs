import { build } from 'vite'
import { copyFile, readFile, writeFile } from 'node:fs/promises'

// Allow a new domain to be chosen without committing an unowned URL to the page.
const site = process.env.SITE_URL || process.env.CF_PAGES_URL
const url = site ? new URL(site) : null
if (url && (!['https:', 'http:'].includes(url.protocol) || url.username || url.password || url.pathname !== '/' || url.search || url.hash)) {
  throw new Error('SITE_URL must be the public origin of the site, including https://')
}

await build({ build: { assetsInlineLimit: 0 } })
for (const font of ['dmsans', 'newsreader']) {
  await copyFile('assets/fonts/' + font + '-OFL.txt', 'dist/assets/' + font + '-OFL.txt')
}
if (url) {
  const html = await readFile('dist/index.html', 'utf8')
  await writeFile('dist/index.html', html.replace(
    '<meta property="og:image" content="/society.jpg">',
    [
      '<link rel="canonical" href="' + url.href + '">',
      '<meta property="og:url" content="' + url.href + '">',
      '<meta property="og:image" content="' + new URL('society.jpg', url).href + '">',
    ].join('\n  '),
  ))
}
