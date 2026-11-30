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

## Local modifications
- **design-taste-frontend:** Stop hook removed from SKILL.md frontmatter; description edited; a pointer to
  `OVERRIDES.md` added at the top. `OVERRIDES.md` is ours (real contact details, no stand-in photos on client
  sites, primary action first, no invented content, manual gate). Re-apply all of this when updating. ~40 MB.

`playwright-cli` needs the CLI installed: `npm install -g @playwright/cli@0.1.25` (tested version).

## Reviewed and not installed (2026-11-30)
- **Other emilkowalski/skills** — Swift, Expo/React Native, Sonner, gestures and most animation skills don't
  apply to small static business sites. Add one if a client site actually needs it.
