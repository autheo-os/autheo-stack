# The Autheo Stack

A multi-page static site that shows two distinct stacks:

- **Core stack**: what Autheo runs. Layer 0 DevHub (hosting and placement), the Marketplace (provider supply), Layer 1 (verification and settlement, integration vision), Theo ID (post-quantum identity solution, in development), the MCP server (agent-facing tools), and two business applications: debook (booking) and Close Desk (closing an equity raise).
- **Autheo Foundation**: the ring of projects built around the core. **Autheo Transportation** (trust-it, AssetTrack) plus associated, non-core projects (agent environment, RWA stack, chain security bot).

Every page carries an honest status label (public repo, private repo, prototype, vision, plan). The site is an architecture narrative, not an integration dashboard or a live explorer. No login, secrets, API, JavaScript, tracking scripts or external fonts.

## Pages (17)

| Group | Pages |
| --- | --- |
| Home | `index.html` (one figure that summarises both stacks) |
| Core stack | `core.html`, `devhub.html`, `marketplace.html`, `layer1.html`, `theo-id.html`, `mcp.html`, `debook.html`, `close-desk.html` |
| Foundation | `foundation.html`, `trust-it.html`, `assettrack.html`, `associated.html`, `agents.html`, `rwa.html` |
| Shared | `roadmap.html`, `boundaries.html` |

## Build

The pages are generated. Edit `_src/build.py` and `_src/styles.css`, then:

```sh
python _src/build.py
```

This rewrites `site/*.html`, copies the stylesheet and favicon, and writes `sitemap.xml` and `robots.txt`. Commit the built `site/` folder. Preview with `python -m http.server 4180 --directory site`.

## Deploy

The repo root holds only the static format: `index.html` (a redirect to `site/`), `vercel.json` and the committed `site/` folder. `vercel.json` sets `framework: null`, empty install and build commands and `outputDirectory: site`; `fluid.json` points Shadw at the same folder; `site/vercel.json` sets `outputDirectory: .` so a Root Directory of either `.` or `site` deploys. Links are relative. The default address is `https://autheo-stack.shadw.app/`.

## Sources and boundaries

Facts come from each project's README and repository listing. Live links point only to addresses that answered with HTTP 200 on 2026-12-03; the debook and Close Desk repositories were confirmed public on 2026-12-24 by cloning them. AssetTrack's repository is private, so only its live demo is linked. Theo ID and the post-quantum work are named only: this repository is public, so how they work is not described in it. Diagram arrows show intended relationships, not a claim that the repositories are integrated. Layer 1 is a separate proof rail, not a Marketplace scheduler or payment command; this public site cannot perform settlements.

## History

The earlier single-page version is on the `legacy-2026-12-03` branch. `docs/DESIGN-LOG-v1.md` is the first design log; `DESIGN-LOG.md` records this redo (DADA, Adaptive, Full). `PLANNING-LOG.md` records the earlier P-DADA / PMDAA planning run.
