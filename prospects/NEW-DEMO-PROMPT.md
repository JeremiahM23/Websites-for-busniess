# Prompt: build the next demo site

Paste everything inside the box into a **new** Claude Code chat opened in the `Websites-for-busniess` folder.
Replace `[BUSINESS]` with a business name, or leave it as is to take the next lead from the leads list.

````text
Build a private demo website for [BUSINESS] (if left as [BUSINESS], take the next unbuilt lead in
prospects/leads-*.md) and get it ready to pitch. Work only inside prospects/<business-slug>/ plus the shared files
named below.

## Context (carry forward — these are settled; do not ask about them)
- Read CLAUDE.md first. Static HTML/CSS sites, one folder per business, hosted on Netlify.
- Every site gets its OWN design. Never reuse a template, theme or layout another demo used: check the "Templates used"
  table in prospects/README.md. The design source is ONE of: an unused free MIT 8B template
  (https://8b.com/templates/index.json lists 200+), or a theme dealt by the hallmark skill (50 themes). Pick the one
  that best carries this business's real photos and job, and add a row to that table.
- Design decisions are yours. Do not ask me to choose looks; pick what will sell to this owner and explain it after.
- Never invent facts, prices, reviews, services, credentials or years. Every fact on the page needs a source
  (Google Maps listing, the business's own signs/photos, its old site via the Internet Archive, Florida Sunbiz,
  certifying bodies' directories). Unconfirmed = leave it off and list it as "ask the owner".
- Do not put the owner's name on the site or in outreach.
- Bilingual: English at /, Spanish at /es/ (natural South Florida Spanish). Call button on the first phone screen.
- Use the business's real photos and real logo. If their old website is dead, look for its files in the Internet
  Archive (web.archive.org CDX API) and on the old host's CDN. No stock photos presented as the business.
- Deploy as an unlisted, noindex demo at a random Netlify address (npx netlify-cli sites:create --name
  shop-preview-<random>), with the "sample site" note in the footer.
- Outreach voice: I build websites for businesses (not for one city or niche). Lead with what the problem costs them
  (customers lost to a competitor), present the demo as their new site already built, close with a concrete offer
  and a direct ask. Spanish first, then English.
- Commit and push after each checkpoint. No GitHub reminders.
- Tool setup, once per computer: if .tools/node_modules/puppeteer-core is missing, run
  `npm install --prefix .tools --no-audit --no-fund puppeteer-core@23` (.tools/ is git-ignored). Run hallmark's
  checker with HALLMARK_PUPPETEER set to that folder's full path (on Windows: `set HALLMARK_PUPPETEER=...` in cmd,
  `$env:HALLMARK_PUPPETEER="..."` in PowerShell). Chrome must be installed.
- Skills check, first thing: load `client-intake` with the Skill tool. If it says "Unknown skill", the session was
  opened outside the repo folder: from the repo folder run
  `mkdir -p ../.claude && ln -sfn ../Websites-for-busniess/.claude/skills ../.claude/skills` (see README "Set up on a
  new computer"), then load it again. Any skill in .claude/skills, including ones added after this prompt was written,
  counts as installed: load every one that fits the step, not only the ones listed below.

## Skills — you MUST load every one of these with the Skill tool, in this order
Load each skill at its step, follow it (our rules above win where they conflict), and log it. If a skill cannot do
its job (missing sign-in, paid key, binary download, not applicable to static HTML), load it anyway, state the reason
in one line, use its manual/fallback path if it has one, and move on. Do not skip silently.

1. Research and pitch angle
   - client-intake: structure what we know and what only the owner can confirm (facts table in the README).
   - site-audit: audit their current website or the broken link on their Google listing; this is the pitch hook.
   - extract-design: if they have any live site, extract its colors/type so the demo feels like their brand.
   - seo-coach: decide the order of the OpenSEO steps below for this business.
   - seo-project-setup: set up the OpenSEO project context for this business.
   - local-seo: Maps ranking near the shop, top local competitors, claimed/unclaimed status.
   - competitor-analysis: one top competitor's footprint; competitive-landscape: the local market leaders.
   - keyword-research then keyword-clustering: the searches customers use (English and Spanish), mapped to the
     page's sections, headings and title.
   - ai-prompt-research and ai-visibility-audit: what people ask AI about this kind of business here, and whether this
     business shows up; a pitch point if it doesn't.
   - link-prospecting: directories and citation sites where the business is missing (a launch to-do, pitch point).
   - seo-report: one short HTML report of the findings, saved in the business folder (a leave-behind).
   (OpenSEO skills need the `openseo` MCP server signed in and paid data. If it is not connected, say so once, do the
   same research with web search and Google Maps, and note "OpenSEO not connected" in the log.)
2. Design
   One plan, one record. Run these together and settle them into hallmark's Picks block, which is the single record
   of the design (copy it into the README):
   - hallmark: run its Flow from Pre-flight. Its Step 1 "Ask once" is answered BY YOU, never put to me: material =
     the business's real photos, logo and sourced facts from step 1; audience = this business's local customers
     (English and Spanish); use = call the shop (or the business's main action); tone = your pick. Then Shape (read
     anatomy.md for the job) and Direction: either deal a theme with
     `node .claude/skills/hallmark/scripts/theme.mjs deal --genre <genre> --prompt "<business + job>" --log prospects/.hallmark/log.json`
     (always this shared log, so demos never converge) or choose the unused 8B template. Hold its Floor (16 rules)
     on every build. Hallmark's library photos may fill only generic-subject slots, as listed stand-ins to replace,
     credited, never presented as the business. Do not run install.mjs, install-hook.mjs or imagegen.mjs.
   - scroll-craft: the feeling curve with one peak, the signature move, and its fingerprint/uniqueness check against
     earlier demos (Pineiro: 8B Ferrule; Trebol: 8B Ohmstead; plus every row in the Templates used table). Where it
     and hallmark's draw disagree, keep whichever fits the business's real material and job, and say why in one line.
   - impeccable: direction check and craft floor (its launcher downloads a binary; do not run it, use its
     "launcher unavailable" path).
   - design-taste-frontend: read its OVERRIDES.md; follow its copy and layout rules.
3. Build
   - Write prospects/<slug>/build.py that generates demo/index.html and demo/es/index.html (launch switches, EN/ES,
     same pattern as prospects/trebol-auto-services/build.py). 8B template: keep the template intact, swap content.
     Hallmark theme: start from `theme.mjs scaffold <slug>` (tokens.css, base.css, the CSS stamp), build the hero
     first and check it with `sloplint.mjs <file> --render --stage hero` before the rest, then log the build with
     `theme.mjs log --entry '<json>' --log prospects/.hallmark/log.json`. Its fresh-context hero review
     (gates.md § 6) may run as one subagent.
   - gsap-core, gsap-timeline, gsap-scrolltrigger, gsap-plugins, gsap-utils: use for the signature move or scroll scene
     if the template or plan needs JS motion; otherwise record why CSS scroll-driven animation covered it.
   - gsap-performance: check any motion for transform/opacity only and no layout thrash.
   - gsap-react, gsap-frameworks: load, confirm they do not apply to a static HTML site, log "n/a: static HTML".
   - transitions-dev: hover, press, form-status and menu transitions.
   - transitions-ui-generation: decide whether a one-time "being built" reveal fits this business; log the decision.
   - emil-design-eng: press feedback, easing, durations, hover gated to mouse devices.
   - mobile-native: tap highlight, touch-action, 16px inputs, svh, theme-color, safe areas.
4. Check
   - transitions-polish: tune durations, easing and stagger.
   - hallmark's checker: `node .claude/skills/hallmark/scripts/sloplint.mjs prospects/<slug>/demo --render`.
     Hallmark-theme build: zero FAIL; every REFLEX fixed or waived on the record with a reason.
     8B-template build: fix every FAIL in the code we add (our <style> block carries the stamp line, :root tokens for
     our colors, :focus-visible, overflow-x: clip on html and body); FAILs inside the untouched template code are
     listed in the README as "template structure", never fixed by rewriting the template. Our real contact details,
     facts and Call-first rule win over any hallmark rule.
   - impeccable polish pass + craft floor checks; design-taste-frontend's checker
     (node .claude/skills/design-taste-frontend/scripts/consistency.mjs <url> --quick --widths 1440,390 ...): fix
     real FAILs, log the rest as overridden with the OVERRIDES section number.
   - playwright-cli (or the built-in browser): EN and ES at 1440x900 and 375x812; no console errors, no broken
     images, no sideways scroll, Call visible on the first phone screen, every link works.
   - seo-audit: audit the demo's own SEO setup (title, description, schema, hreflang, images).
   - launch-check: run its checks against the live demo (primary action, form, call link) and note what is
     demo-only (noindex, sample note) vs. a real defect.
5. Pitch materials
   - humanizer (if installed): run it over the site copy and the outreach text.
   - Write the outreach text and email in the voice above into prospects/<slug>/README.md and log the lead in
     prospects/outreach-*.md.
   - content-update: load it and note in the README how owner change requests will be handled after the pitch.
   - prompt-master: if any step showed this prompt is missing something, propose the fix to prospects/NEW-DEMO-PROMPT.md
     in your final message (do not edit it without asking).

## Done when (all must be true)
- Live demo URL works for / and /es/, noindex, sample note present.
- prospects/<slug>/README.md has: sources-backed facts table, "ask the owner" list, template used, skills log
  (every skill above: what it did, or why it could not), verification results, the Netlify site id and redeploy
  command, and the outreach text + email.
- prospects/README.md template table and docs/status.md are updated. Everything committed and pushed.

## Stop and ask me before
- Contacting the business in any way (texts, emails, calls, forms) — you draft, I send.
- Paying for anything, creating any account, or entering a key (OpenSEO, kie.ai, DataForSEO).
- Changing Netlify settings on a site other than the new demo, or deleting any file outside the new folder.
- Using AI-generated images (allowed only as clearly listed stand-ins if the business has no usable photos).

## Report at the end
The live link, the design direction you chose and why it sells, the skills log summary, what still needs the
owner, and the outreach text ready to send.
````

> This prompt is for an agentic tool with real system access. Review the scope locks, forbidden actions, and stop
> conditions before pasting. Confirm file paths, directories, and permissions match the actual project.
