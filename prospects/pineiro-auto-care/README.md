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
| Hours | Mon–Fri 8–5, Sat 8–12, Sun closed | Birdeye (another directory says Sat 7–11:30; confirm) |
| Services | Oil changes, brakes, laser alignment, new tires | Their own listing description on Birdeye |
| Rating | 5.0 · 1,280 reviews | Birdeye |

Not used (unconfirmed): "since 2007", AC repair specialty (mentioned by one reviewer), owner name, prices.

## Demo (v3, 2026-11-30: built on the skill templates)
`demo/index.html` (English) and `demo/es/index.html` (Spanish), both written by `build.py` from one template:
edit copy or facts there, then run `python3 prospects/pineiro-auto-care/build.py`. The live open/closed line reads
its hours from `demo/assets/site.js` (HOURS). Direction and which skill did what: `design-brief.md`.

Built on design-taste-frontend's own templates and kit (`demo/assets`): the full-bleed photo hero (`hero-photo`)
with the text in a box, the service page from `moments/_demo/in-page-service` with **pinned chapters** (the services
section holds on screen while four steps and photos change as you scroll) and **picture-develops** (the shop photo
in the hours section develops in like film). Dealt palette steel-orange (stone grey, workshop orange), type Hanken
Grotesk, ring mark. Sections: hero, services, hours and the shop (with the 5.0 rating and a live open/closed line),
close with a full-width Call button, footer columns. Phone: call bar at the bottom.

View locally:
```bash
cd prospects/pineiro-auto-care/demo
```
```bash
python3 -m http.server 8000
```
Then open http://localhost:8000 (Español at /es/).

### Verified 2026-11-30
- copy-lint (design-taste-frontend): 0 FAIL, 0 WARN on both pages.
- Layout checker at 1440, 1024, 820, 768, 390: hero fits the first screen; remaining notes are the pinned section's
  static fallback height (1.76 screens) and a sliver of the next section showing, both design preferences.
- Browser at 1440x900 and 375x812, EN and ES: no sideways scroll, no missing files; Call is in the first screen;
  the live status reads correctly. The in-app browser runs with "reduce motion" on, so the pinned chapters were seen
  in their static fallback only; the moving version was not watched.
- Not checked: tapping Call on a real phone; the impeccable finish review (its launcher downloads a binary, not run).

### Stand-in photos (replace before launch)
Wikimedia Commons, credited in `demo/credits.html`: hero (mechanic beside a car on a lift), oil (dipstick),
brakes (hands on a hub), alignment (suspension work), tires (a tire shop). Shot list for the owner: shopfront and
its sign from the street, the bays from the door, a car on the lift, the alignment machine, hands on a brake job,
the tire rack, the team (with permission).

### Copy to confirm with the owner
Service lines describe each job in general terms; confirm them, plus Saturday hours, before showing.

## Before it could go live (only if they sign)
- Owner confirms every fact above, hours especially; approves services wording.
- Their photos (shop, bays, team) — biggest visual upgrade.
- Remove the footer's "Sample site" line and the `noindex` meta; replace every stand-in photo.
- Domain, hosting, and update the Google Business Profile website link to it.
- Optional: quote-request form.

## Pitch angle
"Your Google listing's website link is broken — here's what customers could see instead, in English and Spanish."
Lead with the dead link and the 1,280 reviews nobody sees on a site. Don't send the demo URL publicly; show it in person or as screenshots.
