import { createMembershipCard, downloadArtwork, drawQuotation } from './stationery.js'

function navigation() {
  const masthead = document.querySelector('.masthead')
  const toggle = masthead.querySelector('.menu-toggle')

  function openMenu(open) {
    masthead.classList.toggle('is-open', open)
    toggle.setAttribute('aria-expanded', String(open))
    toggle.querySelector('span').textContent = open ? 'Close' : 'Menu'
  }

  toggle.addEventListener('click', () => openMenu(!masthead.classList.contains('is-open')))
  document.addEventListener('click', event => {
    if (!toggle.contains(event.target) && masthead.classList.contains('is-open')) openMenu(false)
  })
  document.addEventListener('keydown', event => {
    if (!masthead.classList.contains('is-open')) return
    if (event.key === 'Escape') {
      openMenu(false)
      toggle.focus()
    }
  })
  masthead.addEventListener('focusout', event => {
    if (!masthead.contains(event.relatedTarget) && event.relatedTarget) openMenu(false)
  })
  window.matchMedia('(max-width: 760px)').addEventListener('change', () => openMenu(false))
}

const currency = new Intl.NumberFormat('en-GB', {
  style: 'currency', currency: 'GBP', maximumFractionDigits: 0,
})
const pounds = value => currency.format(value)

function floorPlans() {
  const plans = document.querySelector('#plans')
  const frame = plans.querySelector('.plan-window')
  const plate = plans.querySelector('.plan-plate')
  const reset = () => {
    plate.setAttribute('aria-pressed', 'false')
    frame.scrollLeft = 0
  }
  plans.querySelector('.segments').addEventListener('change', reset)
  plate.addEventListener('click', event => {
    if (plate.getAttribute('aria-pressed') === 'true') return reset()
    // Keep the place that was tapped in view. Keyboard zoom starts in the centre.
    const x = event.detail ? event.offsetX / plate.offsetWidth : .5
    plate.setAttribute('aria-pressed', 'true')
    frame.scrollLeft = (plate.offsetWidth - frame.clientWidth) * x
  })
  plate.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      frame.scrollLeft += event.key === 'ArrowLeft' ? -80 : 80
      event.preventDefault()
    }
  })
  return trigger => {
    const value = trigger.dataset.level || (document.querySelector('#cellar')?.open ? 'reserve' : 'club')
    plans.querySelector('[value="' + value + '"]').checked = true
    reset()
  }
}

function quotation() {
  const quote = document.querySelector('#quote')
  const extras = quote.querySelector('#extras')
  const note = quote.querySelector('#quote-note')
  const initialNote = note.textContent
  const estimate = () => {
    const lines = [['The Chiltern', 350000]]
    extras.querySelectorAll('input:checked').forEach(input => {
      lines.push([input.nextElementSibling.textContent, Number(input.value)])
    })
    const total = lines.reduce((amount, [, price]) => amount + price, 0)
    return { lines: lines.map(([item, price]) => [item, pounds(price)]), total: pounds(total) }
  }
  extras.addEventListener('change', () => {
    quote.querySelector('#quote-price').value = estimate().total
    note.textContent = initialNote
  })
  quote.querySelector('#save-quote').addEventListener('click', () => {
    const image = drawQuotation(estimate())
    downloadArtwork(image, 'The-Chiltern-quotation.png', note)
  })
  return () => { note.textContent = initialNote }
}

const rations = [
  ['Dom Pérignon vintage', 'bottle', 215],
  ['Oscietra caviar', '30 g tin', 98],
  ['Fresh tagliatelle', 'pack', 8],
  ['Brie de Meaux', 'wedge', 17],
  ['Sourdough', 'loaf', 7],
  ['Chardonnay', 'bottle', 32],
]

const schedules = {
  weekly: {
    label: 'Weekly', interval: 'every week', quantities: [1, 1, 2, 1, 1, 1],
    comment: 'Fresh tagliatelle every week. A very reassuring arrangement.',
  },
  fortnightly: {
    label: 'Fortnightly', interval: 'every fortnight', quantities: [1, 2, 4, 2, 2, 3],
    comment: 'Double the Brie. We suggest inviting the neighbours round in week one.',
  },
  monthly: {
    label: 'Monthly', interval: 'every month', quantities: [2, 3, 6, 3, 4, 6],
    comment: 'A brave choice. By week three, the grapes will all be in bottles.',
  },
}

function provisions() {
  const radios = document.querySelectorAll('input[name="frequency"]')
  const manifest = document.querySelector('#manifest')
  const confirm = manifest.querySelector('#confirm-order')
  const note = manifest.querySelector('.committee-note')
  const lines = manifest.querySelector('.order-lines')
  let selected
  let approved

  function total() {
    return pounds(rations.reduce((cost, [, , price], i) => cost + price * selected.quantities[i], 0))
  }

  function update() {
    selected = schedules[document.querySelector('input[name="frequency"]:checked').value]
    document.querySelector('#delivery-total').textContent = total()
    document.querySelector('#frequency-comment').textContent = selected.comment
  }

  function renderOrder() {
    lines.replaceChildren()
    rations.forEach(([item, unit, price], index) => {
      const row = document.createElement('div')
      const title = document.createElement('dt')
      const quantity = document.createElement('small')
      const amount = document.createElement('dd')
      const count = selected.quantities[index]
      title.textContent = item
      quantity.textContent = count + ' × ' + unit + ' at ' + pounds(price)
      amount.textContent = pounds(count * price)
      title.append(quantity)
      row.append(title, amount)
      lines.append(row)
    })
    manifest.querySelector('#manifest-total').textContent = total()
    manifest.querySelector('#manifest-lead').textContent = 'A Waitrose delivery for two, ' + selected.interval + '.'
    confirm.textContent = approved === selected ? 'Cancel Standing Order' : approved ? 'Replace Standing Order' : 'Approve Standing Order'
    note.textContent = approved ? approved.label + ' restocks are in the minutes of the committee.' : ''
    document.querySelector('.order-status').textContent = approved ? 'On the Society books · ' + approved.label + ' restock' : ''
  }

  confirm.addEventListener('click', () => {
    approved = approved === selected ? null : selected
    renderOrder()
    note.textContent = approved
      ? 'Carried unanimously. The pantry is to be replenished ' + approved.interval + ', subject to the continued existence of Thursdays.'
      : 'Struck from the minutes. The last wedge of Brie is now strictly for emergencies.'
  })
  radios.forEach(radio => radio.addEventListener('change', update))
  update()
  return renderOrder
}

function membership() {
  const verdicts = {
    wine: ['Keeper of the Cellar', 'An excellent vintage of applicant. The key to the cellar is yours.'],
    silver: ['Custodian of the Silver', 'An admirable grasp of priorities. Please bring the fish knives to the first meeting.'],
    dog: ['Minister for Labradors', 'Quite right. The Labrador has already been elected chair.'],
  }
  const dialog = document.querySelector('#admission')
  const canvas = dialog.querySelector('canvas')
  const input = dialog.querySelector('#member-name')
  const note = dialog.querySelector('#save-note')
  const initialNote = note.textContent
  const number = String(Math.floor(Math.random() * 9000) + 1000)
  let title

  function issue() {
    const name = input.value.trim() || 'The Bearer'
    canvas.setAttribute('aria-label', name + ', honorary member of Thame Preppers Society, ' + title)
    createMembershipCard(canvas, name, title, number)
    note.textContent = initialNote
  }
  input.addEventListener('input', issue)
  dialog.querySelector('#save-card').addEventListener('click', () => {
    downloadArtwork(canvas, 'Thame-Preppers-Society.png', note)
  })
  return trigger => {
    const verdict = verdicts[trigger.dataset.choice]
    title = verdict[0]
    dialog.querySelector('#verdict').textContent = verdict[1]
    issue()
    document.fonts.ready.then(issue)
  }
}

export function initSociety(edition = {}) {
  navigation()
  const prepare = {
    ...edition,
    plans: floorPlans(),
    quote: quotation(),
    manifest: provisions(),
    admission: membership(),
  }
  document.querySelectorAll('[data-dialog]').forEach(trigger => {
    const id = trigger.dataset.dialog
    const dialog = document.getElementById(id)
    trigger.setAttribute('aria-haspopup', 'dialog')
    trigger.setAttribute('aria-controls', id)
    trigger.addEventListener('click', () => {
      prepare[id]?.(trigger)
      dialog.showModal()
      dialog.querySelector('.sheet').scrollTop = 0
    })
  })

  document.querySelectorAll('dialog').forEach(dialog => {
    let backdrop
    dialog.addEventListener('pointerdown', event => { backdrop = event.target === dialog })
    dialog.addEventListener('click', event => {
      if (event.target.closest('[data-close]') || (backdrop && event.target === dialog)) dialog.close()
    })
  })
}
