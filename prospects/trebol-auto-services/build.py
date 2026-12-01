"""Builds demo/index.html (English) and demo/es/index.html (Spanish) from the 8B "Ohmstead" template.

Source: template-ohmstead/index.html, MIT, by 8B (https://8b.com/templates/ohmstead/). A different template from every
other demo in this repo (Pineiro uses Ferrule): our rule is one design per business. Its CSS, motion kit and scroll
scenes are kept; this script swaps the content section by section, following template-ohmstead/AGENTS.md (keep ids,
data-8b-* attributes and class names; six rooms with one photo each; --len on the footer wordmark).

The opening's photo stage (.op-stage, .op-sheet, .op-hero, .op-photo) is styled in the template's CSS but not in its
markup; we add that markup so the first screen shows Trebol's real shopfront.

Every fact comes from Trebol's Google listing, the signs in its shopfront photo, or public Google reviews (README.md).
Removed because Trebol has no real material for them (never invent facts): prices and team.

Run:  python3 prospects/trebol-auto-services/build.py
"""
import json
import re
import urllib.parse
from pathlib import Path

HERE = Path(__file__).parent
SRC = (HERE / "template-ohmstead" / "index.html").read_text(encoding="utf-8")
PHONE, TEL = "(305) 825-8144", "tel:+13058258144"
ADDR1, ADDR2 = "1710 W 41st St, Bay 1 &amp; 2", "Hialeah, FL 33012"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Trebol+Auto+Services+1710+W+41st+St+Hialeah+FL+33012"
NAME = "Trebol Auto Services"

# Launch switches. Leave SITE_URL empty and PUBLISH False while this is a private demo.
SITE_URL = ""
PUBLISH = False

ARROW = '<svg class="m-btn__arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 4l4 4-4 4"/></svg>'
# their logo, redrawn as a vector from the shop sign: a green disc with a white four-leaf clover (heart-shaped
# leaves on the diagonals, thin gaps between them) and a stem curving out below the bottom leaves.
_HEART = "M50 47 C45 42 31 35 31 25 C31 17 37 12 43 12 C46.5 12 48.8 14 50 16.5 C51.2 14 53.5 12 57 12 C63 12 69 17 69 25 C69 35 55 42 50 47 Z"
_CLOVER_INNER = ('<circle cx="50" cy="50" r="49" fill="#1f8a5a"/><g fill="#ffffff">'
                 '<path d="M48.8 50 C51 61 51.2 73 47.4 86 L51.6 86.6 C55 73 54.4 61 51.8 50 Z"/>'
                 '<g transform="translate(50 45) scale(.84) translate(-50 -50)">'
                 + "".join(f'<path d="{_HEART}" transform="rotate({a} 50 50)"/>' for a in (-45, 45, 135, 225)) + "</g></g>")
# the green car-roof swoosh from their sign: hugs the clover on the left, runs low over "TR" (the hood), rises over
# "EB" (windshield and roof) and comes down past the "L" to a point. Traced from the shopfront photo, in logo pixels.
SWOOSH = ('<svg class="nav__swoosh" viewBox="0 0 200 55" aria-hidden="true">'
          '<path d="M-2 41 C-10 37 -11 25 -6 20 C-1 15 10 13 22 12.4 C40 11.6 52 11.5 60 9 C68 6.5 76 2.5 88 1.6 '
          'C100 0.8 112 1 124 3 C140 5.6 160 10 178 15 C184 16.7 189 18.5 193 20" fill="none" stroke="#1f8a5a" '
          'stroke-width="4.4" stroke-linecap="round"/></svg>')
CLOVER = f'<svg class="nav__mark" viewBox="0 0 100 100" aria-hidden="true">{_CLOVER_INNER}</svg>'
FAVICON = "data:image/svg+xml," + urllib.parse.quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'>{_CLOVER_INNER}</svg>".replace('"', "'"), safe="")

T = {
  "en": dict(
    lang="en", root="", other="es/", other_lang="es", other_label="Español",
    title="Trebol Auto Services — Certified auto repair in Hialeah, FL",
    desc="TechNet Professional auto repair shop in Hialeah, in business since 1993: repairs, oil changes, new and used tires, flat repair and a free tire pressure light check at 1710 W 41st St. Rated 5.0 on Google. Call (305) 825-8144.",
    nav=[("#rooms", "Services"), ("#charge", "Free tire check"), ("#reviews", "Reviews"), ("#contact", "Hours")],
    menu="Menu", close="Close", skip="Skip to content", call="Call the shop", top="Trebol Auto Services, back to the top",
    h1="Certified auto repair in Hialeah, since 1993",
    aside="A TechNet Professional shop with an AATI certified technician on West 41st Street. Rated 5.0 on Google.",
    hero_alt="The Trebol Auto Service shopfront: blue walls, the green clover sign and the TechNet Automotive Service sign over the doors",
    ground_alt="A car raised on a lift in a Trebol bay",
    h2="From the call to the drive home",
    note="Every job goes the same way, whether it's an oil change or a noise nobody else could find.",
    see="See what we fix",
    steps=[("You call", f"Call {PHONE} with the year, the model and what the car is doing. Appointments are recommended."),
           ("You drive in", "Bay 1 &amp; 2 at 1710 W 41st St, Monday to Saturday, 9 am to 4 pm. There's a waiting room."),
           ("We explain, then fix", "Customers say Sonny explains every step and every price. Then the work is done in the bay.")],
    rooms_title="What we fix",
    rooms_lead="Two bays and a certified technician on West 41st Street. Call for a price on any of these.",
    rooms=[("Repairs", "When the car makes a noise, pulls or won't start right, bring it in. Every step and every price explained.", "shop/at-the-wheel", "A Trebol mechanic working at the rear wheel of a car on the lift", "Certified technician"),
           ("Oil changes", "Monday to Saturday. Appointments are recommended, so call ahead.", "shop/bays", "Two blue lifts and a tool cabinet in the Trebol bays", "Two bays"),
           ("Tire pressure light", "The horseshoe light with an exclamation mark. We check it for free on most vehicles.", "shop/dashboard", "The gauges and steering wheel of a car, seen from the driver's seat", "Free check"),
           ("Tires", "New and used tires from most major brands. Call and ask about your size.", "shop/wheel", "A front wheel and tire in the shop, the hood open above it", "New and used"),
           ("Flats", "A nail or a slow leak? Bring it in: we repair flats.", "shop/rear", "The back of a car parked in the shop between the lifts", "We repair flats"),
           ("Diagnostics", "A warning light or a problem you can't pin down: diagnostics is one of the shop's listed services.", "shop/bay-rear", "A car in the Trebol bay between the blue lift columns", "Diagnostics")],
    tidy_title="A spotless shop with a waiting room",
    tidy_tab="Bay 1 &amp; 2, West 41st St",
    tidy_wide_alt="A car on the lift in a clean Trebol bay",
    tidy_small_alt="The driver's side of a car being worked on in the shop",
    tidy=[("Clean, say the reviews", "“This shop is spotless clean,” wrote one driver. Cleanliness is one of the topics in its Google reviews."),
          ("Wait inside", "There's a waiting room and a restroom, so you're not standing in the lot."),
          ("Easy to get in", "Wheelchair-accessible entrance and parking, and you can pay by card or tap your phone.")],
    ch_title="Tire pressure light on? We'll check it for free",
    ch_p="It's on the banner out front. That light means a tire is low or a sensor needs looking at. Drive in and we check it at no charge.",
    ch_list=["Available on most vehicles", "Ask us for the details when you call", "Flats repaired the same visit", "New and used tires if you need one"],
    ch_btn="Call for the free check", ch_tab=("Tire pressure light check", "Free", "on most vehicles"),
    ch_alt="The Trebol shopfront with its banner: TPMS light on? We'll check it for free",
    ll_title="Why drivers keep coming back",
    ll_p="Owner Sonny Trujillo runs the shop. Here is what customers find when they come in.",
    ll_btn="Call the shop",
    ll_rows=["TechNet Professional shop", "AATI certified technician", "In business since 1993", "Every step and price explained", "Rated 5.0 on Google"],
    ll_due="Check", ll_done="Yes", ll_label="What you get at Trebol",
    faq_title="Questions drivers ask",
    faq_lead=f"Something else? Call <a class=\"m-link\" href=\"{TEL}\">{PHONE}</a>.",
    faq=[("Do I need an appointment?", "Appointments are recommended, so the bay is ready when you arrive. Call and ask for a time."),
         ("What are your hours?", "Monday to Saturday, 9 am to 4 pm. Closed Sunday."),
         ("Is the tire pressure light check really free?", "Yes, on most vehicles. That's the shop's own offer, on the banner out front. Ask for the details when you call."),
         ("Do you sell used tires?", "Yes. New and used, from most major brands. We also repair flats."),
         ("Do you work on imports?", "Yes. Import repair is listed on the shop's TechNet profile, along with general repair, diagnostics and tires."),
         ("How can I pay?", "Credit and debit cards, and tap to pay with your phone."),
         ("Is there somewhere to wait?", "Yes, there's a waiting room and a restroom. The entrance and parking are wheelchair accessible.")],
    night_title="Light on the dash?",
    night_p="Check engine, tire pressure or a noise you can't place: call the shop and tell us what you see.",
    night_small="Monday to Saturday, 9 am to 4 pm",
    rv_title="What drivers say on Google",
    rv_lead="From public Google reviews, kept short and unedited.",
    reviews=[("Sonny and his team took care of my daughters car. We were treated with honesty and genuine care.", "Luis Q. · Google", "en"),
             ("He explains you every step, every price.", "Google review", "en"),
             ("This shop is spotless clean, has a waiting room and Sonny (the mechanic) is the most conscious and automobile-knowledgable that I have ever met.", "Richard M. · Google", "en"),
             ("Very good, honest mechanic and a lot of clear information!", "Alexis R. · Google", "en"),
             ("Where my personal car and work’s fleet get repaired.", "Pedro P. · Google", "en"),
             ("Felicidades excellente servicio.", "Ricardo M. · Google", "es"),
             ("Very knowledgeable mechanic with extremely high customer service quality", "Google review", "en"),
             ("Clean place, pleasent,reasonable price.", "Google review", "en")],
    ct_title="Tell us what the car is doing",
    ct_p="Can't call right now, or the shop is closed? Leave your number and the shop calls you back during business hours.",
    ct_alt="The Trebol Auto Service shopfront on West 41st Street",
    f_name="Name", f_phone="Phone", f_car="Year, make and model", f_job="What do you need",
    jobs=["A repair", "Oil change", "Tire pressure light check", "Tires or a flat", "Something else"],
    f_msg="What is the car doing?", f_send="Ask for a call back",
    f_done="Thanks. The shop will call you back.", f_fail=f"It didn't send. Please call {PHONE}.",
    ct_h3="Call or drive in", hours="Monday to Saturday, 9 am to 4 pm. Closed Sunday.", directions="Get directions",
    pay="Cards and tap to pay accepted.",
    ft_lead="Certified auto repair on West 41st Street in Hialeah, Florida. In business since 1993.",
    ft_note="Sample site prepared for Trebol Auto Services, not the official website. Photos from the shop's Google listing",
    credits="credits",
    status=dict(open="Open now, until {t}.", opens_today="Closed now, opens today at {t}.", opens="Closed now, opens {d} at {t}.", tomorrow="tomorrow",
                days=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]),
  ),
  "es": dict(
    lang="es", root="../", other="../", other_lang="en", other_label="English",
    title="Trebol Auto Services — Taller mecánico certificado en Hialeah, FL",
    desc="Taller TechNet Professional en Hialeah, abierto desde 1993: mecánica, cambio de aceite, gomas nuevas y usadas, ponches y revisión gratis de la luz de presión de las gomas en 1710 W 41st St. 5.0 en Google. Llame al (305) 825-8144.",
    nav=[("#rooms", "Servicios"), ("#charge", "Revisión gratis"), ("#reviews", "Reseñas"), ("#contact", "Horario")],
    menu="Menú", close="Cerrar", skip="Ir al contenido", call="Llamar al taller", top="Trebol Auto Services, volver arriba",
    h1="Taller mecánico certificado en Hialeah, desde 1993",
    aside="Taller TechNet Professional con técnico certificado AATI en la calle 41 oeste. 5.0 en Google.",
    hero_alt="La fachada de Trebol Auto Service: paredes azules, el letrero verde del trébol y el letrero de TechNet sobre las puertas",
    ground_alt="Un carro levantado en un elevador en una bahía de Trebol",
    h2="De la llamada a cuando se va manejando",
    note="Todo trabajo va igual, sea un cambio de aceite o un ruido que nadie más encontró.",
    see="Ver lo que arreglamos",
    steps=[("Usted llama", f"Llame al {PHONE} con el año, el modelo y qué le pasa al carro. Se recomienda hacer cita."),
           ("Usted viene", "Bahía 1 y 2 en 1710 W 41st St, de lunes a sábado, de 9 am a 4 pm. Hay sala de espera."),
           ("Le explicamos y lo arreglamos", "Los clientes dicen que Sonny explica cada paso y cada precio. Luego se hace el trabajo en la bahía.")],
    rooms_title="Lo que arreglamos",
    rooms_lead="Dos bahías y un técnico certificado en la calle 41 oeste. Llame para el precio.",
    rooms=[("Mecánica", "Si el carro hace un ruido, se va de lado o no arranca bien, tráigalo. Le explicamos cada paso y cada precio.", "shop/at-the-wheel", "Un mecánico de Trebol trabajando en la rueda trasera de un carro en el elevador", "Técnico certificado"),
           ("Aceite", "De lunes a sábado. Se recomienda hacer cita, así que llame antes.", "shop/bays", "Dos elevadores azules y un gabinete de herramientas en las bahías de Trebol", "Dos bahías"),
           ("Luz de las gomas", "La luz en forma de herradura con un signo de exclamación. Se la revisamos gratis en la mayoría de los carros.", "shop/dashboard", "El tablero y el timón de un carro, vistos desde el asiento del chofer", "Revisión gratis"),
           ("Gomas", "Gomas nuevas y usadas de las marcas principales. Llame y pregunte por su medida.", "shop/wheel", "Una rueda delantera y su goma en el taller, con el capó abierto", "Nuevas y usadas"),
           ("Ponches", "¿Un clavo o una goma que se baja? Tráigala: arreglamos ponches.", "shop/rear", "La parte de atrás de un carro en el taller, entre los elevadores", "Arreglamos ponches"),
           ("Diagnóstico", "Una luz en el tablero o una falla que no se encuentra: el diagnóstico es uno de los servicios del taller.", "shop/bay-rear", "Un carro en la bahía de Trebol entre las columnas azules del elevador", "Diagnóstico")],
    tidy_title="Un taller impecable, con sala de espera",
    tidy_tab="Bahía 1 y 2, calle 41 oeste",
    tidy_wide_alt="Un carro en el elevador en una bahía limpia de Trebol",
    tidy_small_alt="El lado del chofer de un carro en reparación en el taller",
    tidy=[("Limpio, dicen las reseñas", "“This shop is spotless clean”, escribió un cliente. La limpieza es uno de los temas de sus reseñas en Google."),
          ("Espere adentro", "Hay sala de espera y baño, así que no tiene que esperar en el parqueo."),
          ("Fácil de llegar", "Entrada y parqueo accesibles para silla de ruedas, y puede pagar con tarjeta o con el teléfono.")],
    ch_title="¿Luz de presión de las gomas? Se la revisamos gratis",
    ch_p="Lo dice el letrero de afuera. Esa luz quiere decir que una goma está baja o que hay que revisar un sensor. Venga y se la revisamos sin costo.",
    ch_list=["En la mayoría de los carros", "Pregunte los detalles cuando llame", "Ponches arreglados en la misma visita", "Gomas nuevas y usadas si le hace falta una"],
    ch_btn="Llamar para la revisión gratis", ch_tab=("Revisión de la luz de las gomas", "Gratis", "en la mayoría de los carros"),
    ch_alt="La fachada de Trebol con su letrero: TPMS light on? We'll check it for free",
    ll_title="Por qué los clientes vuelven",
    ll_p="El dueño, Sonny Trujillo, está al frente del taller. Esto es lo que encuentran los clientes.",
    ll_btn="Llamar al taller",
    ll_rows=["Taller TechNet Professional", "Técnico certificado AATI", "Abierto desde 1993", "Le explican cada paso y cada precio", "5.0 en Google"],
    ll_due="Ver", ll_done="Sí", ll_label="Lo que tiene en Trebol",
    faq_title="Lo que preguntan los clientes",
    faq_lead=f"¿Otra pregunta? Llame al <a class=\"m-link\" href=\"{TEL}\">{PHONE}</a>.",
    faq=[("¿Necesito cita?", "Se recomienda hacer cita, para que la bahía esté lista cuando llegue. Llame y pida una hora."),
         ("¿Cuál es el horario?", "De lunes a sábado, de 9 am a 4 pm. Domingo cerrado."),
         ("¿De verdad es gratis revisar la luz de las gomas?", "Sí, en la mayoría de los carros. Es la oferta del taller, en el letrero de afuera. Pregunte los detalles cuando llame."),
         ("¿Venden gomas usadas?", "Sí. Nuevas y usadas, de las marcas principales. También arreglamos ponches."),
         ("¿Trabajan carros importados?", "Sí. La reparación de importados aparece en el perfil TechNet del taller, junto con mecánica general, diagnóstico y gomas."),
         ("¿Cómo puedo pagar?", "Tarjetas de crédito y débito, y pago con el teléfono."),
         ("¿Hay dónde esperar?", "Sí, hay sala de espera y baño. La entrada y el parqueo son accesibles para silla de ruedas.")],
    night_title="¿Una luz en el tablero?",
    night_p="Check engine, la luz de las gomas o un ruido que no sabe de dónde viene: llame al taller y díganos qué ve.",
    night_small="De lunes a sábado, de 9 am a 4 pm",
    rv_title="Lo que dicen en Google",
    rv_lead="De reseñas públicas de Google, cortas y sin editar, en su idioma original.",
    reviews=None,
    ct_title="Cuéntenos qué le pasa al carro",
    ct_p="¿No puede llamar ahora, o el taller está cerrado? Deje su número y el taller le llama en horario de trabajo.",
    ct_alt="La fachada de Trebol Auto Service en la calle 41 oeste",
    f_name="Nombre", f_phone="Teléfono", f_car="Año, marca y modelo", f_job="Qué necesita",
    jobs=["Una reparación", "Cambio de aceite", "Revisión de la luz de las gomas", "Gomas o un ponche", "Otra cosa"],
    f_msg="¿Qué le pasa al carro?", f_send="Pedir que me llamen",
    f_done="Gracias. El taller le va a llamar.", f_fail=f"No se pudo enviar. Por favor, llame al {PHONE}.",
    ct_h3="Llame o venga", hours="De lunes a sábado, de 9 am a 4 pm. Domingo cerrado.", directions="Cómo llegar",
    pay="Aceptamos tarjetas y pago con el teléfono.",
    ft_lead="Taller mecánico certificado en la calle 41 oeste de Hialeah, Florida. Abierto desde 1993.",
    ft_note="Sitio de muestra preparado para Trebol Auto Services, no es el sitio oficial. Fotos del perfil de Google del taller",
    credits="créditos",
    status=dict(open="Abierto ahora, hasta las {t}.", opens_today="Cerrado ahora, abre hoy a las {t}.", opens="Cerrado ahora, abre {d} a las {t}.", tomorrow="mañana",
                days=["el domingo", "el lunes", "el martes", "el miércoles", "el jueves", "el viernes", "el sábado"]),
  ),
}
T["es"]["reviews"] = [T["en"]["reviews"][5]] + T["en"]["reviews"][:5] + T["en"]["reviews"][6:]


def schema(t):
    es = t["lang"] == "es"
    services = (["Mecánica general", "Cambio de aceite", "Gomas nuevas y usadas", "Arreglo de ponches", "Revisión de la luz TPMS"] if es
                else ["Auto repair", "Oil changes", "New and used tires", "Flat tire repair", "TPMS light check"])
    data = {
        "@context": "https://schema.org", "@type": "AutoRepair", "name": NAME, "alternateName": "Trebol Auto Service Inc",
        "description": t["desc"], "telephone": "+1-305-825-8144",
        "address": {"@type": "PostalAddress", "streetAddress": "1710 W 41st St, Bay 1 & 2", "addressLocality": "Hialeah",
                    "addressRegion": "FL", "postalCode": "33012", "addressCountry": "US"},
        "areaServed": {"@type": "City", "name": "Hialeah"}, "foundingDate": "1993", "legalName": "Trebol Auto Service, Inc.", "knowsLanguage": ["es", "en"],
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "16:00"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servicios" if es else "Services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in services]},
        "inLanguage": "es" if es else "en", "paymentAccepted": "Credit card, debit card, NFC mobile payments",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                           ("Wheelchair-accessible entrance", "Wheelchair-accessible parking lot", "Restroom", "Waiting room")],
    }
    if SITE_URL:
        data.update(url=SITE_URL + ("/es/" if es else "/"), image=SITE_URL + "/share.jpg")
        data["@id"] = SITE_URL + "/#business"
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def img(r, name, alt, w, h, extra='loading="lazy"', cls="", sizes="(max-width: 760px) 100vw, 60vw"):
    src = f"{r}assets/img/{name}"
    c = f' class="{cls}"' if cls else ""
    big = f", {src}-1920.jpg 1920w" if (HERE / "demo" / "assets" / "img" / f"{name}-1920.jpg").exists() else ""
    return (f'<img{c} src="{src}.jpg" srcset="{src}-640.jpg 640w, {src}-960.jpg 960w, {src}.jpg 1280w{big}" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {extra}>')


def replace_block(html, start_pat, end_tag, new):
    m = re.search(start_pat, html)
    assert m, start_pat
    end = html.index(end_tag, m.start()) + len(end_tag)
    return html[:m.start()] + new + html[end:]


def drop(html, pat):
    new, n = re.subn(pat, "", html, flags=re.S)
    assert n, pat
    return new


def page(t):
    r, h = t["root"], SRC
    es = t["lang"] == "es"
    # head
    h = h.replace('<html lang="en">', f'<html lang="{t["lang"]}">')
    h = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + t["desc"], h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t["title"], h)
    h = h.replace('<meta property="og:image" content="https://your-domain.example/preview.png" data-8b-placeholder="og-image">',
                  f'<meta property="og:image" content="{(SITE_URL + "/") if SITE_URL else r}share.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">')
    h = re.sub(r'<link rel="icon" href="[^"]*" data-8b-placeholder="favicon">', f'<link rel="icon" href="{FAVICON}">', h)
    head = ['<meta name="generator" content="8B Templates">']
    if not PUBLISH:
        head.append('<meta name="robots" content="noindex, nofollow">')
    if SITE_URL:
        here = SITE_URL + ("/es/" if es else "/")
        head += [f'<link rel="canonical" href="{here}">', f'<link rel="alternate" hreflang="en" href="{SITE_URL}/">',
                 f'<link rel="alternate" hreflang="es" href="{SITE_URL}/es/">', f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">',
                 f'<meta property="og:url" content="{here}">']
    else:
        head.append(f'<link rel="alternate" hreflang="{t["other_lang"]}" href="{t["other"]}">')
    head.append('<meta name="theme-color" content="#0f2a1c">')
    head.append(f'<meta property="og:locale" content="{"es_US" if es else "en_US"}">')
    head.append(schema(t))
    cov = f"{r}assets/img/shop/shopfront"
    head.append(f'<link rel="preload" as="image" href="{cov}.jpg" imagesrcset="{cov}-640.jpg 640w, {cov}-960.jpg 960w, {cov}.jpg 1280w, {cov}-1920.jpg 1920w" imagesizes="(max-width: 760px) 130vw, 84vw" fetchpriority="high">')
    h = h.replace('<meta name="generator" content="8B Templates">', "\n".join(head))

    # navigation
    links = "".join(f'<li><a class="m-link" href="{a}">{b}</a></li>' for a, b in t["nav"])
    links += f'<li><a class="m-link" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a></li>'
    mlinks = "".join(f'<li><a class="m-text-3" href="{a}">{b}</a></li>' for a, b in t["nav"])
    mlinks += f'<li><a class="m-text-3" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a></li>'
    h = replace_block(h, r'<header id="navigation"', "</header>", f'''<a class="skip-link" href="#opening">{t['skip']}</a>
<header id="navigation" data-8b-section="navigation">
  <div class="nav__bar">
    <a class="nav__logo" href="#opening" aria-label="{t['top']}">
      {SWOOSH}{CLOVER}
      <span class="nav__word">Trebol<small class="nav__sub">Auto Service Inc</small></span>
    </a>
    <nav class="nav__links" aria-label="Main">
      <ul>{links}</ul>
    </nav>
    <div class="nav__end">
      <a class="m-link" href="{TEL}">{PHONE}</a>
      <a class="m-btn-2" href="{TEL}"><span class="m-btn-2__label">{t['call']}</span></a>
    </div>
    <button class="m-icon-btn nav__menu" type="button" aria-expanded="false" aria-controls="menu"><span class="m-icon-btn__label">{t['menu']}</span><span class="m-icon-btn__lines" aria-hidden="true"></span></button>
  </div>
  <div class="menu" id="menu" hidden>
    <div class="menu__top">
      <span class="m-text-4">{NAME}</span>
      <button class="m-icon-btn menu__close" type="button" aria-expanded="true" aria-controls="menu"><span class="m-icon-btn__label">{t['close']}</span><span class="m-icon-btn__lines" aria-hidden="true"></span></button>
    </div>
    <nav aria-label="{t['menu']}">
      <ul class="menu__links">{mlinks}</ul>
    </nav>
    <div class="menu__end">
      <a class="m-btn" href="{TEL}"><span class="m-btn__label">{t['call']}</span>{ARROW}</a>
      <a class="m-link" href="{MAPS}">{ADDR1}, {ADDR2}</a>
    </div>
  </div>
</header>''')

    # opening: photo stage (shopfront) + the template's blue sheet with the three steps
    steps = "\n".join(f'''        <li class="op-step m-rule">
          <span class="op-step__no m-text-5" aria-hidden="true"></span>
          <h3 class="m-text-4">{a}</h3>
          <p class="m-text">{b}</p>
        </li>''' for a, b in t["steps"])
    h = replace_block(h, r'<section id="opening"', "</section>", f'''<section id="opening" data-8b-section="opening" aria-labelledby="opening-title">
  <div class="op-stage">
    <div class="op-ground"><div class="op-ground__drift">{img(r, "shop/lift", t['ground_alt'], 1600, 1200, 'loading="eager" aria-hidden="true"', sizes="(max-width: 760px) 260vw, 110vw").replace(f'alt="{t["ground_alt"]}"', 'alt=""')}</div></div>
    <div class="op-sheet m-surface">
      <div class="op-hero">
        <div class="op-title-wrap"><h1 class="m-text-2 op-title" id="opening-title">{t['h1']}</h1></div>
        <div class="op-aside-wrap"><div class="op-aside">
          <p class="m-text-6"><b data-open-now></b> {t['aside']}</p>
          <a class="m-link" href="{MAPS}">{ADDR1}, {ADDR2}</a>
        </div></div>
      </div>
      <figure class="m-notch op-photo">
        {img(r, "shop/shopfront", t['hero_alt'], 1600, 1200, 'fetchpriority="high"', sizes="(max-width: 760px) 130vw, 84vw")}
        <div class="m-notch__tab"><a class="m-btn" href="{TEL}"><span class="m-btn__label">{PHONE}</span>{ARROW}</a></div>
      </figure>
    </div>
  </div>
  <div class="op-second">
    <div class="op-second__sheet m-surface-2">
      <div class="op-second__head">
        <h2 class="m-text-2 op-second__title">{t['h2']}</h2>
        <div class="op-second__note m-rule">
          <p class="m-text">{t['note']}</p>
          <div class="op-second__cta"><a class="m-btn-2" href="{TEL}"><span class="m-btn-2__label">{t['call']}</span></a><a class="m-link" href="#rooms">{t['see']}</a></div>
        </div>
      </div>
      <ol class="op-steps" data-8b-items=":scope > li">
{steps}
      </ol>
    </div>
  </div>
</section>''')

    # rooms -> six services, one photo each, same order
    rows = "\n".join(f'''        <li class="rooms__row">
          <h3 class="m-text-3 rooms__name">{n}</h3>
          <p class="m-text-6">{p}</p>
        </li>''' for n, p, *_ in t["rooms"])
    figs = "\n".join(f'''        <figure class="m-notch rooms__photo">
          {img(r, ph, alt, 1200, 1600, sizes="(max-width: 760px) 92vw, 40vw")}
          <div class="m-notch__tab"><span class="m-text-5">{tab}</span></div>
        </figure>''' for _, _, ph, alt, tab in t["rooms"])
    h = replace_block(h, r'<section id="rooms"', "</section>", f'''<section id="rooms" data-8b-section="rooms" aria-labelledby="rooms-title">
  <div class="rooms__sheet m-surface u-sheet">
    <div class="rooms__head">
      <h2 class="m-text-2" id="rooms-title" data-8b-motion="lines" data-8b-split="lines">{t['rooms_title']}</h2>
      <div class="m-rule" data-8b-motion="rule">
        <p class="m-text-6">{t['rooms_lead']}</p>
      </div>
    </div>
    <div class="rooms__body">
      <ol class="rooms__list" data-8b-items=":scope > li" data-8b-fixed="6">
{rows}
      </ol>
      <div class="rooms__frame" data-8b-items=":scope > figure" data-8b-fixed="6">
{figs}
      </div>
    </div>
  </div>
</section>''')

    notes = "\n".join(f'''      <li class="m-rule" data-8b-motion="rule">
        <h3 class="m-text-4">{a}</h3>
        <p class="m-text-7">{b}</p>
      </li>''' for a, b in t["tidy"])
    h = replace_block(h, r'<section id="tidy"', "</section>", f'''<section id="tidy" class="u-ground" data-8b-section="tidy" aria-labelledby="tidy-title">
  <h2 class="m-text-2 tidy__title" id="tidy-title" data-8b-motion="lines" data-8b-split="lines">{t['tidy_title']}</h2>
  <div class="tidy__grid">
    <figure class="m-notch-2 tidy__wide" data-8b-motion="notch">
      {img(r, "shop/lift", t['tidy_wide_alt'], 1600, 1200, sizes="(max-width: 760px) 92vw, 62vw")}
      <div class="m-notch-2__tab"><span class="m-text-5">{t['tidy_tab']}</span></div>
    </figure>
    <figure class="m-notch-2 tidy__small" data-8b-motion="notch">
      {img(r, "shop/interior", t['tidy_small_alt'], 1200, 1600, sizes="(max-width: 760px) 92vw, 30vw")}
    </figure>
    <ul class="tidy__notes" data-8b-items=":scope > li">
{notes}
    </ul>
  </div>
</section>''')

    chl = "".join(f'<li class="m-text">{x}</li>' for x in t["ch_list"])
    a, b, c = t["ch_tab"]
    h = replace_block(h, r'<section id="charge"', "</section>", f'''<section id="charge" data-8b-section="charge" aria-labelledby="charge-title">
  <div class="charge__panel">
    <div class="charge__view">
      {img(r, "shop/shopfront", t['ch_alt'], 1600, 1200, 'loading="lazy" style="object-position: 8% 30%"', sizes="(max-width: 760px) 240vw, 100vw")}
    </div>
    <div class="charge__sheet m-surface">
      <h2 class="m-text-3" id="charge-title">{t['ch_title']}</h2>
      <p class="m-text-6">{t['ch_p']}</p>
      <ul class="charge__list" data-8b-items=":scope > li">{chl}</ul>
      <a class="m-btn" href="{TEL}"><span class="m-btn__label">{t['ch_btn']}</span>{ARROW}</a>
      <aside class="charge__tab m-surface-2" aria-label="{a}">
        <span class="m-text-5">{a}</span>
        <strong class="m-text-3">{b}</strong>
        <span class="m-text-6">{c}</span>
      </aside>
    </div>
  </div>
</section>''')

    llr = "\n".join(f'      <li class="ll__row"><span class="m-text-4 ll__item">{x}</span><span class="ll__state"><span class="m-badge ll__due">{t["ll_due"]}</span><span class="m-badge-2 ll__done">{t["ll_done"]}</span></span><span class="ll__fill" aria-hidden="true"></span></li>' for x in t["ll_rows"])
    h = replace_block(h, r'<section id="landlords"', "</section>", f'''<section id="landlords" data-8b-section="landlords" aria-labelledby="landlords-title">
  <div class="ll__sheet m-surface u-sheet">
    <div class="ll__intro">
      <h2 class="m-text-3" id="landlords-title" data-8b-motion="lines" data-8b-split="lines">{t['ll_title']}</h2>
      <div class="m-rule" data-8b-motion="rule">
        <p class="m-text-6">{t['ll_p']}</p>
      </div>
      <a class="m-btn" href="{TEL}"><span class="m-btn__label">{t['ll_btn']}</span>{ARROW}</a>
    </div>
    <ol class="ll__list" data-8b-items=":scope > li" aria-label="{t['ll_label']}">
{llr}
    </ol>
  </div>
</section>''')

    for sec in ("prices", "team"):
        h = drop(h, r'<!-- ' + sec + r':[^\n]*-->\n<section id="' + sec + r'".*?</section>\n')
    h = drop(h, r'<script data-8b-part="scene-script:team">.*?</script>\n')

    faq = "\n".join(f'      <details class="faq__item"><summary class="m-text-4">{q}</summary><p class="m-text-6">{a}</p></details>' for q, a in t["faq"])
    h = replace_block(h, r'<section id="faq"', "</section>", f'''<section id="faq" data-8b-section="faq" aria-labelledby="faq-title">
  <div class="faq__sheet m-surface u-sheet">
    <div class="faq__head">
      <h2 class="m-text-3" id="faq-title" data-8b-motion="lines" data-8b-split="lines">{t['faq_title']}</h2>
      <div class="m-rule" data-8b-motion="rule">
        <p class="m-text-6">{t['faq_lead']}</p>
      </div>
    </div>
    <div class="faq__list" data-8b-items=":scope > details">
{faq}
    </div>
  </div>
</section>''')

    h = replace_block(h, r'<section id="night"', "</section>", f'''<section id="night" class="u-ground" data-8b-section="night" aria-labelledby="night-title">
  <div class="night__stage">
    <div class="night__grid" aria-hidden="true"></div>
    <div class="night__panel">
      <h2 class="m-text-2" id="night-title">{t['night_title']}</h2>
      <p class="m-text-7">{t['night_p']}</p>
      <a class="m-link-2 night__phone" href="{TEL}"><span class="m-text-3">{PHONE}</span></a>
      <p class="m-text-5">{t['night_small']}</p>
    </div>
  </div>
</section>''')

    card = lambda q, who, ql: f'        <li class="reviews__card"><blockquote class="m-text" lang="{ql}">“{q}”</blockquote><p class="m-text-6">{who}</p></li>'
    rv = t["reviews"]
    h = replace_block(h, r'<section id="reviews"', "</section>", f'''<section id="reviews" data-8b-section="reviews" aria-labelledby="reviews-title">
  <div class="reviews__sheet m-surface u-sheet">
    <div class="reviews__head">
      <h2 class="m-text-3" id="reviews-title" data-8b-motion="lines" data-8b-split="lines">{t['rv_title']}</h2>
      <div class="m-rule" data-8b-motion="rule">
        <p class="m-text-6">{t['rv_lead']}</p>
      </div>
    </div>
    <div class="reviews__track">
      <ul class="reviews__list" data-8b-items=":scope > li">
{chr(10).join(card(*x) for x in rv[:4])}
      </ul>
      <ul class="reviews__list" data-8b-items=":scope > li">
{chr(10).join(card(*x) for x in rv[4:])}
      </ul>
    </div>
  </div>
</section>''')

    jobs = "".join(f"<option>{j}</option>" for j in t["jobs"])
    h = replace_block(h, r'<section id="contact"', "</section>", f'''<section id="contact" data-8b-section="contact" aria-labelledby="contact-title">
  <div class="contact__panel">
    {img(r, "shop/shopfront", t['ct_alt'], 1600, 1200, 'loading="lazy"', "contact__view", sizes="(max-width: 760px) 380vw, 100vw")}
    <div class="contact__sheet m-surface">
      <div class="contact__head">
        <h2 class="m-text-2" id="contact-title" data-8b-motion="lines" data-8b-split="lines">{t['ct_title']}</h2>
        <p class="m-text-6">{t['ct_p']}</p>
      </div>
      <form class="contact__form" name="callback" action="#contact" method="post" data-netlify="true" netlify-honeypot="company">
        <input type="hidden" name="form-name" value="callback">
        <p hidden><label>Company <input name="company" tabindex="-1" autocomplete="off"></label></p>
        <label class="m-field"><span class="m-field__label">{t['f_name']}</span><input class="m-field__input" name="name" autocomplete="name" required></label>
        <label class="m-field"><span class="m-field__label">{t['f_phone']}</span><input class="m-field__input" type="tel" name="phone" autocomplete="tel" required></label>
        <label class="m-field"><span class="m-field__label">{t['f_car']}</span><input class="m-field__input" name="car" autocomplete="off"></label>
        <label class="m-field"><span class="m-field__label">{t['f_job']}</span><select class="m-field__input" name="job">{jobs}</select></label>
        <label class="m-field contact__wide"><span class="m-field__label">{t['f_msg']}</span><textarea class="m-field__input" name="message" rows="4"></textarea></label>
        <button class="m-btn" type="submit"><span class="m-btn__label">{t['f_send']}</span>{ARROW}</button>
        <p class="m-text-6 contact__wide contact__status" role="status" hidden data-done="{t['f_done']}" data-fail="{t['f_fail']}"></p>
      </form>
      <div class="contact__details m-rule" data-8b-motion="rule">
        <h3 class="m-text-4">{t['ct_h3']}</h3>
        <a class="m-link" href="{TEL}">{PHONE}</a>
        <a class="m-link" href="{MAPS}">{t['directions']}</a>
        <p class="m-text-6">{t['hours']}</p>
        <p class="m-text-6">{ADDR1}, {ADDR2}. {t['pay']}</p>
      </div>
    </div>
  </div>
</section>''')

    flinks = "".join(f'<li><a class="m-link-2" href="{a}">{b}</a></li>' for a, b in t["nav"])
    h = replace_block(h, r'<footer id="footer"', "</footer>", f'''<footer id="footer" class="u-ground" data-8b-section="footer">
  <p class="footer__word" style="--len:6" aria-hidden="true" data-8b-motion="lines" data-8b-split="lines">Trebol</p>
  <p class="footer__sub" aria-hidden="true">Auto Service Inc</p>
  <div class="footer__cols">
    <div class="footer__col m-rule" data-8b-motion="rule">
      <h2 class="m-text-4">{NAME}</h2>
      <p class="m-text-7">{t['ft_lead']}</p>
    </div>
    <nav class="footer__col m-rule" aria-label="Footer" data-8b-motion="rule">
      <ul>{flinks}</ul>
    </nav>
    <div class="footer__col m-rule" data-8b-motion="rule">
      <a class="m-link-2" href="{TEL}">{PHONE}</a>
      <a class="m-link-2" href="{MAPS}">{ADDR1}, {ADDR2}</a>
      <a class="m-link-2" href="{t['other']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a>
    </div>
  </div>
  <p class="footer__small m-text-7">© 2026 {NAME} · Design: <a href="https://8b.com/" style="color:inherit" data-8b-credit>8B</a><br>{t['ft_note']} (<a href="{r}credits.html" style="color:inherit">{t['credits']}</a>)</p>
</footer>''')

    # the scroll-spy reads every nav link as a selector; skip the language link
    old = "const links = [...root.querySelectorAll('.nav__links a')];"
    assert old in h
    h = h.replace(old, "const links = [...root.querySelectorAll('.nav__links a[href^=\"#\"]')];")
    # calm the bay photo behind the first screen
    h = h.replace("</head>", "<style>#opening .op-ground::after { content: ''; position: absolute; inset: 0; background: rgb(15 42 28 / .55); }</style>\n</head>", 1)
    # contact form: post to Netlify Forms
    h = re.sub(r'<script data-8b-part="section-script:contact">.*?</script>', """<script data-8b-part="section-script:contact">
(() => {
  const form = document.querySelector('#contact .contact__form');
  const status = form.querySelector('.contact__status');
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (!form.reportValidity()) return;
    try {
      const res = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() });
      if (!res.ok) throw new Error(res.status);
      status.textContent = status.dataset.done; form.reset();
    } catch { status.textContent = status.dataset.fail; }
    status.hidden = false;
  });
})();
</script>""", h, flags=re.S)

    # palette: the shop's own building and sign. Dark clover green ground, cream sheets, building blue as the accent.
    for k, v in {"--color-1": "#f7f6f2", "--color-2": "#1b2420", "--color-3": "#4a4c47", "--color-4": "#dfdcd4", "--color-5": "#a9c1f2",
                 "--color-6": "#0f2a1c", "--color-7": "#a9bdb0", "--color-8": "#1b3a28"}.items():
        h, n = re.subn(k + r": #[0-9a-fA-F]{6};", f"{k}: {v};", h, count=1)
        assert n, k
    h = h.replace("</head>", """<style>
#navigation .nav__mark { width: 34px; height: 34px; flex: none; }
#navigation .nav__logo { position: relative; padding: 16px 38px 4px 0; }
#navigation .nav__swoosh { position: absolute; left: 0; top: 0; width: 200px; height: 55px; overflow: visible; pointer-events: none; }
/* the name set like the sign: TREBOL, with AUTO SERVICE INC small underneath */
#navigation .nav__word { display: grid; justify-items: start; gap: 4px; text-transform: uppercase; letter-spacing: .04em; font-size: 24px; line-height: .9; }
#navigation .nav__sub { font-size: 9.5px; font-weight: 500; letter-spacing: .2em; line-height: 1; color: #2f7a4c; }
#footer .footer__word { margin-bottom: 0; }
#footer .footer__sub { margin: clamp(4px, 1vw, 14px) 0 clamp(40px, 6vw, 80px) .06em; font-size: clamp(13px, 2.7vw, 40px); font-weight: 400; letter-spacing: .34em; line-height: 1; text-transform: uppercase; color: var(--color-7); }
#opening .op-photo > img { object-position: 50% 12%; }
#opening .op-aside b { font-weight: 500; color: #155c35; }
#opening .op-photo .m-notch__tab .m-btn { min-height: 52px; font-size: 17px; }
#charge .charge__tab strong, #charge .charge__tab span { color: #1b2420; }
.contact__status:empty { display: none; }
@media (max-width: 760px) { #opening .op-photo > img { object-position: 50% 20%; } }
/* phone feel (mobile-native): no gray tap flash, no double-tap delay, button labels not selectable */
html { -webkit-tap-highlight-color: transparent; }
a, button, summary, select { touch-action: manipulation; }
.m-btn, .m-btn-2, .m-icon-btn, summary { -webkit-user-select: none; user-select: none; }
/* press feedback (emil-design-eng): answers the finger on press, not on release */
.m-btn, .m-btn-2, .m-icon-btn { transition: transform 140ms cubic-bezier(.23, 1, .32, 1), color .3s, border-color .3s; }
.m-btn:active, .m-btn-2:active, .m-icon-btn:active { transform: scale(.97); }
/* browser surfaces in the palette (impeccable craft floor) */
::selection { background: #a9c1f2; color: #1b2420; }
html { scrollbar-color: #1f8a5a #0f2a1c; accent-color: #1f8a5a; }
.m-field__input { caret-color: #1f8a5a; }
/* thumb-sized tap targets for the small text links */
#footer .m-link-2, #opening .op-second__cta .m-link, #contact .contact__details .m-link, #opening .op-aside .m-link { display: inline-flex; align-items: center; min-height: 44px; }
#footer .footer__col ul { display: grid; gap: 4px; }
/* skip link: first tab stop, visible only on focus */
.skip-link { position: fixed; z-index: 100; top: 10px; left: 10px; padding: 12px 18px; border-radius: 6px; background: #1b2420; color: #f7f6f2; font-weight: 500; transform: translateY(-160%); transition: transform 160ms cubic-bezier(.23, 1, .32, 1); }
.skip-link:focus-visible { transform: none; }
</style>
</head>""", 1)

    # live open / closed line (Miami time)
    st = t["status"]
    h = h.replace("</body>", f"""<script>
(() => {{
  const H = [null, [9, 16], [9, 16], [9, 16], [9, 16], [9, 16], [9, 16]];
  const S = {json.dumps(st, ensure_ascii=False)};
  const fmt = h => {{ const x = h > 12 ? h - 12 : h; return x + (h < 12 ? ' am' : ' pm'); }};
  let p; try {{ p = Object.fromEntries(new Intl.DateTimeFormat('en-US', {{ timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }}).formatToParts(new Date()).map(x => [x.type, x.value])); }} catch {{ return; }}
  const d = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday), now = (+p.hour % 24) + (+p.minute) / 60, today = H[d];
  let text;
  if (today && now >= today[0] && now < today[1]) text = S.open.replace('{{t}}', fmt(today[1]));
  else if (today && now < today[0]) text = S.opens_today.replace('{{t}}', fmt(today[0]));
  else for (let i = 1; i <= 7 && !text; i++) {{ const n = (d + i) % 7; if (H[n]) text = S.opens.replace('{{d}}', i === 1 ? S.tomorrow : S.days[n]).replace('{{t}}', fmt(H[n][0])); }}
  document.querySelectorAll('[data-open-now]').forEach(el => {{ el.textContent = text; }});
}})();
</script>
</body>""", 1)
    for word in ("Ohmstead", "Sheffield", "0114", "example", "data-8b-placeholder", "£"):
        left = [l.strip()[:90] for l in h.splitlines() if word in l and "<!--" not in l and "8b.com" not in l and "data-8b-part" not in l and not l.strip().startswith(("#", "."))]
        if left:
            print(f"  note: '{word}' still in", t["lang"], left[:3])
    return h


for key, out in (("en", HERE / "demo" / "index.html"), ("es", HERE / "demo" / "es" / "index.html")):
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page(T[key]), encoding="utf-8")
    print("wrote", out.relative_to(HERE))

if SITE_URL and PUBLISH:
    (HERE / "demo" / "sitemap.xml").write_text(f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url><loc>{SITE_URL}/</loc><xhtml:link rel="alternate" hreflang="es" href="{SITE_URL}/es/"/><xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/"/></url>
  <url><loc>{SITE_URL}/es/</loc><xhtml:link rel="alternate" hreflang="en" href="{SITE_URL}/"/><xhtml:link rel="alternate" hreflang="es" href="{SITE_URL}/es/"/></url>
</urlset>
""", encoding="utf-8")
    (HERE / "demo" / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
else:
    for f in ("sitemap.xml", "robots.txt"):
        (HERE / "demo" / f).unlink(missing_ok=True)
