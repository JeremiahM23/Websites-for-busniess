# Elite Barbershop Doral: prospect

Status: **prospect, not a client.** Demo built 2026-12-03 (lead #3 in `../leads-2026-11-30.md`, listed there as
"El Patron BarberShop Doral"). Not contacted yet.

## Why them
- First organic result on Google Maps for "barbershop near 7902 NW 36th St" (two paid ads above), 4.9 from 510 reviews.
- **No website.** The Google listing says "Add website"; its only link is "Book online" (Booksy). People who Google
  "elite barbershop doral prices / hours / near me" (autocomplete suggestions) land on directories.
- Hammer & Nails Doral, across the street at 7901 NW 36th St, has its own site; so does ManCave For Men.
- Full audit: `audit-2026-12-03.md`. Leave-behind (Spanish, printable): `seo-report.html`.

## Name change: El Patron is now Elite
- Searching "El Patron BarberShop Doral" on Google Maps opens the Elite Barbershop Doral listing at the same suite.
- Sunbiz: ELITE BARBERSHOP DORAL LLC, doc L23000442618, filed 2023-09-22, active, 7902 NW 36th St #6, Doral 33166;
  annual reports 2024 to 2026.
- One barber's Booksy photo shows an "El Patron Barbershop" shirt at the same pool table.
- The leads file's phone, (305) 764-5766, is out of date. Listing and business card: (305) 639-8260.

## Facts used on the demo (checked 2026-12-03)
| Fact | Value | Source |
|---|---|---|
| Legal name | Elite Barbershop Doral LLC, active | Florida Sunbiz, L23000442618 |
| Address | 7902 NW 36th St, Suite 6, Doral, FL 33166; floor 1, Boykin Center | Google Maps ("suit# 6", "Floor 1 Boykin Center"), Sunbiz |
| Phone | (305) 639-8260 | Google Maps, business card photo |
| Hours | Mon to Sat 9 am to 8 pm, Sun 10 am to 3 pm | Google Maps (Booksy's shop page says 8 am to 8 pm: ask) |
| Rating | 4.9, 510 reviews | Google Maps, 2026-12-03 |
| Booksy | 5.0, 883 reviews, 5 barbers | booksy.com shop page 1134712 |
| Tagline | "Exclusivos como tu imagen" / "Exclusive, like your image" | business card (Google photo) |
| Colours | black and gold, crowned E with laurel | business card, gold sign on the building |
| Services (menu) | men's haircut, kids' haircut, haircut and beard, VIP (cut, beard, eyebrows, mask, mini facial), house call, cut and beard with hot towel, beard shave with hot towel, beard dye, eyebrows, nose wax, relaxer, black mask / mini facial | one barber's Booksy menu |
| Prices | not shown on the site (Booksy from-prices: haircut $30+, cut and beard $45+, VIP $110+, house call $150+ ...) | Booksy |
| Room | pool table, Pac-Man cabinet, ring lights | Booksy cover photo, Google photos |
| Amenities | parking lot, accessible entrance, child friendly, credit cards | Google Maps, Booksy |
| Latino-owned | "Identifies as Latino-owned" (not used on the site) | Google Maps |
| Reviews | 4 quotes, exact excerpts: Daymara N., Gabriel L., Adrian R., Nathalie G. | Google Maps |
| Instagram | @elite_barbershop_doral | business card, Booksy |

Owners are on Sunbiz and Booksy; per the house rule they are **not named** on the site or in outreach, and no quote
that names a barber is used.

## Ask the owner
1. Hours: Google says 9 to 8, Booksy's shop page 8 to 8. Which is right?
2. Walk-ins: one barber's Booksy page says "No walk-ins". Shop-wide?
3. Do all barbers offer VIP and house calls, or only some?
4. Show prices on the site, or keep "prices on Booksy"?
5. Logo master file (the crowned E). The site uses an "Elite" wordmark and a gold E favicon until then.
6. Photo approval: all photos come from their Google and Booksy listings.
7. Is "Designs" (cut-in line designs) a service they want listed? It's shown from a photo.
8. Review count (510) will go stale; update at launch.
9. TikTok or Facebook pages to link?
10. Is the old number (305) 764-5766 dead? If it still rings, list it nowhere.
11. An email address for the contact section and the Google listing.
12. Which booking link: the shop page on Booksy (used now) or one barber's?
13. Do they own a domain? If not, which name do they want?

## Demo
On the 8B "Undertone" hair-salon template (MIT, https://8b.com/templates/undertone/), copy in `template-undertone/`.
`build.py` writes `demo/index.html` (EN) and `demo/es/index.html` (ES):
```bash
python3 prospects/elite-barbershop-doral/build.py
```
Kept from the template: nav, opening, shades (sticky held photo scene), cut, late (word-mask scene), prices, contact,
footer. Removed: consult, chairs, transform, care, and the contact form (Booksy takes bookings).

### Picks (Hallmark record)
- Theme: 8B Undertone by request (house rule: one unused 8B template per demo). The Hallmark deal (Almanac, Ink,
  Hedgerow) didn't fit a black-and-gold barbershop. The build is logged in `../.hallmark/log.json`.
- Job: book (Booksy), with Call next to it. Posture: committed. Shape: stage.
- Colour: the template's tokens swapped for the card's black (#0c0b09) and gold (#c4953a / #d9b45c) on warm cream.
- Hero: black ground, h1 "Exclusive, like your image" with "your image" in gold, gold Book on Booksy and Call, a proof
  line (4.9 from 510 Google reviews, 5.0 from 883 on Booksy, with drawn stars), live open/closed line, and the shop
  floor photo (pool table, barbers at work) bleeding off the right edge with a torn-paper edge (the template's motif).
- Peak (signature): the shop's own room (Booksy cover) seen through the letters of ELITE, held on scroll.
- Close: contact on cream, Book first, then call, directions, three gold torn notes (parking, paying, kids) and the gold
  sign on the building ("look for this").
- Fingerprint vs earlier demos: Pineiro (8B Ferrule: trade/quote layout, call-back form) and Trebol (8B Ohmstead:
  cream sheets on green, steps, FAQ). Elite differs in grammar (editorial stage), hero (black type over photo),
  act order, close (booking on gold, no form) and signature (word mask). No shared layout.

### Photos
All from the shop's Google and Booksy listings: `demo/assets/img/shop-sources.txt`. No stock, no AI images.

### Visual pass, 2026-12-03 (impeccable "bolder" + craft floor)
Changed: hero photo (sign → shop floor, bleeding off the edge with a torn edge; on phones it sits under the buttons with
a torn top edge), gold second line in the h1, rating proof line in the hero, contact off the flat mustard onto cream
with gold notes, sign photo moved to contact, every Book button one gold style (the taste checker flagged three).
Checked local and live, EN and ES at 1440 and 375: Call ends at 412 px of 812 on a phone, no sideways scroll, no
console errors. sloplint still 23 template FAILs per page. Taste checker live: button-styles fixed; new advisory
hero-screen and flush (the photo bleeds to the hero's bottom edge on purpose, OVERRIDES §3).

### Verified 2026-12-03
- Live, EN and ES at 1440x900 and 375x812 (in-app browser): no console errors, no sideways scroll, all images 200
  (four below the fold load lazily), Call bottom at 348 px (EN) / 412 px (ES) of 812 on a phone, menu opens and closes
  with Escape.
- Links: Booksy, Instagram, Maps directions, 8b.com, /es/ all 200. `tel:+13056398260` on both pages.
- SEO: one h1 per page, titles 64/59 chars, descriptions 134/131 chars, all 13 images have alt text, hreflang en/es/
  x-default, BarberShop JSON-LD with phone, geo and hours, og:image share.jpg. Canonical and sitemap only switch on
  with `PUBLISH = True`.
- Consistency: phone, address and hours match on both pages and in the schema. No TODO/lorem/placeholder text.
- Demo-only, not defects: noindex (meta and X-Robots-Tag header), robots.txt Disallow, the sample-site note, the
  "Powered by Netlify" badge Netlify injects.
- Hallmark sloplint (`--render`), each page: 23 FAIL, all template structure (44d x1, 50 x12, 56 x1, 67 x9); 0 in
  our code. 26b waived (no form controls). Remaining REFLEX items are template.
- design-taste-frontend `consistency.mjs`, live: our FAILs fixed (tap size, text contrast, map link, photo upscale).
  Left: OVERRIDES §1 real contact details (street number, postcode, coordinates, phone); §3 advisory rhythm
  (section height, one-section, container edges, row lines, split pair, section gaps); template structure (card
  layout, button shape, heading scale, stagger, tilt, effect kind, no-visual, nav-covers, collide); Netlify badge
  focus-visible (hosting, not our page).
- Not checked: scroll motion (in-app browser has reduced motion on, scenes seen static), tapping Call on a real
  phone, Lighthouse.

## Live demo
Unlisted: **https://shop-preview-e7b3c41a.netlify.app** (Spanish: /es/). noindex, sample-site note in the footer.
Netlify site id `eef52575-2c88-4e14-89e9-d1e53c4c7cbb`. Redeploy from the repo root (delete any `demo/.hallmark`
folder sloplint left first):
```bash
npx -y netlify-cli deploy --site eef52575-2c88-4e14-89e9-d1e53c4c7cbb --dir prospects/elite-barbershop-doral/demo --prod --no-build
```
If they say no, delete the project in Netlify.

## At launch (only if they sign)
Set `SITE_URL` and `PUBLISH = True` in `build.py`, rebuild (removes noindex, adds canonical, robots and sitemap),
remove the sample note, add the domain, and put the site on the Google listing ("Add website"). Then the missing
listings: Yelp, Facebook, Apple Maps (Business Connect), Bing Places, Birdeye; fix or remove the stale Fresha page.

## Change requests after the pitch (content-update)
Each owner request becomes one exact edit in `build.py` (copy dictionary `L` or the constants at the top), rebuilt and
checked at phone and desktop width. Before they sign: redeploy the demo and send the link. After they sign: follow the
publishing permissions in their `CLIENT.md` (moved to `clients/elite-barbershop-doral/`), log each change in
`HANDOFF.md` with how to undo it. Prices, reviews and services only from what they send or approve.

## Skills log
| Skill | What it did |
|---|---|
| client-intake | Facts table and ask-the-owner list above (read from SKILL.md: project skills don't register with the Skill tool when the session opens in the parent folder) |
| site-audit | No site to audit: the hook is "no website on the listing" (`audit-2026-12-03.md`) |
| extract-design | No live site; colours and mark taken from the business card and the gold sign |
| seo-coach, seo-project-setup, local-seo, competitor-analysis, competitive-landscape, keyword-research, keyword-clustering, ai-prompt-research, ai-visibility-audit, link-prospecting | OpenSEO not connected. Same research by web search, Google Maps and autocomplete: Maps position and competitors, keywords (EN/ES) mapped into title and headings, AI answers for "best barbershop in Doral" (EN/ES), missing citations |
| seo-report | OpenSEO `save_report` unavailable; one self-contained HTML leave-behind written instead (`seo-report.html`) |
| hallmark | Deal run and logged, Floor held, stamp and waiver in our CSS, sloplint run (results above) |
| scroll-craft | One peak (ELITE word mask over the room), signature move, fingerprint check vs Pineiro and Trebol |
| impeccable | Launcher not run (binary download); its "launcher unavailable" path and craft floor applied |
| design-taste-frontend | OVERRIDES read, checker run, real FAILs fixed, rest logged by section |
| gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-utils | Not used: the template's CSS scroll-driven animations carry both scenes |
| gsap-performance | Our motion is transform and opacity only; the template's filter/clip-path/scale scenes left as built |
| gsap-react, gsap-frameworks | n/a: static HTML |
| transitions-dev | Press feedback and menu entry (`@starting-style`, 200 ms) |
| transitions-ui-generation | No "being built" reveal: it would undercut "your site, already built" and delay Call |
| emil-design-eng | Press scale .97 at 140 ms ease-out, hover only on mouse devices |
| mobile-native | No tap flash, touch-action, svh, theme-color, safe areas; no inputs, so the 16 px rule doesn't apply |
| transitions-polish | Durations 140/200 ms ease-out, reduced-motion guard |
| playwright-cli | Built-in browser used for the same checks (results above) |
| seo-audit | OpenSEO crawl unavailable; manual audit of title, description, schema, hreflang, alts (results above); descriptions shortened |
| launch-check | Links, call link, content scan, consistency checked live; no form; real-phone tap still needed |
| humanizer | Site copy clean (no dashes, contrasts or stock words); outreach narrowed "top in Doral" to what was checked |
| content-update | Change-request process noted above |
| prompt-master | Proposed prompt fixes reported to Jeremiah, file not edited |

## Outreach (not sent: Jeremiah sends)
Go in person first if possible (barbers rarely answer mid-cut); the text is for after talking, or as an Instagram DM.
No phone or email found other than the shop line. Fill in `[Tu nombre]` / `[número]`.

### Text / Instagram DM (Español)
> Hola, hago páginas web para negocios. Elite sale primero en Google Maps cuando buscan barbería cerca de la 36, con 510 reseñas, pero no tiene
> página web. El que busca "elite barbershop doral precios" o el horario termina en directorios, y Hammer & Nails, aquí
> enfrente, sí tiene la suya. Ya les hice la página nueva, en español e inglés, con sus fotos, su menú y el botón de
> Booksy: https://shop-preview-e7b3c41a.netlify.app/es/
> Se la dejo en su propio dominio y enlazada en su perfil de Google esta misma semana. ¿Le puedo llamar mañana 10 minutos?

### Text / Instagram DM (English)
> Hi, I build websites for businesses. Elite comes up first on Google Maps for barbershops near NW 36th St, with 510 reviews, but
> there's no website on the listing. People searching "elite barbershop doral prices" or your hours end up on
> directories, and Hammer & Nails across the street has its own site. I already built yours, in English and Spanish,
> with your photos, your menu and the Booksy button: https://shop-preview-e7b3c41a.netlify.app
> I can have it live on your own domain and linked from your Google listing this week. Can I call you tomorrow for 10 minutes?

### Email (Español primero)
Asunto: La página web de Elite Barbershop Doral ya está hecha

> Hola,
>
> Hago páginas web para negocios. Elite es la primera barbería en Google Maps cerca de la 36, con 4.9 estrellas y 510
> reseñas, y aun así no tiene página web. Google sugiere "elite barbershop doral prices" y "hours" a quien la busca, y
> esa gente termina en directorios. Hammer & Nails, enfrente, y ManCave For Men tienen la suya.
>
> Ya les hice la página nueva, en español y en inglés:
> https://shop-preview-e7b3c41a.netlify.app/es/
> Tiene las fotos de la barbería, el menú de servicios, reseñas reales, el horario con "abierto ahora", y botones para
> reservar en Booksy, llamar y llegar. En el celular, reservar o llamar está en la primera pantalla.
>
> Esta semana la pongo en su propio dominio y la enlazo en su perfil de Google. Le cambio lo que quiera antes: precios,
> fotos, horario. ¿Le puedo llamar mañana 10 minutos para cerrarlo?
>
> [Tu nombre] · [número]

Subject: Elite Barbershop Doral's website is built

> Hi,
>
> I build websites for businesses. Elite comes up first on Google Maps for barbershops near NW 36th St, with 4.9 stars and 510
> reviews, and there's still no website on the listing. Google suggests "elite barbershop doral prices" and "hours" to
> people looking for you, and they end up on directories. Hammer & Nails across the street and ManCave For Men both
> have their own.
>
> I already built yours, in English and Spanish:
> https://shop-preview-e7b3c41a.netlify.app
> It has the shop's photos, the service menu, real reviews, your hours with an "open now" line, and buttons to book on
> Booksy, call and get directions. On a phone, Book and Call are on the first screen.
>
> This week I can put it on your own domain and link it from your Google listing. I'll change anything first: prices,
> photos, hours. Can I call you tomorrow for 10 minutes to set it up?
>
> [Your name] · [number]
