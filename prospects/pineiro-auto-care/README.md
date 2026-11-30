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

## Demo (rebuilt 2026-11-30 with design-taste-frontend)
`demo/index.html` (English) and `demo/es/index.html` (Spanish, written by hand from the English page).
Built with the skill's full run: kit copied to `demo/assets` (trimmed to what the page uses), gate armed, parts dealt.
- Kind: service. Deal: hero split, nav-split, close-type, footer-dark, rhythm surface-pairs, buttons block, mark stack.
- Palette flour-terracotta (warm off-white, brick-red accent), type Manrope. Moment: word-highlight on the reviews line.
- Sections: hero, services (peek-list: the photo changes with the row), reviews statement, visit (address, hours, map), close and footer.
- Main action everywhere: Call (305) 456-6807 (`tel:+13054566807`); phone call bar on mobile.

View locally:
```bash
cd prospects/pineiro-auto-care/demo
```
```bash
python3 -m http.server 8000
```
Then open http://localhost:8000 (Español at /es/).

### Verified 2026-11-30
- copy-lint: 0 FAIL, 0 WARN (EN and ES).
- Layout checker at 1440, 1024, 820, 768, 390: no findings (EN); ES at 1440, 768, 390: no findings.
- Gate: PASS with 4 waivers in `.taste-skill/waivers.json` (git-ignored): real ZIP and phone (agency override), visit row
  height (design preference), one contrast hit that is the phone call bar over a link mid-scroll.
- Browser: both pages load with no console errors and no missing files after trimming the kit.
- Not checked: tapping Call on a real phone.

### Stand-in photos (replace before launch)
All from Wikimedia Commons (credits in `demo/credits.html`), none of Pineiro's shop: hero (mechanic beside a car on a lift),
oil (dipstick), brakes (hands on a hub; a brake disc in the menu), alignment (suspension work), tires (a tire shop),
visit (a two-post lift). Shot list for the owner: shopfront from the street, the bays from the door, a car on the lift,
the alignment machine, hands on a brake job, the tire rack, the team (only with permission).

### Copy to confirm with the owner
Service lines are general descriptions of each job (oil ready when you arrive, pads and rotors checked, alignment for a car that
pulls, tires fitted in the bay). Confirm each, plus Saturday hours, before showing.

## Before it could go live (only if they sign)
- Owner confirms every fact above, hours especially; approves services wording.
- Their photos (shop, bays, team) — biggest visual upgrade.
- Remove the footer's "Sample site" line and the `noindex` meta; replace every stand-in photo.
- Domain, hosting, and update the Google Business Profile website link to it.
- Optional: quote-request form.

## Pitch angle
"Your Google listing's website link is broken — here's what customers could see instead, in English and Spanish."
Lead with the dead link and the 1,280 reviews nobody sees on a site. Don't send the demo URL publicly; show it in person or as screenshots.
