# Piñeiro demo: ready-to-present checklist

Work top to bottom. Present only when every box in sections A–D is ticked.
Who: **C** = Claude does it, **J** = Jeremiah does it.

## A. Content that sells
- [x] **C** Reviews section with 4–6 short, real quotes from their Google reviews (first name only, "Google review"),
      replacing the template's invented ones. Marked "confirm with owner".
- [x] **C** (done as copy, not a strip: "since 2007" now in the hero, services, reviews and footer) "Since 2007" strip: their real sign photo, "Servicio rápido", "American and Asian cars only",
      "calidad, garantía y precios bajos" (guarantee wording held back until the owner explains it).
- [x] **C** Rewrite "How a visit goes" step 3 and the three call tips so every line says something concrete.
- [x] **C** Spanish page read through as a Hialeah customer would read it (gomas, carro, alineamiento, usted).
- [x] **C** (contact section already has address, hours, phone and Get directions) Map/directions block with the address, hours and a "Get directions" button near the end.

## B. Works like a real business site
- [x] **C** Call-back form (name, phone, car, what's wrong) wired for Netlify Forms, so it works the day it's hosted.
- [x] **C** Live "Open now / Closed, opens at…" line from their hours (Miami time), in both languages.
- [x] **C** (red "P" tab icon done; a separate iPhone home-screen icon is not made) Favicon and app icon: red "P" like their sign.
- [x] **C** Every link and button checked: Call, Directions, Español/English, menu, footer, credits page.

## C. Quality checks
- [ ] **J** (moved to you: the in-app browser runs with reduce motion on, so I can't watch it) Watch the scroll animation in a normal browser (the in-app one has reduce motion on) and fix anything
      that jumps or overlaps.
- [x] **C** Phone, tablet and desktop pass in both languages: nothing overlaps, nothing scrolls sideways,
      Call is on the first screen.
- [x] **C** Speed and accessibility check (Lighthouse or equivalent): fix anything below 90.
      Lighthouse, phone: speed 93, accessibility 100, best practices 100. Desktop: 99/100/100. SEO shows 54 only
      because of the demo's noindex and relative language links; both switch at launch.
- [ ] **J** Open it on your own phone and tap Call, Directions and the language switch.

## D. Ready to show
- [x] **J** Netlify account (free) so the demo can live at a private link like `pineiro-demo.netlify.app`
      (still marked noindex). Showing it from a link on your phone beats a laptop.
- [x] **C** Deploy the demo to that private link once the account exists.
      Live (unlisted, noindex): https://shop-preview-1e484d1c.netlify.app (Spanish: /es/). Netlify site id
      eea3dbe9-0d59-4e18-9c0a-125741f27f8d. Badge turned off, form detection on; the call-back form was tested live
      and works (one "TEST - setup check" entry in Netlify > Forms, safe to delete).
- [x] **C** (`prospects/outreach-2026-11-30.md`, with a 2-minute show-it-on-your-phone order) Update the outreach script with what we now know (since 2007, American and Asian cars, their sign's words).
- [x] **C** (`leave-behind.html`: Spanish front, English back; open it and print, or show it on your phone; fill in your name, number and the demo link) One-page leave-behind (EN/ES): what he gets, the $1,500 Launch Site and $99/month Care Plan, next steps.
- [x] **C** (`visit-questions.md`, 10 questions in Spanish and English) List of questions to ask him in person: Saturday hours, A/C and diagnostics, the guarantee, permission
      for the photos and the AI cover.

## Notes
- The leave-behind includes English + Spanish in the $1,500. `docs/service-plan.md` still lists multi-language as
  "not included": update the plan if bilingual is now standard for this area.
- Rating now cited from Google (5.0, 1,215 reviews on Google Maps, 30 Nov 2026), shown as "more than 1,200".
- Google's listing also shows Saturday 7:00–11:30 AM, matching the owner's sign (Birdeye says 8–12).
- The form posts to Netlify Forms; on the local test server it shows the honest "didn't send, please call" message.

## Final check (2026-12-01, after the car checker and oil reminder)
- Lighthouse on the live Spanish page: phone 99 speed / 100 accessibility / 100 best practices; desktop 99/100/100.
- Live EN and ES at 375, 768 and 1440 px: no sideways scroll, nothing off-screen, Call visible on the first screen, new section fits, no console errors.
- Left for Jeremiah: the C-section phone test (also tap "Add to my calendar"), and fill in name and number on the leave-behind and texts.

## E. After he says yes (not before presenting)
Intake → deposit → domain in his name → real photos → confirmed facts → launch switch in `build.py` →
launch-check → Google Business Profile link → Search Console.
