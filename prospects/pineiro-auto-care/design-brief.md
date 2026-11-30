# Pineiro Auto Care: surface brief (demo homepage)

Mode: Persuade. Visitor: a Hialeah driver on a phone who wants the car fixed; success is a tap on the phone number.
Not shipped: this file stays out of `demo/`.

## Direction contract

THESIS: The site is the shop's painted sign. Hialeah storefronts sell with hand-painted rótulos: the name, the
services in two languages and the phone number painted big enough to read from the street. The page refuses the
category default (stock hero photo, headline, three service cards).

OWN-WORLD: Lime-washed white wall, chrome-yellow sign field, fire-engine red and deep blue paint. Bungee for
sign lettering with a painted drop shade in a second colour, Yellowtail for one script word, Archivo for reading
text. Square painted panels, keylined photo frames, flat paint, a faint stucco grain. No gradients, no glass.

STORY: Visitor sees the sign (who, what, where), sees the phone number as the biggest thing on the wall and taps it.
Scrolls to the painted service board (English and Spanish pairs), then hours and address, then the number again.

FIRST VIEWPORT: Full-width yellow sign field. Left: PINEIRO / AUTO CARE in red and blue sign letters, script
"Hialeah", one line of services, the phone painted as a red panel button, Get directions beside it. Right: one
keylined shop photo. Phone: sign stacked, the phone panel inside the first screen.

FORM: Painted shop sign (rótulo), option 1 of 4 offered; seed: none (pinned) "Painted shop sign", chosen by the user.
Signature interaction: sign words and board rows are brush-painted in left to right (GSAP clip-path wipe), once.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md,
and every shipping raster carrying its provenance.

## Skills used
- impeccable: new-world process, direction contract, craft floor (no eyebrow labels, themed selection/focus/scrollbar).
  Its launcher was not run (it downloads a binary); followed its "launcher unavailable" path.
- design-taste-frontend: copy rules (copy-lint), equal edges, real photos only as listed stand-ins, layout checker.
- gsap-core / gsap-timeline / gsap-scrolltrigger / gsap-performance: entrance timeline, scroll-triggered board,
  matchMedia for reduced motion, transforms and clip-path only.
- transitions-dev: motion tokens and the learn-more hover on the directions link.
- emil-design-eng: press scale on buttons, hover only on hover devices, strong ease-out.
- Not applicable: extract-design (Pineiro has no site to extract), react-bits (React library; this is a static site).
