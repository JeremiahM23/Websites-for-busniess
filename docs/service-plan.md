# Service plan (v1)

Working notes so future sessions don't have to rediscover these decisions.
Last updated: 2026-11-30. Prices are starting assumptions to test with real prospects, not market research.

## What we sell first: the Launch Site

One focused site for a local service business, built around one customer action
(book, call, or request a quote).

Included:
- Up to 5 pages (usually: Home, Services, About, Contact, plus one the business needs, e.g. Gallery or Service Area)
- One primary call to action on every page (tap-to-call, booking link, or quote form)
- Mobile-first design, the owner's real logo, photos and copy; we write and tighten the copy from an intake call
- Quote/contact form that emails the owner
- Link to the booking tool they already use (Square, Booksy, Calendly, etc.); we do not build booking
- Basic local SEO: titles, descriptions, business schema, Google Business Profile link
- Domain connected, HTTPS, hosting set up
- Launch test of the main action on a real phone and a desktop, recorded in the launch checklist

Not included (quote separately only if a client asks and pays): logo design, photography,
e-commerce, custom booking or payment systems, blogs, multi-language, ongoing SEO campaigns.

Starting price (assumption): $1,500 flat, 50% to start, 50% at launch. First client may get a discount
in exchange for a testimonial and permission to use the site as a case study.

Lead-in: free 1-page audit of a prospect's current site or Google listing, focused on whether a
customer on a phone can complete the main action. This is our sales tool.

## Optional monthly plan: Care Plan

Starting price (assumption): $99/month, 3-month minimum, cancel anytime after.

- Hosting, domain renewal reminders, HTTPS
- Up to 3 small content edits per month (hours, photos, announcements, service/price text the owner provides)
- Monthly check that the main action works (form submits and arrives, booking link opens the right calendar, phone link dials)
- Change history and one-step undo for every published edit
- Plain status on every request: live, ready for review, or blocked
- Message-to-update agent (see below) offered once the workflow is proven

## Tech defaults

- Static site (plain HTML/CSS or Astro) in a git repo per client. No WordPress: less to patch, nothing to hack.
- Hosting: Netlify (free tier fits small sites; built-in forms; deploy previews give us a preview link per change).
- Editable business facts (hours, phone, address, announcements, services) live in one data file per
  client, so routine edits touch data, not layout.
- Git history = change log. Revert commit = undo.
- Client owns their domain. We get delegated access, never their password.

## Demo agent workflow: "We close at 4 this Friday"

1. Owner sends the message from an authorized number/email.
2. Agent resolves "this Friday" to an exact date and treats it as a one-day exception.
3. Agent finds every place hours appear (data file, footer, contact page, schema).
4. Adds a dated exception that expires automatically; regular Friday hours stay unchanged.
5. Builds a deploy preview and checks the rendered page on mobile and desktop.
6. Publishes if the client allowed hours exceptions to auto-publish; otherwise sends the preview and asks for approval.
7. Verifies the live page, then replies with status, what changed, when it reverts, and how to undo.
8. Reminds the owner that Google Business Profile hours are separate (unless we have access and permission to update them).

For the demo, the "agent" is a Claude Code session working on the client repo, with a person relaying the
message. An SMS/email inbox integration waits until a paying client wants it.

## Build now vs. later

Now:
- Starter site template (reusable components, one data file for business facts)
- Intake questionnaire
- Launch checklist (main-action test on mobile + desktop)
- One demo site for a real or sample business, plus the "close at 4" demo
- Starter skills (written 2026-11-30, untested on a real client): client-intake, site-audit, launch-check, content-update

Later, only when someone is paying:
- Inbound SMS/email channel for the agent
- Per-client permission config for auto-publish
- Per-client credential isolation tooling beyond separate repos and Netlify sites
- Usage/credit tracking per client
- Revise the four starter skills after the first client; add new skills (e.g. brand setup) once a workflow repeats 2–3 times
