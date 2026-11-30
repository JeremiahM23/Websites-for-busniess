"""Generate es/index.html from index.html. Run after editing the English page: python3 build-es.py"""
import pathlib
src = pathlib.Path('index.html').read_text(encoding='utf-8')
pairs = [
 ('<html lang="en">', '<html lang="es">'),
 ('<title>Pineiro Auto Care — Auto Repair in Hialeah, FL</title>', '<title>Pineiro Auto Care — Taller mecánico en Hialeah, FL</title>'),
 ('content="Oil changes, brakes, laser alignment and new tires in Hialeah. 5.0 stars from 1,280 reviews. 3623 E 4th Ave. Call (305) 456-6807."',
  'content="Cambio de aceite, frenos, alineación láser y gomas nuevas en Hialeah. 5.0 estrellas en 1,280 reseñas. 3623 E 4th Ave. Llame al (305) 456-6807."'),
 ('<link rel="alternate" hreflang="es" href="es/">', '<link rel="alternate" hreflang="en" href="../">'),
 ('href="styles.css"', 'href="../styles.css"'),
 ('Skip to content', 'Saltar al contenido'),
 ('Sample website prepared for Pineiro Auto Care · not the official site', 'Sitio de muestra preparado para Pineiro Auto Care · no es el sitio oficial'),
 ('aria-label="Pineiro Auto Care, home"', 'aria-label="Pineiro Auto Care, inicio"'),
 ('aria-label="Main"', 'aria-label="Principal"'),
 ('>Services</a>', '>Servicios</a>'),
 ('>Hours &amp; location</a>', '>Horario y ubicación</a>'),
 ('<a class="lang" href="es/" hreflang="es" lang="es">Español</a>', '<a class="lang" href="../" hreflang="en" lang="en">English</a>'),
 ('Auto repair · Hialeah, FL', 'Taller mecánico · Hialeah, FL'),
 ('Oil changes, brakes, alignment and tires in Hialeah', 'Cambio de aceite, frenos, alineación y gomas en Hialeah'),
 ('Call to tell us what your car needs, or drive in to East 4th Avenue Monday to Saturday.',
  'Llámenos y díganos qué necesita su carro, o venga a la East 4th Avenue de lunes a sábado.'),
 ('Get directions', 'Cómo llegar'),
 ('aria-label="Reviews and hours"', 'aria-label="Reseñas y horario"'),
 ('from 1,280 customer reviews on', 'en 1,280 reseñas de clientes en'),
 ('<span>Mon – Fri</span>', '<span>Lun – Vie</span>'),
 ('<span>Saturday</span>', '<span>Sábado</span>'),
 ('<span>Sunday</span><span>Closed</span>', '<span>Domingo</span><span>Cerrado</span>'),
 ('What we work on', 'Nuestros servicios'),
 ('The four jobs we do most. If your car needs something else, call and ask.',
  'Los cuatro trabajos que más hacemos. Si su carro necesita otra cosa, llame y pregunte.'),
 ('<h3>Oil changes</h3>', '<h3>Cambio de aceite</h3>'),
 ('Fresh oil and a new filter to keep the engine running as it should.', 'Aceite nuevo y filtro nuevo para que el motor funcione como debe.'),
 ('<h3>Brakes</h3>', '<h3>Frenos</h3>'),
 ("Squealing, grinding or a soft pedal? Bring it in and we'll check the brakes.", '¿Chillan, raspan o el pedal está suave? Tráigalo y revisamos los frenos.'),
 ('<h3>Laser alignment</h3>', '<h3>Alineación láser</h3>'),
 ('Car pulling to one side or the wheel off-center? We align it with laser equipment.', '¿El carro se va hacia un lado o el timón está torcido? Lo alineamos con equipo láser.'),
 ('<h3>New tires</h3>', '<h3>Gomas nuevas</h3>'),
 ("New tires sold and installed. Call to check what's in stock for your car.", 'Venta e instalación de gomas nuevas. Llame para saber qué hay disponible para su carro.'),
 ("Not sure what's wrong? Describe it on the phone.", '¿No sabe qué tiene? Explíquenos por teléfono.'),
 ('>Call (305) 456-6807', '>Llame al (305) 456-6807'),
 ('Call (305) 456-6807</a>', 'Llame al (305) 456-6807</a>'),
 ('Hours and location', 'Horario y ubicación'),
 ('Opening hours', 'Horario'),
 ('<th scope="row">Monday</th>', '<th scope="row">Lunes</th>'),
 ('<th scope="row">Tuesday</th>', '<th scope="row">Martes</th>'),
 ('<th scope="row">Wednesday</th>', '<th scope="row">Miércoles</th>'),
 ('<th scope="row">Thursday</th>', '<th scope="row">Jueves</th>'),
 ('<th scope="row">Friday</th>', '<th scope="row">Viernes</th>'),
 ('<th scope="row">Saturday</th>', '<th scope="row">Sábado</th>'),
 ('<th scope="row">Sunday</th><td>Closed</td>', '<th scope="row">Domingo</th><td>Cerrado</td>'),
 ('Car acting up? Call the shop.', '¿Problemas con el carro? Llame al taller.'),
 ('<a class="btn btn-ghost" href="es/" hreflang="es" lang="es">Ver en español</a>', '<a class="btn btn-ghost" href="../" hreflang="en" lang="en">View in English</a>'),
 ('Sample site · not affiliated with or published by Pineiro Auto Care', 'Sitio de muestra · no afiliado ni publicado por Pineiro Auto Care'),
 ('aria-label="Quick actions"', 'aria-label="Acciones rápidas"'),
 ('>Call now</a>', '>Llamar</a>'),
 ('>Directions</a>', '>Cómo llegar</a>'),
]
out = src
for a, b in pairs:
    if a not in out: raise SystemExit(f'not found: {a[:60]}')
    out = out.replace(a, b)
out = out.replace('8:00 am – 5:00 pm', '8:00 a.m. – 5:00 p.m.').replace('8:00 am – 12:00 pm', '8:00 a.m. – 12:00 p.m.')
pathlib.Path('es').mkdir(exist_ok=True)
pathlib.Path('es/index.html').write_text(out, encoding='utf-8')
print('wrote es/index.html')
