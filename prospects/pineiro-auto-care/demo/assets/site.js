// Pineiro Auto Care demo, v2. The page reads fine without this file; it adds the live open/closed status,
// today in the week strip, the service tabs, the phone call bar and the GSAP motion
// (gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-performance: transforms only, matchMedia for reduced motion).
document.documentElement.classList.remove('no-js');
const es = document.documentElement.lang === 'es';

// ---- Hours, from the shop's listing (Birdeye). Index 0 = Sunday. [open, close] in 24h, null = closed.
const HOURS = [null, [8, 17], [8, 17], [8, 17], [8, 17], [8, 17], [8, 12]];
const DAY = es ? ['domingo', 'lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado'] : ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const fmt = h => es ? (h === 12 ? '12 pm' : h < 12 ? `${h} am` : `${h - 12} pm`) : (h === 12 ? 'noon' : h < 12 ? `${h} am` : `${h - 12} pm`);

function shopNow() {
  const parts = new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(new Date());
  const get = t => parts.find(p => p.type === t).value;
  const day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(get('weekday'));
  return { day, hour: Number(get('hour')) + Number(get('minute')) / 60 };
}

function statusText() {
  const { day, hour } = shopNow();
  const today = HOURS[day];
  if (today && hour >= today[0] && hour < today[1]) {
    return { state: 'open', text: es ? `Abierto ahora, hasta las ${fmt(today[1])}` : `Open now, until ${fmt(today[1])}` };
  }
  if (today && hour < today[0]) {
    return { state: 'closed', text: es ? `Cerrado, abre hoy a las ${fmt(today[0])}` : `Closed, opens today at ${fmt(today[0])}` };
  }
  for (let i = 1; i <= 7; i++) {
    const d = (day + i) % 7;
    if (HOURS[d]) {
      const when = i === 1 ? (es ? 'mañana' : 'tomorrow') : (es ? `el ${DAY[d]}` : DAY[d]);
      return { state: 'closed', text: es ? `Cerrado, abre ${when} a las ${fmt(HOURS[d][0])}` : `Closed, opens ${when} at ${fmt(HOURS[d][0])}` };
    }
  }
}

const now = statusText();
document.querySelectorAll('[data-status]').forEach(el => {
  el.dataset.state = now.state;
  const t = el.querySelector('.status__text');
  t.textContent = now.text;
  t.classList.add('is-swapping'); // transitions-dev 04: text swap
});

// Today in the week strip and the hours tile.
const { day: todayIdx } = shopNow();
document.querySelectorAll('.day').forEach(li => li.classList.toggle('is-today', Number(li.dataset.day) === todayIdx));
const todayHours = document.querySelector('[data-today-hours]');
if (todayHours) {
  const h = HOURS[todayIdx];
  todayHours.textContent = h ? `${fmt(h[0])} – ${fmt(h[1])}` : (es ? 'Cerrado hoy' : 'Closed today');
}

// ---- Service tabs (transitions-dev 16: sliding pill).
const tablist = document.querySelector('.t-tabs');
if (tablist) {
  const tabs = [...tablist.querySelectorAll('.t-tab')];
  const pill = tablist.querySelector('.t-tabs-pill');
  const place = (tab, snap) => {
    if (!pill) return;
    if (snap) pill.classList.add('is-snap');
    pill.style.width = `${tab.offsetWidth}px`;
    pill.style.transform = `translate(${tab.offsetLeft}px, ${tab.offsetTop}px)`;
    if (snap) { void pill.offsetWidth; pill.classList.remove('is-snap'); }
  };
  const select = (tab, focus) => {
    tabs.forEach(t => {
      const on = t === tab;
      t.setAttribute('aria-selected', on);
      t.tabIndex = on ? 0 : -1;
      const panel = document.getElementById(t.getAttribute('aria-controls'));
      panel.hidden = !on;
      if (on) { panel.classList.remove('is-entering'); void panel.offsetWidth; panel.classList.add('is-entering'); }
    });
    place(tab, false);
    if (focus) tab.focus();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => select(t));
    t.addEventListener('keydown', e => {
      const step = e.key === 'ArrowRight' ? 1 : e.key === 'ArrowLeft' ? -1 : 0;
      if (step) { e.preventDefault(); select(tabs[(i + step + tabs.length) % tabs.length], true); }
    });
  });
  const current = () => tabs.find(t => t.getAttribute('aria-selected') === 'true');
  place(current(), true);
  addEventListener('resize', () => place(current(), true));
  document.fonts?.ready.then(() => place(current(), true));
}

// ---- Phone call bar: after the hero's call tile scrolls away, hidden while the closing number shows.
const bar = document.querySelector('.callbar');
const heroCall = document.querySelector('.tile--call');
const closeCall = document.querySelector('.closing__number');
if (bar && heroCall && 'IntersectionObserver' in window) {
  const seen = new Map();
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => seen.set(e.target, e.isIntersecting));
    const shown = !seen.get(heroCall) && heroCall.getBoundingClientRect().bottom < 0 && !seen.get(closeCall);
    bar.classList.toggle('is-shown', shown);
    bar.inert = !shown;
  });
  io.observe(heroCall);
  if (closeCall) io.observe(closeCall);
  bar.inert = true;
}

// ---- Motion.
if (window.gsap) {
  const { gsap } = window;
  if (window.ScrollTrigger) gsap.registerPlugin(window.ScrollTrigger);
  const mm = gsap.matchMedia();
  mm.add('(prefers-reduced-motion: no-preference)', () => {
    gsap.timeline({ defaults: { ease: 'expo.out' } })
      .from('.hero h1 .line > span', { yPercent: 105, duration: 1.1, stagger: 0.09 })
      .from('.hero__lead', { y: 14, opacity: 0, duration: 0.8 }, 0.35)
      .from('.bento > *', { y: 28, opacity: 0, duration: 0.9, stagger: 0.07 }, 0.45);

    if (window.ScrollTrigger) {
      gsap.to('.tile--photo img', { yPercent: 8, ease: 'none', scrollTrigger: { trigger: '.tile--photo', start: 'top bottom', end: 'bottom top', scrub: 0.6 } });
      gsap.from('.services h2 .line > span', { yPercent: 105, duration: 1, ease: 'expo.out', stagger: 0.08, scrollTrigger: { trigger: '.services', start: 'top 75%', once: true } });
      gsap.from('.reviews__num', { yPercent: 30, opacity: 0, duration: 1.1, ease: 'expo.out', scrollTrigger: { trigger: '.reviews', start: 'top 75%', once: true } });
      gsap.from('.week .day', { y: 18, opacity: 0, duration: 0.6, ease: 'expo.out', stagger: 0.04, scrollTrigger: { trigger: '.week', start: 'top 85%', once: true } });
    }
  });
}
