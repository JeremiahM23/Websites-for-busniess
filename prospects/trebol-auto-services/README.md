# Trebol Auto Services — prospect

Status: **prospect, not a client.** Demo site built 2026-12-01 for the pitch (lead #2 in `../leads-2026-11-30.md`).

## Why them
- 5.0 stars on Google (78 reviews, 1 Dec 2026; Birdeye said 88). In Hialeah since 1995, TechNet Professional shop.
- **The website on their Google listing is broken.** Google now lists `trebolautoservice.com`, and it shows a
  "404 – Page Not Found" page (checked 1 Dec 2026). The domain points to Square/Weebly hosting (199.34.228.77), so it
  is probably a lapsed Square Online or Weebly site. Customers who tap "Website" get an error page.
- The leads file said "Facebook page only"; that was from Birdeye. Google's listing has the broken site.
- No other agency mockup found for them (unlike Pineiro).

## Facts used on the demo (fact-checked 2026-12-01)
| Fact | Value | Source |
|---|---|---|
| Legal name | Trebol Auto Service, Inc. (active; 2026 annual report filed) | Florida Sunbiz, doc P93000075004 |
| Owner | Sonny Trujillo, president and registered agent | Sunbiz; "Sonny" also named in 3 Google reviews |
| In business since | 1993: corporation filed 10/25/1993 as Trebol Auto Center Corp., renamed Trebol Auto Service, Inc. in 2011 | Sunbiz. A MapQuest blurb once said "since 1995" (no longer on the page); a 2022 review says "established 30 years ago". Site uses 1993; confirm with Sonny |
| Address | 1710 W 41st St, Bay 1 & 2, Hialeah, FL 33012 | Google, Sunbiz, TechNet (Sunbiz shows this address since 2011, so no "same street for 30 years" claim) |
| Phone | (305) 825-8144 | Google, TechNet, MapQuest |
| Hours | Mon–Sat 9 am–4 pm, Sun closed | Google and the shop's door sign ("MON – SAT 9 AM – 4 PM") in its shopfront photo. MapQuest/Yelp say Mon–Fri 8:30–4, Sat closed: out of date |
| TechNet Professional | current member, listed in TechNet's shop finder | technetprofessional.com/find-shop (searched the address); sign over the door |
| TechNet profile services | Diagnostic, General Repair, Tire, Towing, Electric, Import, Synchrony | TechNet shop finder |
| AATI certified technician | sign by the door | shopfront photo |
| Free TPMS light check | "TPMS light on? We'll check it for FREE (ask us for further details / available on most vehicles)" | banner, shopfront photo |
| Tires | "New & used, most major brands, we repair flats" | banner, shopfront photo |
| Oil change, mechanic, restroom, appointments recommended | Google "About" | Google Maps |
| Payments | credit and debit cards, NFC mobile payments | Google Maps |
| Accessibility | wheelchair-accessible entrance and parking lot | Google Maps |
| Waiting room, clean shop | reviews (Richard M.) | Google reviews |
| Rating | 5.0, 78 reviews | Google Maps, 1 Dec 2026 |
| Review quotes | 8 quotes, exact text incl. original spelling | Google Maps |

On the site from the TechNet profile: diagnostics (a service row) and imports (an FAQ). Not used, ask Sonny first:
towing and "Electric" (could mean electrical work or electric cars), Synchrony financing, the TechNet nationwide warranty
(TechNet advertises 24 months / 24,000 miles for member shops), and "family-run, started with his dad" (one Yelp review).
Removed in the fact-check: "since 1995", "thirty years on the same street", "one certified mechanic", the fleets service
row (based on one review), and invented process lines ("so the right oil is ready", "shows you before the work starts").

## Copy to confirm with the owner
- "A certified mechanic checks it and explains every step and every price before the work starts" and "We explain,
  then fix": based on reviews ("He explains you every step, every price"); confirm it's how they work.
- The four service lines, and whether to add more (brakes, A/C, diagnostics are likely but not confirmed).
- Whether Sonny is the owner, and if he wants his name on the site.

## Demo (v2, 2026-12-01: redesigned on the 8B "Ohmstead" template)
v1 reused Pineiro's Ferrule layout; the user's rule is one design per business, so v2 is a full redesign on a
different free MIT template: Ohmstead by 8B (https://8b.com/templates/ohmstead/), copied to `template-ohmstead/`.
`demo/index.html` (English) and `demo/es/index.html` (Spanish) are written by `build.py`. Edit copy or facts there, then:
```bash
python3 prospects/trebol-auto-services/build.py
```
Look: cream sheets on a dark clover-green ground (from their sign), the building's blue as the accent (step sheet,
buttons, the "Free" tab), a clover mark in the nav and tab icon, Host Grotesk type, photos opening from notched corners.

First screen: the template's photo stage (styled in its CSS but missing from its markup; we added the markup). A cream
sheet over a darkened photo of their bay, with the h1 "Certified auto repair in Hialeah, since 1995", the live
open/closed line, the address, and their real shopfront with the Call button in the photo's notch.

Sections: three steps (call, drive in, we explain then fix) on a blue sheet; "What we fix" with six services and a
sticky photo frame (repairs, oil changes, tire pressure light, tires, flats, work vehicles); "A spotless shop with a
waiting room"; the free tire-pressure-light check over their own "We'll check it for FREE" banner; "Why drivers keep
coming back" checklist (TechNet, AATI, since 1995, explained prices, 5.0); FAQ from listing facts; "Light on the dash?"
phone stage; eight real Google review quotes; call-back form (Netlify Forms) over the shopfront; "Trebol" wordmark
footer. Removed (no real material): prices, team.

### Photos
All from the Trebol listing on Google Maps (`demo/assets/img/shop-sources.txt`). The shopfront photo appears to be posted
by the business; the Camaro photos may be a customer's. Private demo only: owner must approve them or send his own
before launch. No AI images, no stock photos.

### Verified 2026-12-01
- v2, local and live, EN and ES, at 1440x900 and 375x812: no console errors (after fixing the template's scroll-spy,
  which broke on the Español link), no missing images, no sideways scroll, Call button on the first screen, phone link
  `tel:+13058258144`, live open/closed line. Scroll motion seen only in its still version (in-app browser has reduce
  motion on). v2 has no oil reminder (that tool is Pineiro's).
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

## Design skills pass (2026-12-01)
Skills run: impeccable (polish + craft floor; its launcher downloads a binary, so its "launcher unavailable" path was
used and its detector did not run), mobile-native, emil-design-eng, design-taste-frontend (`consistency.mjs`, the
gate's checker, at 1440 and 390 px).
Fixed: body and label contrast to 7:1 (`--color-3` #4a4c47, open-now green #155c35, ink on the blue "Free" tab);
sharper photos (1920 px shopfront and lift, `sizes` per placement, including the tall phone crops); thumb-sized
footer and inline links; a skip link; no gray tap flash, no double-tap delay, unselectable button labels;
press feedback (scale .97, 140 ms ease-out); themed text selection, scrollbar, caret and form accent; a theme-color
for the phone status bar.
Checker FAILs left on purpose: real phone, street and postcode (OVERRIDES §1); section height, one-section,
hero-screen, flush, off-grid, container-edges and other layout rhythm items from the Ohmstead template (OVERRIDES §3,
advisory); button-shape (the template's clip-path hover fill); "collide" on phones (the rooms list scrolls under the
sticky photo frame by design, a moment at a time). Not checked: real-phone feel (tap, keyboard), scroll motion (the
in-app browser has reduced motion on).

## Logo (2026-12-01)
The menu bar and footer use `trebol-auto-service.svg`, a vector logo supplied by Jeremiah (copy in `logo-source/`):
green #087449 swoosh and badge, white clover, near-black #181a1b lettering. `demo/assets/img/trebol-logo.svg` is that
file unchanged; `trebol-logo-light.svg` is the same file with cream letters and a lighter green for the dark footer.
Earlier attempts (a trace of their old Weebly `tas-logo.png`, kept in `logo-source/` with `trace-logo.py`) are no
longer used. At launch, ask Sonny to confirm the logo (or send his master file).
Their archived site (about, services, contact pages from May 2024) is another source to mine for facts.

## Owner's name (2026-12-03)
Per Jeremiah: don't name the owner, on the site or in outreach. Removed from our copy, and the two review quotes that
named him were swapped for other sentences from the same reviews (Luis Q., Richard M.), quoted as written.
