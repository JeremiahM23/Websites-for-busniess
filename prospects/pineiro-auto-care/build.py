"""Writes demo/index.html (English) and demo/es/index.html (Spanish) from one template.

v3 is built on design-taste-frontend's own page templates: the full-bleed photo hero (hero-photo) and the service
page with pinned chapters and picture-develops (moments/_demo/in-page-service). The kit lives in demo/assets.

Run from anywhere:  python3 prospects/pineiro-auto-care/build.py
Facts (phone, address, hours, services, rating) come from README.md's fact table. Change them here only;
the live open/closed line reads the same hours from HOURS in demo/assets/site.js.
"""
from pathlib import Path

HERE = Path(__file__).parent / "demo"
PHONE = "(305) 456-6807"
TEL = "tel:+13054566807"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=3623+E+4th+Ave+Hialeah+FL+33013"

T = {
  "en": dict(
    lang="en", root="", other_href="es/", other_lang="es", other_label="Español",
    title="Pineiro Auto Care: auto repair shop in Hialeah, FL",
    desc="Oil changes, brakes, laser alignment and new tires at 3623 E 4th Ave, Hialeah. Call (305) 456-6807 or drive in Monday to Saturday.",
    skip="Skip to content", nav_label="Main", nav_services="Services", nav_hours="Hours",
    call="Call " + PHONE, directions="Get directions", menu="Menu",
    h1="Auto repair shop in Hialeah",
    lead="Oil changes, brakes, laser alignment and new tires at 3623 E 4th Ave. Call with your car's year and model for a price.",
    hero_alt="A mechanic walks past a car raised on a lift in a sunlit repair bay",
    facts=[("Reviews", "5.0 from 1,280 on Birdeye"), ("Weekdays", "8 am to 5 pm"), ("Saturday", "8 am to noon"), ("Language", "English y español")],
    chapters_h="Four jobs we do in the bay",
    rows=[
      ("oil", "Oil changes", "Tell us the year and model when you call, so the right oil is ready when you pull in."),
      ("brakes", "Brakes", "Squealing, grinding or a soft pedal: bring the car in and we check the pads and rotors."),
      ("align", "Laser alignment", "For a car that pulls to one side or wears its tires on one edge."),
      ("tires", "New tires", "Ask which sizes we can get for your car, and we fit them in the bay."),
    ],
    alts=dict(oil="A hand pulls the oil dipstick from an open engine bay", brakes="Gloved hands working on a wheel hub and brake parts",
              align="A mechanic in gloves working on a car's suspension from below", tires="A tire shop with racks of tires and a car on the lift"),
    visit_h="Hours and the shop", visit_p="Closed on Sunday. Call before you come and tell us what the car is doing.",
    hours=[("mon-fri", "Monday to Friday", "8 am to 5 pm"), ("sat", "Saturday", "8 am to noon"), ("sun", "Sunday", "Closed")],
    addr_name="Address", phone_name="Phone",
    lift_alt="A blue two-post car lift beside a silver car in a repair bay",
    close_h="Call Pineiro Auto Care", close_p="Monday to Friday 8 am to 5 pm, Saturday 8 am to noon.",
    lede="Auto repair on East 4th Avenue in Hialeah, in English and Spanish.",
    col_services="Services", col_visit="Visit", hours_link="Hours", lang_label="Language",
    sample="Sample site prepared for Pineiro Auto Care, not the official website.",
    credits="Photographs via Wikimedia Commons",
  ),
  "es": dict(
    lang="es", root="../", other_href="../", other_lang="en", other_label="English",
    title="Pineiro Auto Care: taller mecánico en Hialeah, FL",
    desc="Cambio de aceite, frenos, alineación láser y gomas nuevas en 3623 E 4th Ave, Hialeah. Llame al (305) 456-6807 o venga de lunes a sábado.",
    skip="Saltar al contenido", nav_label="Principal", nav_services="Servicios", nav_hours="Horario",
    call="Llamar al " + PHONE, directions="Cómo llegar", menu="Menú",
    h1="Taller mecánico en Hialeah",
    lead="Cambio de aceite, frenos, alineación láser y gomas nuevas en 3623 E 4th Ave. Llame con el año y modelo de su carro para el precio.",
    hero_alt="Un mecánico camina junto a un carro subido en el elevador, en un taller con luz de sol",
    facts=[("Reseñas", "5.0 de 1,280 en Birdeye"), ("Lunes a viernes", "8 am a 5 pm"), ("Sábado", "8 am a 12 pm"), ("Idioma", "Español and English")],
    chapters_h="Cuatro trabajos que hacemos en el taller",
    rows=[
      ("oil", "Cambio de aceite", "Díganos el año y modelo cuando llame, para tener listo el aceite correcto cuando llegue."),
      ("brakes", "Frenos", "Si chillan, rechinan o el pedal está blando, traiga el carro y revisamos las pastillas y los discos."),
      ("align", "Alineación láser", "Para el carro que se va hacia un lado o gasta las gomas por un solo borde."),
      ("tires", "Gomas nuevas", "Pregunte qué medidas conseguimos para su carro, y se las montamos en el taller."),
    ],
    alts=dict(oil="Una mano saca la varilla del aceite de un motor abierto", brakes="Manos con guantes trabajando en el buje y las piezas del freno",
              align="Un mecánico con guantes trabaja en la suspensión de un carro desde abajo", tires="Una gomera con estantes de gomas y un carro en el elevador"),
    visit_h="Horario y el taller", visit_p="Cerrado el domingo. Llame antes de venir y cuéntenos qué le pasa al carro.",
    hours=[("mon-fri", "Lunes a viernes", "8 am a 5 pm"), ("sat", "Sábado", "8 am a 12 pm"), ("sun", "Domingo", "Cerrado")],
    addr_name="Dirección", phone_name="Teléfono",
    lift_alt="Un elevador azul de dos columnas junto a un carro plateado en el taller",
    close_h="Llame a Pineiro Auto Care", close_p="Lunes a viernes de 8 am a 5 pm, sábado de 8 am a 12 pm.",
    lede="Taller mecánico en la East 4th Avenue de Hialeah, en español y en inglés.",
    col_services="Servicios", col_visit="Visítenos", hours_link="Horario", lang_label="Idioma",
    sample="Sitio de muestra preparado para Pineiro Auto Care, no es el sitio oficial.",
    credits="Fotografías de Wikimedia Commons",
  ),
}

PHOTOS = dict(oil="f196345761", brakes="f198617437", align="f194512646", tires="f148154690")
ARROW = '<svg class="m-arrow" viewBox="0 0 12 12" aria-hidden="true"><path class="m-arrow__stem" d="M1 6h8"/><path class="m-arrow__head" d="M4.5 2.5 8 6l-3.5 3.5"/></svg>'


def page(t):
    r = t["root"]
    a = f"{r}assets/"
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in t["facts"])
    steps = "\n".join(
        f'''          <li class="mo-pc__step">
            <h3>{name}</h3>
            <p>{line}</p>
            <figure class="mo-pc__visual"><img src="{a}img/photo-{PHOTOS[k]}-960.jpg" srcset="{a}img/photo-{PHOTOS[k]}-500.jpg 500w, {a}img/photo-{PHOTOS[k]}-960.jpg 960w" sizes="(max-width: 1023px) 92vw, 50vw" alt="{t['alts'][k]}" width="960" height="1200" data-source="stand-in" data-subject="{k}"></figure>
          </li>''' for k, name, line in t["rows"])
    hours = "".join(f'<dt data-days="{d}">{n}</dt><dd>{h}</dd>' for d, n, h in t["hours"])
    svc_links = "".join(f'<li><a href="#services">{name}</a></li>' for _, name, _ in t["rows"])
    return f'''<!doctype html>
<html lang="{t['lang']}" data-type="service" data-radius="soft" data-buttons="solid" data-motion>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<!-- prospect demo: never indexed, never published under their name before they agree -->
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="website">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{r}share.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="#eeeeeb">
<link rel="alternate" hreflang="{t['other_lang']}" href="{t['other_href']}">
<meta name="site-kind" content="other">
<meta name="page-type" content="service">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{a}system.css">
<link rel="stylesheet" href="{a}ui/cards.css">
<link rel="stylesheet" href="{a}motion/motion.css">
<link rel="stylesheet" href="{a}layout/layout.css">
<style>
:root {{
  --p-bg: #eeeeeb; --p-surface: #e1e1dd; --p-ink: #1c1d1f; --p-muted: #5c5e62;
  --p-accent: #c2501b; --p-accent-ink: #ffffff; --p-action: #c2501b; --p-action-ink: #ffffff;
  --p-inv-bg: #1c1d1f; --p-inv-surface: #28292b; --p-inv-ink: #eeeeeb; --p-inv-muted: #969796;
  --p-inv-accent: #c2501b; --p-inv-accent-ink: #ffffff; --p-inv-action: #c2501b; --p-inv-action-ink: #ffffff;
  --font-display: "Hanken Grotesk", system-ui, sans-serif;
  --font-text: "Hanken Grotesk", system-ui, sans-serif;
  --display-weight: 400;
  --display-tracking: -0.03em;
  --display-tracking-xl: -0.038em;
}}
/* picture-develops: the visit section's photograph, as tall as the text beside it */
.develop {{ margin: 0; border-radius: var(--r-lg); overflow: hidden; height: min(560px, var(--ly-fit)); }}
.develop > img {{ display: block; width: 100%; height: 100%; object-fit: cover; }}
.rows .rows__name small {{ display: block; font-weight: 400; color: var(--muted); font-size: var(--t-small); }}
.status-line {{ display: inline-flex; align-items: center; gap: 10px; font-weight: 500; }}
.status-line::before {{ content: ""; width: 9px; height: 9px; border-radius: 50%; background: var(--muted); flex: none; }}
.status-line[data-state="open"]::before {{ background: #1a8a4c; box-shadow: 0 0 0 4px rgba(26, 138, 76, 0.16); }}
.status-line[data-state="closed"]::before {{ background: var(--p-accent); }}
@media (max-width: 639px) {{ .hero .status-line {{ display: none; }} }}
@media (max-width: 1023px) {{ .develop {{ height: auto; aspect-ratio: 4 / 3; margin-top: var(--s-7); }} }}
</style>
<script>document.documentElement.classList.add('m-enter');setTimeout(()=>document.documentElement.classList.add('m-enter-done'),700)</script>
<script>document.documentElement.classList.add('mo-js');setTimeout(()=>document.documentElement.classList.add('mo-safe'),2500)</script>
<link rel="modulepreload" href="{a}moments/moments.js">
<link rel="modulepreload" href="{a}moments/lib.js">
<link rel="modulepreload" href="{a}moments/pinned-chapters/moment.js">
<link rel="modulepreload" href="{a}moments/picture-develops/moment.js">
</head>
<body>
<!-- type: service (auto repair shop)
     templates: hero-photo (assets/layout/hero-photo.html) and the service page of moments/_demo/in-page-service.html
     deal: palette steel-orange (stone grey like a shop floor, the orange of a floor jack and safety paint), type hanken,
     buttons solid, mark ring; moments pinned-chapters (#services) and picture-develops (#hours)
     photographs: stand-ins from Wikimedia Commons until the shop sends its own -->
<header class="nav">
  <div class="wrap nav__bar">
    <a class="skip-link" href="#top">{t['skip']}</a>
    <a class="nav__logo" href="#top"><span class="mark" data-mark="ring" aria-hidden="true"></span>Pineiro Auto Care</a>
    <nav class="nav__links" aria-label="{t['nav_label']}">
      <div class="nav__item"><a class="nav__link" href="#services">{t['nav_services']}</a></div>
      <div class="nav__item"><a class="nav__link" href="#hours">{t['nav_hours']}</a></div>
      <div class="nav__item"><a class="nav__link" href="{t['other_href']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a></div>
    </nav>
    <div class="nav__actions">
      <a class="btn btn--primary" href="{TEL}">{t['call']}</a>
    </div>
    <button class="nav__toggle" type="button" aria-expanded="false" aria-label="{t['menu']}"><svg width="18" height="18" viewBox="0 0 18 18" aria-hidden="true"><path d="M2 5h14M2 13h14" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg></button>
  </div>
</header>

<main id="top">
  <section class="hero hero--photo" data-enter data-calm="left" aria-labelledby="hero-h">
    <img class="hero__bg" src="{a}img/photo-f201752795-960.jpg" srcset="{a}img/photo-f201752795-500.jpg 500w, {a}img/photo-f201752795-960.jpg 960w" sizes="100vw" alt="{t['hero_alt']}" style="--ly-pos: 70% 45%; --ly-pos-phone: 60% 40%" fetchpriority="high" data-source="stand-in" data-subject="repair bay">
    <div class="wrap"><div class="hero-text">
      <div class="hero__text">
        <p class="status-line t-small" data-status></p>
        <h1 id="hero-h">{t['h1']}</h1>
        <p class="hero__lead">{t['lead']}</p>
        <div class="btn-row"><a class="btn btn--primary" href="{TEL}">{t['call']}{ARROW}</a><a class="btn btn--secondary" href="{MAPS}">{t['directions']}</a></div>
      </div>
    </div></div>
  </section>

  <section class="section" id="services" style="--h: 2" data-moment="pinned-chapters" aria-labelledby="services-h">
    <div class="wrap mo-pc__grid">
      <div class="mo-pc__text">
        <h2 id="services-h">{t['chapters_h']}</h2>
        <ol class="mo-pc__steps">
{steps}
        </ol>
      </div>
      <div class="mo-pc__visuals frame"></div>
    </div>
  </section>

  <section class="section ground-surface" id="hours" aria-labelledby="hours-h">
    <div class="wrap grid grid--top">
      <div class="span-6">
        <div class="section-head">
          <h2 id="hours-h">{t['visit_h']}</h2>
          <p>{t['visit_p']}</p>
        </div>
        <ul class="rows">
          {''.join(f'<li data-days="{d}"><span class="rows__name">{n}</span><span class="rows__value">{h}</span></li>' for d, n, h in t['hours'])}
          <li><span class="rows__name">{t['addr_name']}<small>Hialeah, FL 33013</small></span><span class="rows__value">3623 E 4th Ave</span></li>
          <li><span class="rows__name">{t['facts'][0][0]}</span><span class="rows__value">{t['facts'][0][1]}</span></li>
          <li><span class="rows__name">{t['phone_name']}</span><span class="rows__value"><a class="link" href="{TEL}">{PHONE}</a></span></li>
        </ul>
        <div class="btn-row"><a class="btn btn--primary" href="{MAPS}">{t['directions']}</a><p class="status-line" data-status></p></div>
      </div>
      <figure class="develop span-6 start-7" data-moment="picture-develops"><img src="{a}img/photo-f186889537-960.jpg" srcset="{a}img/photo-f186889537-500.jpg 500w, {a}img/photo-f186889537-960.jpg 960w" sizes="(max-width: 1023px) 92vw, 50vw" alt="{t['lift_alt']}" width="960" height="1440" loading="lazy" data-source="stand-in" data-subject="repair bay"></figure>
    </div>
  </section>
</main>

<footer class="footer closing" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <div class="closing__cta close--type">
      <div class="section-head"><h2 id="close-h">{t['close_h']}</h2><p>{t['close_p']}</p></div>
      <a class="btn btn--primary btn--xl btn--wide" href="{TEL}">{t['call']}{ARROW}</a>
    </div>
    <div class="closing__links">
      <div class="grid">
        <div class="span-6 stack-5">
          <a class="nav__logo" href="#top"><span class="mark" data-mark="ring" aria-hidden="true"></span>Pineiro Auto Care</a>
          <p class="footer__lede">{t['lede']}</p>
        </div>
        <div class="span-3 start-7 footer__col"><h3>{t['col_services']}</h3><ul>{svc_links}</ul></div>
        <div class="span-3 footer__col"><h3>{t['col_visit']}</h3><ul><li><a href="#hours">{t['hours_link']}</a></li><li><a href="{MAPS}">{t['directions']}</a></li><li><a href="{t['other_href']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a></li></ul></div>
      </div>
      <div class="footer__legal">
        <span>&copy; 2026 Pineiro Auto Care. {t['sample']}</span>
        <a class="credits" href="{r}credits.html">{t['credits']}</a>
      </div>
    </div>
  </div>
</footer>

<nav class="actionbar" aria-label="{t['call']}">
  <a class="btn btn--primary" href="{TEL}">{t['call']}</a>
</nav>

<script type="module" src="{a}system.js"></script>
<script type="module" src="{a}motion/motion.js"></script>
<script type="module" src="{a}layout/layout.js"></script>
<script src="{a}site.js" defer></script>
</body>
</html>
'''


for key, out in (("en", HERE / "index.html"), ("es", HERE / "es" / "index.html")):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(T[key]), encoding="utf-8")
    print("wrote", out.relative_to(HERE.parent))
