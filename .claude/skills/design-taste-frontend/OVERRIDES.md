# Agency overrides for tasteskill

These win over SKILL.md, the references, and the checker's output. They exist because our sites are real
local businesses whose job is to get calls, bookings and quote requests. `CLAUDE.md` rules also win.

## 1. Real contact details (replaces house rule 9)
Client sites show the client's real phone number as a working `tel:` link, their real street address with
number and postcode, and their real email. `.example` stand-ins are only for prospect mockups and demos.
Checker FAILs `phone-number`, `street-number`, `postcode`, `coordinates`, `company-number` and the
`.example`/placeholder checks are **not** to be "fixed" on a client site. Ignore them and list them as
"overridden: real contact details" in the report.

## 2. Photographs (replaces stand-in photo guidance)
- Use the client's own photos, or photos they approve.
- Never present stand-in or stock photos as the business, its staff, its premises or its work.
- Stand-ins are allowed only on prospect mockups and demos, and must be listed in `HANDOFF.md` as
  "replace before launch". `launch-check` fails if any remain.
- A licensed stock photo of a generic subject (e.g. tools, a haircut close-up) is allowed only if the client
  approves it; keep the licence credit.

## 3. The primary action comes first (relaxes house rule 3 and section checks)
- The primary action (call / book / quote) must be visible on the first mobile screen and reachable from
  every section. A sticky phone or booking bar on mobile is allowed.
- "One section per screen" is a guideline. Checker FAILs `one-section`, `section-height`, `screen-height`,
  `screen-short` are advisory: fix them when it costs nothing, ignore them when content needs the room
  (hours, service lists, a quote form).

## 4. Content
Never invent prices, reviews, testimonials, credentials, years in business, stats or services, even to fill a
section the skill wants. Fewer sections beat invented ones. Keep the skill's copy guidance (plain, specific,
no slop words) but use only facts from the client's `CLIENT.md`.

## 5. Motion and weight
Local business pages stay light: hero entrance and hover states are fine; skip "dealt moments" that add
noticeable load time or distract from the primary action on a phone. Respect `prefers-reduced-motion`.

## 6. The gate
The Stop hook that blocked ending a session until the gate passed has been removed. Run the gate manually
when a design pass is finished:

```bash
node .claude/skills/design-taste-frontend/scripts/gate.mjs <page.html | http://localhost:PORT/>
```

Fix open FAILs not covered by sections 1–5, report the rest as overridden. Stop after two gate rounds if
remaining FAILs are only design preferences. The release gate is `launch-check`, not this gate.
`.taste-skill/` build folders are git-ignored.

Requires Node 22+ and Chromium.
