const toggle = document.querySelector('#open');
const mobile = document.querySelector('#mobile');
const drop = document.querySelector('.drop');
function setMenu(open) {
  toggle.setAttribute('aria-expanded', String(open));
  mobile.hidden = !open;
}
toggle.addEventListener('click', () => setMenu(mobile.hidden));
document.addEventListener('click', event => {
  if (!event.target.closest('#open')) setMenu(false);
  if (!drop.contains(event.target) || event.target.closest('a')) drop.open = false;
});
document.addEventListener('keydown', event => {
  if (event.key !== 'Escape') return;
  if (!mobile.hidden) { setMenu(false); toggle.focus(); }
  if (drop.open) { drop.open = false; drop.querySelector('summary').focus(); }
});
matchMedia('(max-width:970px)').addEventListener('change', () => { setMenu(false); drop.open = false; });

function setupCarousel(rail) {
  const cards = [...rail.children];
  const tools = rail.nextElementSibling;
  const motion = tools.querySelector('.motion');
  const progress = tools.querySelector('.progress span');
  const position = tools.querySelector('.position');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let timer, inView = false, playing = !reduced.matches && !document.querySelector('.hero');
  tools.hidden = false;

  function page() {
    const step = cards[1].offsetLeft - cards[0].offsetLeft;
    const count = Math.round((rail.clientWidth + step - cards[0].offsetWidth) / step);
    const last = cards.length - count;
    const index = Math.max(0, Math.min(last, Math.round(rail.scrollLeft / step)));
    return {step, count, last, index};
  }
  function update() {
    const {count, index} = page();
    progress.style.width = (100 * count / cards.length) + '%';
    progress.style.left = (100 * index / cards.length) + '%';
    const range = count === 1 ? String(index + 1) : (index + 1) + '–' + (index + count);
    position.textContent = range + ' of ' + cards.length;
  }
  function advance(delta) {
    const {step, last, index} = page();
    const next = (index + delta + last + 1) % (last + 1);
    rail.scrollTo({left: next * step, behavior: reduced.matches ? 'instant' : 'smooth'});
  }
  function setPlaying(value) {
    playing = value;
    motion.classList.toggle('paused', !playing);
    motion.setAttribute('aria-label', playing ? 'Pause slideshow' : 'Play slideshow');
    clearInterval(timer);
    if (playing && inView) {
      timer = setInterval(() => {
        if (!document.hidden && !rail.matches(':hover')) advance(1);
      }, 6000);
    }
  }
  motion.addEventListener('click', () => setPlaying(!playing));
  for (const [selector, delta] of [['.previous', -1], ['.next', 1]]) {
    tools.querySelector(selector).addEventListener('click', () => {
      setPlaying(false);
      advance(delta);
    });
  }
  for (const event of ['pointerdown', 'focusin', 'wheel']) {
    rail.addEventListener(event, () => setPlaying(false), {passive: true});
  }
  rail.addEventListener('scroll', update);
  const resize = new ResizeObserver(update);
  resize.observe(rail);
  const visibility = new IntersectionObserver(([entry]) => {
    inView = entry.isIntersecting && entry.intersectionRatio >= .5;
    setPlaying(playing);
  }, {threshold: .5});
  visibility.observe(rail);
  update();
  setPlaying(playing);
  return () => {
    clearInterval(timer);
    resize.disconnect();
    visibility.disconnect();
  };
}
let disposeCarousel;

function setupFeatures(hero) {
  const track = hero.querySelector('.features');
  const slides = [...track.children];
  const controls = hero.querySelector('.feature-controls');
  const buttons = [...controls.querySelectorAll('.feature-picker button')];
  const motion = controls.querySelector('.motion');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let index = 0, playing = !reduced.matches, visible = false, start;
  controls.hidden = false;

  function sync() {
    hero.classList.toggle('playing', playing);
    hero.classList.toggle('suspended', !visible || document.hidden);
    motion.classList.toggle('paused', !playing);
    motion.setAttribute('aria-label', playing ? 'Pause featured care' : 'Play featured care');
    track.setAttribute('aria-live', playing ? 'off' : 'polite');
  }
  function show(next, auto = false) {
    if (!auto) playing = false;
    index = (next + slides.length) % slides.length;
    slides.forEach((slide, i) => {
      slide.inert = i !== index;
      slide.setAttribute('aria-hidden', String(i !== index));
      buttons[i].setAttribute('aria-current', String(i === index));
    });
    sync();
  }

  // The progress bar is the clock, so the next slide waits while off screen.
  hero.addEventListener('animationend', event => {
    if (playing && event.animationName === 'feature-time') show(index + 1, true);
  });
  controls.querySelector('.previous').addEventListener('click', () => show(index - 1));
  controls.querySelector('.next').addEventListener('click', () => show(index + 1));
  buttons.forEach((button, i) => button.addEventListener('click', () => show(i)));
  motion.addEventListener('click', () => { playing = !playing; sync(); });
  hero.addEventListener('focusin', event => {
    if (event.target !== motion) { playing = false; sync(); }
  });
  hero.addEventListener('keydown', event => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    show(index + (event.key === 'ArrowLeft' ? -1 : 1));
    buttons[index].focus({preventScroll: true});
  });
  track.addEventListener('touchstart', event => {
    start = event.touches.length === 1 ? event.touches[0] : null;
  }, {passive: true});
  track.addEventListener('touchend', event => {
    if (!start) return;
    const end = event.changedTouches[0];
    const dx = end.clientX - start.clientX;
    if (Math.abs(dx) > 45 && Math.abs(dx) > Math.abs(end.clientY - start.clientY)) {
      show(index + (dx < 0 ? 1 : -1));
    }
    start = null;
  }, {passive: true});
  const visibility = new IntersectionObserver(([entry]) => {
    visible = entry.intersectionRatio >= .4;
    sync();
  }, {threshold: .4});
  visibility.observe(hero);
  const stop = () => { playing = false; sync(); };
  reduced.addEventListener('change', stop);
  document.addEventListener('visibilitychange', sync);
  sync();
  return () => {
    visibility.disconnect();
    reduced.removeEventListener('change', stop);
    document.removeEventListener('visibilitychange', sync);
  };
}
let disposeFeatures;

const search = document.querySelector('#search');
if (search) {
  const norm = value => value.toLowerCase().replace(/[^a-z0-9+]/g,'');
  const options = [...document.querySelectorAll('#results li')];
  function update() {
    let n = 0;
    for (const li of options) {
      const match = norm(li.textContent+' '+li.dataset.tags).includes(norm(search.value));
      li.hidden = !match;
      if (match) n++;
    }
    document.querySelector('#count').textContent = n + (n === 1 ? ' treatment' : ' treatments');
    document.querySelector('#none').hidden = n !== 0;
  }
  search.addEventListener('input', update);
  window.addEventListener('pageshow', update);
  document.querySelector('#clear').addEventListener('click', () => { search.value = ''; update(); search.focus(); });
}

if (disposeCarousel) disposeCarousel();
const rail = document.querySelector('#care-cards');
disposeCarousel = rail ? setupCarousel(rail) : null;

if (disposeFeatures) disposeFeatures();
const hero = document.querySelector('.hero');
disposeFeatures = hero ? setupFeatures(hero) : null;
