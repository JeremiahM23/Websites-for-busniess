---
name: launch-check
description: Pre-launch test before calling a client site ready or after any change to its primary action, forms, booking links or hosting. Verifies setup from a fresh clone and tests the main customer action end to end on mobile and desktop.
---

# Launch check

## Inputs
- Client name; the deploy preview URL (or live URL after launch)
- `clients/<name>/CLIENT.md` for the primary action and its exact destination

## Steps
1. **Fresh clone:** clone the repo into a temp directory, follow only `HANDOFF.md` → "Run locally". If any step is missing or wrong, fix the instructions, not just your local setup.
2. **Build:** production build succeeds with no errors.
3. **Content scan:** grep the built output for `MISSING`, `TODO`, `lorem`, `<...>` placeholders, `example.com`. Any hit = fail. Also fail if `HANDOFF.md` lists any stand-in photo marked "replace before launch".
4. **Links:** script-check all internal links and images return 200.
5. **Primary action, mobile (Playwright iPhone viewport) and desktop:**
   - Call: `tel:` href equals the number in CLIENT.md
   - Booking: link opens the exact calendar/service in CLIENT.md (follow it, confirm business name on the page)
   - Form: submit a clearly marked test entry on the deploy preview; confirm it reached the provider. **Ask the user to confirm the email arrived in the owner's inbox** — you can't see that inbox.
6. **Consistency:** phone, hours, address identical on every page and in the structured data.
7. **Real device:** emulation is not a real phone. Before first launch, ask the user to tap the main action on an actual phone and confirm.
8. Record results in `HANDOFF.md` log: each check pass/fail, how it was verified, what still needs a human.

## Done when
All checks pass, the real-device and inbox confirmations are recorded, and the handoff log is committed and pushed. A site with a failing primary action is not ready, however it looks.
