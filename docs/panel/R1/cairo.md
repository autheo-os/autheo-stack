# Critic: Evidence (Cairo), R1, measurement seat

Anchor used: Cairo, How Charts Lie: a figure is honest only if a reader can reproduce it.
Method: live browser (127.0.0.1:4180) for layout and text size; Python for contrast and source parse.

## Measurements

| # | Item | Result |
|---|------|--------|
| 1 | Hero SVG bottom, 1280x800 | 743px (caption 783px), under fold; scrollWidth 1265 (no sideways scroll). Confirmed |
| 1 | Hero SVG bottom, 375x812 | 801px, under 812; scrollWidth 375. Confirmed, but 11px margin and the figure caption sits below the fold |
| 2 | Smallest hero text | 10.6px desktop (25 text nodes), 8.4px mobile (23). Confirmed. Mobile 8.4px is below the usual 9-10px floor; fails comfortable legibility. Desktop 10.6px is mono caps, borderline |
| 3 | Body text #eef4e8 on #07120d | 17.0:1 (14.98 on panel) |
| 3 | Muted #a9bdb0 / soft #7d9887 on bg | 9.62 / 6.10 (soft on panel 5.37) |
| 3 | Lime #c3fa70 on #07120d / panel | 15.64 / 13.77 |
| 3 | Amber #ffb454 on #211a10 / #050d09 | 9.76 / 11.15 |
| 3 | Dark ink #0a1a10 on lime slab | 14.75 |
| 3 | Non-text: line #294a39 on bg | 1.94 (decorative borders only); amber small-node stroke #8a6a38 3.93 (passes 3:1) |
| 4 | Focus | `a/button/[tabindex]:focus-visible` = 2px lime outline, 3px offset, 15.6:1. Skip link present on every page. Derived from CSS, not hand-tabbed |
| 4 | h1 count | exactly 1 on all 15 pages |
| 4 | Heading skips | 14 of 15 pages jump h2 to h4 (footer column titles `<h4>`). Home is clean (122233344) |
| 5 | Figures traced | see below |
| 6 | Weight (bytes) | html 6,111 to 15,201 (total 130,592 for 15 pages); styles.css 16,304. Largest: index 15,201, foundation 11,437, core 10,828 |
| 6 | External requests | 0: no script/img/iframe/css/font with an http src. External URLs are only outbound `<a>` links and canonical |

AA verdict: every text pair passes AA (4.5), most AAA.

## Figure trace (home + foundation)

- "44 read-only tools" (home hero, home cards): sourced only on mcp.html ("44 tools / 5 resources"), which itself cites a repo but no count date or file. On home it has no on-page source. TRUE as a repeat of mcp.html, not self-sourcing.
- "v0.2" on debook card (foundation): no source on the foundation page; found only on debook.html.
- "Statuses checked 2026-12-03": dated, but the check method is not stated.
- "Three transport projects / Three associated projects": count matches the cards. TRUE.
- "5 resources" appears in cards on core/mcp, not home. TRUE on mcp.html.
- Layer 1 "integration vision", "PLAN", "EARLY PREVIEW", "PRIVATE REPO · LIVE DEMO" are status labels with no linked evidence on the foundation page.

## OBJECTIONs

1. MAJOR: mobile hero minimum text 8.4px (labels "ANCHORS ON LAYER 1 ...", slab eyebrows 8.9px). Fix: raise `.k`/`.kb`/note text in the 360x600 viewBox to at least 11 user units (renders about 10.7px), or drop the eyebrow rows on mobile.
2. MAJOR: "44 read-only tools" is stated on the home page with no on-page source. Fix: link it to mcp.html and add "per autheo-MCP README, checked 2026-12-03" there, naming the file.
3. MINOR: h2 to h4 skip on 14 pages. Fix: make footer titles `<h3>` or `<p class="ft">`; same for the footer on home.
4. MINOR: "v0.2" and the status chips on foundation have no source. Fix: wrap chips as links to each project page or add "(source: repo tag)" in the page footer.
5. MINOR: desktop hero small text 10.6px mono caps with letter-spacing. Fix: lift `.k` from 10.5 to 12 viewBox units.
6. MINOR: mobile hero bottom is 11px from the fold, caption cut off. Fix: trim hero padding by about 24px so the caption lands above 812.
7. MINOR: "Statuses checked 2026-12-03" gives no method. Fix: add "against each repo's default branch".

## Verdict

OBJECT. Layout, contrast, focus, weight and zero external requests all verified and pass. Two majors remain (8.4px mobile text, an unsourced headline number); both are cheap fixes.
