#!/usr/bin/env python3
"""Build the Elite Barbershop Doral demo (EN at demo/index.html, ES at demo/es/index.html).

The page is the free MIT 8B "Undertone" template (template-undertone/), kept intact: its fonts, tokens,
atoms, section styles, motion kit and scene scripts are copied in as they are. We swap the content, drop the
sections we have no real material for (consult, chairs, transform, care), recolour through its tokens, and add
one small <style> block of our own (stamp line first) plus an open/closed line.

Every fact comes from the sources table in README.md. Edit copy here, then run:
    python3 prospects/elite-barbershop-doral/build.py
"""
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE / "template-undertone" / "hair-salon-website-template" / "index.html"
OUT = HERE / "demo"

# Launch switches. While PUBLISH is False the pages are noindex and carry the sample-site note.
PUBLISH = False
SITE_URL = "https://shop-preview-e7b3c41a.netlify.app"  # demo address; the real domain at launch

# ---------------------------------------------------------------- facts (sources in README.md)
PHONE_DISPLAY = "(305) 639-8260"
PHONE_TEL = "+13056398260"
BOOKSY = "https://booksy.com/en-us/1134712_elite-barbershop-doral_barber-shop_15889_miami"
INSTAGRAM = "https://www.instagram.com/elite_barbershop_doral/"
MAPS = "https://www.google.com/maps/search/?api=1&query=Elite+Barbershop+Doral%2C+7902+NW+36th+St+Suite+6%2C+Doral%2C+FL+33166"
STREET = "7902 NW 36th St, Suite 6"
CITY = "Doral, FL 33166"
GEO = (25.808244, -80.3265356)

T = TEMPLATE.read_text(encoding="utf-8")


def part(name):
    m = re.search(r'<(style|script) data-8b-part="%s">.*?</\1>' % re.escape(name), T, re.S)
    if not m:
        raise SystemExit("template part missing: " + name)
    return m.group(0)


HEADER_COMMENT = T[T.index("<!--"): T.index("-->") + 3]
FONTS = T[T.index("<style>"): T.index("</style>") + 8]

# Recolour through the template's own tokens: black and gold from the shop's card and sign.
TOKENS = part("tokens")
for old, new in {
    "#f6f6f4": "#f3efe6",  # --color-1 paper
    "#0e0e0e": "#0c0b09",  # --color-2 ink black (the card)
    "#d3261e": "#c4953a",  # --color-3 gold (the crest), ink on it reads 7:1
    "#dcdcd8": "#e4ddcd",  # --color-4 grey ground -> warm
    "#36c6cb": "#d9b45c",  # --color-5 light gold (the sign's letters)
    "#555553": "#4d473c",  # --color-7 secondary text
    "#ffffff": "#fffcf5",  # --color-6 paper white, warmed
    "#a3a39f": "#b9b09d",  # --color-8 muted on black
}.items():
    TOKENS = TOKENS.replace(old, new)

STYLE_PARTS = [
    FONTS, part("layers"), TOKENS, part("base"), part("system"), part("section:nav"), part("section:opening"),
    part("section:shades"), part("section:cut"), part("section:late"), part("section:prices"),
    part("section:contact"), part("section:footer"), part("motion"), part("scene:opening"), part("scene:shades"),
    part("scene:cut"), part("scene:late"),
]
SCRIPTS = [part("section-script:nav"), part("motion-kit"), part("scene-script:shades"), part("scene-script:late")]
GATE = part("motion-gate")

OUR_CSS = """/* Hallmark · v2.0.0 · theme: 8B Undertone (by request: the house rule is one unused free MIT 8B template per demo) · genre: editorial · shape: stage · job: book · posture: committed · nav: centred wordmark, section links left, phone, language and Book right, hides on scroll · footer: a mast, the ELITE wordmark under links and contact · hero: stage · signature: the shop's own room seen through the letters of ELITE, held on scroll */
/* Hallmark · waive 26b · no control on this page can be disabled: the page has links and a menu button, no form · the booking form was dropped, Booksy takes the bookings */
/* Hallmark · critique: one black-and-gold world from the shop's card; every picture is theirs; booking leads, the phone is one tap away on the first screen */
html, body { overflow-x: clip; }
html { -webkit-tap-highlight-color: transparent; }
a, button { touch-action: manipulation; }
.m-btn__label, .m-btn-2__label, .m-btn-3__label { -webkit-user-select: none; user-select: none; }
::selection { background: var(--color-5); color: var(--color-2); }
body { caret-color: var(--color-3); scrollbar-color: var(--color-3) var(--color-1); }
.m-btn, .m-btn-2, .m-btn-3 { transition: transform 140ms cubic-bezier(.2, .7, .2, 1); }
.m-btn:active, .m-btn-2:active, .m-btn-3:active { transform: scale(.97); }
@media (prefers-reduced-motion: reduce) { .m-btn:active, .m-btn-2:active, .m-btn-3:active { transform: none; } }
@media (prefers-reduced-motion: no-preference) {
  #nav .nav__menu { transition: opacity 200ms cubic-bezier(.2, .7, .2, 1), translate 200ms cubic-bezier(.2, .7, .2, 1); }
  @starting-style { #nav .nav__menu { opacity: 0; translate: 0 -12px; } }
}
#nav .nav__bar { padding-top: max(12px, env(safe-area-inset-top)); }
#nav:not([data-solid]) .nav__bar { background: var(--color-2); }
#nav .e-lang { min-height: 44px; display: inline-flex; align-items: center; }
#nav:not([data-solid]) .nav__bar, #nav:not([data-solid]) .nav__toggle { color: var(--color-6); }
#nav .nav__book { color: var(--color-2); }
#nav .nav__book::before { background: var(--color-5); }
#nav:not([data-solid]) .nav__bar .m-link-2:focus-visible, #nav:not([data-solid]) .nav__logo:focus-visible { outline-color: var(--color-6); }
#opening .opening__screen--2 { background: var(--color-2); }
#opening .opening__actions { gap: 16px 24px; }
#opening .e-call { color: var(--color-6); min-height: 44px; display: inline-flex; align-items: center; }
#opening .e-call:focus-visible { outline: 2px solid var(--color-5); outline-offset: 4px; }
#opening .e-status { color: var(--color-5); }
#opening .opening__tone .m-text { color: var(--color-6); }
#cut .cut__item blockquote { grid-column: 1 / 3; color: var(--color-2); }
#cut .cut__item .e-source { color: var(--color-7); }
#prices .prices__item { justify-content: flex-start; }
#opening .opening__statement .e-gold { color: var(--color-5); }
#opening .opening__close { grid-column: 8 / 13; margin: -15svh calc(-1 * var(--space-1)) -9svh 0; min-height: 100svh; background: var(--color-2); clip-path: polygon(1.46% 0%, 0.68% 4%, 2.93% 8%, 0.33% 12%, 2.41% 16%, 1.65% 20%, 0.26% 24%, 2.28% 28%, 0.17% 32%, 1.95% 36%, 0.31% 40%, 0.41% 44%, 1.91% 48%, 3.72% 52%, 0.56% 56%, 1.00% 60%, 2.82% 64%, 4.26% 68%, 2.60% 72%, 1.79% 76%, 4.39% 80%, 0.21% 84%, 3.86% 88%, 1.30% 92%, 0.65% 96%, 0.53% 100%, 100% 100%, 100% 0%); }
#opening .opening__close img { object-position: 50% 58%; }
#opening .e-proof { display: flex; flex-wrap: wrap; gap: 8px 24px; margin-top: 20px; color: var(--color-6); }
#opening .e-proof span { display: inline-flex; align-items: center; gap: 8px; }
#opening .e-proof svg { width: 16px; height: 16px; flex: none; fill: var(--color-5); }
#opening .e-status { margin-top: 12px; }
#contact { background: var(--color-1); color: var(--color-2); }
#contact .contact__rule { background: var(--color-5); color: var(--color-2); }
.m-btn-3::before { background: var(--color-5); }
.m-btn-3::after { background: var(--color-6); }
#contact .contact__photo img { object-position: 50% 52%; }
#contact .contact__hours div { border-bottom-color: color-mix(in srgb, var(--color-2) 35%, transparent); }
#contact .contact__book { grid-column: 7 / 13; display: grid; gap: 24px; align-content: start; justify-items: start; }
#contact .contact__book .m-link { min-height: 44px; display: inline-flex; align-items: center; }
#contact .contact__book .e-big { font-size: clamp(30px, 3.4vw, 54px); }
#contact .m-link:focus-visible, #contact .m-btn:focus-visible, #contact .m-btn-3:focus-visible { outline: 2px solid var(--color-2); }
#footer { padding-bottom: max(28px, env(safe-area-inset-bottom)); }
#footer .e-sample { flex-basis: 100%; color: var(--color-8); }
#footer .footer__base a, #footer .footer__nav a, #footer .footer__contact a { min-height: 44px; display: inline-flex; align-items: center; }
#footer .footer__nav ul { row-gap: 0; }
#footer .footer__contact { gap: 0; }
@media (hover: hover) { .m-btn:hover { color: var(--color-2); } }
@media (max-width: 900px) {
  #contact .contact__book { grid-column: 1; }
  #opening .opening__close { grid-column: 1; grid-row: auto; margin: 8px calc(-1 * var(--space-1)) 0; min-height: 0; height: 62svh; clip-path: polygon(0% 0.99%, 5% 2.61%, 10% 0.58%, 15% 1.86%, 20% 2.04%, 25% 1.19%, 30% 1.75%, 35% 0.20%, 40% 0.19%, 45% 0.66%, 50% 2.18%, 55% 1.37%, 60% 1.01%, 65% 1.87%, 70% 1.45%, 75% 0.96%, 80% 2.54%, 85% 2.24%, 90% 0.78%, 95% 1.84%, 100% 1.68%, 100% 100%, 0% 100%); }
}
"""

# ---------------------------------------------------------------- copy
L = {
    "en": {
        "lang": "en", "prefix": "", "other": "es/", "other_label": "Español", "other_short": "ES", "other_lang": "es",
        "title": "Elite Barbershop Doral | Barbershop at 7902 NW 36th St, Doral FL",
        "desc": "Fades, cut and beard, hot towel shaves and kids' cuts on NW 36th St in Doral. Book on Booksy or call (305) 639-8260. Open 7 days.",
        "skip": "Skip to content", "menu_open": "Open the menu", "menu_close": "Close the menu",
        "nav": [("#shades", "Cuts"), ("#cut", "Reviews"), ("#late", "The shop"), ("#prices", "Menu")],
        "book": "Book", "book_long": "Book on Booksy",
        "h1": "Exclusive, like your image", "h1_a": "Exclusive, like", "h1_b": "your image", "proof_g": "4.9 from 510 Google reviews", "proof_b": "5.0 from 883 on Booksy",
        "lede": "Fades, beards and kids' cuts on NW 36th Street in Doral.",
        "call": "Call " + PHONE_DISPLAY,
        "tones": [("Mon to Sat", "9 am to 8 pm"), ("Sunday", "10 am to 3 pm")],
        "sign_alt": "The gold Elite Barbershop sign on the Boykin Center building on NW 36th Street",
        "shades_title": "Pick your cut",
        "shades_intro": "Every barber here keeps a Booksy calendar with their own menu and prices. Choose the cut, then the chair.",
        "strips": [
            ("haircut.jpg", "A textured top with a taper, finished in the chair", "Cut", "Haircut", "Scissors, clippers, any style", "30% 40%"),
            ("fade.jpg", "A curly top over a high fade", "Cut", "Fade", "Blended clean", "50% 35%"),
            ("cut-beard.jpg", "A combed-back cut with a shaped beard", "Beard", "Cut and beard", "With hot and cold towel", "50% 50%"),
            ("hot-towel.jpg", "A barber working on a client under a hot towel", "Beard", "Hot towel", "Beard shave and clean-up", "50% 40%"),
            ("kids-cut.jpg", "A boy's taper cut, seen from the side", "Kids", "Kids' cut", "Child-friendly shop", "50% 30%"),
            ("design.jpg", "A line design cut into the side of a fade", "Extra", "Designs", "Lines cut in", "50% 50%"),
        ],
        "cut_line1": "Clean cut.", "cut_line2": "Sharp line.",
        "cut_alt": "A barber cutting a client's hair in the chair at Elite Barbershop",
        "cut_lede": "4.9 stars from 510 Google reviews. Here is what four of them say.",
        "source": "Google review",
        "reviews": [
            ("Daymara N.", "Always does a clean, sharp cut and takes his time to make sure everything looks right.", "en"),
            ("Gabriel L.", "I've been getting my haircut here for over a year now, and I'll definitely keep coming back.", "en"),
            ("Adrian R.", "Always consistent, precise, and the guy is super friendly.", "en"),
            ("Nathalie G.", "He truly has gifted hands!", "en"),
        ],
        "room_alt": "Inside the shop: a pool table, a Pac-Man cabinet, ring lights and the barber chairs",
        "late_lede": "Pool table, Pac-Man, ring lights.",
        "late_copy": "That's the room at 7902 NW 36th St, floor 1 of the Boykin Center, with every barber's calendar on Booksy.",
        "late_btn": "See open times",
        "menu_title": "Menu",
        "menu_note": "Prices are on Booksy, next to each barber, before you book.",
        "scissors_alt": "A barber at Elite Barbershop holding his scissors up to the camera",
        "groups": [
            ("Cuts", ["Men's haircut", "Kids' haircut", "Haircut and beard", "VIP: cut, beard, eyebrows, mask, mini facial", "House call"]),
            ("Beard", ["Cut and beard with hot towel", "Beard shave with hot towel", "Beard dye"]),
            ("Extras", ["Eyebrows", "Nose wax", "Relaxer", "Black mask, mini facial"]),
        ],
        "contact_title": "Book your chair",
        "contact_lede": "Pick the barber and the time on Booksy, day or night. Or call the shop while it's open.",
        "floor": "Floor 1, Boykin Center",
        "hours": [("Mon to Sat", "9 am to 8 pm"), ("Sunday", "10 am to 3 pm")],
        "directions": "Get directions",
        "rules": [
            ("Parking", "Parking lot with accessible spaces and a step-free entrance."),
            ("Paying", "Cards accepted, and there is Wi-Fi."),
            ("Kids", "Kids' haircuts are on the menu, and the shop is child-friendly."),
        ],
        "pool_alt": "The pool table in the middle of the shop, with barbers at work behind it",
        "barber_alt": "A barber in an Elite Barbershop shirt at the front desk",
        "footer_nav": [("#shades", "Cuts"), ("#cut", "Reviews"), ("#late", "The shop"), ("#prices", "Menu"), ("#contact", "Book")],
        "top": "Back to the top",
        "rights": "© 2026 Elite Barbershop Doral LLC. Design: ",
        "sample": "Sample site, built as a preview for the owners of Elite Barbershop Doral. Not their official website. Photos are the shop's own, from its Google and Booksy listings.",
        "status": {"open": "Open now, until {t}", "today": "Closed now. Opens today at {t}", "tomorrow": "Closed now. Opens tomorrow at {t}", "am": "am", "pm": "pm"},
    },
    "es": {
        "lang": "es", "prefix": "../", "other": "../", "other_label": "English", "other_short": "EN", "other_lang": "en",
        "title": "Elite Barbershop Doral | Barbería en Doral, 7902 NW 36th St",
        "desc": "Fades, corte y barba, toalla caliente y cortes de niño en Doral. Reserva en Booksy o llama al (305) 639-8260. Abierto los 7 días.",
        "skip": "Ir al contenido", "menu_open": "Abrir el menú", "menu_close": "Cerrar el menú",
        "nav": [("#shades", "Cortes"), ("#cut", "Reseñas"), ("#late", "El local"), ("#prices", "Menú")],
        "book": "Reservar", "book_long": "Reserva en Booksy",
        "h1": "Exclusivos como tu imagen", "h1_a": "Exclusivos como", "h1_b": "tu imagen", "proof_g": "4.9 en 510 reseñas de Google", "proof_b": "5.0 en 883 reseñas de Booksy",
        "lede": "Fades, barbas y cortes de niño en la NW 36th Street, Doral.",
        "call": "Llama al " + PHONE_DISPLAY,
        "tones": [("Lun a sáb", "9 am a 8 pm"), ("Domingo", "10 am a 3 pm")],
        "sign_alt": "El letrero dorado de Elite Barbershop en el edificio Boykin Center, en la NW 36th Street",
        "shades_title": "Escoge tu corte",
        "shades_intro": "Cada barbero tiene su calendario en Booksy, con su menú y sus precios. Escoge el corte y después la silla.",
        "strips": [
            ("haircut.jpg", "Corte con textura arriba y degradado, terminado en la silla", "Corte", "Corte", "Tijera, máquina, cualquier estilo", "30% 40%"),
            ("fade.jpg", "Pelo rizado arriba con un fade alto", "Corte", "Fade", "Bien degradado", "50% 35%"),
            ("cut-beard.jpg", "Corte peinado hacia atrás con la barba perfilada", "Barba", "Corte y barba", "Con toalla caliente y fría", "50% 50%"),
            ("hot-towel.jpg", "Un barbero atendiendo a un cliente con toalla caliente", "Barba", "Toalla caliente", "Afeitado y limpieza de barba", "50% 40%"),
            ("kids-cut.jpg", "El corte degradado de un niño, de perfil", "Niños", "Corte de niño", "Barbería para la familia", "50% 30%"),
            ("design.jpg", "Un diseño de líneas en el lado de un fade", "Extra", "Diseños", "Líneas a navaja", "50% 50%"),
        ],
        "cut_line1": "Corte limpio.", "cut_line2": "Línea fina.",
        "cut_alt": "Un barbero cortándole el pelo a un cliente en la silla de Elite Barbershop",
        "cut_lede": "4.9 estrellas en 510 reseñas de Google. Esto dicen cuatro de ellas.",
        "source": "Reseña de Google",
        "reviews": [
            ("Daymara N.", "Always does a clean, sharp cut and takes his time to make sure everything looks right.", "en"),
            ("Gabriel L.", "I've been getting my haircut here for over a year now, and I'll definitely keep coming back.", "en"),
            ("Adrian R.", "Profesional, rápido, y mi cabello nunca se ha visto mejor. Siempre es un placer cortarme el cabello aquí.", "es"),
            ("Nathalie G.", "He truly has gifted hands!", "en"),
        ],
        "room_alt": "Dentro de la barbería: mesa de billar, una máquina de Pac-Man, aros de luz y las sillas",
        "late_lede": "Billar, Pac-Man y aros de luz.",
        "late_copy": "Así es el local en el 7902 NW 36th St, primer piso del Boykin Center, con el calendario de cada barbero en Booksy.",
        "late_btn": "Ver horarios libres",
        "menu_title": "Menú",
        "menu_note": "Los precios están en Booksy, con cada barbero, antes de reservar.",
        "scissors_alt": "Un barbero de Elite Barbershop mostrando sus tijeras a la cámara",
        "groups": [
            ("Cortes", ["Corte de caballero", "Corte de niño", "Corte y barba", "VIP: corte, barba, cejas, mascarilla y mini facial", "Servicio a domicilio"]),
            ("Barba", ["Corte y barba con toalla caliente", "Afeitado de barba con toalla caliente", "Tinte de barba"]),
            ("Extras", ["Cejas", "Cera de nariz", "Alisado", "Mascarilla negra y mini facial"]),
        ],
        "contact_title": "Reserva tu silla",
        "contact_lede": "Escoge barbero y hora en Booksy, a cualquier hora. O llama a la barbería cuando esté abierta.",
        "floor": "Primer piso, Boykin Center",
        "hours": [("Lunes a sábado", "9 am a 8 pm"), ("Domingo", "10 am a 3 pm")],
        "directions": "Cómo llegar",
        "rules": [
            ("Parqueo", "Parqueo con espacios accesibles y entrada sin escalones."),
            ("Pago", "Aceptan tarjeta, y hay Wi-Fi."),
            ("Niños", "El corte de niño está en el menú, y la barbería es para toda la familia."),
        ],
        "pool_alt": "La mesa de billar en medio de la barbería, con los barberos trabajando detrás",
        "barber_alt": "Un barbero con la camiseta de Elite Barbershop en el mostrador",
        "footer_nav": [("#shades", "Cortes"), ("#cut", "Reseñas"), ("#late", "El local"), ("#prices", "Menú"), ("#contact", "Reservar")],
        "top": "Volver arriba",
        "rights": "© 2026 Elite Barbershop Doral LLC. Diseño: ",
        "sample": "Sitio de muestra, hecho como propuesta para los dueños de Elite Barbershop Doral. No es su página oficial. Las fotos son de la barbería, de sus perfiles en Google y Booksy.",
        "status": {"open": "Abierto ahora, hasta las {t}", "today": "Cerrado ahora. Abre hoy a las {t}", "tomorrow": "Cerrado ahora. Abre mañana a las {t}", "am": "am", "pm": "pm"},
    },
}

e = html.escape


def schema(c):
    data = {
        "@context": "https://schema.org",
        "@type": "BarberShop",
        "name": "Elite Barbershop Doral",
        "image": SITE_URL + "/share.jpg",
        "telephone": PHONE_TEL,
        "url": SITE_URL + ("/es/" if c["lang"] == "es" else "/"),
        "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": "Doral",
                    "addressRegion": "FL", "postalCode": "33166", "addressCountry": "US"},
        "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "20:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Sunday", "opens": "10:00", "closes": "15:00"},
        ],
        "sameAs": [BOOKSY, INSTAGRAM],
        "availableLanguage": ["en", "es"],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def page(c):
    p = c["prefix"]
    img = p + "assets/img/"
    robots = "" if PUBLISH else '<meta name="robots" content="noindex, nofollow">\n'
    canonical = ('<link rel="canonical" href="%s">\n' % (SITE_URL + ("/es/" if c["lang"] == "es" else "/"))) if PUBLISH else ""
    head = f"""<!doctype html>
{HEADER_COMMENT}
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(c['title'])}</title>
<meta name="description" content="{e(c['desc'])}">
{robots}{canonical}<meta name="generator" content="8B Templates">
<meta name="theme-color" content="#0c0b09">
<link rel="alternate" hreflang="en" href="{SITE_URL}/">
<link rel="alternate" hreflang="es" href="{SITE_URL}/es/">
<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(c['title'])}">
<meta property="og:description" content="{e(c['desc'])}">
<meta property="og:image" content="{SITE_URL}/share.jpg">
<meta property="og:locale" content="{'es_US' if c['lang'] == 'es' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D'http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg'%20viewBox%3D'0%200%2064%2064'%3E%3Crect%20width%3D'64'%20height%3D'64'%20rx%3D'14'%20fill%3D'%230c0b09'%2F%3E%3Ctext%20x%3D'32'%20y%3D'46'%20font-family%3D'Georgia%2Cserif'%20font-size%3D'40'%20font-weight%3D'700'%20text-anchor%3D'middle'%20fill%3D'%23d9b45c'%3EE%3C%2Ftext%3E%3C%2Fsvg%3E">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" href="https://fonts.gstatic.com/s/bricolagegrotesque/v9/3y9U6as8bTXq_nANBjzKo3IeZx8z6up5BeSl5jBNz_19PpZJMnuECpwUxJBOm_OJBCaaD30YfKfjZZoLvZvl-Molsg.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="https://fonts.gstatic.com/s/geist/v5/gyByhwUxId8gMEwcGFU.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{img}pool-hero.jpg" as="image" fetchpriority="high">
<style data-agency="elite">
{OUR_CSS}</style>
{chr(10).join(STYLE_PARTS)}
{GATE}
{schema(c)}
</head>"""

    navlinks = "\n".join(f'      <a class="m-link-2" href="{h}">{e(t)}</a>' for h, t in c["nav"])
    menulinks = "\n".join(f'      <a class="m-text-2" href="{h}">{e(t)}</a>' for h, t in c["nav"])
    tones = "\n".join(
        f'      <div class="opening__tone">\n        <dt class="m-badge-2">{e(a)}</dt>\n        <dd class="m-text">{e(b)}</dd>\n      </div>'
        for a, b in c["tones"])
    rot = ["-6.5deg", "-3.9deg", "-1.3deg", "1.3deg", "3.9deg", "6.5deg"]
    strips = []
    for i, (f, alt, tag, name, desc, pos) in enumerate(c["strips"]):
        badge = "m-badge" if i % 2 else "m-badge-2"
        strips.append(
            f'      <li class="shades__strip" style="--shades-li-shades-strip-rotate-from: {rot[i]}; --shades-li-shades-strip-zindex-from: {6 - i}; --shades-li-shades-strip-zindex-to: {6 - i}">\n'
            f'        <figure class="shades__photo"><img src="{img}{f}" width="600" height="800" alt="{e(alt)}" loading="lazy" style="object-position: {pos}"></figure>\n'
            f'        <span class="{badge} shades__tone">{e(tag)}</span>\n'
            f'        <h3 class="m-text-5 shades__name">{e(name)}</h3>\n'
            f'        <div class="shades__meta"><p class="m-text-3 shades__desc">{e(desc)}</p></div>\n'
            f'      </li>')
    reviews = "\n".join(
        f'      <li class="cut__item"><h3 class="m-text-5">{e(n)}</h3><p class="m-text-3 e-source">{e(c["source"])}</p>'
        f'<blockquote class="m-text" lang="{ql}"><p>“{e(q)}”</p></blockquote></li>'
        for n, q, ql in c["reviews"])
    groups = []
    for title, items in c["groups"]:
        lis = "\n".join(f'        <li class="prices__item"><span class="m-text">{e(i)}</span></li>' for i in items)
        band = {0: "cut", 1: "colour", 2: "light"}[len(groups)]
        groups.append(
            f'    <div class="prices__group">\n      <h3 class="m-text-5 prices__group-title">{e(title)}</h3>\n'
            f'      <span class="prices__band prices__band--{band}" aria-hidden="true"></span>\n'
            f'      <ul data-8b-items=":scope > .prices__item">\n{lis}\n      </ul>\n    </div>')
    hours = "\n".join(f'      <div><dt class="m-text-3">{e(a)}</dt><dd class="m-text">{e(b)}</dd></div>' for a, b in c["hours"])
    rules = []
    for i, (lab, txt) in enumerate(c["rules"]):
        r = ["-2deg", "1.5deg", "-1deg"][i]
        rules.append(f'    <li class="m-surface contact__rule" data-8b-motion="stamp" style="--stamp-rotate-to: {r}" data-8b-enter="90%"><p class="m-text-3">{e(lab)}</p><p class="m-text">{e(txt)}</p></li>')
    footnav = "\n".join(f'        <li><a class="m-link-2" href="{h}">{e(t)}</a></li>' for h, t in c["footer_nav"])
    sample = "" if PUBLISH else f'\n    <p class="m-text e-sample">{e(c["sample"])}</p>'
    st = c["status"]

    body = f"""
<body>
<header id="nav" class="nav" data-8b-section="navigation">
  <a class="m-link-2 nav__skip" href="#main">{e(c['skip'])}</a>
  <div class="nav__bar">
    <nav class="nav__links" aria-label="{'Secciones' if c['lang'] == 'es' else 'Sections'}">
{navlinks}
    </nav>
    <a class="m-text-2 nav__logo" href="#opening">Elite</a>
    <div class="nav__end">
      <a class="m-link-2 nav__tel" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      <a class="m-link-2 e-lang" href="{c['other']}" hreflang="{c['other_lang']}" lang="{c['other_lang']}"><span aria-hidden="true">{c['other_short']}</span><span class="visually-hidden">{c['other_label']}</span></a>
      <a class="m-btn nav__book" href="{BOOKSY}"><span class="m-btn__label">{e(c['book'])}</span></a>
      <button class="m-iconbtn nav__toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="{e(c['menu_open'])}"><span class="m-iconbtn__icon" aria-hidden="true"></span></button>
    </div>
  </div>
  <div class="nav__menu" id="menu" hidden>
    <div class="nav__menu-head">
      <a class="m-text-2 nav__logo" href="#opening">Elite</a>
      <button class="m-iconbtn nav__close" type="button" aria-label="{e(c['menu_close'])}"><span class="m-iconbtn__icon" aria-hidden="true"></span></button>
    </div>
    <nav class="nav__menu-links" aria-label="Menu">
{menulinks}
      <a class="m-text-2" href="{BOOKSY}">{e(c['book'])}</a>
    </nav>
    <div class="nav__menu-foot">
      <a class="m-link-2" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      <a class="m-link-2" href="{INSTAGRAM}">Instagram</a>
      <a class="m-link-2" href="{c['other']}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{c['other_label']}</a>
    </div>
  </div>
</header>
<main id="main">
<section id="opening" class="opening" data-8b-section="opening" aria-labelledby="opening-title">
  <div class="opening__screen opening__screen--2">
    <h1 class="m-text-2 opening__statement" id="opening-title">{e(c['h1_a'])} <span class="e-gold">{e(c['h1_b'])}</span></h1>
    <div class="opening__body">
    <p class="m-text opening__para">{e(c['lede'])}</p>
    <div class="opening__actions"><a class="m-btn-3" href="{BOOKSY}"><span class="m-btn-3__label">{e(c['book_long'])}</span></a><a class="m-text-5 m-link e-call" href="tel:{PHONE_TEL}">{e(c['call'])}</a></div>
    <p class="m-text-4 e-proof"><span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 .8l2.2 4.6 5 .7-3.6 3.5.9 5L8 12.2 3.5 14.6l.9-5L.8 6.1l5-.7z"/></svg>{e(c['proof_g'])}</span><span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 .8l2.2 4.6 5 .7-3.6 3.5.9 5L8 12.2 3.5 14.6l.9-5L.8 6.1l5-.7z"/></svg>{e(c['proof_b'])}</span></p>
    <p class="m-text-4 e-status" data-status hidden></p>
    </div>
    <figure class="opening__close">
      <img fetchpriority="high" src="{img}pool-hero.jpg" width="1126" height="2000" alt="{e(c['pool_alt'])}">
    </figure>
    <dl class="opening__tones">
{tones}
    </dl>
  </div>
</section>
<section id="shades" class="shades" data-8b-section="shades" aria-labelledby="shades-title">
  <div class="shades__stage">
    <div class="shades__head">
      <h2 class="m-text-2 shades__title" id="shades-title">{e(c['shades_title'])}</h2>
      <p class="m-text shades__intro">{e(c['shades_intro'])}</p>
    </div>
    <ul class="shades__row" data-8b-items=":scope > .shades__strip" data-8b-fixed="6">
{chr(10).join(strips)}
    </ul>
  </div>
</section>
<section id="cut" class="cut" data-8b-section="cut" aria-labelledby="cut-title">
  <div class="cut__stage">
    <div class="cut__half cut__half--top"><img src="{img}cutting.jpg" width="900" height="1200" alt="{e(c['cut_alt'])}" loading="lazy"></div>
    <div class="cut__half cut__half--bottom" aria-hidden="true"><img src="{img}cutting.jpg" width="900" height="1200" alt="" loading="lazy"></div>
    <h2 class="m-text-2 cut__title" id="cut-title"><span class="cut__line cut__line--1">{e(c['cut_line1'])}</span> <span class="cut__line cut__line--2">{e(c['cut_line2'])}</span></h2>
    <span class="cut__rule" aria-hidden="true"></span>
  </div>
  <div class="cut__body">
    <p class="m-text-4 cut__lede">{e(c['cut_lede'])}</p>
    <ul class="cut__list" data-8b-items=":scope > .cut__item">
{reviews}
    </ul>
  </div>
</section>
<section id="late" class="late" data-8b-section="late" aria-labelledby="late-title">
  <div class="late__track">
    <div class="late__stage">
      <figure class="late__photo"><img src="{img}room-1920.jpg" width="1920" height="1080" alt="{e(c['room_alt'])}" loading="lazy"></figure>
      <div class="late__mask"><h2 class="m-text-2 late__word" id="late-title" style="--len:5">Elite</h2></div>
    </div>
  </div>
  <div class="late__body">
    <p class="m-text-5 late__lede">{e(c['late_lede'])}</p>
    <div class="late__copy">
      <p class="m-text">{e(c['late_copy'])}</p>
      <a class="m-btn-3 late__btn" href="{BOOKSY}"><span class="m-btn-3__label">{e(c['late_btn'])}</span></a>
    </div>
  </div>
</section>
<section id="prices" class="prices" data-8b-section="prices" aria-labelledby="prices-title">
  <div class="prices__head">
    <h2 class="m-text-2 prices__title" id="prices-title">{e(c['menu_title'])}</h2>
    <p class="m-text prices__note">{e(c['menu_note'])}</p>
    <figure class="prices__photo" data-8b-motion="tint"><img src="{img}scissors.jpg" width="1000" height="562" alt="{e(c['scissors_alt'])}" loading="lazy" style="object-position: 62% 50%"></figure>
  </div>
  <div class="prices__chart">
{chr(10).join(groups)}
  </div>
</section>
<section id="contact" class="contact" data-8b-section="contact" aria-labelledby="contact-title">
  <div class="contact__intro">
    <h2 class="m-text-2 contact__title" id="contact-title">{e(c['contact_title'])}</h2>
    <p class="m-text-4 contact__lede">{e(c['contact_lede'])}</p>
    <address class="contact__details">
      <p class="m-text">{e(STREET)}<br>{e(c['floor'])}<br>{e(CITY)}</p>
      <p class="m-text"><a class="m-link" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></p>
      <p class="m-text"><a class="m-link" href="{INSTAGRAM}">@elite_barbershop_doral</a></p>
    </address>
    <dl class="contact__hours">
{hours}
    </dl>
  </div>
  <div class="contact__book">
    <a class="m-btn-3" href="{BOOKSY}"><span class="m-btn-3__label">{e(c['book_long'])}</span></a>
    <a class="m-link m-text-5 e-big" href="tel:{PHONE_TEL}">{e(c['call'])}</a>
    <a class="m-link m-text" href="{MAPS}">{e(c['directions'])}</a>
  </div>
  <ul class="contact__rules" data-8b-items=":scope > .contact__rule">
{chr(10).join(rules)}
  </ul>
  <figure class="contact__photo" data-8b-motion="tear"><img src="{img}sign.jpg" width="1000" height="1287" alt="{e(c['sign_alt'])}" loading="lazy"></figure>
</section>
</main>
<footer id="footer" class="footer" data-8b-section="footer">
  <div class="footer__top">
    <figure class="footer__photo" data-8b-motion="tint"><img src="{img}barber.jpg" width="700" height="933" alt="{e(c['barber_alt'])}" loading="lazy"></figure>
    <nav class="footer__nav" aria-label="Footer">
      <ul>
{footnav}
        <li><a class="m-link-2" href="{c['other']}" hreflang="{c['other_lang']}" lang="{c['other_lang']}">{c['other_label']}</a></li>
      </ul>
    </nav>
    <address class="footer__contact">
      <p class="m-text">{e(STREET)}, {e(CITY)}</p>
      <a class="m-link-2" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
      <a class="m-link-2" href="{INSTAGRAM}">Instagram</a>
      <a class="m-link-2" href="{BOOKSY}">Booksy</a>
    </address>
  </div>
  <p class="m-text-2 footer__mark" aria-hidden="true" style="--len:5">Elite</p>
  <div class="footer__base">
    <p class="m-text-3">{e(c['rights'])}<a href="https://8b.com/" style="color:inherit" data-8b-credit>8B</a></p>
    <a class="m-link-2" href="#opening">{e(c['top'])}</a>{sample}
  </div>
</footer>
{chr(10).join(SCRIPTS)}
<script data-agency="status">
(() => {{
  const el = document.querySelector('[data-status]');
  if (!el) return;
  const hours = {{0: [10, 15], 1: [9, 20], 2: [9, 20], 3: [9, 20], 4: [9, 20], 5: [9, 20], 6: [9, 20]}};
  const words = {json.dumps(st, ensure_ascii=False)};
  const fmt = h => (h % 12 || 12) + ' ' + (h < 12 ? words.am : words.pm);
  const parts = Object.fromEntries(new Intl.DateTimeFormat('en-US', {{ timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }}).formatToParts(new Date()).map(p => [p.type, p.value]));
  const day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(parts.weekday);
  const now = +parts.hour + parts.minute / 60;
  const [open, close] = hours[day];
  let text;
  if (now >= open && now < close) text = words.open.replace('{{t}}', fmt(close));
  else if (now < open) text = words.today.replace('{{t}}', fmt(open));
  else text = words.tomorrow.replace('{{t}}', fmt(hours[(day + 1) % 7][0]));
  el.textContent = text;
  el.hidden = false;
}})();
</script>
</body>
</html>
"""
    return head + body


def main():
    (OUT / "es").mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(page(L["en"]), encoding="utf-8")
    (OUT / "es" / "index.html").write_text(page(L["es"]), encoding="utf-8")
    lic = TEMPLATE.parent / "LICENSE"
    (OUT / "LICENSE-8B.txt").write_text(lic.read_text(encoding="utf-8"), encoding="utf-8")
    if PUBLISH:
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
        (OUT / "sitemap.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            f"<url><loc>{SITE_URL}/</loc></url>\n<url><loc>{SITE_URL}/es/</loc></url>\n</urlset>\n")
    else:
        (OUT / "robots.txt").write_text("User-agent: *\nDisallow: /\n")
        (OUT / "_headers").write_text("/*\n  X-Robots-Tag: noindex, nofollow\n")
    print("built", OUT / "index.html", OUT / "es" / "index.html")


if __name__ == "__main__":
    main()
