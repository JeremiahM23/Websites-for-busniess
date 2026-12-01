# Pineiro Auto Care — prospect

Status: **prospect, not a client.** Demo site built 2026-11-30 for the pitch. Not published anywhere.

## Why them
- 5.0 stars from 1,280 reviews (Birdeye), in Hialeah since 2007 (per a directory description — confirm).
- The website link on their listing is `pineiro-auto-care.business.site`. Google shut down all business.site
  websites in 2024, so customers who tap "Website" get nothing.
- Another agency appears to be pitching them (unofficial mockup at `pineiro-auto-care-hialeah.pages.dev`).

## Facts used on the demo (all from public listings)
| Fact | Value | Source |
|---|---|---|
| Phone | (305) 456-6807 | Birdeye structured data |
| Address | 3623 E 4th Ave, Hialeah, FL 33013 | Birdeye |
| Hours | Mon–Fri 8–5, Sat 7–11:30, Sun closed | Owner's own sign on Google (posted ~2024); Birdeye says Sat 8–12; confirm |
| Since | 2007 | Owner's sign on Google: "Desde 2007" |
| Cars | American and Asian only | Owner's sign: "Solo autos americanos y asiáticos" |
| Tagline | Servicio rápido; calidad, garantía y precios bajos | Owner's sign and business card on Google |
| Name | Piñeiro (with ñ) on signs; "Pineiro" on listings | Owner's signs and photos |
| Services | Oil changes, brakes, laser alignment, new tires | Their own listing description on Birdeye |
| Rating | 5.0 · 1,280 reviews | Birdeye |

Not used (unconfirmed): AC repair specialty (mentioned by one reviewer), owner name, prices, the photo of a man the owner posted (not identified).

## Demo (v4, 2026-11-30: built on the 8B "Ferrule" template)
`demo/index.html` (English) and `demo/es/index.html` (Spanish) are written by `build.py` from
`template-ferrule/index.html`, the free MIT plumber template by 8B (https://8b.com/templates/ferrule/). Its CSS,
scroll animation and layout are untouched; the script swaps in Pineiro's content following `template-ferrule/AGENTS.md`.
Edit copy or facts in `build.py`, then run `python3 prospects/pineiro-auto-care/build.py`.

Colors (v4.2): taken from the shop's own building on Google (red signs and fascia, blue walls and columns,
white posts, a checkered stripe): red #e3262f, navy #0d1b3d, royal blue #1f4fb5, white ground #f4f5f7, and a
checkered band over the call section and footer. Spanish uses the word on their sign, "alineamiento".

Sections kept: giant staggered headline over a photo band with the Call button; a dark second screen ("Oil, brakes,
alignment and tires."); the four services as giant words with photos; how a visit goes (3 steps on a line that fills
blue to orange); a huge orange phone number with the 5.0 rating and three call tips; contact with hours and
directions; the "PINEIRO" wordmark footer (keeps the "Design: 8B" credit the MIT template asks for).
Removed because Pineiro has no real material for them: prices, recent jobs, team, the six reviews, FAQ, and the
call-back form (it sent nothing until connected). Add them back once the owner gives real prices, photos and reviews.

View locally:
```bash
cd prospects/pineiro-auto-care/demo
```
```bash
python3 -m http.server 8000
```
Then open http://localhost:8000 (Español at /es/).

### Verified 2026-11-30
- Browser at 1440x900 and 375x812 (EN and ES): no console errors, no missing files, no sideways scroll, the Call button
  inside the first screen on both. The in-app browser runs with reduce motion on, so the scroll scenes were seen in
  their still versions only; open it in a normal browser to see the motion.
- Not checked: tapping Call on a real phone; Firefox (the template's scroll scenes are off there by design).

### Photos
**Cover (`demo/assets/img/owner/cover-ai.jpg`) is an AI-made image of the shop at sunset, supplied by Jeremiah.**
It shows the real building, but its small signs carry invented or garbled text, including services we have not
confirmed ("Mecánica general, Diagnóstico electrónico, Sistema de A/C"). The crop hides most of it. It may be
derived from a customer's Google photo (Frank Quintana). Owner must approve it, or replace it with a real photo, before
launch, and confirm or strike those services.

Five of the shop's own photos, posted by the business on its Google profile ("By owner"), are in
`demo/assets/img/owner/` (sources in `owner-sources.txt`): shopfront by day (contact), lifts (oil
changes), Hunter alignment machine (alignment), alignment rack (call section). Used in the private demo only; ask the
owner to approve them, or send originals, before launch. Brakes and tires still use stand-ins.

### AI images (replace or approve before launch)
Brakes (`demo/assets/img/ai/brakes.jpg`) and tires (`demo/assets/img/ai/tires.jpg`) are AI-made images of generic
shop work, supplied by Jeremiah; they don't claim to be this shop. No Wikimedia stand-ins remain.
Shot list for real photos: a brake job and a tire on the changer in their own bays, the shopfront at sunset.

### Copy to confirm with the owner
Service lines describe each job in general terms; confirm them, plus Saturday hours, before showing.

## Research (2026-11-30): everything public about the business
| Fact | Value | Source |
|---|---|---|
| Legal name | Pineiro Auto Care Corp., active Florida corporation, filed 2018 (an earlier corp of the same name is inactive) | Sunbiz |
| Owner | Rodolfo Pineiro (officer, director and registered agent) | Sunbiz |
| Google rating | 5.0 from 1,215 reviews (1,210 five-star, 4 one-star) | Google Maps |
| Google review topics | cleanliness 63, oil change 29, clean workshop 15, clean place 12, honest workers 7, guaranteed work 3, friendly service 4, wait time 4 | Google Maps |
| Payments | Credit and debit cards | Google Maps (About) |
| Accessibility | Wheelchair-accessible entrance, parking lot and restroom; restroom on site | Google Maps (About) |
| Wi-Fi | Listed | MapQuest/Yelp (confirm) |
| Facebook | facebook.com/p/Pineiro-Auto-Care-100063471731056 (login needed to read) | Facebook |
| Yelp | 7 reviews, about 4 stars, unclaimed; one negative (3 years ago: oil filter not fitted correctly) | Yelp via MapQuest |
| Birdeye | 5.0, about 1,277 reviews, unclaimed | Birdeye |
| Other services listed | diagnostics, A/C service, transmission diagnosis, suspension | Openbay (unconfirmed) |
| Saturday hours | 7:00–11:30 (owner's sign, Google) · 7:30–11:30 (Yelp) · 8–12 (Birdeye) · 8–2 (Yellow Pages) | ask the owner |
| Competition | another agency's mockup at pineiro-auto-care-hialeah.pages.dev (tech style, "1,135 reviews"); a scraper "website" at pineiro-auto-care.com-place.com | search |

On the site now from this research: payments, accessibility, the Facebook link, named Yelp quotes (incl. one in Spanish),
schema.org payment, accessibility and sameAs. Held back until the owner confirms: Wi-Fi, the extra services, the
owner's name.

## Live demo
Unlisted link: **https://shop-preview-1e484d1c.netlify.app** (noindex, random address, sample-site note).
Redeploy after any change (from the repo root, after `python3 prospects/pineiro-auto-care/build.py`):
```bash
npx -y netlify-cli deploy --site eea3dbe9-0d59-4e18-9c0a-125741f27f8d --dir prospects/pineiro-auto-care/demo --prod --no-build
```
If the owner says no, delete the site in Netlify (Project configuration > Delete project).

## SEO (set up 2026-11-30)
- In the page now: title and description with services, city and phone; one h1; alt text on every photo; English and
  Spanish linked with hreflang; schema.org **AutoRepair** data (name, address, phone, hours, services, since 2007,
  Spanish and English) in each language; a 1200x630 share image (`demo/share.jpg`, from the cover); images
  compressed (about 1.6 MB total).
- No review stars in the data on purpose: Google ignores reviews a business marks up about itself, and the 5.0 is
  Birdeye's.
- **At launch**, in `build.py`: set `SITE_URL = "https://their-domain"` and `PUBLISH = True`, then rebuild. That
  removes `noindex` and adds the canonical link, absolute hreflang links, og:url, `sitemap.xml` and `robots.txt`
  (tested with a fake domain).
- **Off-site, biggest local win:** change the website link on their Google Business Profile from the dead
  `business.site` address to the new domain (owner's account), and submit the sitemap in Google Search Console.

## Before it could go live (only if they sign)
- Owner confirms every fact above, hours especially; approves services wording.
- Their photos (shop, bays, team) — biggest visual upgrade.
- Remove the footer's "Sample site" line and the `noindex` meta; replace every stand-in photo.
- Domain, hosting, and update the Google Business Profile website link to it.
- Optional: quote-request form.

## Pitch angle
"Your Google listing's website link is broken — here's what customers could see instead, in English and Spanish."
Lead with the dead link and the 1,280 reviews nobody sees on a site. Don't send the demo URL publicly; show it in person or as screenshots.

## Customer tools (added 2026-12-01)
- **"Do you work on my car?"**: type a make; American and Asian makes say yes (with the Call button), European makes say no, electric-only brands (Tesla, Rivian, Lucid, Polestar) say "call to ask". Lists are `MAKES_*` in `build.py`; confirm with the owner (visit question 14).
- **Oil change reminder**: last change date + interval + miles a week gives the next date (capped at 6 months), with an "Add to my calendar" .ics file and a Google Calendar link. Nothing is sent anywhere; it all runs in the visitor's browser.
