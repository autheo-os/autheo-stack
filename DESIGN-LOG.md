# DESIGN-LOG: Autheo Stack redo (DADA)

Brief: redo the public autheo-stack as a prettier multi-page site with two distinct stacks: the Core Autheo stack and the Autheo Foundation (Autheo Transportation: debook, trust-it, AssetTrack; plus associated non-core projects).
**Mode:** Adaptive (public audience). **Run type:** Full. **Bound:** two panel rounds (R1 whole, R2 targeted re-check), then ship; a gate or styling disagreement is logged, not chased.
**Tools used:** headless-browser pane (render, measure), one subagent per seat (Krug, Debord, Cairo in R1; Krug, Debord in R2) filing to `docs/panel/R1` and `docs/panel/R2`. Graph, workflow and ledger tools: none used. `scripts/import_log.py` not run, so this run is not in the DADA ledger.

## 1. Traversal Plan
Seed (labels from the anchor graph):
`Make It Bigger (Paula Scher)` (Stance) -> `Visual Hierarchy (Arnheim, Dondis)` and `Grid Systems in Graphic Design (Josef Müller-Brockmann)` (Rules) -> `Making and Breaking the Grid (Timothy Samara)` (Breaker) ; criterion `MAYA: Most Advanced Yet Acceptable (Raymond Loewy)` ; dotted counterpoint `Art as Technique (Viktor Shklovsky)`.
Pages (15): home; core, devhub, marketplace, layer1, mcp; foundation, debook, trust-it, assettrack, associated, agents, rwa; roadmap, boundaries. Multi-page because every project has its own status and sources.
Tools per job: render and measure = browser pane; panel = subagents; graph, task tracking, ledger = none.

### Frontier
| Candidate | Reached via | From anchor | Status |
|---|---|---|---|
| Split one page into two stacks with two themes (lime / amber) | grounds (Rules) | Visual Hierarchy | TAKEN M1 |
| Hero: one figure summarising both stacks, complete on first screen | extends | Make It Bigger | TAKEN M2 |
| Break the grid: Foundation as a ring around the core slabs | BREAK | Making and Breaking the Grid | TAKEN M3 |
| Dotted: plain-language status over decoration | counterpoint | Art as Technique | TAKEN M5 |
| Status chips on every map mark | R1 Krug | Visual Hierarchy | DEFERRED (hero density) |
| Replace "proof rail" and "01b" jargon | R1 Krug | MAYA | DEFERRED (log) |
| Show mobile lede, add a Start button | R2 Krug | MAYA | DEFERRED (mobile first-screen height) |
| Re-verify roadmap facts | R1 Debord | none | DEFERRED (needs owner; labelled "carried over") |

## 2. Decision Records
- **M1 KEEP-THE-RULE: two stacks, two themes.** Core = lime on dark green, Foundation = amber on dark brown, home neutral; `data-stack` attribute drives colour, sub-navigation. Advanced pole: two distinct visual worlds. Acceptable pole: shared nav, type and components. Depends on nothing.
- **M2 KEEP-THE-RULE: landing figure.** Two inline SVGs (1200x480 desktop, 360x600 mobile), each mark a link. Inventory: 4 core pieces, 3 transport projects, 3 associated projects; all shown. First-screen rule measured at 1280x800 and 375x812.
- **M3 BREAK: the ring.** Foundation drawn as a ring round a hub, not as more slabs, so the two stacks differ in form as well as colour. Depends on M1.
- **M4 KEEP-THE-RULE: honest status labels** (public repo, private repo, prototype, vision, plan) on every card; live links only where HTTP 200 was checked; AssetTrack linked by demo only (repo private); trust-it live site omitted (503).
- **M5 ADAPT after R1** (panel objections): headings rewritten so no heading claims more than its status line; dashed links labelled INTENDED; Layer 0 renamed "BASE LAYER" to stop colliding with "Foundation"; mobile nav wraps; mobile hero text raised; footer headings no longer skip levels. Reopened M2.
- **M6 ADAPT after R2:** present-tense verbs on index and foundation softened to planned/designed; debook body reduced to what its README supports; roadmap dates marked "carried over, not re-verified".
- Decisions the owner should confirm: RWA stack, agent environment and chain security bot placed as Foundation associated projects, not core; chain security bot is described only from its preview-site README.

## 3. Panel Reports
**R0 premortem** (old single page, `docs/DESIGN-LOG-v1.md`): one long scroll, one diagram, no separation between core and ecosystem. Becomes M1.
**R1** (Krug, Debord, Cairo; all OBJECT): Krug 3 major (mobile nav clipped, hero text 8.4 px, h1 not saying what the site is). Debord 8 major (headings overstate status lines, "LIVE DEMO", Layer 0 / Foundation collision, repo owners unstated), 3 minor. Cairo 2 major (8.4 px text, "44 tools" unsourced on home), 5 minor (footer h4 skip, foundation v0.2 and chips unsourced, 10.6 px desktop text). Contrast all passes AA (body 17.0, muted 9.6, soft 6.1, lime 15.6, amber 9.8). Zero external requests. Dotted pair Krug / Debord held.
**R2** (Krug, Debord re-check): Krug ACCEPT with minors (nav resolved; text, lede, chips, jargon partial; first-action open). Debord OBJECT, narrow (5 verbs, 1 date), all fixed in M6 and not re-judged.
**Not convened:** Mace, Arnheim, Greenberg seats (bounded run); no inclusion (Mace) seat was seated, so accessibility rests on Cairo's contrast and heading measurements only.

## 4. Anchor Ledger
| Anchor | Where it shows |
|---|---|
| Make It Bigger (Paula Scher) | hero figure is the first thing, 770 px bottom at 1280x800 |
| Visual Hierarchy (Arnheim, Dondis) | slab size order, base slab filled, hub, two accent colours |
| Grid Systems in Graphic Design (Josef Müller-Brockmann) | 4 equal slabs, shared 12-col layout, one nav |
| Making and Breaking the Grid (Timothy Samara) | Foundation as ring against the slab grid |
| MAYA: Most Advanced Yet Acceptable (Raymond Loewy) | advanced: ring figure, dual themes; acceptable: ordinary nav, system fonts, plain labels |
| Art as Technique (Viktor Shklovsky) | counterpoint, used to defamiliarise "stack" into two forms; kept second to the status text |

## 5. Compliance Check
- Mode stated: yes. Run type stated: yes. Seed labels verbatim: yes.
- Frontier maintained: yes. At least one BREAK taken: yes (M3). Dotted pair on panel: yes.
- Premortem R0: yes. Rounds: R1 whole (3 seats), R2 targeted (2 seats). S3 (quiet WHOLE round): NOT met, bound reached. S4 push: partial, hero label sizes raised and re-measured, no larger push.
- Final-state figure re-measure: desktop bottom 770 px (<800), min text 11.1 px; mobile bottom 786 px (<812), min text 10.3 px; no sideways scroll at either size; all 15 pages `scrollWidth` equals viewport. Re-measured after R1 fixes; M6 edits touch no figure.
- Legibility probe (Krug R2): debook traced to its page and to the intended Layer 1 link: pass on both sizes.
- Links: internal links and anchors all resolve; 15 external URLs returned 200 on 2026-12-03.
- Skipped: mobile lede and Start button, node status chips, jargon removal, roadmap re-verification (all logged DEFERRED); R2 fixes after Debord not re-judged; stale root `styles.css` and `stack-map.svg` still present (delete was blocked, owner to remove).

## Open items for the next run
1. Status chips and a named first action on the home map.
2. Replace "proof rail" and "01b".
3. Re-verify the roadmap and dependency map facts against the owner.
4. Seat Mace (inclusion) and Greenberg; convene one quiet WHOLE round.
5. Run `scripts/import_log.py` if the dada repo is available.

---

# Update 2026-12-24 (Extend, bounded: no critic panel was convened)

Brief, in the owner's words: move debook and Close Desk back under Autheo, and add Theo ID along with them.

- **M7 KEEP-THE-RULE: core stack grows from four pieces to seven.** debook moves from Autheo Transportation to the core stack; Close Desk and Theo ID get their own pages. Autheo Transportation keeps trust-it and AssetTrack. Nothing was deleted, and `debook.html` keeps its address.
- **M8 KEEP-THE-RULE: the landing figure still shows every piece.** Core rows can hold two half slabs, so seven pieces fit where four were. On phones the small number labels were dropped to keep the figure on the first screen.
- **Claims.** Theo ID and the post-quantum work are named as in development, on test networks and not audited. How they work stays out of this public repository (owner's instruction). Close Desk facts come from its README.
- **Measured** at 1280 x 800, 375 x 812 and 390 x 844: the whole figure is above the fold, no page scrolls sideways, no label overflows its slab, every internal link resolves.
- **Added** `fluid.json`, which was missing.
- **Not done:** no panel round, no `og:image`, statuses of the pages that did not change were not checked again.
