"""Builds demo/index.html (English) and demo/es/index.html (Spanish) from the 8B "Ferrule" template.

Source: template-ferrule/index.html, MIT, by 8B (https://8b.com/templates/ferrule/). Its CSS, motion kit and scroll
scenes are kept as they are; this script swaps the content section by section, following template-ferrule/AGENTS.md
(keep ids, data-8b-* attributes and class names; set --len to each giant line's character count).

Every fact comes from Trebol's own Google listing, its signs (photo of the shopfront) or public reviews; see README.md.
Removed because Trebol has no real material for them (our rule: never invent facts): prices, recent jobs, team,
heat pump advice, the FAQ. The nav's area select is removed with its span.

Run:  python3 prospects/trebol-auto-services/build.py
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
SRC = (HERE / "template-ferrule" / "index.html").read_text(encoding="utf-8")
PHONE, TEL = "(305) 825-8144", "tel:+13058258144"
ADDR1, ADDR2 = "1710 W 41st St, Bay 1 &amp; 2", "Hialeah, FL 33012"
ADDR_TXT = "1710 W 41st St, Bay 1 & 2, Hialeah, FL 33012"
MAPS = "https://www.google.com/maps/search/?api=1&amp;query=Trebol+Auto+Services+1710+W+41st+St+Hialeah+FL+33012"
NAME = "Trebol Auto Services"

# Launch switches. Leave SITE_URL empty and PUBLISH False while this is a private demo.
# At launch: SITE_URL = "https://their-domain.com" (no trailing slash) and PUBLISH = True, then rebuild.
SITE_URL = ""
PUBLISH = False
# a four-leaf clover, the mark on their sign (replaces the template's asterisk)
STAR = '<svg class="m-star" viewBox="-60 -60 120 120" aria-hidden="true"><g><circle cx="-19" cy="-19" r="22"/><circle cx="19" cy="-19" r="22"/><circle cx="-19" cy="19" r="22"/><circle cx="19" cy="19" r="22"/></g></svg>'
ARROW = '<svg class="m-btn__icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8"/></svg>'
FAVICON = "data:image/svg+xml,%3Csvg%20xmlns%3D'http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg'%20viewBox%3D'0%200%2064%2064'%3E%3Crect%20width%3D'64'%20height%3D'64'%20rx%3D'14'%20fill%3D'%23157a3e'%2F%3E%3Cg%20fill%3D'%23ffffff'%3E%3Ccircle%20cx%3D'23'%20cy%3D'23'%20r%3D'10'%2F%3E%3Ccircle%20cx%3D'41'%20cy%3D'23'%20r%3D'10'%2F%3E%3Ccircle%20cx%3D'23'%20cy%3D'41'%20r%3D'10'%2F%3E%3Ccircle%20cx%3D'41'%20cy%3D'41'%20r%3D'10'%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E"
HOURS_EN = "Monday to Saturday, 9 am to 4 pm. Closed Sunday."
HOURS_ES = "De lunes a sábado, de 9 am a 4 pm. Domingo cerrado."

T = {
  "en": dict(
    lang="en", root="", other="es/", other_lang="es", other_label="Español",
    title="Trebol Auto Services — TechNet auto repair shop in Hialeah, FL",
    desc="Certified auto repair in Hialeah since 1995: repairs, oil changes, new and used tires, flat repair and a free TPMS light check at 1710 W 41st St. Rated 5.0 on Google. Call (305) 825-8144.",
    nav=[("#services", "Services"), ("#visit", "How it works"), ("#contact", "Hours")],
    menu_links=[("#services", "Services"), ("#visit", "How a visit goes"), ("#tools", "Tire light and oil reminder"), ("#call", "Call"), ("#contact", "Hours and address")],
    menu="Menu", close="Close menu", call="Call the shop", sample="Sample site",
    h1=["Certified", "auto repair", "in Hialeah"],
    tag="Call or drive in,<br>Monday to Saturday", tag2="Hialeah, since 1995.",
    note="A TechNet Professional shop on West 41st Street. Rated 5.0 on Google.",
    hero_alt="The Trebol Auto Service shopfront: blue walls, the green clover sign and the TechNet Automotive Service sign over the doors",
    st=["Repairs, oil,", "tires and", "flats."], st_tag="TechNet Professional shop. AATI certified technician.",
    sides=[("Tire light on?", "We'll check it for free. That's on the banner out front. Ask for details; most vehicles."),
           ("Tires", "New and used, most major brands. Flats repaired.")],
    more="See the services",
    sv_title=["What we do", "in the bay"],
    sv_lead="Two bays on West 41st Street, a TechNet Professional shop since 1995. Call for a price.",
    rows=[("Repairs", "shop/lift.jpg", "Tell us what the car is doing. A certified mechanic checks it and explains every step and every price before the work starts.", "A car raised on a two-post lift in a Trebol bay"),
          ("Oil changes", "shop/bays.jpg", "Bring the car in Monday to Saturday. Tell us the year and model when you call, so the right oil is ready.", "Two blue lifts and a tool cabinet in the Trebol bays"),
          ("Tires", "shop/wheel.jpg", "New and used tires from most major brands. Ask which sizes we can get for your car.", "Close-up of a front wheel and tire in the shop"),
          ("Flats", "shop/at-the-wheel.jpg", "Flat tire? We repair flats. And if the tire pressure light is on, we check it for free.", "A Trebol mechanic working at the rear wheel of a car on the lift")],
    vi_title=["How a visit", "goes"], vi_lead="Three steps, from the call to the drive home.",
    steps=[("You call", f"Call {PHONE}. Tell us the year, the model and what the car is doing. Appointments are recommended."),
           ("You drive in", f"Bring the car to {ADDR1} in Hialeah, Monday to Saturday from 9 am to 4 pm. There's a waiting room."),
           ("We explain, then fix", "The mechanic tells you what he found and what it costs before he starts, then does the work in the bay.")],
    em_title="Warning light, a flat, or an oil change due? Call the shop.", em_tag="Monday to Saturday",
    em_p="Trebol Auto Services is rated 5.0 out of 5 on Google.",
    tips=["Have the year and model of the car ready.", "Tell us what the car is doing: the noise, the light on the dash, the flat.", "Ask for an appointment so the bay is ready when you come."],
    em_alt="A car in the Trebol bay, between the blue lift columns",
    ct_title=["Tell us what", "the car is", "doing"], ct_tag="Call or drive in,<br>Monday to Saturday",
    ct_hours="Mon to Sat 9 am to 4 pm, Sun closed.", directions="Get directions",
    ct_p=f"{ADDR1}, {ADDR2}. Credit and debit cards and tap to pay accepted. Wheelchair-accessible entrance and parking.", ct_alt="The Trebol Auto Service shopfront on West 41st Street",
    ft_lead="Trebol Auto Services. Certified auto repair on West 41st Street in Hialeah, Florida, since 1995.",
    ft_links=[("#services", "Services"), ("#visit", "How a visit goes"), ("#call", "Call"), ("#contact", "Hours and address")],
    ft_note="Sample site prepared for Trebol Auto Services, not the official website. Photos: from the shop's Google listing",
    credits="credits",
    rv_title=["What drivers", "say on Google"], rv_lead="In Hialeah since 1995. Rated 5.0 out of 5 on Google.",
    reviews=[("Sonny and his team took care of my daughter's car. We were treated with honesty and genuine care. He is incredibly knowledgeable and takes time to explain everything.", "Luis Q., Google", "Honest", "en"),
             ("This shop is spotless clean, has a waiting room and Sonny (the mechanic) is the most conscious and automobile-knowledgable that I have ever met.", "Richard M., Google", "Clean", "en"),
             ("Very good, honest mechanic and a lot of clear information!", "Alexis R., Google", "Clear", "en"),
             ("Where my personal car and work's fleet get repaired.", "Pedro P., Google", "Fleet", "en"),
             ("Felicidades, excelente servicio.", "Ricardo M., Google", "En español", "es"),
             ("He explains you every step, every price.", "Google review", "Prices", "en")],
    topics=[("Honesty comes up in 7 reviews and the mechanic in 11.", "Google review topics", "Honest")],
    rv_note="Quotes are from public Google reviews, as written.",
    tools=dict(title=["Two quick", "checks"], lead="Tire pressure light on? And when is your next oil change due?",
               tp_h="Tire pressure light on?", tp_p="That light (a horseshoe with an exclamation mark) means a tire is low or a sensor needs looking at. Trebol checks it for free on most vehicles; ask for details.",
               tp_call="Call for the free check",
               oil_h="When is my next oil change?", oil_p="Enter your last oil change. Check the sticker on your windshield or your owner's manual for the miles.",
               last="Date of your last oil change", every="Change it every", per="Miles you drive a week",
               miles="miles", calc="Work it out",
               due="Next oil change: around {d}. Add it to your calendar so you don't forget.",
               overdue="It's already due. Call the shop.", ics="Add to my calendar", gcal="Google Calendar",
               ev="Oil change at Trebol Auto Services", ev_d=f"Call {PHONE} or drive in. Mon to Sat 9 am to 4 pm.",
               bad="Please enter the date and the miles you drive a week."),
    form=dict(title="Ask for a call back", intro="Can't call right now, or the shop is closed? Leave your number and what the car is doing, and the shop will call you back during business hours.", name="Your name", phone="Phone", car="Year, make and model", msg="What is the car doing?",
              send="Send", invalid="Please add your name and a phone number.", done="Thanks. The shop will call you back.",
              fail=f"It didn't send. Please call {PHONE}."),
    status=dict(open="Open now, until {t}", opens_today="Closed, opens today at {t}", opens="Closed, opens {d} at {t}", tomorrow="tomorrow",
                days=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], noon="noon"),
  ),
  "es": dict(
    lang="es", root="../", other="../", other_lang="en", other_label="English",
    title="Trebol Auto Services — Taller mecánico certificado TechNet en Hialeah, FL",
    desc="Taller mecánico certificado en Hialeah desde 1995: reparaciones, cambio de aceite, gomas nuevas y usadas, gomas ponchadas y revisión gratis de la luz de presión de las gomas en 1710 W 41st St. 5.0 en Google. Llame al (305) 825-8144.",
    nav=[("#services", "Servicios"), ("#visit", "Cómo funciona"), ("#contact", "Horario")],
    menu_links=[("#services", "Servicios"), ("#visit", "Cómo es la visita"), ("#tools", "Luz de las gomas y aceite"), ("#call", "Llamar"), ("#contact", "Horario y dirección")],
    menu="Menú", close="Cerrar menú", call="Llamar al taller", sample="Sitio de muestra",
    h1=["Taller", "mecánico", "en Hialeah"],
    tag="Llame o venga,<br>de lunes a sábado", tag2="Hialeah, desde 1995.",
    note="Taller TechNet Professional en la calle 41 oeste. 5.0 en Google.",
    hero_alt="La fachada de Trebol Auto Service: paredes azules, el letrero verde del trébol y el letrero de TechNet sobre las puertas",
    st=["Mecánica, aceite,", "gomas y", "ponches."], st_tag="Taller TechNet Professional. Técnico certificado AATI.",
    sides=[("¿Luz de las gomas?", "Se la revisamos gratis. Lo dice el letrero de afuera. Pregunte los detalles; en la mayoría de los carros."),
           ("Gomas", "Nuevas y usadas, de las marcas principales. Arreglamos ponches.")],
    more="Ver los servicios",
    sv_title=["Lo que", "hacemos"],
    sv_lead="Dos bahías en la calle 41 oeste, taller TechNet Professional desde 1995. Llame para el precio.",
    rows=[("Mecánica", "shop/lift.jpg", "Díganos qué hace el carro. Un mecánico certificado lo revisa y le explica cada paso y cada precio antes de empezar.", "Un carro levantado en un elevador de dos columnas en una bahía de Trebol"),
          ("Aceite", "shop/bays.jpg", "Traiga el carro de lunes a sábado. Díganos el año y modelo cuando llame, para tener listo el aceite correcto.", "Dos elevadores azules y un gabinete de herramientas en las bahías de Trebol"),
          ("Gomas", "shop/wheel.jpg", "Gomas nuevas y usadas de las marcas principales. Pregunte qué medidas conseguimos para su carro.", "Una rueda delantera y su goma de cerca en el taller"),
          ("Ponches", "shop/at-the-wheel.jpg", "¿Se le ponchó una goma? Arreglamos ponches. Y si tiene prendida la luz de presión de las gomas, se la revisamos gratis.", "Un mecánico de Trebol trabajando en la rueda trasera de un carro en el elevador")],
    vi_title=["Cómo es", "la visita"], vi_lead="Tres pasos, desde la llamada hasta que se va manejando.",
    steps=[("Usted llama", f"Llame al {PHONE}. Díganos el año, el modelo y qué le pasa al carro. Se recomienda hacer cita."),
           ("Usted viene", f"Traiga el carro a {ADDR1} en Hialeah, de lunes a sábado de 9 am a 4 pm. Hay sala de espera."),
           ("Le explicamos y lo arreglamos", "El mecánico le dice qué encontró y cuánto cuesta antes de empezar, y hace el trabajo en la bahía.")],
    em_title="¿Una luz en el tablero, una goma ponchada o le toca el aceite? Llame al taller.", em_tag="De lunes a sábado",
    em_p="Trebol Auto Services tiene una calificación de 5.0 de 5 en Google.",
    tips=["Tenga a mano el año y el modelo del carro.", "Cuéntenos qué hace el carro: el ruido, la luz del tablero, la goma ponchada.", "Pida cita para que la bahía esté lista cuando llegue."],
    em_alt="Un carro en la bahía de Trebol, entre las columnas azules del elevador",
    ct_title=["Cuéntenos", "qué le pasa", "al carro"], ct_tag="Llame o venga,<br>de lunes a sábado",
    ct_hours="Lun a sáb 9 am a 4 pm, dom cerrado.", directions="Cómo llegar",
    ct_p=f"{ADDR1}, {ADDR2}. Aceptamos tarjetas de crédito y débito y pago con el teléfono. Entrada y parqueo accesibles para silla de ruedas.", ct_alt="La fachada de Trebol Auto Service en la calle 41 oeste",
    ft_lead="Trebol Auto Services. Taller mecánico certificado en la calle 41 oeste de Hialeah, Florida, desde 1995.",
    ft_links=[("#services", "Servicios"), ("#visit", "Cómo es la visita"), ("#call", "Llamar"), ("#contact", "Horario y dirección")],
    ft_note="Sitio de muestra preparado para Trebol Auto Services, no es el sitio oficial. Fotos: del perfil de Google del taller",
    credits="créditos",
    rv_title=["Lo que dicen", "en Google"], rv_lead="En Hialeah desde 1995. Calificación de 5.0 de 5 en Google.",
    reviews=[("Felicidades, excelente servicio.", "Ricardo M., Google", "Servicio", "es"),
             ("Sonny and his team took care of my daughter's car. We were treated with honesty and genuine care. He is incredibly knowledgeable and takes time to explain everything.", "Luis Q., Google", "Honesto", "en"),
             ("This shop is spotless clean, has a waiting room and Sonny (the mechanic) is the most conscious and automobile-knowledgable that I have ever met.", "Richard M., Google", "Limpio", "en"),
             ("Very good, honest mechanic and a lot of clear information!", "Alexis R., Google", "Claro", "en"),
             ("Where my personal car and work's fleet get repaired.", "Pedro P., Google", "Flotas", "en"),
             ("He explains you every step, every price.", "Reseña de Google", "Precios", "en")],
    topics=[("La honestidad sale en 7 reseñas y el mecánico en 11.", "Temas de las reseñas de Google", "Honesto")],
    rv_note="Las citas son de reseñas públicas de Google, en su idioma original.",
    tools=dict(title=["Dos consultas", "rápidas"], lead="¿Tiene prendida la luz de las gomas? ¿Y cuándo le toca el próximo cambio de aceite?",
               tp_h="¿Luz de presión de las gomas?", tp_p="Esa luz (una herradura con un signo de exclamación) quiere decir que una goma está baja o que hay que revisar un sensor. Trebol se la revisa gratis en la mayoría de los carros; pregunte los detalles.",
               tp_call="Llamar para la revisión gratis",
               oil_h="¿Cuándo me toca el cambio de aceite?", oil_p="Ponga su último cambio de aceite. Las millas están en la etiqueta del parabrisas o en el manual del carro.",
               last="Fecha del último cambio de aceite", every="Cambiarlo cada", per="Millas que maneja a la semana",
               miles="millas", calc="Calcular",
               due="Próximo cambio de aceite: alrededor del {d}. Póngalo en su calendario para que no se le olvide.",
               overdue="Ya le toca. Llame al taller.", ics="Agregar a mi calendario", gcal="Google Calendar",
               ev="Cambio de aceite en Trebol Auto Services", ev_d=f"Llame al {PHONE} o venga. Lun a sáb 9 am a 4 pm.",
               bad="Por favor, ponga la fecha y las millas que maneja a la semana."),
    form=dict(title="Pida que le llamen", intro="¿No puede llamar ahora, o el taller está cerrado? Deje su número y qué le pasa al carro, y el taller le llama en horario de trabajo.", name="Su nombre", phone="Teléfono", car="Año, marca y modelo", msg="¿Qué le pasa al carro?",
              send="Enviar", invalid="Por favor, ponga su nombre y un teléfono.", done="Gracias. El taller le va a llamar.",
              fail=f"No se pudo enviar. Por favor, llame al {PHONE}."),
    status=dict(open="Abierto ahora, hasta las {t}", opens_today="Cerrado, abre hoy a las {t}", opens="Cerrado, abre {d} a las {t}", tomorrow="mañana",
                days=["el domingo", "el lunes", "el martes", "el miércoles", "el jueves", "el viernes", "el sábado"], noon="12 pm"),
  ),
}


def schema(t):
    """AutoRepair structured data (schema.org) from the confirmed facts. No aggregateRating: Google does not show
    stars for reviews a business marks up about itself."""
    es = t["lang"] == "es"
    services = (["Mecánica general", "Cambio de aceite", "Gomas nuevas y usadas", "Arreglo de ponches", "Revisión de la luz TPMS"] if es
                else ["Auto repair", "Oil changes", "New and used tires", "Flat tire repair", "TPMS light check"])
    data = {
        "@context": "https://schema.org",
        "@type": "AutoRepair",
        "name": NAME,
        "alternateName": "Trebol Auto Service Inc",
        "description": t["desc"],
        "telephone": "+1-305-825-8144",
        "address": {"@type": "PostalAddress", "streetAddress": "1710 W 41st St, Bay 1 & 2", "addressLocality": "Hialeah",
                    "addressRegion": "FL", "postalCode": "33012", "addressCountry": "US"},
        "areaServed": {"@type": "City", "name": "Hialeah"},
        "foundingDate": "1995",
        "knowsLanguage": ["es", "en"],
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "09:00", "closes": "16:00"}],
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Servicios" if es else "Services",
                            "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in services]},
        "inLanguage": "es" if es else "en",
        "paymentAccepted": "Credit card, debit card, NFC mobile payments",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                           ("Wheelchair-accessible entrance", "Wheelchair-accessible parking lot", "Restroom")],
    }
    if SITE_URL:
        data["url"] = SITE_URL + ("/es/" if es else "/")
        data["image"] = SITE_URL + "/share.jpg"
        data["@id"] = SITE_URL + "/#business"
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def img(r, pid, alt, extra='loading="lazy"', w=1600, h=1067):
    src = f"{r}assets/img/{pid}"
    small = HERE / "demo" / "assets" / "img" / pid.replace(".jpg", "-640.jpg")
    if small.exists():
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


def tools_section(t):
    k = t["tools"]
    title = "".join(f'<span style="--len:{len(x)}">{x}</span>' for x in k["title"])
    every = "".join(f'<option value="{n}"{" selected" if n == 5000 else ""}>{n:,} {k["miles"]}</option>' for n in (3000, 5000, 7500, 10000))
    data = json.dumps(dict(s=k, lang=t["lang"], addr=ADDR_TXT, slug="trebol"), ensure_ascii=False)
    tpms = '<svg class="tl__tpms" viewBox="0 0 64 56" aria-hidden="true"><path d="M14 6C6 14 4 24 6 34c2 10 8 16 14 18h24c6-2 12-8 14-18 2-10 0-20-8-28" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/><path d="M10 50h44" stroke="currentColor" stroke-width="5" stroke-linecap="round" stroke-dasharray="6 6"/><path d="M32 14v18" stroke="currentColor" stroke-width="6" stroke-linecap="round"/><circle cx="32" cy="41" r="3.6" fill="currentColor"/></svg>'
    return f'''<section id="tools" class="l-clip" aria-labelledby="tools-title">
  <div class="tl__head">
    <h2 class="tl__title m-text-2" id="tools-title" data-8b-motion="relay" data-8b-items=":scope > span">{title}</h2>
    <p class="tl__lead m-text-6">{k['lead']}</p>
  </div>
  <div class="tl__grid">
    <div class="tl__card m-surface">
      {tpms}
      <h3 class="m-text-5">{k['tp_h']}</h3>
      <p class="m-text-4 tl__sub">{k['tp_p']}</p>
      <a class="m-btn" href="{TEL}"><span class="m-btn__label">{k['tp_call']}</span>{ARROW}</a>
    </div>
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


TOOLS_JS = "<script>\n(() => {\n  const el = document.getElementById('tl-data'); if (!el) return;\n  const D = JSON.parse(el.textContent), S = D.s;\n    // oil reminder\n  const oil = document.querySelector('#tools [data-oil]');\n  if (oil) {\n    const out = oil.querySelector('[data-out]'), cal = oil.querySelector('[data-cal]'), call = oil.querySelector('[data-call]'), gcal = oil.querySelector('[data-gcal]');\n    const pad = n => String(n).padStart(2, '0');\n    const ymd = d => d.getFullYear() + pad(d.getMonth() + 1) + pad(d.getDate());\n    const today = new Date(); today.setHours(0, 0, 0, 0);\n    oil.last.value = today.getFullYear() + '-' + pad(today.getMonth() + 1) + '-' + pad(today.getDate());\n    let due = null;\n    oil.addEventListener('submit', e => {\n      e.preventDefault();\n      const [y, m, d] = (oil.last.value || '').split('-').map(Number), per = +oil.per.value, every = +oil.every.value;\n      cal.hidden = call.hidden = true; out.className = 'm-text-6';\n      if (!y || !per || per < 1) { out.textContent = S.bad; out.className = 'm-text-6 is-no'; return; }\n      const last = new Date(y, m - 1, d);\n      const byMiles = new Date(last); byMiles.setDate(byMiles.getDate() + Math.round(every / per * 7));\n      const bySix = new Date(last); bySix.setMonth(bySix.getMonth() + 6);\n      due = byMiles < bySix ? byMiles : bySix;\n      if (due <= today) { out.textContent = S.overdue; out.className = 'm-text-6 is-no'; call.hidden = false; return; }\n      const nice = due.toLocaleDateString(D.lang === 'es' ? 'es-US' : 'en-US', { weekday: 'long', month: 'long', day: 'numeric', year: 'numeric' });\n      out.textContent = S.due.replace('{d}', nice);\n      const next = new Date(due); next.setDate(next.getDate() + 1);\n      gcal.href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(S.ev) + '&dates=' + ymd(due) + '/' + ymd(next)\n        + '&details=' + encodeURIComponent(S.ev_d) + '&location=' + encodeURIComponent(D.addr);\n      cal.hidden = false;\n    });\n    oil.querySelector('[data-ics]').addEventListener('click', () => {\n      if (!due) return;\n      const next = new Date(due); next.setDate(next.getDate() + 1);\n      const esc = x => x.replace(/[\\;,]/g, m => '\\\\' + m);\n      const ics = ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//Trebol Auto Services//Oil reminder//EN', 'CALSCALE:GREGORIAN', 'METHOD:PUBLISH', 'BEGIN:VEVENT',\n        'UID:oil-' + ymd(due) + '-' + Date.now() + '@trebol-auto-services', 'DTSTAMP:' + new Date().toISOString().replace(/[-:]/g, '').replace(/\\.\\d+/, ''),\n        'DTSTART;VALUE=DATE:' + ymd(due), 'DTEND;VALUE=DATE:' + ymd(next), 'SUMMARY:' + esc(S.ev), 'DESCRIPTION:' + esc(S.ev_d),\n        'LOCATION:' + esc(D.addr), 'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:' + esc(S.ev), 'TRIGGER:-PT15H', 'END:VALARM',\n        'END:VEVENT', 'END:VCALENDAR'].join('\\r\\n');\n      const url = URL.createObjectURL(new Blob([ics], { type: 'text/calendar;charset=utf-8' }));\n      const a = document.createElement('a'); a.href = url; a.download = 'oil-change-trebol.ics'; document.body.appendChild(a); a.click(); a.remove();\n      setTimeout(() => URL.revokeObjectURL(url), 2000);\n    });\n  }\n})();\n</script>\n"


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
    cov = f"{t['root']}assets/img/shop/shopfront"
    head.append(f'<link rel="preload" as="image" href="{cov}.jpg" imagesrcset="{cov}-640.jpg 640w, {cov}-960.jpg 960w, {cov}.jpg 1280w" imagesizes="(max-width: 760px) 100vw, (max-width: 1180px) 92vw, 1280px" fetchpriority="high">')
    h = h.replace('<meta name="generator" content="8B Templates">', "\n".join(head))

    nav_links = "".join(f'<li><a class="m-btn-3" href="{a}"><span>{b}</span></a></li>' for a, b in t["nav"])
    nav_links += f'<li><a class="m-btn-3" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}"><span>{t["other_label"]}</span></a></li>'
    menu_links = "".join(f'<li><a class="m-text-2" href="{a}">{b}</a></li>' for a, b in t["menu_links"])
    menu_links += f'<li><a class="m-text-2" href="{t["other"]}" hreflang="{t["other_lang"]}" lang="{t["other_lang"]}">{t["other_label"]}</a></li>'
    h = replace_block(h, r'<header id="navigation"', "</header>", f'''<header id="navigation" data-8b-section="navigation">
  <nav class="nav__bar" aria-label="{t['nav'][0][1]}">
    <a class="m-btn-3 nav__brand" href="#opening"><span>{NAME}</span></a>
    <ul class="nav__group">{nav_links}</ul>
    <a class="m-btn-3 nav__phone" href="{TEL}"><span>{PHONE}</span></a>
    <a class="m-btn-2 nav__book" href="{TEL}"><span>{t['call']}</span></a>
    <button class="m-btn-3 nav__menu" type="button" aria-expanded="false" aria-controls="menu"><span>{t['menu']}</span></button>
  </nav>
  <div class="nav__overlay" id="menu" hidden>
    <div class="nav__overlay-top">
      <a class="m-btn-3 nav__brand" href="#opening"><span>{NAME}</span></a>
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
        <div class="op__drift">{img(r, "shop/shopfront.jpg", t['hero_alt'], 'fetchpriority="high"', 1600, 1200).replace('<img ', '<img class="op__img" ')}</div>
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
    <figure class="em__pic m-band">{img(r, "shop/bay-rear.jpg", t['em_alt'], 'loading="lazy"', 1200, 1600)}</figure>
  </div>
</section>''')

    h = h.replace('<section id="emergency"', tools_section(t) + '<section id="emergency"', 1)

    ct_title = "".join(f'<span class="ct__l{i+1}" style="--len:{len(x)}">{x}</span>' for i, x in enumerate(t["ct_title"]))
    h = replace_block(h, r'<section id="contact"', "</section>", f'''<section id="contact" class="l-clip" data-8b-section="contact" aria-labelledby="contact-title">
  <div class="ct__frame"><figure class="ct__band m-band">{img(r, "shop/shopfront.jpg", t['ct_alt'], 'loading="lazy" style="object-position: 50% 62%"', 1600, 1200)}</figure></div>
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
      <span>{ADDR1}<br>{ADDR2}</span>
      <a class="m-link" href="{TEL}">{PHONE}</a>
      <a class="m-link" href="{t['other']}" hreflang="{t['other_lang']}" lang="{t['other_lang']}">{t['other_label']}</a>
    </address>
  </div>
  <div class="ft__rule" data-8b-motion="leader" aria-hidden="true" data-8b-enter="92%"></div>
  <p class="ft__mark m-text-2" aria-label="Trebol"><span style="--len:6">Trebol</span></p>
  <div class="ft__base m-text-4">
    <span>© 2026 {NAME} · Design: <a href="https://8b.com/" style="color:inherit" data-8b-credit>8B</a></span>
    <span>{t['ft_note']} (<a href="{r}credits.html" style="color:inherit">{t['credits']}</a>)</span>
    <a class="m-link" href="{TEL}">{t['call']}</a>
  </div>
</footer>''')

    # palette: the shop's own building (blue walls, the green clover sign, dark lettering) and the yellow lines of its lot
    for k, v in {"--color-1": "#f3f5f9", "--color-2": "#14213d", "--color-3": "#157a3e", "--color-4": "#0f6331",
                 "--color-6": "#3559b8", "--color-7": "#c8cfdc", "--color-8": "#4e5668"}.items():
        h, n = re.subn(k + r": #[0-9a-fA-F]{6};", f"{k}: {v};", h, count=1)
        assert n, k
    # white labels on the green fills, and a yellow-line band from their parking lot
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
#emergency .em__tag { color: #7fd6a0; }
#emergency .em__number, #emergency .em__number:hover { color: #5fd18c; } #emergency .m-star { color: #5fd18c; }
#tools .tl__tpms { width: 56px; height: 49px; color: #e0a100; }
.nav__brand { background: #157a3e; border-color: #157a3e; color: #ffffff; }
@media (hover: hover) { .nav__brand:hover { background: #0f6331; border-color: #0f6331; color: #ffffff; } }
#opening .op__img { object-position: 50% 6%; }
@media (min-width: 640px) and (max-width: 1180px) { .op__star { display: none; } }
#emergency::before, #footer::before { content: ""; display: block; height: 18px; margin: 0 calc(-1 * var(--space-1)) clamp(28px, 4vw, 48px);
  background: repeating-linear-gradient(-45deg, #f2c230 0 12px, #23262d 12px 24px); }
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
  const H = [null, [9, 16], [9, 16], [9, 16], [9, 16], [9, 16], [9, 16]];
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
