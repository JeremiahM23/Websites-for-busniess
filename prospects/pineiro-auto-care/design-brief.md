# Pineiro Auto Care: surface brief (demo homepage)

Mode: Persuade. Visitor: a Hialeah driver on a phone who wants the car fixed; success is a tap on the phone number.
Not shipped: this file stays out of `demo/`.

## Direction contract (v2, 2026-11-30: "modern", replaces the painted-sign version)

THESIS: A modern service brand for a neighborhood shop: the site tells you, live, whether the shop is open right now
and puts the call one tap away. Refuses both the dated auto-shop template (stock hero, red banner, icon cards) and
the dark-with-neon "tech" cliché.

OWN-WORLD: Cool light grey ground (#eef0f2), graphite ink (#0c0f14), one cobalt (#1f45ff) that drenches the
services section and fills the primary buttons. Geist for everything, Geist Mono for hours and numbers. Large
radii (24-32px) on photos and cards, pill buttons, hairline borders, no gradients, no glass.

STORY: Visitor sees what and where, sees "Open now" (or when it opens), taps Call. Scrolls: services with a photo
for each, proof (5.0 from 1,280 reviews), hours and location cards, then the number again.

FIRST VIEWPORT: Left: live status pill, a three-line headline "Auto repair / in Hialeah." at up to 120px, one line
of services, Call (cobalt pill) and Get directions (outline pill), a fact row. Right: tall rounded shop photo with a
solid card for today's hours. Phone: headline, status, both buttons inside the first screen.

FORM: Modern service brand, decided by Claude per the user's standing rule (no option rounds); seed: none (pinned)
"it needs to be modern". Signature: live open/closed status; headline lines rise from a mask (GSAP), hero photo drifts
slower than the scroll.

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md,
and every shipping raster carrying its provenance.

## Skills used
- impeccable: direction contract, craft floor (no eyebrow labels; themed selection, focus and scrollbar; light chosen from the use scene: a driver outdoors on a phone).
  Its launcher was not run (it downloads a binary); followed its "launcher unavailable" path.
- design-taste-frontend: copy rules (copy-lint), equal edges, real photos only as listed stand-ins, layout checker.
- gsap-core / gsap-timeline / gsap-scrolltrigger / gsap-performance: masked line reveal, scrubbed photo drift,
  scroll-triggered reveals, matchMedia for reduced motion, transforms only.
- transitions-dev: motion tokens, learn-more hover on links, text swap for the live status.
- emil-design-eng: press scale on buttons, hover only on hover devices, strong ease-out.
- Not applicable: extract-design (Pineiro has no site to extract), react-bits (React library; this is a static site).
