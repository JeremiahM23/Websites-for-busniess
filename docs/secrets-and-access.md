# Secrets and access

## Where credentials live
- **Password manager** (Bitwarden, shared agency organization vault; set up by the agency owner): hosting logins, domain registrar
  delegate access, form/booking tool logins. One vault entry per client, named `client-<name>`.
- **Hosting provider secret store** (Netlify environment variables per site): any key the deployed site needs at build or run time.
- **Local `.env`** (git-ignored): copied from the client's `.env.example`, filled from the vault. Never committed.

## Who can get values
Only the agency owner(s) listed in the vault. Clients never get our hosting tokens; we use delegated access to theirs.

## Data that never goes in Git
Form submissions stay in the form provider (e.g. Netlify Forms) or the owner's email. Customer records stay in the
client's own tools. If a site uses a CMS or database, the client's `CLIENT.md` must say where live content is stored
and how it is backed up.

## Repository access
This agency repo is private and agency-only. A client (or a client agent with repo credentials) that needs direct
access gets its own private repository containing only its site; we move the folder there first.
