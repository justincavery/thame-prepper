// Downloadable printed matter is drawn locally. Nothing entered on the card leaves the page.
const forest = '#163c2f'
const ink = '#163428'
const gold = '#dbc18a'
const paper = '#faf4df'
const brass = '#886632'
const serif = 'Newsreader, "Times New Roman", serif'
const sans = '"DM Sans", sans-serif'

function page(canvas, background, rule) {
  const context = canvas.getContext('2d')
  const { width, height } = canvas
  const middle = width / 2
  context.fillStyle = background
  context.fillRect(0, 0, width, height)
  context.strokeStyle = rule
  context.lineWidth = 3
  context.strokeRect(30, 30, width - 60, height - 60)
  context.lineWidth = 1.4
  context.strokeRect(43, 43, width - 86, height - 86)

  function text(label, x, y, font, color, align = 'center', max = width - 154) {
    context.font = font
    context.textAlign = align
    context.fillStyle = color
    context.fillText(label, x, y, max)
  }

  function line(x1, x2, y) {
    context.strokeStyle = rule
    context.beginPath()
    context.moveTo(x1, y)
    context.lineTo(x2, y)
    context.stroke()
  }

  function diamond(x, y, radius) {
    context.save()
    context.translate(x, y)
    context.rotate(Math.PI / 4)
    context.fillStyle = rule
    context.fillRect(-radius, -radius, 2 * radius, 2 * radius)
    context.restore()
  }

  for (const x of [43, width - 43]) {
    for (const y of [43, height - 43]) diamond(x, y, 10)
  }
  return { context, text, line, middle, diamond }
}

export function createMembershipCard(canvas, name, title, number) {
  const { context, text, line, middle, diamond } = page(canvas, forest, gold)
  const crest = document.querySelector('.brand img')
  const horizon = document.querySelector('.horizon')
  if (horizon?.naturalWidth) {
    context.globalAlpha = .5
    context.drawImage(horizon, 45, 547, 1350, 270)
    context.globalAlpha = 1
  }
  context.fillStyle = paper
  context.beginPath()
  context.arc(middle, 163, 90, 0, Math.PI * 2)
  context.fill()
  context.drawImage(crest, middle - 74, 90, 148, 148)
  text('T H A M E ,   O X O N', 302, 171, '550 26px ' + sans, gold)
  text('Nº   ' + number, 1140, 171, '550 28px ' + sans, gold)
  text('Thame Preppers Society', middle, 370, '98px ' + serif, paper)
  line(194, 461, 433)
  line(979, 1246, 433)
  diamond(465, 433, 6)
  diamond(975, 433, 6)
  text('H O N O R A R Y   M E M B E R', middle, 444, '550 28px ' + sans, gold)
  text(name, middle, 588, 'italic 104px ' + serif, paper, 'center', 1200)
  text(title, middle, 671, '51px ' + serif, gold)
}

export function drawQuotation({ lines, total }) {
  const canvas = document.createElement('canvas')
  canvas.width = 1240
  canvas.height = 1230 + 92 * lines.length
  const { context, text, line, middle, diamond } = page(canvas, paper, brass)
  context.drawImage(document.querySelector('.brand img'), middle - 76, 80, 152, 152)
  text('Thame Preppers Society', middle, 323, '78px ' + serif, ink)
  text('T H A M E ,    O X F O R D S H I R E', middle, 381, '550 27px ' + sans, brass)
  line(110, 1130, 449)
  text('Quotation for the Chiltern', middle, 566, 'italic 78px ' + serif, ink)
  text('Two storeys, an orangery and uninterrupted access to the cellar.', middle, 636, '31px ' + sans, ink)
  let y = 723
  lines.forEach(([item, cost]) => {
    line(110, 1130, y)
    text(item, 112, y + 62, '38px ' + sans, ink, 'left', 734)
    text(cost, 1126, y + 62, '550 38px ' + sans, ink, 'right')
    y += 92
  })
  line(110, 1130, y)
  text('Estimated total', 112, y + 112, '61px ' + serif, ink, 'left')
  text(total, 1126, y + 112, '69px ' + serif, ink, 'right')
  line(110, 1130, y + 167)
  diamond(middle, y + 167, 8)
  text('Valid for thirty days or until the end of civilisation,', middle, y + 272, 'italic 47px ' + serif, ink)
  text('whichever comes first.', middle, y + 327, 'italic 47px ' + serif, ink)
  text('A fictional estimate from a fictional society. No payment is due.', middle, y + 411, '27px ' + sans, brass)
  return canvas
}

export function downloadArtwork(canvas, filename, note) {
  const link = document.createElement('a')
  link.download = filename
  link.href = canvas.toDataURL('image/png')
  link.click()
  note.textContent = 'Your copy is ready. If the image opens in a new tab, press and hold it to save.'
}
