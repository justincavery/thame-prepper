import { readFileSync } from 'node:fs'
import { defineConfig } from 'vite'

// Keep the interactive forms in the HTML of both editions. Expand them before
// Vite discovers images so dev and production use the same local assets.
export default defineConfig({
  build: {
    assetsInlineLimit: 0,
    rolldownOptions: { input: ['index.html', 'below-stairs.html'] },
  },
  plugins: [{
    name: 'society-stationery',
    transformIndexHtml: {
      order: 'pre',
      handler(html, { path }) {
        return html.replace(/<!-- include ([a-z-]+) -->/g, (_, part) => {
          const content = readFileSync(new URL('./includes/' + part + '.html', import.meta.url), 'utf8')
          return path.includes('below-stairs')
            ? content.replace('href="/membership"', 'href="#membership"')
            : content
        })
      },
    },
  }],
})
