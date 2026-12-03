# Working rules for this repo

## Session start (before any edit)
1. `git status -sb`, `git fetch origin`, compare with remote. Preserve uncommitted or unpushed work; never discard it. If the remote moved, merge or ask before editing.
2. Read only the relevant client's `clients/<name>/HANDOFF.md` and `CLIENT.md`. Load only the files and skills the task needs.
3. Business decisions live in `docs/service-plan.md`; read it only when the task needs them.

## Skills
Load every skill in `.claude/skills/` that fits the task on your own; the user should never have to name one. Say in
the wrap-up which skills you used. Our rules win over third-party skills: real phone numbers, real client facts, no
invented content.
- **New demo or site design:** scroll-craft (plan the page, signature move, uniqueness check against earlier demos),
  design-taste-frontend (read its OVERRIDES.md), hallmark (its Floor and `sloplint.mjs --render` checker), impeccable,
  emil-design-eng, mobile-native; transitions-* and gsap-*
  for motion. Pick a template no earlier demo used (`prospects/README.md` lists them).
- **Prospecting and pitches:** local-seo (Maps ranking, local competitors, unclaimed listings), competitor-analysis,
  keyword-research; site-audit for a prospect's existing site.
- **Client work:** client-intake, content-update, launch-check; seo-project-setup, seo-audit and seo-report once a
  site is live.
- **Browser testing:** playwright-cli.
- OpenSEO skills need the `openseo` MCP server signed in (`/mcp`) and paid SEO data; if it isn't connected, say so once
  and carry on with the rest.
When a workflow repeats 2–3 times without a skill, suggest one; keep client facts out of skills.

## Never commit
Passwords, API keys, hosting tokens, `.env` files, form submissions, customer records, analytics exports.
Commit `.env.example` with variable names and a pointer to where an authorized person gets values
(see `docs/secrets-and-access.md`). If a secret is ever committed, stop and tell the user: it must be rotated, not just deleted.

## Client isolation
- Work on one client per task. Don't read or copy another client's files into it.
- A client agent may only touch `clients/<its-client>/`. If a client or its agent needs direct repo access,
  move that client to its own repository first.

## Checkpoints
At each meaningful checkpoint: test the change, make a focused commit, push.
Then update that client's `HANDOFF.md`: what changed, what was verified (and how), live or not, next action.
If a push fails, tell the user exactly which commits/files exist only on this computer.

## Deployment
Deploying is a separate step from committing. Follow the publishing permissions in the client's `CLIENT.md`.
Payments, booking integrations and page deletion always need explicit client approval.
After deploying, verify the live page and record the result in `HANDOFF.md`.

## Content
Never invent prices, reviews, credentials or services. Use only what the client provided or approved.
