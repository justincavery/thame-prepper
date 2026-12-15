// Each link needs a separate HTML response. Social crawlers ignore URL fragments.
export const cards = [
  {
    id: 'society',
    path: '/',
    title: 'Thame Preppers Society',
    description: 'The end of the world, in good taste. Come downstairs for a glass of something.',
    alt: 'Beneath a fine Oxfordshire house, two Society members raise their glasses in a well-stocked bunker.',
  },
  {
    id: 'bunker',
    path: '/bunker',
    title: 'A home beneath your home | Thame Preppers Society',
    description: 'Tour the Chiltern. Two storeys, gigabit fibre and room for 1,200 bottles. From £350,000, before the Labrador’s pool.',
    alt: 'An exploded drawing of the Chiltern, with the orangery, drawing room and reserve cellar lifted apart.',
  },
  {
    id: 'provisions',
    path: '/provisions',
    title: 'Six months’ provisions. Eat by Thursday. | Thame Preppers Society',
    description: 'The Society’s fictional Waitrose standing order. Fresh pasta, Oscietra caviar and just enough champagne to see us through.',
    alt: 'A bottle of Cuvée de Thame with caviar, Brie, sourdough and fresh pasta. Six months’ provisions. Eat by Thursday.',
  },
  {
    id: 'membership',
    path: '/membership',
    title: 'What would you save first? | Thame Preppers Society',
    description: 'The good wine, the family silver or the Labrador? Answer the committee’s one question to receive your honorary membership card.',
    alt: 'Gold drawings of the wine, family silver and Labrador above the Thame skyline. What would you save first?',
  },
]

export const belowStairs = {
  id: 'below-stairs',
  path: '/below-stairs',
  title: 'Below stairs | Thame Preppers Society',
  description: 'A very ordinary lawn in Thame. A rather less ordinary £350,000 bunker underneath it. Come downstairs for a glass of something.',
  alt: 'Thame Preppers Society. An Oxfordshire house at dusk, with a chandelier and a fireside drawing room hidden under the lawn.',
  square: { id: 'below-stairs-square', alt: 'The Thame Preppers Society house above its underground drawing room at dusk. The end of the world, in good taste.' },
}

export const square = {
  id: 'square',
  alt: 'Thame Preppers Society. The end of the world, in good taste. A Georgian home with its secret underground club.',
}

// Use the same values for the static HTML and for an in-page navigation.
// Preserve image order and put each image's dimensions and description next to it.
export function metadata(card, site) {
  const imageURL = item => new URL('/' + item.id + '.jpg', site).href
  const second = card.path === '/' ? square : card.square
  const images = second ? [card, second] : [card]
  return [
    ['og:url', new URL(card.path, site).href],
    ['og:title', card.title],
    ['og:description', card.description],
    ...images.flatMap(image => [
      ['og:image', imageURL(image)],
      ['og:image:type', 'image/jpeg'],
      ['og:image:width', '1200'],
      ['og:image:height', image === second ? '1200' : '630'],
      ['og:image:alt', image.alt],
    ]),
    ['twitter:title', card.title],
    ['twitter:description', card.description],
    ['twitter:image', imageURL(card)],
    ['twitter:image:alt', card.alt],
  ].map(([tag, value]) => ({ attribute: tag.startsWith('og:') ? 'property' : 'name', tag, value }))
}
