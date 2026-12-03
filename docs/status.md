# Where we are (updated 2026-12-03)

Read this first when continuing the business work on a new computer or session.

## Done
- Agency repo set up: `CLAUDE.md` (session rules), `README.md` (setup), client template, secrets policy.
- Service plan and prices (assumptions to test): `docs/service-plan.md`.
- Skills in `.claude/skills/`: our four (client-intake, site-audit, launch-check, content-update) and
  third-party ones (see `.claude/skills/THIRD_PARTY.md`; taste-skill installed with `OVERRIDES.md`).
- Figma MCP registered in `.mcp.json` (each computer signs in once with `/mcp`).
- Prospect research for the Doral/Hialeah/Miami Lakes area (user is in 33178): `prospects/leads-2026-11-30.md`.
- Demo site for the top lead, Pineiro Auto Care (EN + ES), built on the 8B Ferrule template in the shop's red and blue,
  with its own Google photos plus AI images, reviews, call-back form, live open/closed line, "Do you work on my car?"
  checker and oil change reminder: `prospects/pineiro-auto-care/`. Live, unlisted and noindex:
  https://shop-preview-1e484d1c.netlify.app (ES: /es/). Final QA passed 2026-12-01 (Lighthouse 99/100/100).
- 2026-12-01: Pineiro pitched remotely (no visit or call possible): email to pineiroautocare@gmail.com (address
  supplied by Jeremiah) with the /es/ demo link. Waiting for a reply. Backup: Facebook page message, then a mailed letter
  with a QR code to Rodolfo Pineiro at the shop.
- 2026-12-01: Demo site for lead #2, **Trebol Auto Services** (EN + ES), on the 8B Ohmstead template (new design, not Pineiro's) in the shop's
  clover green, with its real shopfront and bay photos from Google, real reviews, free TPMS check and a
  call-back form: `prospects/trebol-auto-services/`. Live, unlisted and noindex: https://shop-preview-09a74e27.netlify.app
  (ES: /es/). Their Google listing's website, trebolautoservice.com, shows a 404 error: that's the pitch.
- 2026-12-03: Demo site for lead #3. "El Patron BarberShop Doral" is now **Elite Barbershop Doral** (Sunbiz LLC 2023,
  same suite, new phone (305) 639-8260). 4.9 from 510 reviews, first on Maps near the shop, no website. Built on the
  8B Undertone template in the shop's black and gold, with its own Google and Booksy photos, real reviews, the service
  menu and Booksy/Call buttons: `prospects/elite-barbershop-doral/`. Live, unlisted and noindex:
  https://shop-preview-e7b3c41a.netlify.app (ES: /es/). Outreach text, DM and email in its README; leave-behind
  `seo-report.html`. Not contacted yet.
- Bilingual outreach drafts (call/visit script + follow-up text) for Pineiro, Trebol, El Patron:
  `prospects/outreach-2026-11-30.md`. Not sent; needs the user's name and number filled in.

## Decisions made
- Static HTML/CSS sites, hosted on Netlify, one folder per client; no WordPress.
- Lead niche: auto repair shops (call/quote-driven, established, many with no website).
- Bilingual English/Spanish is a selling point in this area.
- Demo sites are never published under a real business's name before they agree, with one exception (decided
  2026-11-30): an unlisted demo at a random Netlify address, marked noindex, with the "sample site" note, shared only
  with that owner. Take it down if they say no.
- Password manager: Bitwarden (not set up yet).

## Waiting on the user
- Confirm Pineiro's hours (listings disagree on Saturday) before showing the demo.
- Check leads #1–#5 on Google Maps (open, phone, no website).
- Create Netlify account and Bitwarden vault.
- Decide whether to rename the repo (typo "busniess").
- Review outreach drafts, then visit/call leads #1–#3 and log results in the table at the end of that file.
- Decide whether bilingual is included in the Launch Site (service plan lists multi-language as "not included",
  but the pitches promise EN + ES).
- Repo was made public on 2026-11-30 so a new computer could clone it. Decide whether to make it private again
  (prospect research and demo are visible to anyone while public).

## Next actions
0. Pineiro: if no reply to the email in 4–5 days, send one follow-up and message the Facebook page; offer the mailed letter.
1. Trebol: pitch it (lead with the 404 on their Google listing). Before that: enable Netlify form detection on its
   project and redeploy, and run Lighthouse.
1b. Elite Barbershop Doral: visit the shop (or DM Instagram) with the demo; drafts in its README. Ask the owner list there.
2. If Pineiro is interested: run `client-intake`, move `prospects/pineiro-auto-care` to `clients/pineiro-auto-care`.
3. First real client site → verify setup from a fresh clone (`launch-check`) and build the reusable template.

## Environment notes
- Cloud sessions for this repo can use the "websites-for-busniess" cloud environment (allows MapQuest, Yelp,
  BBB, Miami New Times, Birdeye for prospecting). Local sessions don't need it.
- Local setup: see README "Set up on a new computer".
