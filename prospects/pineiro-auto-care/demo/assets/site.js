// Pineiro Auto Care demo. Everything works without this file; it adds the board's photo swap,
// today's hours, the phone call bar and the brush-paint motion (gsap-core, gsap-timeline,
// gsap-scrolltrigger, gsap-performance: clip-path and transforms only, matchMedia for reduced motion).

// The services board: the photograph follows the row under the pointer, the focus or a tap.
const rows = [...document.querySelectorAll('[data-show]')];
const shots = [...document.querySelectorAll('[data-shot]')];
function show(key) {
  rows.forEach(r => r.classList.toggle('is-on', r.dataset.show === key));
  shots.forEach(s => s.classList.toggle('is-on', s.dataset.shot === key));
}
rows.forEach(r => {
  const key = r.dataset.show;
  r.addEventListener('pointerenter', () => show(key));
  r.addEventListener('focus', () => show(key));
  r.addEventListener('click', () => show(key));
});

// Today's row in the hours, in the shop's own time zone.
const hours = document.querySelector('.hours');
if (hours) {
  const day = new Intl.DateTimeFormat('en-US', { weekday: 'short', timeZone: 'America/New_York' }).format(new Date()).toLowerCase();
  hours.querySelectorAll('dt').forEach(dt => {
    if ((dt.dataset.days || '').split(',').includes(day)) {
      dt.classList.add('is-today');
      dt.nextElementSibling?.classList.add('is-today');
    }
  });
}

// The phone call bar shows once the hero's phone panel has scrolled off, and hides while the close's number is on screen.
const bar = document.querySelector('.callbar');
const heroCall = document.querySelector('.phone-panel');
const closeCall = document.querySelector('.closing__number');
if (bar && heroCall && 'IntersectionObserver' in window) {
  const seen = new Map();
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => seen.set(e.target, e.isIntersecting));
    const heroGone = !seen.get(heroCall) && heroCall.getBoundingClientRect().bottom < 0;
    const shown = heroGone && !seen.get(closeCall);
    bar.classList.toggle('is-shown', shown);
    bar.inert = !shown;
  });
  io.observe(heroCall);
  if (closeCall) io.observe(closeCall);
  bar.inert = true;
}

// Brush-paint motion: sign words and board rows are painted in left to right, once.
if (window.gsap) {
  const { gsap } = window;
  if (window.ScrollTrigger) gsap.registerPlugin(window.ScrollTrigger);
  const mm = gsap.matchMedia();
  mm.add('(prefers-reduced-motion: no-preference)', () => {
    const wet = { clipPath: 'inset(0% 100% 0% 0%)' };
    const dry = { clipPath: 'inset(0% 0% 0% 0%)', ease: 'power3.out' };

    gsap.timeline({ defaults: { duration: 0.7 } })
      .fromTo('.hero__l1', wet, { ...dry, duration: 0.8 })
      .fromTo('.hero__l2', wet, dry, '-=0.45')
      .fromTo('.hero__script', wet, { ...dry, duration: 0.9, ease: 'power2.inOut' }, '-=0.35')
      .from('.hero__services, .hero__actions, .hero__meta', { y: 12, opacity: 0, duration: 0.5, stagger: 0.06, ease: 'power3.out' }, '-=0.5')
      .from('.hero__photo', { y: 16, opacity: 0, duration: 0.6, ease: 'power3.out' }, 0.2);

    if (window.ScrollTrigger) {
      gsap.fromTo('.board__head h2', wet, { ...dry, duration: 0.8, scrollTrigger: { trigger: '.board', start: 'top 75%', once: true } });
      gsap.utils.toArray('.board__name').forEach(el => {
        gsap.fromTo(el, wet, { ...dry, duration: 0.6, scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
      });
      gsap.fromTo('.rating__num', wet, { ...dry, duration: 0.8, scrollTrigger: { trigger: '.rating', start: 'top 80%', once: true } });
      gsap.from('.stars svg', { scale: 0.6, opacity: 0, duration: 0.4, stagger: 0.07, ease: 'back.out(2)', scrollTrigger: { trigger: '.rating', start: 'top 80%', once: true } });
    }
  });
}
