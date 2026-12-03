# Websites for Business — agency repo

This private repo holds the source of truth for our website business: client sites, shared templates,
reusable agent skills, and the notes a new session needs to keep working.

## Layout

```
CLAUDE.md                 Rules every Claude session follows (start checks, commits, handoffs)
docs/service-plan.md      What we sell, prices, tech defaults, build-now vs. later
docs/secrets-and-access.md Where credentials live and who can reach what
templates/                Reusable starter site and components (copied into new clients)
.claude/skills/           Reusable agent skills (loaded by Claude Code automatically):
  client-intake/          New client → CLIENT.md + short plan
  site-audit/             One-page audit of an existing site (sales lead-in)
  launch-check/           Fresh-clone + main-action test before "ready"
  content-update/         Client change request → edit, preview/publish, log, reply
  design-taste-frontend/, mobile-native/, emil-design-eng/, playwright-cli/, prompt-master/  Third-party (see THIRD_PARTY.md)
.mcp.json                 Shared MCP servers (Figma)
prospects/<name>/         Audits for businesses that aren't clients yet
clients/_template/        Copy this to start a new client
clients/<client-name>/    One folder per client:
  CLIENT.md               Stable facts: goal, primary action, contacts, publishing permissions
  HANDOFF.md              Current state: last change, verified?, live?, next action
  .env.example            Variable names the site needs (never values)
  site/                   The website code
```

## Set up on a new computer

Prerequisites: Git, Node.js 22+ (design-taste-frontend's checker needs 22) (or the version in a site's `.nvmrc`), and the browser CLI used for testing:

```bash
npm install -g @playwright/cli@0.1.25
```

Figma (optional): `.mcp.json` registers Figma's MCP server. In Claude Code run `/mcp`, choose figma, and sign in
with the agency Figma account. Each computer signs in once; no token goes in Git.

```bash
git clone https://github.com/JeremiahM23/Websites-for-busniess.git
```

```bash
cd Websites-for-busniess
```

**Skills:** Claude Code loads the skills in `.claude/skills/` only when a session is opened in this repo folder.
If you open the folder above it instead (as the desktop app setup here does), link the skills there once per computer,
from the repo folder (macOS/Linux):

```bash
mkdir -p ../.claude && ln -sfn ../Websites-for-busniess/.claude/skills ../.claude/skills
```

The link points at the whole folder, so skills added to the repo later load too, with no extra step. Check: the
Skill tool can load `client-intake`.

Start with `docs/status.md` for where things stand. Then for the client you're working on, follow the "Run locally" section of `clients/<client-name>/HANDOFF.md`.
Copy that client's `.env.example` to `.env` and fill in values from the password manager
(see `docs/secrets-and-access.md`). `.env` is git-ignored.

## Continue working on a client

Open the repo in Claude Code and say: "Continue working on <client-name>."
Claude reads `CLAUDE.md`, checks git state, then reads that client's `HANDOFF.md` and `CLIENT.md`.

## Start a new client

```bash
cp -r clients/_template clients/<client-name>
```

Fill in `CLIENT.md` from the intake call, then build the site in `clients/<client-name>/site/`.
