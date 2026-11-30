// Pineiro Auto Care demo, v3: the live open/closed line in English or Spanish, in Miami time.
// (The kit's own open-now line reads 24-hour times in English only, so this page carries its own.)
(() => {
  const es = document.documentElement.lang === 'es';
  // Index 0 = Sunday. [open, close] in 24h from the shop's listing; null = closed.
  const HOURS = [null, [8, 17], [8, 17], [8, 17], [8, 17], [8, 17], [8, 12]];
  const DAY = es ? ['el domingo', 'el lunes', 'el martes', 'el miércoles', 'el jueves', 'el viernes', 'el sábado'] : ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  const fmt = h => h === 12 ? (es ? '12 pm' : 'noon') : h < 12 ? `${h} am` : `${h - 12} pm`;
  let parts;
  try {
    parts = Object.fromEntries(new Intl.DateTimeFormat('en-US', { timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' })
      .formatToParts(new Date()).map(p => [p.type, p.value]));
  } catch { return; }
  const day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(parts.weekday);
  const hour = Number(parts.hour) % 24 + Number(parts.minute) / 60;
  const today = HOURS[day];
  let state = 'closed', text;
  if (today && hour >= today[0] && hour < today[1]) {
    state = 'open';
    text = es ? `Abierto ahora, hasta las ${fmt(today[1])}` : `Open now, until ${fmt(today[1])}`;
  } else if (today && hour < today[0]) {
    text = es ? `Cerrado, abre hoy a las ${fmt(today[0])}` : `Closed, opens today at ${fmt(today[0])}`;
  } else {
    for (let i = 1; i <= 7 && !text; i++) {
      const d = (day + i) % 7;
      if (!HOURS[d]) continue;
      const when = i === 1 ? (es ? 'mañana' : 'tomorrow') : DAY[d];
      text = es ? `Cerrado, abre ${when} a las ${fmt(HOURS[d][0])}` : `Closed, opens ${when} at ${fmt(HOURS[d][0])}`;
    }
  }
  document.querySelectorAll('[data-status]').forEach(el => { el.dataset.state = state; el.textContent = text; });
  // today's row in the hours list
  const key = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'][day];
  document.querySelectorAll('.rows li[data-days]').forEach(li => {
    const d = li.dataset.days;
    const on = d === key || (d === 'mon-fri' && day >= 1 && day <= 5);
    li.style.fontWeight = on ? '600' : '';
    if (on) li.setAttribute('aria-current', 'date');
  });
})();
