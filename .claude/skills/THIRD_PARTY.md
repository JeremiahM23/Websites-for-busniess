# Third-party skills

Copied (not linked) so every clone gets the same version. Read the diff before updating any of these:
skills are instructions Claude follows.

| Skill | Source | Commit | License |
|---|---|---|---|
| prompt-master | github.com/nidhinjs/prompt-master | 49b3a72 | MIT |
| emil-design-eng | github.com/emilkowalski/skills (skills/emil-design-eng) | cdc447a | MIT |
| mobile-native | github.com/emilkowalski/skills (skills/mobile-native) | cdc447a | MIT |
| playwright-cli | github.com/microsoft/playwright-cli (skills/playwright-cli) | 0083b63 | Apache-2.0 |

`playwright-cli` needs the CLI installed: `npm install -g @playwright/cli@0.1.25` (tested version).

## Reviewed and not installed (2026-11-30)
- **leonxlnx/taste-skill** — conflicts with client work: its house rules forbid real phone numbers and
  street numbers (FAILs `phone-number`), push stand-in stock photos when a client has none, require one section
  per screen, and add a Stop hook that blocks ending a session until its gate passes. 40 MB of assets.
  Fine for personal experiments outside this repo; not for client sites.
- **Other emilkowalski/skills** — Swift, Expo/React Native, Sonner, gestures and most animation skills don't
  apply to small static business sites. Add one if a client site actually needs it.
