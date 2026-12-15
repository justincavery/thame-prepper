import { initSociety } from './society.js'

initSociety()

const descent = document.querySelector('.descent')
const hill = descent.querySelector('.grounds')
const surface = descent.querySelector('.surface')
const invitation = descent.querySelector('.invitation')
const name = descent.querySelector('#headline')
const roots = descent.querySelector('.soil')
const room = descent.querySelector('.salon-view')
const caption = descent.querySelector('#bunker')

function progress(from, to, p) {
  const x = Math.max(0, Math.min(1, (p - from) / (to - from)))
  return x * x * (3 - 2 * x)
}

let frame
let position
let active
function paint() {
  frame = 0
  if (!active) return
  const { top, height } = descent.getBoundingClientRect()
  const screen = surface.offsetHeight
  const distance = height - screen
  if (!distance) return
  const p = Math.min(1, Math.max(0, -top / distance))
  if (position === p) return
  position = p

  // The cutout (including every individual chimney) sits in front of live
  // type. There is no fade on the name. The lawn completely eclipses it.
  const sink = progress(0, .48, p)
  const lift = 1.065 * progress(.11, .96, p)
  const peel = progress(.085, .44, p)
  const fold = .22 * peel
  const edge = 1 - lift - fold
  const enter = progress(.36, 1, p)
  name.style.translate = '0 ' + (.58 * sink * screen) + 'px'
  // The cut edge rolls up faster than the house. The ceiling travels just
  // behind it, then comes to rest as the room settles into its natural frame.
  hill.style.setProperty('--fold', fold * screen + 'px')
  hill.style.transform = 'translate3d(0,' + (-lift * screen) + 'px,0)'
  roots.style.transform = 'perspective(180svh) rotateX(' + (67 * (1 - peel)) + 'deg)'
  room.style.transform = 'translate3d(0,' + (Math.max(0, edge) * .94 * screen) + 'px,0) scale(' + (1.075 - .075 * enter) + ')'
  // On phones the room has a dark lower margin. Bring the words in as the
  // ceiling comes into view, keeping the anchor itself in normal flow.
  caption.style.setProperty('--arrival', -Math.min(.295, (1 - p) * 1.07) * screen + 'px')
  invitation.style.opacity = 1 - progress(0, .16, p)
  descent.classList.toggle('past-garden', p >= .16)
  descent.classList.toggle('in-transit', p > 0 && p < 1)
}

function requestPaint() {
  if (!frame) frame = requestAnimationFrame(paint)
}

function configure() {
  position = undefined
  // CSS chooses the layout, including reduced motion and landscape phones.
  // Switching between the two layouts changes the height of the whole scene.
  active = getComputedStyle(surface).position === 'sticky'
  if (active) {
    window.addEventListener('scroll', requestPaint, { passive: true })
    paint()
  } else {
    window.removeEventListener('scroll', requestPaint)
    descent.classList.remove('past-garden', 'in-transit')
    for (const layer of [name, hill, roots, invitation, room, caption]) layer.removeAttribute('style')
  }
}

descent.classList.add('enhanced')
configure()
new ResizeObserver(configure).observe(descent)
window.addEventListener('pageshow', requestPaint)
