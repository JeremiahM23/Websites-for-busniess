"""Writes demo/index.html (English) and demo/es/index.html (Spanish) from one template.

Run from anywhere:  python3 prospects/pineiro-auto-care/build.py
Facts (phone, address, hours, services, rating) come from README.md's fact table. Change them here only.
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
    skip="Skip to content", nav_services="Services", nav_hours="Hours",
    call="Call " + PHONE, call_label="Call the shop",
    script="auto repair in Hialeah",
    services_line="<b>Oil changes</b>, <b>brakes</b>, <b>laser alignment</b> and <b>new tires</b>, on East 4th Avenue.",
    directions="Get directions",
    meta="<span class=\"nw\"><strong>Mon to Fri</strong> 8 am to 5 pm</span> &nbsp;·&nbsp; <span class=\"nw\"><strong>Sat</strong> 8 am to noon</span>",
    hero_alt="A mechanic walks past a car raised on a lift in a sunlit repair bay",
    board_h="Services", board_script="Servicios",
    board_intro="Four jobs drivers bring us most. Tap one to see it, then call with your car's year and model for a price.",
    rows=[
      ("oil", "Oil changes", "Cambio de aceite", "Tell us the year and model when you call, so the right oil is ready when you pull in."),
      ("brakes", "Brakes", "Frenos", "Squealing, grinding or a soft pedal: bring the car in and we check the pads and rotors."),
      ("align", "Laser alignment", "Alineación láser", "For a car that pulls to one side or wears its tires on one edge."),
      ("tires", "New tires", "Gomas nuevas", "Ask which sizes we can get for your car, and we fit them in the bay."),
    ],
    alts=dict(oil="A hand pulls the oil dipstick from an open engine bay", brakes="Gloved hands working on a wheel hub and brake parts",
              align="A mechanic in gloves working on a car's suspension from below", tires="A tire shop with racks of tires and a car on the lift"),
    board_cta="Call for a price on your car",
    rating_h="1,280 customer reviews on Birdeye",
    rating_p="Drivers rate Pineiro Auto Care 5.0 out of 5. Call before you come and tell us what the car is doing.",
    rating_link="Read the reviews",
    stars_label="5.0 out of 5 stars",
    addr_h="Find the shop", door_h="Hours", door_script="Horario",
    days=[("mon,tue,wed,thu,fri", "Mon to Fri", "8 am to 5 pm"), ("sat", "Saturday", "8 am to noon"), ("sun", "Sunday", "Closed")],
    door_note="Call ahead and we tell you when to bring the car.",
    close_h="Call Pineiro Auto Care", close_hours="Monday to Friday 8 am to 5 pm, Saturday 8 am to noon.",
    sample="Sample site prepared for Pineiro Auto Care, not the official website.",
    credits="Photographs via Wikimedia Commons", lang_label="Language",
  ),
  "es": dict(
    lang="es", root="../", other_href="../", other_lang="en", other_label="English",
    title="Pineiro Auto Care: taller mecánico en Hialeah, FL",
    desc="Cambio de aceite, frenos, alineación láser y gomas nuevas en 3623 E 4th Ave, Hialeah. Llame al (305) 456-6807 o venga de lunes a sábado.",
    skip="Saltar al contenido", nav_services="Servicios", nav_hours="Horario",
    call="Llamar al " + PHONE, call_label="Llame al taller",
    script="taller mecánico en Hialeah",
    services_line="<b>Cambio de aceite</b>, <b>frenos</b>, <b>alineación láser</b> y <b>gomas nuevas</b>, en la East 4th Avenue.",
    directions="Cómo llegar",
    meta="<span class=\"nw\"><strong>Lun a vie</strong> 8 am a 5 pm</span> &nbsp;·&nbsp; <span class=\"nw\"><strong>Sáb</strong> 8 am a 12 pm</span>",
    hero_alt="Un mecánico camina junto a un carro subido en el elevador, en un taller con luz de sol",
    board_h="Servicios", board_script="Services",
    board_intro="Los cuatro trabajos que más nos piden. Toque uno para verlo y llame con el año y modelo de su carro para darle un precio.",
    rows=[
      ("oil", "Cambio de aceite", "Oil changes", "Díganos el año y modelo cuando llame, para tener listo el aceite correcto cuando llegue."),
      ("brakes", "Frenos", "Brakes", "Si chillan, rechinan o el pedal está blando, traiga el carro y revisamos las pastillas y los discos."),
      ("align", "Alineación láser", "Laser alignment", "Para el carro que se va hacia un lado o gasta las gomas por un solo borde."),
      ("tires", "Gomas nuevas", "New tires", "Pregunte qué medidas conseguimos para su carro, y se las montamos en el taller."),
    ],
    alts=dict(oil="Una mano saca la varilla del aceite de un motor abierto", brakes="Manos con guantes trabajando en el buje y las piezas del freno",
              align="Un mecánico con guantes trabaja en la suspensión de un carro desde abajo", tires="Una gomera con estantes de gomas y un carro en el elevador"),
    board_cta="Llame para el precio de su carro",
    rating_h="1,280 reseñas de clientes en Birdeye",
    rating_p="Los clientes le dan a Pineiro Auto Care un 5.0 de 5. Llame antes de venir y cuéntenos qué le pasa al carro.",
    rating_link="Leer las reseñas",
    stars_label="5.0 de 5 estrellas",
    addr_h="Dónde estamos", door_h="Horario", door_script="Hours",
    days=[("mon,tue,wed,thu,fri", "Lun a vie", "8 am a 5 pm"), ("sat", "Sábado", "8 am a 12 pm"), ("sun", "Domingo", "Cerrado")],
    door_note="Llame antes y le decimos cuándo traer el carro.",
    close_h="Llame a Pineiro Auto Care", close_hours="Lunes a viernes de 8 am a 5 pm, sábado de 8 am a 12 pm.",
    sample="Sitio de muestra preparado para Pineiro Auto Care, no es el sitio oficial.",
    credits="Fotografías de Wikimedia Commons", lang_label="Idioma",
  ),
}

PHOTOS = dict(oil="f196345761", brakes="f198617437", align="f194512646", tires="f148154690")

STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.8 6 6.5.7-4.9 4.4 1.4 6.4L12 16.9l-5.8 3.2 1.4-6.4-4.9-4.4 6.5-.7z"/></svg>'
CHEV = '<span class="t-learn-chevron"><svg viewBox="0 0 16 16" aria-hidden="true"><path class="t-learn-arm t-learn-arm-top" d="M6 4L10 8"/><path class="t-learn-arm t-learn-arm-bot" d="M10 8L6 12"/></svg></span>'
PHONE_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'


def img(root, pid, w, alt, extra=""):
    base = f"{root}assets/img/photo-{pid}"
    return (f'<img src="{base}-960.jpg" srcset="{base}-500.jpg 500w, {base}-960.jpg 960w" '
            f'sizes="(max-width: 899px) 92vw, 40vw" width="960" height="{w}" alt="{alt}" {extra}>')


def page(t):
    r = t["root"]
    rows = "\n".join(
        f'''          <li class="board__row{' is-on' if i == 0 else ''}" data-show="{k}" tabindex="0">
            <span class="board__name">{name}</span>
            <span class="board__alt" lang="{t['other_lang']}">{alt}</span>
            <p class="board__line">{line}</p>
          </li>''' for i, (k, name, alt, line) in enumerate(t["rows"]))
    shots = "\n".join(
        "          " + img(r, PHOTOS[k], 1200, t["alts"][k], ('class="is-on" ' if i == 0 else "") + 'data-shot="' + k + '" loading="lazy"')
        for i, k in enumerate(PHOTOS))
    days = "".join(f'<dt data-days="{d}">{a}</dt><dd>{b}</dd>' for d, a, b in t["days"])
    return f'''<!doctype html>
<html lang="{t['lang']}">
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
<meta name="theme-color" content="#f6c616">
<link rel="alternate" hreflang="{t['other_lang']}" href="{t['other_href']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;600&family=Bungee&family=Yellowtail&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/site.css">
</head>
<body>
<a class="skip-link" href="#top">{t['skip']}</a>

<header class="nav">
  <div class="wrap nav__bar">
    <a class="nav__logo" href="#top">Pineiro <span>Auto Care</span></a>
    <nav class="nav__links" aria-label="{t['nav_services']}">
      <a href="#services">{t['nav_services']}</a>
      <a href="#hours">{t['nav_hours']}</a>
      <a class="nav__lang" href="{t['other_href']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a>
    </nav>
    <a class="btn btn--call" href="{TEL}">{t['call']}</a>
  </div>
</header>

<main id="top">
  <section class="hero field-yellow" aria-labelledby="hero-h">
    <div class="wrap hero__grid">
      <div class="hero__text">
        <h1 id="hero-h" class="sign">
          <span class="hero__l1 shade-blue paint">Pineiro</span>
          <span class="hero__l2 shade-red paint">Auto Care</span>
          <span class="hero__script script paint">{t['script']}</span>
        </h1>
        <p class="hero__services">{t['services_line']}</p>
        <div class="hero__actions">
          <a class="phone-panel" href="{TEL}">
            <span class="phone-panel__label">{PHONE_ICON}{t['call_label']}</span>
            <span class="phone-panel__number">{PHONE}</span>
          </a>
          <a class="t-learn" href="{MAPS}">{t['directions']}{CHEV}</a>
        </div>
        <p class="hero__meta"><span class="nw">3623 E 4th Ave, Hialeah</span> &nbsp;·&nbsp; {t['meta']}</p>
      </div>
      <div class="framed hero__photo">
        {img(r, "f201752795", 1434, t['hero_alt'], 'fetchpriority="high"')}
      </div>
    </div>
  </section>

  <section class="board field-blue" id="services" aria-labelledby="services-h">
    <div class="wrap">
      <div class="board__head">
        <h2 id="services-h" class="sign shade-ink paint">{t['board_h']}</h2>
        <span class="script" lang="{t['other_lang']}">{t['board_script']}</span>
        <p class="board__intro">{t['board_intro']}</p>
      </div>
      <div class="board__grid">
        <div>
          <ul class="board__rows">
{rows}
          </ul>
          <div class="board__cta">
            <a class="btn btn--call" href="{TEL}">{t['call']}</a>
            <p>{t['board_cta']}</p>
          </div>
        </div>
        <div class="framed board__photo">
{shots}
        </div>
      </div>
    </div>
  </section>

  <section class="visit wall" id="hours" aria-labelledby="rating-h">
    <div class="wrap visit__grid">
      <div>
        <div class="rating">
          <div class="rating__score">
            <span class="rating__num sign shade-blue paint">5.0</span>
            <span class="stars" role="img" aria-label="{t['stars_label']}">{STAR * 5}</span>
          </div>
          <h2 id="rating-h">{t['rating_h']}</h2>
          <p>{t['rating_p']}</p>
        </div>
        <div class="address">
          <h3>{t['addr_h']}</h3>
          <address>3623 E 4th Ave<br>Hialeah, FL 33013</address>
          <a class="t-learn" href="{MAPS}">{t['directions']}{CHEV}</a>
        </div>
      </div>
      <div class="door field-red">
        <h2 class="sign">{t['door_h']}<span class="script" lang="{t['other_lang']}">{t['door_script']}</span></h2>
        <dl class="hours">{days}</dl>
        <p class="door__note">{t['door_note']}</p>
      </div>
    </div>
  </section>
</main>

<footer class="closing field-red" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <h2 id="close-h" class="sign">{t['close_h']}</h2>
    <a class="closing__number" href="{TEL}">{PHONE}</a>
    <p class="closing__hours">{t['close_hours']}</p>
    <div class="footer__row">
      <div>
        <p>Pineiro Auto Care · 3623 E 4th Ave, Hialeah, FL 33013</p>
        <p>© 2026 Pineiro Auto Care. {t['sample']}</p>
      </div>
      <nav class="footer__links" aria-label="{t['lang_label']}">
        <a href="{t['other_href']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a>
        <a href="{r}credits.html">{t['credits']}</a>
      </nav>
    </div>
  </div>
</footer>

<div class="callbar">
  <a class="btn btn--call" href="{TEL}">{t['call']}</a>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js" defer></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js" defer></script>
<script src="{r}assets/site.js" defer></script>
</body>
</html>
'''


for key, out in (("en", HERE / "index.html"), ("es", HERE / "es" / "index.html")):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(T[key]), encoding="utf-8")
    print("wrote", out.relative_to(HERE.parent))
