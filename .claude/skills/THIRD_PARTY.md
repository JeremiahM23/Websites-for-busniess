# Third-party skills

Copied (not linked) so every clone gets the same version. Read the diff before updating any of these:
skills are instructions Claude follows.

| Skill | Source | Commit | License |
|---|---|---|---|
| prompt-master | github.com/nidhinjs/prompt-master | 49b3a72 | MIT |
| emil-design-eng | github.com/emilkowalski/skills (skills/emil-design-eng) | cdc447a | MIT |
| mobile-native | github.com/emilkowalski/skills (skills/mobile-native) | cdc447a | MIT |
| playwright-cli | github.com/microsoft/playwright-cli (skills/playwright-cli) | 0083b63 | Apache-2.0 |
| design-taste-frontend | github.com/leonxlnx/taste-skill (skills/taste-skill) | 952435f | MIT |
| impeccable | github.com/pbakaus/impeccable (.claude/skills/impeccable) | 89dd7ea | Apache-2.0 |
| gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-utils, gsap-performance, gsap-frameworks, gsap-react | github.com/greensock/gsap-skills (skills/) | aed9cfd | MIT |
| transitions-dev, transitions-polish, transitions-ui-generation | github.com/Jakubantalik/transitions.dev (skills/) | 88b2ba2 | Transitions.dev License (use in client sites OK; don't redistribute the library) |
| extract-design | github.com/Manavarya09/design-extract (skills/extract-design) | 25fa810 | MIT |
| scroll-craft | github.com/nateherkai/scroll-craft (plugins/nateherk-design/skills/scroll-craft) | 75d81f7 | MIT |
| hallmark | github.com/nutlope/hallmark (skills/hallmark) | 04977e1 | MIT |
| ai-prompt-research, ai-visibility-audit, competitive-landscape, competitor-analysis, keyword-clustering, keyword-research, link-prospecting, local-seo, seo-audit, seo-coach, seo-project-setup, seo-report | github.com/every-app/open-seo (plugins/openseo/skills) | 6f68494 | MIT |

## Local modifications
- **design-taste-frontend:** Stop hook removed from SKILL.md frontmatter; description edited; a pointer to
  `OVERRIDES.md` added at the top. `OVERRIDES.md` is ours (real contact details, no stand-in photos on client
  sites, primary action first, no invented content, manual gate). Re-apply all of this when updating. ~40 MB.

- **impeccable:** copied the skill folder only. Not copied: its `.claude/settings.json` hooks (they run its engine on
  every edit) and its subagents. Its launcher downloads a platform binary on first run; that has not been run here,
  so sessions follow its "launcher unavailable" path (read PRODUCT.md/DESIGN.md and the references directly).
- **extract-design:** needs `npx designlang` (an npm package) when used; only useful for copying an existing site's look.

- **scroll-craft** (installed 2026-12-01): copied the skill folder only (not the plugin wrapper, README media or
  `.env.example`). Its `scripts/kie.mjs` generates images and video through kie.ai, a paid service, and only runs with a
  `KIE_AI_API_KEY`; none is set here, and our rules allow AI images only as stand-ins listed for replacement. Its
  verification scripts need `npm i playwright-core` and Chrome; `encode.sh` needs ffmpeg. Our rules win: real
  photos and facts, no invented content, and the Call button on the first phone screen beats its scroll scenes.

- **OpenSEO skills** (installed 2026-12-01): the 12 skills of its Claude plugin, instructions only, no scripts. They all
  work through the OpenSEO MCP server, added to `.mcp.json` as `openseo` (https://app.openseo.so/mcp). Nothing works
  until someone signs in with `/mcp` to an OpenSEO account, and SEO data costs money: the hosted plan ($10/month,
  openseo.so) or your own pay-as-you-go DataForSEO key. Most useful here: `local-seo` (Maps ranking, unclaimed listings
  for prospecting) and `seo-audit`. Not installed: the app itself (a Cloudflare/Docker web app) and the repo's
  internal developer skills in `.agents/skills`. Our `site-audit` is a different skill (phone usability for a pitch).

- **hallmark** (installed 2026-12-03): copied the skill folder only (not its site, eval harness or plugin wrapper).
  Not run: `scripts/install.mjs` (installs itself into the home folder) and `scripts/install-hook.mjs` (writes a lint
  hook into `.claude/settings.json`); `scripts/imagegen.mjs` needs a paid `TOGETHER_API_KEY` (none set). Its checker
  `scripts/sloplint.mjs --render` needs Node and Chrome (puppeteer for the render pass). Its description says to use
  it only for new builds, never on an existing design unless asked by name (`/hallmark redesign|audit <path>`).

`playwright-cli` needs the CLI installed: `npm install -g @playwright/cli@0.1.25` (tested version).

## Reviewed and not installed (2026-11-30)
- **react-bits** (github.com/DavidHDev/react-bits, MIT + Commons Clause) — a React component library, not a Claude
  skill. Our sites are static HTML, so it can't drop in; use it as a reference if a client site is ever built in React.
- **Other emilkowalski/skills** — Swift, Expo/React Native, Sonner, gestures and most animation skills don't
  apply to small static business sites. Add one if a client site actually needs it.
