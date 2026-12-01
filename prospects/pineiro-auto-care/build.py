"""v4: builds demo/index.html (English) and demo/es/index.html (Spanish) from the 8B "Ferrule" template.

Source: template-ferrule/index.html, MIT, by 8B (https://8b.com/templates/ferrule/). Its CSS, motion kit and scroll
scenes are kept as they are; this script swaps the content section by section, following template-ferrule/AGENTS.md
(keep ids, data-8b-* attributes and class names; set --len to each giant line's character count).

Removed because Pineiro has no real material for them (our rule: never invent facts): prices, recent jobs, team,
heat pump advice, the six reviews, the FAQ and the call-back form. The nav's area select is removed with its span.

Run:  python3 prospects/pineiro-auto-care/build.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
SRC = (HERE / "template-ferrule" / "index.html").read_text(encoding="utf-8")
PHONE, TEL = "(305) 456-6807", "tel:+13054566807"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=3623+E+4th+Ave+Hialeah+FL+33013"

# Launch switches. Leave SITE_URL empty and PUBLISH False while this is a private demo.
# At launch: SITE_URL = "https://their-domain.com" (no trailing slash) and PUBLISH = True, then rebuild.
# That removes noindex and adds the canonical link, absolute hreflang links, og:url, sitemap.xml and robots.txt.
SITE_URL = ""
PUBLISH = False
STAR = '<svg class="m-star" viewBox="-60 -60 120 120" aria-hidden="true"><path d="M-13 -22.52L-13 -44A13 13 0 0 1 13 -44L13 -22.52L31.61 -33.26A13 13 0 0 1 44.61 -10.74L26 0L44.61 10.74A13 13 0 0 1 31.61 33.26L13 22.52L13 44A13 13 0 0 1 -13 44L-13 22.52L-31.61 33.26A13 13 0 0 1 -44.61 10.74L-26 0L-44.61 -10.74A13 13 0 0 1 -31.61 -33.26Z"/></svg>'
ARROW = '<svg class="m-btn__icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
FAVICON = "data:image/svg+xml,%3Csvg%20xmlns%3D'http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg'%20viewBox%3D'0%200%2064%2064'%3E%3Crect%20width%3D'64'%20height%3D'64'%20rx%3D'14'%20fill%3D'%23e3262f'%2F%3E%3Ctext%20x%3D'32'%20y%3D'45'%20font-family%3D'Arial%2CHelvetica%2Csans-serif'%20font-size%3D'38'%20font-weight%3D'700'%20text-anchor%3D'middle'%20fill%3D'%23ffffff'%3EP%3C%2Ftext%3E%3C%2Fsvg%3E"

T = {
  "en": dict(
    lang="en", root="", other="es/", other_lang="es", other_label="Español",
    title="Piñeiro Auto Care — Auto repair shop in Hialeah, FL",
    desc="Fast service on American and Asian cars since 2007: oil changes, brakes, laser alignment and new tires at 3623 E 4th Ave, Hialeah. Rated 5.0 on Google. Call (305) 456-6807.",
    nav=[("#services", "Services"), ("#visit", "How it works"), ("#contact", "Hours")],
    menu_links=[("#services", "Services"), ("#visit", "How a visit goes"), ("#tools", "Car check and oil reminder"), ("#call", "Call"), ("#contact", "Hours and address")],
    menu="Menu", close="Close menu", call="Call the shop", sample="Sample site",
    h1=["Auto repair", "shop in", "Hialeah"],
    tag="Call or drive in,<br>Monday to Saturday", tag2="Hialeah, since 2007.",
    note="Fast service on American and Asian cars. Rated 5.0 from more than 1,200 Google reviews.",
    hero_alt="The Piñeiro Auto Care shop at sunset, with its red and blue signs over the open bays",
    st=["Oil, brakes,", "alignment", "and tires."], st_tag="Fast service. American and Asian cars only.",
    sides=[("Under the hood", "Oil changes. Tell us the year and model when you call, so the right oil is ready."),
           ("At the wheels", "Brakes, laser alignment and new tires, fitted in the bay.")],
    more="See the four services",
    sv_title=["What we fix", "in the bay"],
    sv_lead="Four jobs on American and Asian cars, in the bays on East 4th Avenue since 2007. Call for a price.",
    rows=[("Oil changes", "owner/lifts.jpg", "Tell us the year and model when you call, so the right oil is ready when you pull in.", "Blue two-post lifts in the Piñeiro Auto Care bays, against red and blue walls"),
          ("Brakes", "ai/brakes.jpg", "Squealing, grinding or a soft pedal: bring the car in and we check the pads and rotors.", "A gloved hand fitting a new brake pad beside the rotor and red caliper"),
          ("Alignment", "owner/alignment-machine.jpg", "Laser alignment for a car that pulls to one side or wears its tires on one edge.", "The shop's Hunter alignment machine in front of the red and blue wall"),
          ("Tires", "ai/tires.jpg", "Ask which sizes we can get for your car, and we fit them in the bay.", "Gloved hands mounting a tire on an alloy wheel at a red tire changer")],
    vi_title=["How a visit", "goes"], vi_lead="Three steps, from the call to the drive home.",
    steps=[("You call", f"Call {PHONE}. Tell us the year, the model and what the car is doing, and ask for a price."),
           ("You drive in", "Bring the car to 3623 E 4th Ave in Hialeah, Monday to Friday 8 am to 5 pm or Saturday 7 to 11:30 am."),
           ("Fast service in the bay", "Oil, brakes, alignment or tires, done in our bays on East 4th Avenue. There's a waiting area in the office.")],
    em_title="Brakes squealing, car pulling, or an oil change due? Call the shop.", em_tag="Monday to Saturday",
    em_p="Piñeiro Auto Care is rated 5.0 out of 5 from more than 1,200 Google reviews.",
    tips=["Have the year and model of the car ready.", "Tell us what the car is doing: the noise, the pull, the warning light.", "We work on American and Asian cars only, so tell us the make first."],
    em_alt="The red alignment rack in the shop, under a Jeep sign",
    ct_title=["Tell us what", "the car is", "doing"], ct_tag="Call or drive in,<br>Monday to Saturday",
    ct_hours="Mon to Fri 8 am to 5 pm, Sat 7 to 11:30 am, Sun closed.", directions="Get directions",
    ct_p="3623 E 4th Ave, Hialeah, FL 33013. Credit and debit cards accepted. Wheelchair-accessible entrance, parking and restroom.", ct_alt="The Piñeiro Auto Care shopfront on East 4th Avenue by day",
    ft_lead="Piñeiro Auto Care. Fast service for American and Asian cars on East 4th Avenue in Hialeah, Florida, since 2007.",
    ft_links=[("#services", "Services"), ("#visit", "How a visit goes"), ("#call", "Call"), ("#contact", "Hours and address")],
    ft_note="Sample site prepared for Piñeiro Auto Care, not the official website. Photos: the shop's own Google photos and AI images",
    credits="credits",
    rv_title=["What drivers", "say on Google"], rv_lead="In Hialeah since 2007. Rated 5.0 out of 5 from more than 1,200 Google reviews.",
    reviews=[("Outstanding service, very honest mechanic.", "Google review", "Honest", "en"),
             ("Excellent service, professionalism, and fantastic prices. I am very grateful for the service.", "Google review", "Service", "en"),
             ("10/10 Service. Fast. Reliable. Best prices, service and quality in Dade County.", "Google review", "Fast", "en"),
             ("Muy buen servicio, son muy profesionales en lo que hacen. Siempre vengo aquí desde que me lo recomendaron.", "Evelio G., Yelp", "En español", "es"),
             ("I came to align my car and the service was amazing. They explained everything so well and were extremely patient with me.", "Nahian F., Yelp", "Alignment", "en"),
             ("Professionals and honest. They always complete the job with an excellent quality.", "Roberto M., Yelp", "Quality", "en")],
    topics=[("Cleanliness and a clean workshop come up in more than 75 reviews.", "Google review topics", "Clean"),
            ("Oil changes are mentioned in 29 reviews; honest workers in 7; guaranteed work in 3.", "Google review topics", "Oil")],
    rv_note="Quotes are from public Google and Yelp reviews, as written.",
    tools=dict(title=["Two quick", "checks"], lead="Does the shop work on your car? And when is your next oil change due?",
               mk_h="Do you work on my car?", mk_p="Type the make. The shop works on American and Asian cars only.",
               mk_label="Make of your car", mk_ph="Like Toyota or Ford",
               yes="Yes. The shop works on {m}. Call for a price.", no="Sorry, {m} isn't one the shop works on. Piñeiro takes American and Asian cars only.",
               ask="Call the shop to ask about {m}.", unknown="That make isn't on our list. Call the shop to ask.",
               oil_h="When is my next oil change?", oil_p="Enter your last oil change. Check the sticker on your windshield or your owner's manual for the miles.",
               last="Date of your last oil change", every="Change it every", per="Miles you drive a week",
               miles="miles", calc="Work it out",
               due="Next oil change: around {d}. Add it to your calendar so you don't forget.",
               overdue="It's already due. Call the shop.", ics="Add to my calendar", gcal="Google Calendar",
               ev="Oil change at Piñeiro Auto Care", ev_d="Call (305) 456-6807 or drive in. Mon to Fri 8 am to 5 pm, Sat 7 to 11:30 am.",
               bad="Please enter the date and the miles you drive a week."),
    form=dict(title="Ask for a call back", intro="Can't call right now, or the shop is closed? Leave your number and what the car is doing, and the shop will call you back during business hours.", name="Your name", phone="Phone", car="Year, make and model", msg="What is the car doing?",
              send="Send", invalid="Please add your name and a phone number.", done="Thanks. The shop will call you back.",
              fail="It didn't send. Please call (305) 456-6807."),
    status=dict(open="Open now, until {t}", opens_today="Closed, opens today at {t}", opens="Closed, opens {d} at {t}", tomorrow="tomorrow",
                days=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], noon="noon"),
  ),
  "es": dict(
    lang="es", root="../", other="../", other_lang="en", other_label="English",
    title="Piñeiro Auto Care — Taller mecánico en Hialeah, FL",
    desc="Servicio rápido para autos americanos y asiáticos desde 2007: cambio de aceite, frenos, alineamiento láser y gomas nuevas en 3623 E 4th Ave, Hialeah. 5.0 en Google. Llame al (305) 456-6807.",
    nav=[("#services", "Servicios"), ("#visit", "Cómo funciona"), ("#contact", "Horario")],
    menu_links=[("#services", "Servicios"), ("#visit", "Cómo es la visita"), ("#tools", "Su carro y el aceite"), ("#call", "Llamar"), ("#contact", "Horario y dirección")],
    menu="Menú", close="Cerrar menú", call="Llamar al taller", sample="Sitio de muestra",
    h1=["Taller", "mecánico en", "Hialeah"],
    tag="Llame o venga,<br>de lunes a sábado", tag2="Hialeah, desde 2007.",
    note="Servicio rápido para autos americanos y asiáticos. 5.0 en más de 1,200 reseñas de Google.",
    hero_alt="El taller Piñeiro Auto Care al atardecer, con sus letreros rojos y azules sobre las puertas abiertas del taller",
    st=["Aceite, frenos,", "alineamiento", "y gomas."], st_tag="Servicio rápido. Solo autos americanos y asiáticos.",
    sides=[("Bajo el capó", "Cambio de aceite. Díganos el año y modelo cuando llame, para tener listo el aceite correcto."),
           ("En las ruedas", "Frenos, alineamiento láser y gomas nuevas, montados en el taller.")],
    more="Ver los cuatro servicios",
    sv_title=["Lo que", "arreglamos"],
    sv_lead="Cuatro trabajos en autos americanos y asiáticos, en el taller de la East 4th Avenue desde 2007. Llame para el precio.",
    rows=[("Aceite", "owner/lifts.jpg", "Díganos el año y modelo cuando llame, para tener listo el aceite correcto cuando llegue.", "Elevadores azules de dos columnas en el taller Piñeiro Auto Care, con paredes rojas y azules"),
          ("Frenos", "ai/brakes.jpg", "Si chillan, rechinan o el pedal está blando, traiga el carro y revisamos las pastillas y los discos.", "Una mano con guante coloca una pastilla de freno nueva junto al disco y la mordaza roja"),
          ("Alineamiento", "owner/alignment-machine.jpg", "Alineamiento láser para el carro que se va hacia un lado o gasta las gomas por un solo borde.", "La máquina de alineamiento Hunter del taller frente a la pared roja y azul"),
          ("Gomas", "ai/tires.jpg", "Pregunte qué medidas conseguimos para su carro, y se las montamos en el taller.", "Manos con guantes montan una goma en un rin de aluminio en una desmontadora roja")],
    vi_title=["Cómo es", "la visita"], vi_lead="Tres pasos, desde la llamada hasta que se va manejando.",
    steps=[("Usted llama", f"Llame al {PHONE}. Díganos el año, el modelo y qué le pasa al carro, y pida el precio."),
           ("Usted viene", "Traiga el carro a 3623 E 4th Ave en Hialeah, de lunes a viernes de 8 am a 5 pm o el sábado de 7 a 11:30 am."),
           ("Servicio rápido en el taller", "Aceite, frenos, alineamiento o gomas, hecho en nuestro taller de la East 4th Avenue. Hay un área de espera en la oficina.")],
    em_title="¿Frenos que chillan, un carro que se va de lado o toca el cambio de aceite? Llame al taller.", em_tag="De lunes a sábado",
    em_p="Piñeiro Auto Care tiene una calificación de 5.0 de 5 en más de 1,200 reseñas de Google.",
    tips=["Tenga a mano el año y el modelo del carro.", "Cuéntenos qué hace el carro: el ruido, si se va de lado, la luz del tablero.", "Trabajamos solo autos americanos y asiáticos, así que díganos primero la marca."],
    em_alt="La rampa roja de alineamiento del taller, bajo un letrero de Jeep",
    ct_title=["Cuéntenos", "qué le pasa", "al carro"], ct_tag="Llame o venga,<br>de lunes a sábado",
    ct_hours="Lun a vie 8 am a 5 pm, sáb 7 a 11:30 am, dom cerrado.", directions="Cómo llegar",
    ct_p="3623 E 4th Ave, Hialeah, FL 33013. Aceptamos tarjetas de crédito y débito. Entrada, parqueo y baño accesibles para silla de ruedas.", ct_alt="La fachada de Piñeiro Auto Care en la East 4th Avenue de día",
    ft_lead="Piñeiro Auto Care. Servicio rápido para autos americanos y asiáticos en la East 4th Avenue de Hialeah, Florida, desde 2007.",
    ft_links=[("#services", "Servicios"), ("#visit", "Cómo es la visita"), ("#call", "Llamar"), ("#contact", "Horario y dirección")],
    ft_note="Sitio de muestra preparado para Piñeiro Auto Care, no es el sitio oficial. Fotos: las del taller en Google e imágenes de IA",
    credits="créditos",
    rv_title=["Lo que dicen", "en Google"], rv_lead="En Hialeah desde 2007. Calificación de 5.0 de 5 en más de 1,200 reseñas de Google.",
    reviews=[("Muy buen servicio, son muy profesionales en lo que hacen. Siempre vengo aquí desde que me lo recomendaron.", "Evelio G., Yelp", "Servicio", "es"),
             ("Outstanding service, very honest mechanic.", "Reseña de Google", "Honesto", "en"),
             ("Excellent service, professionalism, and fantastic prices. I am very grateful for the service.", "Reseña de Google", "Precios", "en"),
             ("10/10 Service. Fast. Reliable. Best prices, service and quality in Dade County.", "Reseña de Google", "Rápido", "en"),
             ("I came to align my car and the service was amazing. They explained everything so well and were extremely patient with me.", "Nahian F., Yelp", "Alineamiento", "en"),
             ("Professionals and honest. They always complete the job with an excellent quality.", "Roberto M., Yelp", "Calidad", "en")],
    topics=[("La limpieza y el taller limpio salen en más de 75 reseñas.", "Temas de las reseñas de Google", "Limpio"),
            ("El cambio de aceite sale en 29 reseñas; trabajadores honestos en 7; trabajo garantizado en 3.", "Temas de las reseñas de Google", "Aceite")],
    rv_note="Las citas son de reseñas públicas, en su idioma original.",
    tools=dict(title=["Dos consultas", "rápidas"], lead="¿El taller trabaja su carro? ¿Y cuándo le toca el próximo cambio de aceite?",
               mk_h="¿Trabajan mi carro?", mk_p="Escriba la marca. El taller trabaja solo autos americanos y asiáticos.",
               mk_label="Marca de su carro", mk_ph="Como Toyota o Ford",
               yes="Sí. El taller trabaja {m}. Llame para el precio.", no="Lo sentimos, el taller no trabaja {m}. Piñeiro trabaja solo autos americanos y asiáticos.",
               ask="Llame al taller para preguntar por {m}.", unknown="Esa marca no está en nuestra lista. Llame al taller para preguntar.",
               oil_h="¿Cuándo me toca el cambio de aceite?", oil_p="Ponga su último cambio de aceite. Las millas están en la etiqueta del parabrisas o en el manual del carro.",
               last="Fecha del último cambio de aceite", every="Cambiarlo cada", per="Millas que maneja a la semana",
               miles="millas", calc="Calcular",
               due="Próximo cambio de aceite: alrededor del {d}. Póngalo en su calendario para que no se le olvide.",
               overdue="Ya le toca. Llame al taller.", ics="Agregar a mi calendario", gcal="Google Calendar",
               ev="Cambio de aceite en Piñeiro Auto Care", ev_d="Llame al (305) 456-6807 o venga. Lun a vie 8 am a 5 pm, sáb 7 a 11:30 am.",
               bad="Por favor, ponga la fecha y las millas que maneja a la semana."),
    form=dict(title="Pida que le llamen", intro="¿No puede llamar ahora, o el taller está cerrado? Deje su número y qué le pasa al carro, y el taller le llama en horario de trabajo.", name="Su nombre", phone="Teléfono", car="Año, marca y modelo", msg="¿Qué le pasa al carro?",
              send="Enviar", invalid="Por favor, ponga su nombre y un teléfono.", done="Gracias. El taller le va a llamar.",
              fail="No se pudo enviar. Por favor, llame al (305) 456-6807."),
    status=dict(open="Abierto ahora, hasta las {t}", opens_today="Cerrado, abre hoy a las {t}", opens="Cerrado, abre {d} a las {t}", tomorrow="mañana",
                days=["el domingo", "el lunes", "el martes", "el miércoles", "el jueves", "el viernes", "el sábado"], noon="12 pm"),
  ),
}


def schema(t):
    """AutoRepair structured data (schema.org) from the confirmed facts. No aggregateRating: Google does not show
    stars for reviews a business marks up about itself, and the 5.0 comes from Birdeye, not this site."""
    import json
    es = t["lang"] == "es"
    services = (["Cambio de aceite", "Frenos", "Alineamiento láser", "Gomas nuevas"] if es
                else ["Oil changes", "Brakes", "Laser alignment", "New tires"])
    data = {
        "@context": "https://schema.org",
        "@type": "AutoRepair",
        "name": "Piñeiro Auto Care",
        "alternateName": "Pineiro Auto Care",
        "description": t["desc"],
        "telephone": "+1-305-456-6807",
        "address": {"@type": "PostalAddress", "streetAddress": "3623 E 4th Ave", "addressLocality": "Hialeah",
                    "addressRegion": "FL", "postalCode": "33013", "addressCountry": "US"},
        "areaServed": {"@type": "City", "name": "Hialeah"},
        "foundingDate": "2007",
        "knowsLanguage": ["es", "en"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "17:00"},
            {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "07:00", "closes": "11:30"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servicios" if es else "Services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in services]},
        "inLanguage": "es" if es else "en",
        "paymentAccepted": "Credit card, debit card",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                           ("Wheelchair-accessible entrance", "Wheelchair-accessible parking lot", "Wheelchair-accessible restroom")],
        "sameAs": ["https://www.facebook.com/p/Pineiro-Auto-Care-100063471731056/"],
    }
    if SITE_URL:
        data["url"] = SITE_URL + ("/es/" if es else "/")
        data["image"] = SITE_URL + "/share.jpg"
        data["@id"] = SITE_URL + "/#business"
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def img(r, pid, alt, extra='loading="lazy"', w=1600, h=1067):
    src = f"{r}assets/img/{pid}" if "/" in pid else f"{r}assets/img/photo-{pid}-960.jpg"
    small = (HERE / "demo" / "assets" / "img" / pid.replace(".jpg", "-640.jpg"))
    if "/" in pid and small.exists():
        extra += f' srcset="{src.replace(".jpg", "-640.jpg")} 640w, {src.replace(".jpg", "-960.jpg")} 960w, {src} 1280w" sizes="(max-width: 760px) 100vw, (max-width: 1180px) 92vw, 1280px"'
    return f'<img src="{src}" width="{w}" height="{h}" alt="{alt}" {extra}>'


def replace_block(html, start_pat, end_tag, new):
    m = re.search(start_pat, html)
    assert m, start_pat
    end = html.index(end_tag, m.start()) + len(end_tag)
    return html[:m.start()] + new + html[end:]


def drop(html, pat):
    new, n = re.subn(pat, "", html, flags=re.S)
    assert n, pat
    return new


# make checker: the shop's sign says American and Asian cars only. EV-only brands: ask (not confirmed).
MAKES_YES = ["Acura", "Buick", "Cadillac", "Chevrolet", "Chrysler", "Dodge", "Ford", "Genesis", "GMC", "Honda", "Hummer", "Hyundai",
             "Infiniti", "Isuzu", "Jeep", "Kia", "Lexus", "Lincoln", "Mazda", "Mercury", "Mitsubishi", "Nissan", "Pontiac", "Ram",
             "Saturn", "Scion", "Subaru", "Suzuki", "Toyota"]
MAKES_NO = ["Alfa Romeo", "Aston Martin", "Audi", "Bentley", "BMW", "Ferrari", "Fiat", "Jaguar", "Lamborghini", "Land Rover",
            "Maserati", "Mercedes-Benz", "Mini", "Peugeot", "Porsche", "Rolls-Royce", "Saab", "Smart", "Volkswagen", "Volvo"]
MAKES_ASK = ["Tesla", "Rivian", "Lucid", "Polestar"]
ALIASES = {"chevy": "Chevrolet", "vw": "Volkswagen", "mercedes": "Mercedes-Benz", "benz": "Mercedes-Benz", "range rover": "Land Rover",
           "dodge ram": "Ram", "infinity": "Infiniti", "hyndai": "Hyundai", "hiunday": "Hyundai", "toyta": "Toyota", "mini cooper": "Mini"}


def tools_section(t):
    k = t["tools"]
    title = "".join(f'<span style="--len:{len(x)}">{x}</span>' for x in k["title"])
    opts = "".join(f'<option value="{m}"></option>' for m in sorted(MAKES_YES + MAKES_NO + MAKES_ASK))
    every = "".join(f'<option value="{n}"{" selected" if n == 5000 else ""}>{n:,} {k["miles"]}</option>' for n in (3000, 5000, 7500, 10000))
    data = json.dumps(dict(yes=MAKES_YES, no=MAKES_NO, ask=MAKES_ASK, alias=ALIASES, s=k, lang=t["lang"]), ensure_ascii=False)
    return f'''<section id="tools" class="l-clip" aria-labelledby="tools-title">
  <div class="tl__head">
    <h2 class="tl__title m-text-2" id="tools-title" data-8b-motion="relay" data-8b-items=":scope > span">{title}</h2>
    <p class="tl__lead m-text-6">{k['lead']}</p>
  </div>
  <div class="tl__grid">
    <form class="tl__card m-surface" data-make novalidate>
      <h3 class="m-text-5">{k['mk_h']}</h3>
      <p class="m-text-4 tl__sub">{k['mk_p']}</p>
      <label class="tl__field"><span class="m-text-4">{k['mk_label']}</span>
        <input class="m-field" name="make" list="tl-makes" placeholder="{k['mk_ph']}" autocomplete="off" autocapitalize="words" enterkeyhint="go"></label>
      <datalist id="tl-makes">{opts}</datalist>
      <div class="tl__answer" role="status" aria-live="polite"><p class="m-text-6" data-out></p>
        <a class="m-btn" href="{TEL}" data-call hidden><span class="m-btn__label">{PHONE}</span>{ARROW}</a></div>
    </form>
    <form class="tl__card m-surface" data-oil novalidate>
      <h3 class="m-text-5">{k['oil_h']}</h3>
      <p class="m-text-4 tl__sub">{k['oil_p']}</p>
      <label class="tl__field"><span class="m-text-4">{k['last']}</span><input class="m-field" type="date" name="last" required></label>
      <div class="tl__pair">
        <label class="tl__field"><span class="m-text-4">{k['every']}</span><select class="m-field tl__select" name="every">{every}</select></label>
        <label class="tl__field"><span class="m-text-4">{k['per']}</span><input class="m-field" type="number" name="per" inputmode="numeric" min="10" max="3000" step="10" value="250" required></label>
      </div>
      <button class="m-btn" type="submit"><span class="m-btn__label">{k['calc']}</span>{ARROW}</button>
      <div class="tl__answer" role="status" aria-live="polite"><p class="m-text-6" data-out></p>
        <div class="tl__cal" data-cal hidden><button class="m-btn" type="button" data-ics><span class="m-btn__label">{k['ics']}</span>{ARROW}</button>
        <a class="m-btn-3" data-gcal target="_blank" rel="noopener"><span>{k['gcal']}</span></a></div>
        <a class="m-btn" href="{TEL}" data-call hidden><span class="m-btn__label">{PHONE}</span>{ARROW}</a></div>
    </form>
  </div>
  <script type="application/json" id="tl-data">{data}</script>
</section>
'''


TOOLS_JS = "<script>\n(() => {\n  const el = document.getElementById('tl-data'); if (!el) return;\n  const D = JSON.parse(el.textContent), S = D.s;\n  const norm = x => x.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9 ]/g, ' ').replace(/\\s+/g, ' ').trim();\n  const index = {};\n  for (const [kind, list] of [['yes', D.yes], ['no', D.no], ['ask', D.ask]]) for (const m of list) index[norm(m)] = [kind, m];\n  for (const [a, m] of Object.entries(D.alias)) index[norm(a)] = index[norm(m)];\n  // make checker\n  const mk = document.querySelector('#tools [data-make]');\n  if (mk) {\n    const input = mk.querySelector('input'), out = mk.querySelector('[data-out]'), call = mk.querySelector('[data-call]');\n    const check = final => {\n      const q = norm(input.value);\n      let hit = index[q];\n      if (!hit && q.length >= 3) { const keys = Object.keys(index).filter(k => k.startsWith(q)); if (keys.length === 1) hit = index[keys[0]]; }\n      if (!hit && q && final === false) { out.textContent = ''; out.className = 'm-text-6'; call.hidden = true; return; }\n      if (!q) { out.textContent = ''; call.hidden = true; return; }\n      const [kind, name] = hit || ['unknown', input.value.trim()];\n      out.textContent = S[kind].replace('{m}', name);\n      out.className = 'm-text-6' + (kind === 'no' ? ' is-no' : '');\n      call.hidden = kind === 'no';\n    };\n    input.addEventListener('input', () => check(false));\n    input.addEventListener('change', () => check(true));\n    mk.addEventListener('submit', e => { e.preventDefault(); check(true); });\n  }\n  // oil reminder\n  const oil = document.querySelector('#tools [data-oil]');\n  if (oil) {\n    const out = oil.querySelector('[data-out]'), cal = oil.querySelector('[data-cal]'), call = oil.querySelector('[data-call]'), gcal = oil.querySelector('[data-gcal]');\n    const pad = n => String(n).padStart(2, '0');\n    const ymd = d => d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate());\n    const today = new Date(); today.setHours(0, 0, 0, 0);\n    oil.last.value = today.getFullYear() + '-' + pad(today.getMonth() + 1) + '-' + pad(today.getDate());\n    let due = null;\n    oil.addEventListener('submit', e => {\n      e.preventDefault();\n      const [y, m, d] = (oil.last.value || '').split('-').map(Number), per = +oil.per.value, every = +oil.every.value;\n      cal.hidden = call.hidden = true; out.className = 'm-text-6';\n      if (!y || !per || per < 1) { out.textContent = S.bad; out.className = 'm-text-6 is-no'; return; }\n      const last = new Date(y, m - 1, d);\n      const byMiles = new Date(last); byMiles.setDate(byMiles.getDate() + Math.round(every / per * 7));\n      const bySix = new Date(last); bySix.setMonth(bySix.getMonth() + 6);\n      due = byMiles < bySix ? byMiles : bySix;\n      if (due <= today) { out.textContent = S.overdue; out.className = 'm-text-6 is-no'; call.hidden = false; return; }\n      const nice = due.toLocaleDateString(D.lang === 'es' ? 'es-US' : 'en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });\n      out.textContent = S.due.replace('{d}', nice);\n      const next = new Date(due); next.setDate(next.getDate() + 1);\n      gcal.href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(S.ev) + '&dates=' + ymd(due) + '/' + ymd(next)\n        + '&details=' + encodeURIComponent(S.ev_d) + '&location=' + encodeURIComponent('3623 E 4th Ave, Hialeah, FL 33013');\n      cal.hidden = false;\n    });\n    oil.querySelector('[data-ics]').addEventListener('click', () => {\n      if (!due) return;\n      const next = new Date(due); next.setDate(next.getDate() + 1);\n      const esc = x => x.replace(/[\\;,]/g, m => '\\\\' + m);\n      const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Pineiro Auto Care//Oil reminder//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT',\n        'UID:oil-' + ymd(due) + '-' + Date.now() + '@pineiro-auto-care', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').replace(/\\.\\d+/, ''),\n        'DTSTART;VALUE=DATE:' + ymd(due), 'DTEND;VALUE=DATE:' + ymd(next), 'SUMMARY:' + esc(S.ev), 'DESCRIPTION:' + esc(S.ev_d),\n        'LOCATION:' + esc('3623 E 4th Ave, Hialeah, FL 33013'), 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc(S.ev), 'TRIGGER:-PT15H', 'END:VALARM',\n        'END:VEVENT', 'END:VCALENDAR'].join('\\r\\n');\n      const url = URL.createObjectURL(new Blob([ics], { type: 'text/calendar;charset=utf-8' }));\n      const a = document.createElement('a'); a.href = url; a.download = 'oil-change-pineiro.ics'; document.body.appendChild(a); a.click(); a.remove();\n      setTimeout(() => URL.revokeObjectURL(url), 2000);\n    });\n  }\n})();\n</script>\n"


def page(t):
    r, h = t["root"], SRC
    # head
    h = h.replace('<html lang="en">', f'<html lang="{t["lang"]}">')
    h = re.sub(r"<title>.*?</title>", f"<title>{t['title']}</title>", h)
    h = re.sub(r'(<meta (?:name="description"|property="og:description") content=")[^"]*', lambda m: m.group(1) + t["desc"], h)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + t["title"], h)
    h = h.replace('<meta property="og:image" content="https://your-domain.example/preview.png" data-8b-placeholder="og-image">', f'<meta property="og:image" content="{(SITE_URL + "/") if SITE_URL else r}share.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">')
    h = re.sub(r'<link rel="icon" href="[^"]*" data-8b-placeholder="favicon">', f'<link rel="icon" href="{FAVICON}">', h)
    head = ['<meta name="generator" content="8B Templates">']
    if not PUBLISH:
        head.append('<meta name="robots" content="noindex, nofollow">')
    if SITE_URL:
        here = SITE_URL + ("/" if t["lang"] == "en" else "/es/")
        head += [f'<link rel="canonical" href="{here}">',
                 f'<link rel="alternate" hreflang="en" href="{SITE_URL}/">',
                 f'<link rel="alternate" hreflang="es" href="{SITE_URL}/es/">',
                 f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">',
                 f'<meta property="og:url" content="{here}">']
    else:
        head.append(f'<link rel="alternate" hreflang="{t["other_lang"]}" href="{t["other"]}">')
    head.append(f'<meta property="og:locale" content="{"en_US" if t["lang"] == "en" else "es_US"}">')
    head.append(schema(t))
    cov = f"{t['root']}assets/img/owner/cover-ai"
    head.append(f'<link rel="preload" as="image" href="{cov}.jpg" imagesrcset="{cov}-640.jpg 640w, {cov}-960.jpg 960w, {cov}.jpg 1280w" imagesizes="(max-width: 760px) 100vw, (max-width: 1180px) 92vw, 1280px" fetchpriority="high">')
    h = h.replace('<meta name="generator" content="8B Templates">', "\n".join(head))

    nav_links = "".join(f'<li><a class="m-btn-3" href="{a}"><span>{b}</span></a></li>' for a, b in t["nav"])
    nav_links += f'<li><a class="m-btn-3" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}"><span>{t["other_label"]}</span></a></li>'
    menu_links = "".join(f'<li><a class="m-text-2" href="{a}">{b}</a></li>' for a, b in t["menu_links"])
    menu_links += f'<li><a class="m-text-2" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a></li>'
    h = replace_block(h, r'<header id="navigation"', "</header>", f'''<header id="navigation" data-8b-section="navigation">
  <nav class="nav__bar" aria-label="{t['nav'][0][1]}">
    <a class="m-btn-3 nav__brand" href="#opening"><span>Piñeiro Auto Care</span></a>
    <ul class="nav__group">{nav_links}</ul>
    <a class="m-btn-3 nav__phone" href="{TEL}"><span>{PHONE}</span></a>
    <a class="m-btn-2 nav__book" href="{TEL}"><span>{t['call']}</span></a>
    <button class="m-btn-3 nav__menu" type="button" aria-expanded="false" aria-controls="menu"><span>{t['menu']}</span></button>
  </nav>
  <div class="nav__overlay" id="menu" hidden>
    <div class="nav__overlay-top">
      <a class="m-btn-3 nav__brand" href="#opening"><span>Piñeiro Auto Care</span></a>
      <button class="m-icon-btn nav__close" type="button" aria-label="{t['close']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg></button>
    </div>
    <ul class="nav__overlay-links" data-8b-items=":scope > li">{menu_links}</ul>
    <div class="nav__overlay-foot">
      <a class="m-btn-3" href="{MAPS}"><span>{t['directions']}</span></a>
      <a class="m-btn-2" href="{TEL}"><span>{PHONE}</span></a>
    </div>
  </div>
</header>''')

    h1 = "".join(f'<span class="op__line op__l{i+1}" style="--len:{len(x)}"><span>{x}</span></span>' for i, x in enumerate(t["h1"]))
    st = "".join(f'<span class="op__line op__m{i+1}" style="--len:{len(x)}"><span>{x}</span></span>' for i, x in enumerate(t["st"]))
    sides = "".join(f'<div class="op__side"><span class="m-badge-{2 if i == 0 else 3}">{a}</span><p class="m-text-4">{b}</p></div>' for i, (a, b) in enumerate(t["sides"]))
    h = replace_block(h, r'<section id="opening"', "</section>", f'''<section id="opening" class="l-clip" data-8b-section="opening" aria-labelledby="opening-title">
  <div class="op__first">
    <div class="op__spacer" aria-hidden="true"></div>
    <div class="op__frame">
      <div class="op__band">
        <div class="op__drift">{img(r, "owner/cover-ai.jpg", t['hero_alt'], 'fetchpriority="high"', 1360, 1020).replace('<img ', '<img class="op__img" ')}</div>
        <div class="op__shade" aria-hidden="true"></div>
      </div>
    </div>
    <div class="op__type">
      <h1 class="op__title m-text-2" id="opening-title">{h1}</h1>
      <div class="op__tag">
        <p class="m-text-3">{t['tag']}</p>
        <p class="m-text-4">{t['tag2']}</p>
      </div>
      <p class="op__note m-text-4"><span><b data-open-now></b> {t['note']}</span></p>
      <div class="op__star">{STAR}</div>
      <a class="m-btn op__cta" href="{TEL}"><span class="m-btn__label">{PHONE}</span>{ARROW}</a>
    </div>
  </div>
  <div class="op__second">
    <div class="op__type">
      <h2 class="op__title2 m-text-2">{st}</h2>
      <p class="op__tag2 m-text-3">{t['st_tag']}</p>
      <div class="op__sides">
        {sides}
        <a class="m-link op__more m-text-4" href="#services">{t['more']}</a>
      </div>
    </div>
  </div>
</section>''')

    sv_title = "".join(f'<span style="--len:{len(x)}">{x}</span>' for x in t["sv_title"])
    rows = "\n".join(f'''    <li class="sv__row">
      <h3 class="sv__word m-text-2" style="--len:{len(name)}"><span>{name}</span></h3>
      <div class="sv__info"><p class="m-text-4">{line}</p></div>
      <figure class="sv__pic m-band">{img(r, pid, alt)}</figure>
    </li>''' for name, pid, line, alt in t["rows"])
    h = replace_block(h, r'<section id="services"', "</section>", f'''<section id="services" class="l-clip" data-8b-section="services" aria-labelledby="services-title">
  <div class="sv__head">
    <h2 class="sv__title m-text-2" id="services-title" data-8b-motion="relay" data-8b-items=":scope > span">{sv_title}</h2>
    <p class="sv__lead m-text-6">{t['sv_lead']}</p>
  </div>
  <ol class="sv__list" data-8b-items=":scope > li">
{rows}
  </ol>
</section>''')

    vi_title = "".join(f'<span style="--len:{len(x)}">{x}</span>' for x in t["vi_title"])
    steps = "\n".join(f'      <li class="vi__step"><span class="vi__num">{i+1}</span><div class="vi__body"><h3 class="m-text-5">{a}</h3><p class="m-text">{b}</p></div></li>' for i, (a, b) in enumerate(t["steps"]))
    h = replace_block(h, r'<section id="visit"', "</section>", f'''<section id="visit" class="l-clip" data-8b-section="visit" aria-labelledby="visit-title">
  <div class="vi__head">
    <h2 class="vi__title m-text-2" id="visit-title" data-8b-motion="relay" data-8b-items=":scope > span">{vi_title}</h2>
    <p class="vi__lead m-text-6">{t['vi_lead']}</p>
  </div>
  <div class="vi__track">
    <div class="vi__line" aria-hidden="true"><div class="vi__fill"></div></div>
    <ol class="vi__steps" data-8b-items=":scope > li">
{steps}
    </ol>
  </div>
</section>''')

    for sec in ("prices", "work", "team", "heat", "faq"):
        h = drop(h, r'(<!--[^\n]*-->\n)?<section id="' + sec + r'".*?</section>\n')

    tips = "".join(f'<li><span class="m-badge">{i+1}</span><p class="m-text">{x}</p></li>' for i, x in enumerate(t["tips"]))
    h = replace_block(h, r'<section id="emergency"', "</section>", f'''<section id="emergency" class="l-clip" data-8b-section="emergency" aria-labelledby="emergency-title">
  <span id="call"></span>
  <div class="em__top">
    <h2 class="em__title m-text-5" id="emergency-title">{t['em_title']}</h2>
    <p class="em__tag m-text-3">{STAR}<span>{t['em_tag']}</span></p>
  </div>
  <a class="em__number m-text-2" href="{TEL}"><span style="--len:{len(PHONE)}">{PHONE}</span></a>
  <div class="em__foot">
    <p class="m-text-6">{t['em_p']}</p>
    <ol class="em__tips" data-8b-items=":scope > li">{tips}</ol>
    <figure class="em__pic m-band">{img(r, "owner/alignment-rack.jpg", t['em_alt'], 'loading="lazy"', 1200, 1600)}</figure>
  </div>
</section>''')

    h = h.replace('<section id="emergency"', tools_section(t) + '<section id="emergency"', 1)

    ct_title = "".join(f'<span class="ct__l{i+1}" style="--len:{len(x)}">{x}</span>' for i, x in enumerate(t["ct_title"]))
    h = replace_block(h, r'<section id="contact"', "</section>", f'''<section id="contact" class="l-clip" data-8b-section="contact" aria-labelledby="contact-title">
  <div class="ct__frame"><figure class="ct__band m-band">{img(r, "owner/shop-day.jpg", t['ct_alt'], 'loading="lazy" style="object-position: 50% 16%"', 1600, 1200)}</figure></div>
  <div class="ct__type">
    <h2 class="ct__title m-text-2" id="contact-title">{ct_title}</h2>
    <div class="ct__tag"><p class="m-text-3">{t['ct_tag']}</p><p class="m-text-4">{t['ct_hours']}</p></div>
  </div>
  <div class="ct__body">
    <div class="ct__ways">
      <a class="m-btn-3" href="{TEL}"><span>{PHONE}</span></a>
      <a class="m-btn-3" href="{MAPS}"><span>{t['directions']}</span></a>
      <p class="m-text-4">{t['ct_p']}</p>
    </div>
    <form class="ct__form m-surface" name="callback" method="post" action="#contact" data-netlify="true" netlify-honeypot="company" novalidate aria-label="{t['form']['title']}">
      <input type="hidden" name="form-name" value="callback">
      <p hidden><label>Company <input name="company" tabindex="-1" autocomplete="off"></label></p>
      <div class="ct__field--wide ct__intro"><h3 class="m-text-3">{t['form']['title']}</h3><p class="m-text-4">{t['form']['intro']}</p></div>
      <label class="ct__field"><span class="m-text-4">{t['form']['name']}</span><input class="m-field" type="text" name="name" autocomplete="name" required></label>
      <label class="ct__field"><span class="m-text-4">{t['form']['phone']}</span><input class="m-field" type="tel" name="phone" autocomplete="tel" required></label>
      <label class="ct__field ct__field--wide"><span class="m-text-4">{t['form']['car']}</span><input class="m-field" type="text" name="car" autocomplete="off"></label>
      <label class="ct__field ct__field--wide"><span class="m-text-4">{t['form']['msg']}</span><textarea class="m-field" name="message" rows="3"></textarea></label>
      <div class="ct__send">
        <p class="ct__status m-text-4" role="status" data-done="{t['form']['done']}" data-invalid="{t['form']['invalid']}" data-fail="{t['form']['fail']}"></p>
        <button class="m-btn" type="submit"><span class="m-btn__label">{t['form']['send']}</span>{ARROW}</button>
      </div>
    </form>
  </div>
</section>''')

    ft_links = "".join(f'<li><a class="m-link" href="{a}">{b}</a></li>' for a, b in t["ft_links"])
    h = replace_block(h, r'<footer id="footer"', "</footer>", f'''<footer id="footer" data-8b-section="footer">
  <div class="ft__top">
    <p class="ft__lead m-text-6">{t['ft_lead']}</p>
    <ul class="ft__links m-text" data-8b-items=":scope > li">{ft_links}</ul>
    <address class="ft__addr m-text">
      <span>3623 E 4th Ave<br>Hialeah, FL 33013</span>
      <a class="m-link" href="{TEL}">{PHONE}</a>
      <a class="m-link" href="{t['other']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a>
      <a class="m-link" href="https://www.facebook.com/p/Pineiro-Auto-Care-100063471731056/" rel="noopener">Facebook</a>
    </address>
  </div>
  <div class="ft__rule" data-8b-motion="leader" aria-hidden="true" data-8b-enter="92%"></div>
  <p class="ft__mark m-text-2" aria-label="Piñeiro"><span style="--len:7">Piñeiro</span></p>
  <div class="ft__base m-text-4">
    <span>© 2026 Piñeiro Auto Care · Design: <a href="https://8b.com/" style="color:inherit" data-8b-credit>8B</a></span>
    <span>{t['ft_note']} (<a href="{r}credits.html" style="color:inherit">{t['credits']}</a>)</span>
    <a class="m-link" href="{TEL}">{t['call']}</a>
  </div>
</footer>''')

    # palette v4.2: the shop's own building (red signs and fascia, blue walls and columns, white posts)
    for k, v in {"--color-1": "#f4f5f7", "--color-2": "#0d1b3d", "--color-3": "#e3262f", "--color-4": "#b0161f",
                 "--color-6": "#1f4fb5", "--color-7": "#c9ced8", "--color-8": "#4f5666"}.items():
        h, n = re.subn(k + r": #[0-9a-fA-F]{6};", f"{k}: {v};", h, count=1)
        assert n, k
    # white labels on the red fills (the template sets dark text on its accent), and the checkered band from the shop floor
    h = h.replace("</head>", """<style>
.m-btn, .m-badge-3 { color: #ffffff; }
#tools { padding: clamp(72px, 9vw, 140px) var(--space-1); background: var(--color-1); }
#tools .tl__head { container-type: inline-size; display: grid; grid-template-columns: repeat(12, minmax(0, 1fr)); column-gap: 12px; align-items: end; margin-bottom: clamp(36px, 5vw, 72px); }
#tools .tl__title { grid-column: 1 / 9; display: grid; }
#tools .tl__title > span { display: block; white-space: nowrap; font-size: min(10cqw, calc(66cqw / (var(--len) * 0.53))); }
#tools .tl__title > span:nth-child(2) { padding-left: 18cqw; color: var(--color-3); }
#tools .tl__lead { grid-column: 9 / -1; max-width: 32ch; padding-bottom: .4em; }
#tools .tl__grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(14px, 2vw, 24px); max-width: 1180px; margin: 0 auto; align-items: start; }
#tools .tl__card { display: grid; gap: 16px; border-top: 6px solid var(--color-6); }
#tools .tl__card + .tl__card { border-top-color: var(--color-3); }
#tools .tl__card h3 { margin: 0; }
#tools .tl__sub { margin: -6px 0 0; color: var(--color-8); }
#tools .tl__field { display: grid; gap: 6px; }
#tools .tl__pair { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
#tools .tl__select { background: var(--color-5) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%230d1b3d' stroke-width='2'/%3E%3C/svg%3E") no-repeat right 16px center; padding-right: 40px; }
#tools .m-btn { justify-self: start; color: #fff; }
#tools [hidden] { display: none !important; }
#tools .tl__answer { display: grid; gap: 12px; }
#tools .tl__answer p:empty { display: none; }
#tools .tl__answer p { margin: 0; padding: 14px 16px; border-radius: 14px; background: var(--color-1); border-left: 4px solid var(--color-6); }
#tools .tl__answer p.is-no { border-left-color: var(--color-3); }
#tools .tl__cal { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; }
#tools .tl__cal .m-btn-3 { min-height: 48px; }
@media (max-width: 860px) {
  #tools .tl__head { grid-template-columns: 1fr; row-gap: 18px; }
  #tools .tl__title, #tools .tl__lead { grid-column: 1; }
  #tools .tl__grid { grid-template-columns: 1fr; }
}
@media (max-width: 420px) { #tools .tl__pair { grid-template-columns: 1fr; } }
#contact .ct__intro h3 { margin: 0 0 6px; color: var(--color-2); } #contact .ct__intro p { margin: 0; max-width: 52ch; }
#emergency .em__tag { color: #ff8f8f; }
.nav__brand { background: #e3262f; border-color: #e3262f; color: #ffffff; }
@media (hover: hover) { .nav__brand:hover { background: #b0161f; border-color: #b0161f; color: #ffffff; } }
#opening .op__img { object-position: 50% 55%; }
@media (min-width: 1181px) { #opening .op__img { object-position: 50% 46%; } }
@media (min-aspect-ratio: 16/9) { #opening .op__img { object-position: 50% 58%; } }
@media (min-aspect-ratio: 2/1) { #opening .op__img { object-position: 50% 64%; } }
@media (min-width: 640px) and (max-width: 1180px) { .op__star { display: none; } }
#emergency::before, #footer::before { content: ""; display: block; height: 18px; margin: 0 calc(-1 * var(--space-1)) clamp(28px, 4vw, 48px);
  background: repeating-conic-gradient(#0d1b3d 0 25%, #ffffff 0 50%) 0 0 / 18px 18px; }
</style>
</head>""", 1)
    # bigger tap areas on the small text links (footer, menu, "see the services")
    h = h.replace("</head>", "<style>#footer .m-link, #footer .ft__base a, .op__more, .nav__overlay-links a { display: inline-flex; align-items: center; min-height: 44px; }</style>\n</head>", 1)
    # reviews: real quotes from their public reviews (quoted as written) and Google's review topics
    rv_title = "".join(f'<span style="--len:{len(x)}">{x}</span>' for x in t["rv_title"])
    cards = "\n".join(f'      <li class="rv__item"><blockquote class="rv__card m-surface"><p class="m-text-6" lang="{ql}">“{q}”</p><footer class="rv__who"><span class="m-text-4">{who}</span><span class="m-badge">{tag}</span></footer></blockquote></li>' for q, who, tag, ql in t["reviews"])
    cards += "\n" + "\n".join(f'      <li class="rv__item"><blockquote class="rv__card m-surface"><p class="m-text-6">{q}</p><footer class="rv__who"><span class="m-text-4">{who}</span><span class="m-badge">{tag}</span></footer></blockquote></li>' for q, who, tag in t["topics"])
    h = replace_block(h, r'<section id="reviews"', "</section>", f'''<section id="reviews" class="l-clip" data-8b-section="reviews" aria-labelledby="reviews-title">
  <div class="rv__head">
    <h2 class="rv__title m-text-2" id="reviews-title" data-8b-motion="relay" data-8b-items=":scope > span">{rv_title}</h2>
    <p class="rv__lead m-text-6">{t['rv_lead']}</p>
  </div>
  <div class="rv__viewport" data-loop-row>
    <ul class="rv__row" data-8b-items=":scope > li">
{cards}
    </ul>
  </div>
</section>''')
    # scripts for removed parts
    h = re.sub(r'<script data-8b-part="section-script:contact">.*?</script>', """<script data-8b-part="section-script:contact">
(() => {
  const form = document.querySelector('#contact .ct__form');
  if (!form) return;
  const status = form.querySelector('.ct__status');
  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (!form.checkValidity()) { status.textContent = status.dataset.invalid; form.querySelector(':invalid')?.focus(); return; }
    try {
      const res = await fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(form)).toString() });
      if (!res.ok) throw new Error(res.status);
      status.textContent = status.dataset.done; form.reset();
    } catch { status.textContent = status.dataset.fail; }
  });
})();
</script>""", h, flags=re.S)
    h = h.replace("</body>", TOOLS_JS + "</body>", 1)
    # live open / closed line, from the hours (Miami time)
    st = t["status"]
    h = h.replace("</body>", f"""<script>
(() => {{
  const H = [null, [8, 17], [8, 17], [8, 17], [8, 17], [8, 17], [7, 11.5]];
  const S = {json.dumps(st, ensure_ascii=False)};
  const fmt = h => {{ const m = Math.round((h % 1) * 60), hh = Math.floor(h); if (hh === 12 && !m) return S.noon; const x = hh > 12 ? hh - 12 : hh; return x + (m ? ':' + String(m).padStart(2, '0') : '') + (hh < 12 ? ' am' : ' pm'); }};
  let p; try {{ p = Object.fromEntries(new Intl.DateTimeFormat('en-US', {{ timeZone: 'America/New_York', weekday: 'short', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }}).formatToParts(new Date()).map(x => [x.type, x.value])); }} catch {{ return; }}
  const d = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'].indexOf(p.weekday), now = (+p.hour % 24) + (+p.minute) / 60, today = H[d];
  let text;
  if (today && now >= today[0] && now < today[1]) text = S.open.replace('{{t}}', fmt(today[1]));
  else if (today && now < today[0]) text = S.opens_today.replace('{{t}}', fmt(today[0]));
  else for (let i = 1; i <= 7 && !text; i++) {{ const n = (d + i) % 7; if (H[n]) text = S.opens.replace('{{d}}', i === 1 ? S.tomorrow : S.days[n]).replace('{{t}}', fmt(H[n][0])); }}
  document.querySelectorAll('[data-open-now]').forEach(el => {{ el.textContent = text + '.'; }});
}})();
</script>
</body>""", 1)
    h = h.replace("  const select = header.querySelector('[data-area-select]');\n  select.addEventListener(", "  const select = header.querySelector('[data-area-select]');\n  if (select) select.addEventListener(")
    for word in ("Ferrule", "Sheffield", "0114", "example"):
        leftover = [l.strip()[:90] for l in h.splitlines() if word in l and "<!--" not in l and "8b.com" not in l and "data-8b-part" not in l]
        if leftover:
            print(f"  note: '{word}' still in", t["lang"], leftover[:3])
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
    print("wrote sitemap.xml and robots.txt")
else:
    for f in ("sitemap.xml", "robots.txt"):
        (HERE / "demo" / f).unlink(missing_ok=True)
