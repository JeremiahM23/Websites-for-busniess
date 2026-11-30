---
name: client-intake
description: Start a new client or fill gaps in an existing client's facts. Use when the user names a new business to build for, or when a client's CLIENT.md has unfilled fields that block work.
---

# Client intake

## Inputs
- Business name (becomes `clients/<kebab-name>/`)
- Whatever the user has: existing site URL, Google Business Profile, social pages, logo/photos, notes from a call

## Steps
1. If `clients/<name>/` doesn't exist: `cp -r clients/_template clients/<name>`.
2. Review everything available **before asking anything**: existing site, Google listing, provided assets. Record what you learn in `CLIENT.md`, citing the source (e.g. "phone: from Google listing").
3. List only the missing facts that change the work. Required to start building:
   - Who the customer is and what they come to do
   - The one primary action and its exact destination (booking URL, phone number, form recipient email)
   - Services offered (their words), service area, hours
   - Who can request changes and who approves publishing
   - Logo and photos, or permission to use ones from their existing site
   Nice to have (don't block on): brand colors, testimonials they've approved, prices they want shown.
4. Ask the user for the missing required facts in one short list.
5. Write a plan of 5 lines or fewer in `HANDOFF.md` → "Next action": pages, primary action, what's reused from `templates/`.

## Rules
- Never invent prices, reviews, credentials, licenses, years in business or services. Missing = leave out or mark `MISSING`.
- Reviews/testimonials only if the client approves using them, with the reviewer's name as they appear publicly.
- No credentials in these files. Note the password manager entry name only.

## Done when
Every required field in `CLIENT.md` is filled or explicitly marked `MISSING (asked YYYY-MM-DD)`, and `HANDOFF.md` has the plan. Commit and push.
