# Pineiro Auto Care: surface brief (demo homepage)

Mode: Persuade. Visitor: a Hialeah driver on a phone who wants the car fixed; success is a tap on the phone number.
Not shipped: this file stays out of `demo/`.

## Direction contract (v3, 2026-11-30: "completely different, use the skills' templates")

THESIS: The shop as you'd see it pulling in: one big photograph of the bay, the essentials in a box on top, then the
four jobs told as chapters while the page holds still. Replaces v2's bento grid and tabs entirely.

OWN-WORLD: design-taste-frontend's kit and templates: hero-photo, in-page-service. Dealt palette steel-orange
(stone #eeeeeb, ink #1c1d1f, workshop orange #c2501b), Hanken Grotesk, ring mark, solid buttons, soft radius.

STORY: See the shop and "Open now", tap Call. Scroll: the four services as pinned chapters with a photo each;
hours, address, rating and phone beside a developing photo of a lift; close with a full-width Call button.

FIRST VIEWPORT: Full-bleed photo of a repair bay; on its calm left side a solid box with the live status, h1
"Auto repair shop in Hialeah", one sentence, Call and Get directions. Phone: photo on top, words and Call below it.

FORM: Template-led (hero-photo + in-page-service), chosen by Claude per the user's standing rule; seed: none
(pinned) "make the whole layout completely different ... look at the templates from the skills".

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md,
and every shipping raster carrying its provenance.

## Skills used
- impeccable: direction contract, craft floor (no eyebrow labels; themed selection, focus and scrollbar; light chosen from the use scene: a driver outdoors on a phone).
  Its launcher was not run (it downloads a binary); followed its "launcher unavailable" path.
- design-taste-frontend: copy rules (copy-lint), equal edges, real photos only as listed stand-ins, layout checker.
- gsap skills: not used in v3; the kit's own moments (pinned-chapters, picture-develops) and motion layer carry the motion.
- transitions-dev: not used in v3 (the kit's motion layer handles hover and press).
- emil-design-eng: press scale on buttons, hover only on hover devices, strong ease-out.
- Not applicable: extract-design (Pineiro has no site to extract), react-bits (React library; this is a static site).
