# Krug (usability) - R1

Anchor: Don't Make Me Think - self-evident pages, five-second test, trunk test.

## Five-second test
- 1280x800: name = "Autheo Stack" (header + title). Topics: core stack, Foundation, debook/trust-it/AssetTrack. PASS. Diagram carries it; lede sentence is readable.
- 375x812: name and h1 visible, MCP/Layer 1/Marketplace/DevHub, debook/trust-it/AssetTrack visible. Lede paragraph is not seen above the diagram; the h1 ("Run it. Prove it. Put it to use.") says nothing about what this site is. PASS only thanks to the diagram.
- Legibility probe (debook): home node -> debook.html -> flow step 04 "BookingProof recorded on Autheo" (touches Layer 1) and the home dashed "anchors on Layer 1" link; status block says API is not yet wired to storage. Two touches found: Layer 1 and the Load Lab/Postgres-Redis-Kafka stack. Home map does not show which core piece debook uses until you open its page.

## Tasks
1. Where debook fits: 1 click from the diagram, plus a 2-step read. Fine.
2. Core vs foundation: green slabs vs amber ring, labelled. Fine on desktop; nav colours reinforce it.
3. Real vs plan: nav item "What is real" is the 5th tab; on mobile it is clipped off-screen (Roadmap already cut at "Roadm"). Horizontal nav scroll gives no cue. Per-page "What is real today" blocks help.

## OBJECTIONs
1. [major] Mobile nav hides "What is real" and truncates Roadmap (visible: Home, Core stack, Foundation, half Roadmap). The honesty page is the trust anchor. Fix: wrap nav to two rows or move to a menu button; show all five labels.
2. [major] Mobile text ~8.4px in the hero diagram (measured) is unreadable; associated nodes show empty circles with tiny captions beneath. Fix: floor 11-12px on mobile; put labels inside or stack the nodes as a list.
3. [major] H1 "Run it. Prove it. Put it to use." plus "ONE RULE" eyebrow are slogans, not description; the lede that explains it is lost on mobile first screen. Fix: h1 or visible subhead "Map of the Autheo core stack and Foundation projects"; keep lede visible on mobile.
4. [minor] Home map has no status cue (real/prototype/plan) per mark; user must leave the page to know what is real. Fix: small status chip on each node or a "prototype" tag with link to What is real.
5. [minor] Jargon: "proof rail", "01b", "Layer 0 DevHub" numbering with 01 and 01b is puzzling. Fix: plain one-line gloss or drop the numbering.
6. [minor] Hero bottom 743px (desktop) fits; on mobile 801px means the first screen is entirely diagram and no first action is named ("Every mark opens its page" is the only hint). Fix: add a visible "Start: Core stack / Foundation" pair of buttons above the fold.
7. [minor] Foundation/associated circles on desktop: "Chain security bot" and "RWA stack" sit far apart as bare text; clickability not signalled (no underline/arrow). Fix: hover/focus affordance plus an arrow glyph.

Blind spot: I favour familiar patterns; the diagram-as-home is strange but works.

Verdict: OBJECT (3 majors, all mobile-first-screen / navigation; fix them and it passes).
