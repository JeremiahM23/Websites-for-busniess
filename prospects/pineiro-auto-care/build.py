"""Writes demo/index.html (English) and demo/es/index.html (Spanish) from one template.

Run from anywhere:  python3 prospects/pineiro-auto-care/build.py
Facts (phone, address, hours, services, rating) come from README.md's fact table. Change them here only;
the live open/closed status reads the same hours from HOURS in demo/assets/site.js.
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
    skip="Skip to content", nav_label="Main", nav_services="Services", nav_hours="Hours", nav_reviews="Reviews",
    call="Call " + PHONE,
    h1=["Auto repair", 'in <span class="accent">Hialeah.</span>'],
    lead="Oil changes, brakes, laser alignment and new tires on East 4th Avenue. Call, or drive in Monday to Saturday.",
    status_default="Mon to Fri 8 am to 5 pm, Sat 8 am to noon",
    today_label="Today", hours_link="See the week",
    call_top="Call the shop", hero_alt="A mechanic walks past a car raised on a lift in a sunlit repair bay",
    directions="Get directions", address_short="3623 E 4th Ave, Hialeah",
    svc_h=["Four jobs,", "done in the bay."], svc_p="Pick one to see it. Call with your car's year and model and we give you a price.",
    rows=[
      ("oil", "Oil changes", "Cambio de aceite", "Tell us the year and model when you call, so the right oil is ready when you pull in."),
      ("brakes", "Brakes", "Frenos", "Squealing, grinding or a soft pedal: bring the car in and we check the pads and rotors."),
      ("align", "Laser alignment", "Alineación láser", "For a car that pulls to one side or wears its tires on one edge."),
      ("tires", "New tires", "Gomas nuevas", "Ask which sizes we can get for your car, and we fit them in the bay."),
    ],
    alts=dict(oil="A hand pulls the oil dipstick from an open engine bay", brakes="Gloved hands working on a wheel hub and brake parts",
              align="A mechanic in gloves working on a car's suspension from below", tires="A tire shop with racks of tires and a car on the lift"),
    tabs_label="Services", panel_call="Call for a price",
    stars_label="5.0 out of 5 stars",
    rev_h="1,280 drivers reviewed Pineiro Auto Care on Birdeye.",
    rev_p="The average is 5.0 out of 5. Call before you come and tell us what the car is doing.",
    visit_h="Hours and directions",
    days=["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],
    week=[None, "8 am – 5 pm", "8 am – 5 pm", "8 am – 5 pm", "8 am – 5 pm", "8 am – 5 pm", "8 am – noon"], closed="Closed",
    where_label="The shop",
    close_h="Call Pineiro Auto Care", close_hours="Monday to Friday 8 am to 5 pm, Saturday 8 am to noon.",
    sample="Sample site prepared for Pineiro Auto Care, not the official website.",
    credits="Photographs via Wikimedia Commons", lang_label="Language",
  ),
  "es": dict(
    lang="es", root="../", other_href="../", other_lang="en", other_label="English",
    title="Pineiro Auto Care: taller mecánico en Hialeah, FL",
    desc="Cambio de aceite, frenos, alineación láser y gomas nuevas en 3623 E 4th Ave, Hialeah. Llame al (305) 456-6807 o venga de lunes a sábado.",
    skip="Saltar al contenido", nav_label="Principal", nav_services="Servicios", nav_hours="Horario", nav_reviews="Reseñas",
    call="Llamar al " + PHONE,
    h1=["Taller mecánico", 'en <span class="accent">Hialeah.</span>'],
    lead="Cambio de aceite, frenos, alineación láser y gomas nuevas en la East 4th Avenue. Llame, o venga de lunes a sábado.",
    status_default="Lun a vie 8 am a 5 pm, sáb 8 am a 12 pm",
    today_label="Hoy", hours_link="Ver la semana",
    call_top="Llame al taller", hero_alt="Un mecánico camina junto a un carro subido en el elevador, en un taller con luz de sol",
    directions="Cómo llegar", address_short="3623 E 4th Ave, Hialeah",
    svc_h=["Cuatro trabajos,", "hechos en el taller."], svc_p="Escoja uno para verlo. Llame con el año y modelo de su carro y le damos un precio.",
    rows=[
      ("oil", "Cambio de aceite", "Oil changes", "Díganos el año y modelo cuando llame, para tener listo el aceite correcto cuando llegue."),
      ("brakes", "Frenos", "Brakes", "Si chillan, rechinan o el pedal está blando, traiga el carro y revisamos las pastillas y los discos."),
      ("align", "Alineación láser", "Laser alignment", "Para el carro que se va hacia un lado o gasta las gomas por un solo borde."),
      ("tires", "Gomas nuevas", "New tires", "Pregunte qué medidas conseguimos para su carro, y se las montamos en el taller."),
    ],
    alts=dict(oil="Una mano saca la varilla del aceite de un motor abierto", brakes="Manos con guantes trabajando en el buje y las piezas del freno",
              align="Un mecánico con guantes trabaja en la suspensión de un carro desde abajo", tires="Una gomera con estantes de gomas y un carro en el elevador"),
    tabs_label="Servicios", panel_call="Llame para el precio",
    stars_label="5.0 de 5 estrellas",
    rev_h="1,280 clientes reseñaron a Pineiro Auto Care en Birdeye.",
    rev_p="El promedio es 5.0 de 5. Llame antes de venir y cuéntenos qué le pasa al carro.",
    visit_h="Horario y cómo llegar",
    days=["Dom", "Lun", "Mar", "Mié", "Jue", "Vie", "Sáb"],
    week=[None, "8 am – 5 pm", "8 am – 5 pm", "8 am – 5 pm", "8 am – 5 pm", "8 am – 5 pm", "8 am – 12 pm"], closed="Cerrado",
    where_label="El taller",
    close_h="Llame a Pineiro Auto Care", close_hours="Lunes a viernes de 8 am a 5 pm, sábado de 8 am a 12 pm.",
    sample="Sitio de muestra preparado para Pineiro Auto Care, no es el sitio oficial.",
    credits="Fotografías de Wikimedia Commons", lang_label="Idioma",
  ),
}

PHOTOS = dict(oil="f196345761", brakes="f198617437", align="f194512646", tires="f148154690")
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.6l2.8 6 6.5.7-4.9 4.4 1.4 6.4L12 16.9l-5.8 3.2 1.4-6.4-4.9-4.4 6.5-.7z"/></svg>'
CHEV = '<span class="t-learn-chevron"><svg viewBox="0 0 16 16" aria-hidden="true"><path class="t-learn-arm t-learn-arm-top" d="M6 4L10 8"/><path class="t-learn-arm t-learn-arm-bot" d="M10 8L6 12"/></svg></span>'
PHONE_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'
PIN_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>'


def img(root, pid, h, alt, extra=""):
    base = f"{root}assets/img/photo-{pid}"
    return (f'<img src="{base}-960.jpg" srcset="{base}-500.jpg 500w, {base}-960.jpg 960w" '
            f'sizes="(max-width: 1023px) 92vw, 55vw" width="960" height="{h}" alt="{alt}" {extra}>')


def lines(parts):
    return "".join(f'<span class="line"><span>{x}</span></span>' for x in parts)


def page(t):
    r = t["root"]
    tabs = "\n".join(
        f'        <button class="t-tab" role="tab" id="tab-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{name}</button>'
        for i, (k, name, alt, line) in enumerate(t["rows"]))
    panels = "\n".join(
        f'''        <div class="panel" id="p-{k}" role="tabpanel" aria-labelledby="tab-{k}"{'' if i == 0 else ' hidden'}>
          <div class="panel__photo">{img(r, PHOTOS[k], 1200, t["alts"][k], 'loading="lazy"')}</div>
          <div class="panel__text">
            <div><h3>{name}</h3><p class="alt" lang="{t['other_lang']}">{alt}</p></div>
            <p class="body">{line}</p>
            <a class="btn btn--white" href="{TEL}">{PHONE_ICON}{t['panel_call']}</a>
          </div>
        </div>''' for i, (k, name, alt, line) in enumerate(t["rows"]))
    week = "".join(
        f'<li class="day{" day--closed" if t["week"][d] is None else ""}" data-day="{d}"><span class="day__name">{t["days"][d]}</span><span class="day__hours">{t["week"][d] or t["closed"]}</span></li>'
        for d in (1, 2, 3, 4, 5, 6, 0))
    status = f'<p class="status" data-status><span class="status__dot" aria-hidden="true"></span><span class="status__text">{t["status_default"]}</span></p>'
    return f'''<!doctype html>
<html lang="{t['lang']}" class="no-js">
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
<meta name="theme-color" content="#eef0f2">
<link rel="alternate" hreflang="{t['other_lang']}" href="{t['other_href']}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/site.css">
</head>
<body>
<a class="skip-link" href="#top">{t['skip']}</a>

<header class="nav">
  <div class="wrap nav__bar">
    <a class="logo" href="#top"><span class="logo__mark" aria-hidden="true">P</span>Pineiro Auto Care</a>
    <nav class="nav__links" aria-label="{t['nav_label']}">
      <a href="#services">{t['nav_services']}</a>
      <a href="#reviews">{t['nav_reviews']}</a>
      <a href="#hours">{t['nav_hours']}</a>
      <a class="nav__lang" href="{t['other_href']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a>
    </nav>
    <a class="btn btn--primary" href="{TEL}">{t['call']}</a>
  </div>
</header>

<main id="top">
  <section class="hero" aria-labelledby="hero-h">
    <div class="wrap">
      <div class="hero__top">
        <h1 id="hero-h">{lines(t['h1'])}</h1>
        <p class="hero__lead">{t['lead']}</p>
      </div>
      <div class="bento">
        <div class="tile tile--photo">{img(r, "f201752795", 1434, t['hero_alt'], 'fetchpriority="high"')}</div>
        <div class="tile tile--now">
          {status}
          <div class="now__hours"><span>{t['today_label']}</span><span class="mono" data-today-hours>{t['status_default']}</span></div>
          <a class="t-learn" href="#hours">{t['hours_link']}{CHEV}</a>
        </div>
        <a class="tile tile--call" href="{TEL}">
          <span class="call__top"><span>{t['call_top']}</span>{PHONE_ICON}</span>
          <span class="call__number">{PHONE}</span>
        </a>
      </div>
      <div class="hero__more">
        <span>{t['address_short']}</span>
        <a class="t-learn" href="{MAPS}">{t['directions']}{CHEV}</a>
      </div>
    </div>
  </section>

  <section class="services on-dark" id="services" aria-labelledby="services-h">
    <div class="wrap">
      <div class="services__head">
        <h2 id="services-h">{lines(t['svc_h'])}</h2>
        <p>{t['svc_p']}</p>
      </div>
      <div class="t-tabs" role="tablist" aria-label="{t['tabs_label']}">
        <span class="t-tabs-pill" aria-hidden="true"></span>
{tabs}
      </div>
      <div class="panels">
{panels}
      </div>
    </div>
  </section>

  <section class="reviews" id="reviews" aria-labelledby="reviews-h">
    <div class="wrap reviews__row">
      <p class="reviews__num" aria-hidden="true">5.0</p>
      <div class="reviews__copy">
        <div class="stars" role="img" aria-label="{t['stars_label']}">{STAR * 5}</div>
        <h2 id="reviews-h">{t['rev_h']}</h2>
        <p>{t['rev_p']}</p>
      </div>
    </div>
  </section>

  <section class="visit" id="hours" aria-labelledby="visit-h">
    <div class="wrap">
      <div class="visit__head">
        <h2 id="visit-h">{t['visit_h']}</h2>
        {status}
      </div>
      <ol class="week">{week}</ol>
      <div class="where">
        <div>
          <p class="where__label">{t['where_label']}</p>
          <address>3623 E 4th Ave<br>Hialeah, FL 33013</address>
        </div>
        <a class="btn btn--ghost" href="{MAPS}">{PIN_ICON}{t['directions']}</a>
      </div>
    </div>
  </section>
</main>

<footer class="closing on-dark" id="contact" aria-labelledby="close-h">
  <div class="wrap">
    <h2 id="close-h">{t['close_h']}</h2>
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
  <a class="btn btn--primary" href="{TEL}">{PHONE_ICON}{t['call']}</a>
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
