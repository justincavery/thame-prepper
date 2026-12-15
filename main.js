import { cards, metadata } from './scripts/cards.mjs'
import { createMembershipCard, downloadArtwork, drawQuotation } from './stationery.js'

const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)')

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

function architecturalDrawing() {
  const drawing = document.querySelector('.blueprint')
  const slider = drawing.querySelector('input')
  const markers = [...drawing.querySelectorAll('.marker')]
  const floors = markers.map(marker => document.getElementById(marker.getAttribute('aria-controls')))
  const narrow = window.matchMedia('(max-width: 760px)')
  const stage = document.querySelector('.bunker')
  let track
  let pin = 0
  let travel = 0
  let adjusting = false
  let frame
  let animation

  function leader(marker, x, y, elbow, anchor) {
    marker.style.left = x / 8 + '%'
    marker.style.top = y / 3.2 + '%'
    marker.parentElement.querySelector('path').setAttribute('d', 'M' + x + ' ' + y + 'H' + elbow + 'L' + anchor)
  }

  function position(value) {
    const n = Math.round(Math.min(100, Math.max(0, value)))
    slider.value = n
    slider.setAttribute('aria-valuetext', n === 0 ? 'Assembled' : n === 100 ? 'Fully exploded' : n + '% separated')
    slider.style.setProperty('--position', n + '%')
    // A floor measures 320 drawing units high and travels 170 units.
    drawing.style.setProperty('--offset', (n * 170 / 320) + '%')
    drawing.style.setProperty('--guides', Math.max(0, n / 100 - .2))
    drawing.style.setProperty('--hint', adjusting ? 0 : Math.max(0, 1 - n / 32))
    // Move the labels clear of the slab above while the floors are together.
    const closed = Math.max(0, 1 - n / 76)
    leader(markers[1], 712 + 48 * closed, 61 + 142 * closed, 652, '610 185')
    leader(markers[2], 76 - 32 * closed, 44 + 150 * closed, 138, '235 174')
  }

  function adjust(value, animate = false) {
    cancelAnimationFrame(animation)
    adjusting = true
    const from = slider.valueAsNumber
    if (!animate || reducedMotion.matches || from === value) return position(value)
    const start = performance.now()
    function move(now) {
      const progress = Math.max(0, Math.min(1, (now - start) / 630))
      const eased = progress * progress * (3 - 2 * progress)
      position(from + (value - from) * eased)
      if (progress < 1) animation = requestAnimationFrame(move)
    }
    animation = requestAnimationFrame(move)
  }
  slider.addEventListener('input', () => adjust(slider.valueAsNumber))
  drawing.querySelectorAll('[data-position]').forEach(button => {
    button.addEventListener('click', () => adjust(Number(button.dataset.position), true))
  })

  floors.forEach((floor, index) => {
    const marker = markers[index]
    floor.addEventListener('toggle', () => marker.setAttribute('aria-pressed', String(floor.open)))
    marker.addEventListener('click', () => {
      floor.open = true
      if (floor.getBoundingClientRect().bottom > window.innerHeight - 40) {
        floor.scrollIntoView({ block: 'center' })
      }
    })
  })

  function scrollDrawing() {
    frame = null
    if (adjusting || reducedMotion.matches) return
    const { top } = track.getBoundingClientRect()
    const lead = window.innerHeight * .11
    // On short screens, let the page flow and unfold the plate as it comes into view.
    const progress = travel ? (pin + lead - top) / (travel + lead)
      : (window.innerHeight * .72 - drawing.getBoundingClientRect().top) / (window.innerHeight * .68)
    position(progress * 100)
  }

  function queueDrawing() {
    if (!frame) frame = requestAnimationFrame(scrollDrawing)
  }

  // The text stays alongside the moving floors on desktop. On mobile only the
  // drawing is sticky. Neither mode captures wheel, touch or keyboard scrolling.
  function sizeTrack() {
    const sticky = narrow.matches ? drawing : stage
    if (track !== sticky.parentElement) {
      track?.classList.remove('pinned')
      track = sticky.parentElement
    }
    const space = window.innerHeight - sticky.offsetHeight
    pin = Math.min(174, Math.round(space / 2))
    const canPin = space >= 18 && space <= window.innerHeight * .5 && !reducedMotion.matches
    travel = canPin ? Math.min(380, Math.round(window.innerHeight * .39)) : 0
    track.classList.toggle('pinned', travel > 0)
    track.style.setProperty('--pin', pin + 'px')
    track.style.setProperty('--travel', travel + 'px')
    if (!adjusting && reducedMotion.matches) position(100)
    else queueDrawing()
  }
  reducedMotion.addEventListener('change', () => {
    cancelAnimationFrame(animation)
    adjusting = false
    sizeTrack()
  })
  // Changing the sticky container also changes the measured grid on rotation.
  // Write in the following frame, outside the observer's delivery cycle.
  let resizeFrame
  function queueSize() {
    if (resizeFrame) return
    resizeFrame = requestAnimationFrame(() => {
      resizeFrame = null
      sizeTrack()
    })
  }
  const resize = new ResizeObserver(queueSize)
  resize.observe(stage)
  resize.observe(drawing)
  window.addEventListener('resize', queueSize)
  sizeTrack()

  const observer = new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting) {
      window.addEventListener('scroll', queueDrawing, { passive: true })
      queueDrawing()
    } else {
      window.removeEventListener('scroll', queueDrawing)
      cancelAnimationFrame(animation)
      adjusting = false
    }
  })
  observer.observe(drawing)
}

const currency = new Intl.NumberFormat('en-GB', {
  style: 'currency', currency: 'GBP', maximumFractionDigits: 0,
})
const pounds = value => currency.format(value)

function residenceTour() {
  const dialog = document.querySelector('#rooms')
  const windowFrame = dialog.querySelector('.room-window')
  const image = windowFrame.querySelector('img')
  const rooms = [
    {
      title: 'The drawing room',
      description: 'The fairy lights have their own generator. The chandelier, of course, is on the mains.',
      crop: [327, 483, 546],
    },
    {
      title: 'The emergency larder',
      description: 'The good china was being kept for a special occasion. We agreed this was probably it.',
      crop: [560, 470, 574],
    },
    {
      title: 'The grounds',
      description: 'The croquet lawn rose six inches last autumn. We put it down to the moles.',
      crop: [124, 0, 952],
    },
    {
      title: 'The wine cellar',
      description: 'The reds are laid down for twelve years. The Chardonnay is laid down until about half past six.',
      crop: [66, 470, 574],
    },
  ]
  let current = 0

  function show(index) {
    current = (index + rooms.length) % rooms.length
    const { title, description, crop: [x, y, width] } = rooms[current]
    // The printed plate is 1200 by 876 units. Magnify a 2:1 crop of the original.
    image.style.width = 1200 / width * 100 + '%'
    image.style.left = -x / width * 100 + '%'
    image.style.top = -y / (width / 2) * 100 + '%'
    dialog.querySelector('#room-heading').textContent = title
    dialog.querySelector('#room-caption').textContent = description
    dialog.querySelector('#room-count').textContent = (current + 1) + ' / ' + rooms.length
  }

  dialog.querySelectorAll('[data-move]').forEach(button => {
    button.addEventListener('click', () => show(current + Number(button.dataset.move)))
  })
  dialog.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
      event.preventDefault()
      show(current + (event.key === 'ArrowLeft' ? -1 : 1))
    }
  })
  let swipe
  windowFrame.addEventListener('pointerdown', event => {
    swipe = event.isPrimary ? { id: event.pointerId, x: event.clientX, y: event.clientY } : null
    if (swipe) windowFrame.setPointerCapture(swipe.id)
  })
  // A fast horizontal swipe can start a browser fling and swallow the next
  // tap. Leave vertical scrolling and multi-touch gestures to the browser.
  windowFrame.addEventListener('touchmove', event => {
    if (!swipe || !event.cancelable || event.touches.length !== 1) return
    const touch = event.touches[0]
    if (Math.abs(touch.clientX - swipe.x) > 1.4 * Math.abs(touch.clientY - swipe.y)) {
      event.preventDefault()
    }
  }, { passive: false })
  windowFrame.addEventListener('pointerup', event => {
    if (swipe?.id !== event.pointerId) return
    const dx = event.clientX - swipe.x
    const dy = event.clientY - swipe.y
    if (Math.abs(dx) > Math.max(34, 1.4 * Math.abs(dy))) show(current + (dx > 0 ? -1 : 1))
    swipe = null
  })
  windowFrame.addEventListener('pointercancel', () => { swipe = null })
  // Keep the existing illustration visible while the larger edition loads.
  image.addEventListener('load', () => { image.style.backgroundImage = '' })
  return () => {
    const preview = document.querySelector('.house').currentSrc
    if (preview && !image.complete) image.style.backgroundImage = 'url("' + preview + '")'
    show(0)
  }
}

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
  return () => {
    const value = document.querySelector('#cellar').open ? 'reserve' : 'club'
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

function dialogs() {
  const prepare = {
    rooms: residenceTour(),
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

// The address bar, copied links and new tabs all use the same shareable URLs.
// Stay in this document on a normal click so the visitor keeps their selections.
function sectionLinks() {
  const destinations = new Map(cards.map(card => [card.path, card.path === '/' ? 'top' : card.id]))
  destinations.set('/#society', 'society')
  const destination = path => document.getElementById(destinations.get(path))
  const canonical = document.querySelector('link[rel=canonical]') || document.createElement('link')
  const site = canonical.href || location.origin
  function updateSharing() {
    const card = cards.find(entry => entry.path === location.pathname)
    if (!card) return
    document.title = card.path === '/' ? 'Thame Preppers Society — The end of the world, in good taste.' : card.title
    canonical.rel = 'canonical'
    canonical.href = new URL(card.path, site).href
    if (!canonical.isConnected) document.head.append(canonical)
    const previous = document.head.querySelectorAll('meta[property^="og:"],meta[name^="twitter:"]')
    const fixed = ['og:type', 'og:locale', 'og:site_name', 'twitter:card']
    previous.forEach(tag => {
      if (!fixed.includes(tag.name || tag.getAttribute('property'))) tag.remove()
    })
    for (const { attribute, tag, value } of metadata(card, site)) {
      const element = document.createElement('meta')
      element.setAttribute(attribute, tag)
      element.content = value
      document.head.append(element)
    }
  }
  if (!canonical.isConnected) updateSharing()
  document.addEventListener('click', event => {
    if (event.defaultPrevented || event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
    const link = event.target.closest('a[href^="/"]')
    if (!link || link.target || link.hasAttribute('download')) return
    const section = destination(link.getAttribute('href'))
    if (!section) return
    event.preventDefault()
    if (location.href !== link.href) history.pushState(null, '', link.href)
    updateSharing()
    section.focus({ preventScroll: true })
    section.scrollIntoView()
  })
  window.addEventListener('popstate', updateSharing)
  // Preserve explicit anchors and native back/forward scroll restoration.
  if (!location.hash && location.pathname !== '/' && performance.getEntriesByType('navigation')[0]?.type !== 'back_forward') {
    destination(location.pathname)?.scrollIntoView({ behavior: 'instant' })
  }
}
navigation()
architecturalDrawing()
dialogs()
sectionLinks()
