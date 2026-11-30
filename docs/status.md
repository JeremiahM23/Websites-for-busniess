# Where we are (updated 2026-11-30)

Read this first when continuing the business work on a new computer or session.

## Done
- Agency repo set up: `CLAUDE.md` (session rules), `README.md` (setup), client template, secrets policy.
- Service plan and prices (assumptions to test): `docs/service-plan.md`.
- Skills in `.claude/skills/`: our four (client-intake, site-audit, launch-check, content-update) and
  third-party ones (see `.claude/skills/THIRD_PARTY.md`; taste-skill installed with `OVERRIDES.md`).
- Figma MCP registered in `.mcp.json` (each computer signs in once with `/mcp`).
- Prospect research for the Doral/Hialeah/Miami Lakes area (user is in 33178): `prospects/leads-2026-11-30.md`.
- Demo site for the top lead, Pineiro Auto Care (EN + ES), tested: `prospects/pineiro-auto-care/`.

## Decisions made
- Static HTML/CSS sites, hosted on Netlify, one folder per client; no WordPress.
- Lead niche: auto repair shops (call/quote-driven, established, many with no website).
- Bilingual English/Spanish is a selling point in this area.
- Demo sites are never published online under a real business's name before they agree.
- Password manager: Bitwarden (not set up yet).

## Waiting on the user
- Confirm Pineiro's hours (listings disagree on Saturday) before showing the demo.
- Check leads #1–#5 on Google Maps (open, phone, no website).
- Create Netlify account and Bitwarden vault.
- Decide whether to rename the repo (typo "busniess").

## Next actions
1. Draft bilingual outreach (script + text message) for Pineiro, Trebol Auto Services, El Patron BarberShop.
2. If Pineiro is interested: run `client-intake`, move `prospects/pineiro-auto-care` to `clients/pineiro-auto-care`.
3. First real client site → verify setup from a fresh clone (`launch-check`) and build the reusable template.

## Environment notes
- Cloud sessions for this repo can use the "websites-for-busniess" cloud environment (allows MapQuest, Yelp,
  BBB, Miami New Times, Birdeye for prospecting). Local sessions don't need it.
- Local setup: see README "Set up on a new computer".
