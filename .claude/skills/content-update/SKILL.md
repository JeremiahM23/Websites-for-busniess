---
name: content-update
description: Handle a routine change request from a client ("we close at 4 Friday", "swap the hero photo", "add a holiday announcement"). Use for any client-requested edit to an existing site's content.
---

# Content update

## Inputs
- Client name, the request text, who sent it and when

## Steps
1. Read `clients/<name>/CLIENT.md`. If the sender isn't listed as authorized to request changes → status **blocked**, tell the user; change nothing.
2. Turn the request into one exact change. Resolve relative dates against the date the message was sent ("this Friday" → `YYYY-MM-DD`). A one-off ("close at 4 this Friday") is a dated exception; the regular schedule stays.
3. If the meaning is unclear, ask **one** focused question and stop until answered.
4. Find every place the fact appears (data file, footer, contact page, structured data). Make the smallest edit. Prefer the site's data file over editing layout. Dated exceptions should expire automatically if the site supports it; otherwise add a follow-up to `HANDOFF.md` to remove it.
5. Build and check the rendered page at mobile and desktop widths.
6. Check the permission category in `CLIENT.md`:
   - In the auto-publish list → commit, push, deploy, verify live.
   - Otherwise → deploy preview, send the preview link, ask for approval. Status **ready for review**.
   - Payments, booking integrations, deleting pages → always ask for explicit approval, even if auto-publish seems to cover it.
7. Log in `HANDOFF.md`: request, change, verification, status, how to undo (`git revert <sha>` then redeploy).
8. Reply to the client in plain words: **live**, **ready for review**, or **blocked** — what changed, when any exception ends, and that they can ask to undo it. Mention places we don't control that may also need the change (e.g. Google Business Profile hours).

## Rules
- Don't edit anything the request didn't ask for.
- Don't claim a change is live until you've loaded the live page and seen it.
- Never invent content to fill a request (prices, claims, reviews). Ask.
