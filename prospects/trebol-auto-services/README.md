# Trebol Auto Services — prospect

Status: **prospect, not a client.** Demo site built 2026-12-01 for the pitch (lead #2 in `../leads-2026-11-30.md`).

## Why them
- 5.0 stars on Google (78 reviews, 1 Dec 2026; Birdeye said 88). In Hialeah since 1995, TechNet Professional shop.
- **The website on their Google listing is broken.** Google now lists `trebolautoservice.com`, and it shows a
  "404 – Page Not Found" page (checked 1 Dec 2026). The domain points to Square/Weebly hosting (199.34.228.77), so it
  is probably a lapsed Square Online or Weebly site. Customers who tap "Website" get an error page.
- The leads file said "Facebook page only"; that was from Birdeye. Google's listing has the broken site.
- No other agency mockup found for them (unlike Pineiro).

## Facts used on the demo
| Fact | Value | Source |
|---|---|---|
| Name | Trebol Auto Services (listing); "Trebol Auto Service Inc" on the sign | Google Maps; shopfront photo |
| Phone | (305) 825-8144 | Google Maps |
| Address | 1710 W 41st St, Bay 1 & 2, Hialeah, FL 33012 | Google Maps |
| Hours | Mon–Sat 9 am–4 pm, Sun closed | Google Maps; the door sign in the shopfront photo reads "Mon–Sat 9 AM–4 PM" |
| Since | 1995 | MapQuest description; a 2022 review says "established 30 years ago" |
| TechNet Professional | sign over the door | shopfront photo; MapQuest description |
| AATI certified technician | sign by the door | shopfront photo |
| Free TPMS light check | banner: "TPMS light on? We'll check it for FREE (ask us for further details / available on most vehicles)" | shopfront photo |
| Tires | banner: "Tires: new & used, most major brands, we repair flats" | shopfront photo |
| Oil change, mechanic, restroom | Google "About" | Google Maps |
| Appointments recommended | Google "About" | Google Maps |
| Payments | credit and debit cards, NFC mobile payments | Google Maps |
| Accessibility | wheelchair-accessible entrance and parking lot | Google Maps |
| Waiting room | review (Richard M.) | Google review |
| Mechanic's name | "Sonny" (in 3 reviews) | Google reviews; only shown inside the quotes |
| Fleets | "my personal car and work's fleet get repaired" (Pedro P.) | Google review |
| Review topics | honesty 7, mechanic 11 | Google Maps |

Not used (unconfirmed): owner's full name and legal entity (not found on Sunbiz by search), prices, any warranty
(TechNet shops often offer a nationwide warranty, but nothing says Trebol does), custom work (one visitor post about a
custom steering wheel), the man in the gym-pose photo (not identified).

## Copy to confirm with the owner
- "A certified mechanic checks it and explains every step and every price before the work starts" and "We explain,
  then fix": based on reviews ("He explains you every step, every price"); confirm it's how they work.
- The four service lines, and whether to add more (brakes, A/C, diagnostics are likely but not confirmed).
- Whether Sonny is the owner, and if he wants his name on the site.

## Demo
`demo/index.html` (English) and `demo/es/index.html` (Spanish) are written by `build.py` from `template-ferrule/`
(the free MIT "Ferrule" template by 8B, same base as the Pineiro demo). Edit copy or facts in `build.py`, then:
```bash
python3 prospects/trebol-auto-services/build.py
```
Look: the shop's own colors — building blue `#3559b8`, clover green `#157a3e` (buttons, brand pill), dark navy
`#14213d`, a yellow-and-black stripe from their parking-lot lines, a four-leaf clover replacing the template's
asterisk, and the clover as the tab icon. The cover is their real shopfront, cropped so the TREBOL sign, TechNet sign
and both banners show.

Sections: hero (shopfront, "Certified auto repair in Hialeah", live open/closed line, Call); dark second screen
("Repairs, oil, tires and flats.", free TPMS check, tires); four services as giant words with photos; how a visit goes;
real Google reviews; "Two quick checks" (TPMS light explainer with a Call button, oil change reminder with calendar
file); big phone number; contact with hours, address, payments and a call-back form (Netlify Forms); footer wordmark.

### Photos
All from the Trebol listing on Google Maps (`demo/assets/img/shop-sources.txt`). The shopfront photo appears to be posted
by the business; the Camaro photos may be a customer's. Private demo only: owner must approve them or send his own
before launch. No AI images, no stock photos.

### Verified 2026-12-01
- Local and live, EN and ES, at 1440x900 and 375x812: no console errors, no missing images, no sideways scroll, Call
  button on the first screen, phone link `tel:+13058258144`, live "Open now, until 4 pm" line.
- Oil reminder works (Spanish date, calendar link). Scroll motion seen only in its still version (in-app browser has
  reduce motion on).
- Not checked: Lighthouse; tapping Call on a real phone; the call-back form live (Netlify form detection may need turning
  on for this new site: Netlify > Project configuration > Forms > Enable form detection, then redeploy).

## Live demo
Unlisted link: **https://shop-preview-09a74e27.netlify.app** (Spanish: /es/). noindex, random address, sample-site note.
Netlify project id `82f1c070-d2a6-4d8e-aeb4-a01535fa96a0`. Redeploy after a change (from the repo root):
```bash
npx -y netlify-cli deploy --site 82f1c070-d2a6-4d8e-aeb4-a01535fa96a0 --dir prospects/trebol-auto-services/demo --prod --no-build
```
If the owner says no, delete the project in Netlify.

## At launch (only if they sign)
In `build.py` set `SITE_URL` and `PUBLISH = True`, rebuild (removes noindex, adds canonical, sitemap, robots). Replace
the broken `trebolautoservice.com` — best: point that same domain at the new site, so the Google listing link starts
working with no change on Google's side (needs access to his domain account). Remove the "Sample site" note.

## Pitch angle
"The website button on your Google listing opens an error page. Here's what customers could see instead, in Spanish and
English." Lead with the 404 (show it on the phone), then the demo. Mention the free TPMS check banner and TechNet sign
are now on the site too.
