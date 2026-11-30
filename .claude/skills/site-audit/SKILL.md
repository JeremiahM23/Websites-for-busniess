---
name: site-audit
description: One-page audit of a prospect's or client's existing website, focused on whether a customer on a phone can complete the main action (call, book, request a quote). Use as a sales lead-in or before redesigning an existing site.
---

# Site audit

## Inputs
- Site URL (and Google Business Profile URL if known)
- The business type, so you know what the main customer action should be

## Steps
1. Load the site with Playwright at an iPhone viewport (`devices['iPhone 13']`) and at desktop 1440×900. Take one screenshot of each above the fold. (On a fresh computer: `npx playwright install chromium` first.)
2. Check, and record pass/fail with evidence:
   - Main action visible without scrolling on mobile? What is it?
   - Phone number is a working `tel:` link and matches the Google listing
   - Booking/quote link: where does it actually go? (Follow it; don't complete a booking)
   - Contact form exists; note fields. **Do not submit forms on sites we don't run.**
   - Hours, address, phone consistent between site and Google listing
   - HTTPS, page title and description present, obvious broken links/images (check internal links with a script)
   - Mobile load: rough time to usable page; anything that blocks it (huge images, pop-ups)
3. Write `prospects/<name>/audit-YYYY-MM-DD.md` (or `clients/<name>/` if already a client): top 3 problems ranked by lost calls/bookings, each with the evidence and the fix in one sentence. Then the full checklist. One page.

## Rules
- Report what you observed, not guesses. If you couldn't check something, say so.
- Keep the tone factual; the owner may read it.
- Screenshots: keep at most two small ones in the repo; don't commit full-page captures.

## Done when
The audit file exists, every checklist item is pass / fail / couldn't check, and it's committed.
