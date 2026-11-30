# Piñeiro demo: ready-to-present checklist

Work top to bottom. Present only when every box in sections A–D is ticked.
Who: **C** = Claude does it, **J** = Jeremiah does it.

## A. Content that sells
- [ ] **C** Reviews section with 4–6 short, real quotes from their Google reviews (first name only, "Google review"),
      replacing the template's invented ones. Marked "confirm with owner".
- [ ] **C** "Since 2007" strip: their real sign photo, "Servicio rápido", "American and Asian cars only",
      "calidad, garantía y precios bajos" (guarantee wording held back until the owner explains it).
- [ ] **C** Rewrite "How a visit goes" step 3 and the three call tips so every line says something concrete.
- [ ] **C** Spanish page read through as a Hialeah customer would read it (gomas, carro, alineamiento, usted).
- [ ] **C** Map/directions block with the address, hours and a "Get directions" button near the end.

## B. Works like a real business site
- [ ] **C** Call-back form (name, phone, car, what's wrong) wired for Netlify Forms, so it works the day it's hosted.
- [ ] **C** Live "Open now / Closed, opens at…" line from their hours (Miami time), in both languages.
- [ ] **C** Favicon and app icon: red "P" like their sign.
- [ ] **C** Every link and button checked: Call, Directions, Español/English, menu, footer, credits page.

## C. Quality checks
- [ ] **C** Watch the scroll animation in a normal browser (the in-app one has reduce motion on) and fix anything
      that jumps or overlaps.
- [ ] **C** Phone, tablet and desktop pass in both languages: nothing overlaps, nothing scrolls sideways,
      Call is on the first screen.
- [ ] **C** Speed and accessibility check (Lighthouse or equivalent): fix anything below 90.
- [ ] **J** Open it on your own phone and tap Call, Directions and the language switch.

## D. Ready to show
- [ ] **J** Netlify account (free) so the demo can live at a private link like `pineiro-demo.netlify.app`
      (still marked noindex). Showing it from a link on your phone beats a laptop.
- [ ] **C** Deploy the demo to that private link once the account exists.
- [ ] **C** Update the outreach script with what we now know (since 2007, American and Asian cars, their sign's words).
- [ ] **C** One-page leave-behind (EN/ES): what he gets, the $1,500 Launch Site and $99/month Care Plan, next steps.
- [ ] **C** List of questions to ask him in person: Saturday hours, A/C and diagnostics, the guarantee, permission
      for the photos and the AI cover.

## E. After he says yes (not before presenting)
Intake → deposit → domain in his name → real photos → confirmed facts → launch switch in `build.py` →
launch-check → Google Business Profile link → Search Console.
