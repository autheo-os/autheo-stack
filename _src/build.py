"""Builds the Autheo Stack site into ../site from the page bodies below.

Run:  python _src/build.py   (writes site/*.html, copies styles.css and favicon.svg)
"""
import math
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parent
SITE = ROOT.parent / "site"
BASE = "https://autheo-stack.shadw.app/"
REPO = "https://github.com/autheo-os/autheo-stack"
ASOF = "2026-12-03"
NEW = "2026-12-24"  # debook, Close Desk, Layer 1 and Theo ID were checked again on this date

# ---------------------------------------------------------------- icons
def ico(name):
    paths = {
        "devhub": '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
        "market": '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
        "l1": '<path d="M9.5 14.5 14.5 9.5"/><rect x="3" y="12" width="9" height="6" rx="3"/><rect x="12" y="6" width="9" height="6" rx="3"/>',
        "mcp": '<path d="M8 4c-3 0-3 2-3 4v2c0 1-1 2-2 2 1 0 2 1 2 2v2c0 2 0 4 3 4M16 4c3 0 3 2 3 4v2c0 1 1 2 2 2-1 0-2 1-2 2v2c0 2 0 4-3 4"/>',
        "debook": '<rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4M9 15l2 2 4-4"/>',
        "close": '<path d="M5 3h10l4 4v14H5z"/><path d="M8.500 12l2 2 4-4M8.500 18h7"/>',
        "id": '<circle cx="8" cy="12" r="4"/><path d="M12 12h9M17 12v4M20.500 12v3"/>',
        "trust": '<path d="M12 3 5 6v5c0 4.5 3 8 7 10 4-2 7-5.500 7-10V6z"/><path d="m9 12 2 2 4-4"/>',
        "asset": '<circle cx="5" cy="12" r="2.2"/><circle cx="12" cy="6" r="2.2"/><circle cx="19" cy="14" r="2.2"/><circle cx="12" cy="19" r="2.2"/><path d="m6.8 10.8 3.4-3.4M14 7.200l3.400 5M17.400 15.800 14 17.600M10 18l-3.500-4"/>',
        "agent": '<circle cx="12" cy="8" r="3.500"/><path d="M5 20c0-4 3-6 7-6s7 2 7 6M16 3l2 2-2 2"/>',
        "rwa": '<circle cx="12" cy="12" r="8.500"/><path d="M12 7v10M9 9.500c0-1.500 1.500-2 3-2s3 .7 3 2-1.500 1.600-3 2-3 .8-3 2.200 1.500 2 3 2 3-.5 3-2"/>',
        "bot": '<circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><path d="M12 12 18 6"/>',
        "docs": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13h7M9 17h7"/>',
    }
    return ('<span class="ico" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg></span>' % paths[name])


BRAND = ('<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="14" fill="#c3fa70"/>'
         '<path d="M13 43h13l9-22h13M35 21l11 22h6" fill="none" stroke="#0a1a10" stroke-width="5" '
         'stroke-linecap="round" stroke-linejoin="round"/><circle cx="35" cy="21" r="4.500" fill="#0a1a10"/>'
         '<circle cx="46" cy="43" r="4.500" fill="#0a1a10"/></svg>')

# ---------------------------------------------------------------- site map
CORE = [
    ("core.html", "Overview"),
    ("devhub.html", "Layer 0 · DevHub"),
    ("marketplace.html", "Marketplace"),
    ("layer1.html", "Layer 1"),
    ("theo-id.html", "Theo ID"),
    ("mcp.html", "MCP server"),
    ("debook.html", "debook"),
    ("close-desk.html", "Close Desk"),
]
FOUND = [
    ("foundation.html", "Overview"),
    ("trust-it.html", "trust-it"),
    ("assettrack.html", "AssetTrack"),
    ("associated.html", "Associated"),
    ("agents.html", "Agent environment"),
    ("rwa.html", "RWA stack"),
]
LABEL = dict(CORE + FOUND + [("roadmap.html", "Roadmap"), ("boundaries.html", "What is real"), ("index.html", "Home")])
NAV = [("index.html", "Home", ""), ("core.html", "Core stack", "nav-core"), ("foundation.html", "Foundation", "nav-foundation"),
       ("roadmap.html", "Roadmap", ""), ("boundaries.html", "What is real", "")]


def head_html(slug, title, desc, stack):
    canon = BASE + ("" if slug == "index.html" else slug[:-5])
    return f'''<!doctype html>
<html lang="en" data-stack="{stack}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#07120d">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="styles.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''


def header_html(slug, stack):
    cur_top = {"index.html": "index.html", "roadmap.html": "roadmap.html", "boundaries.html": "boundaries.html"}.get(
        slug, "core.html" if stack == "core" else "foundation.html")
    nav = "".join(
        f'<a class="{cls}" href="{f}"{" aria-current=\"page\"" if f == cur_top else ""}>{lab}</a>' for f, lab, cls in NAV)
    sub = ""
    if stack in ("core", "foundation"):
        items = CORE if stack == "core" else FOUND
        label = "Core stack" if stack == "core" else "Autheo Foundation"
        links = "".join(
            f'<a href="{f}"{" aria-current=\"page\"" if f == slug else ""}>{lab}</a>' for f, lab in items)
        sub = f'<div class="subnav"><div class="wrap" role="navigation" aria-label="{label} pages"><span class="sn-label">{label}</span>{links}</div></div>'
    return f'''<header class="site-header"><div class="wrap bar">
<a class="brand" href="index.html" aria-label="Autheo Stack home">{BRAND}<span>AUTHEO <small>/ STACK</small></span></a>
<nav class="nav" aria-label="Main">{nav}</nav></div>{sub}</header>
<main id="main">
'''


def footer_html():
    core = "".join(f'<li><a href="{f}">{l}</a></li>' for f, l in CORE)
    fnd = "".join(f'<li><a href="{f}">{l}</a></li>' for f, l in FOUND)
    return f'''</main>
<footer><div class="wrap">
<div class="foot">
<div><a class="brand" href="index.html">{BRAND}<span>AUTHEO <small>/ STACK</small></span></a>
<p style="margin-top:18px;max-width:38ch">A public architecture map of the Autheo core stack and the Autheo Foundation projects around it. Statuses checked {ASOF}; debook, Close Desk, Layer 1 and Theo ID {NEW}.</p>
<p><a href="{REPO}">Source on GitHub</a> · <a href="boundaries.html">What is real</a> · <a href="roadmap.html">Roadmap</a></p></div>
<div><p class="fh">Core stack</p><ul>{core}</ul></div>
<div><p class="fh">Autheo Foundation</p><ul>{fnd}</ul></div>
</div>
<p class="fine">This site describes architecture and prototypes. Nothing on it is a live service, an offer of securities, or financial, legal or investment advice. No login, tracking scripts, forms or external fonts.</p>
</div></footer>
</body>
</html>
'''


def pager(slug, order):
    names = [f for f, _ in order]
    if slug not in names:
        return ""
    i = names.index(slug)
    out = []
    if i > 0:
        f, l = order[i - 1]
        out.append(f'<a href="{f}"><small>Previous</small><b>← {l}</b></a>')
    else:
        out.append("<span style=\"flex:1\"></span>")
    if i < len(order) - 1:
        f, l = order[i + 1]
        out.append(f'<a href="{f}"><small>Next</small><b>{l} →</b></a>')
    return f'<div class="wrap pager">{"".join(out)}</div>'


def pagehead(crumbs, eyebrow, h1, lede, pills=None, btns=None):
    c = " / ".join(f'<a href="{f}">{l}</a>' if f else f"<span>{l}</span>" for f, l in crumbs)
    p = ""
    if pills:
        p = '<div class="status-row">' + "".join(f'<span class="pill {k}">{t}</span>' for k, t in pills) + "</div>"
    b = ""
    if btns:
        b = '<div class="btns">' + "".join(
            f'<a class="btn{" primary" if pr else ""}" href="{h}"{" rel=\"noopener\"" if h.startswith("http") else ""}>{t}</a>' for h, t, pr in btns) + "</div>"
    return (f'<div class="wrap head"><div class="crumb">{c}</div><div class="eyebrow"><i></i>{eyebrow}</div>'
            f'<h1>{h1}</h1><p class="lede">{lede}</p>{p}{b}</div>')


def sec(kicker, h2, intro, body, alt=False):
    intro_html = f"<p>{intro}</p>" if intro else ""
    return (f'<section{" class=\"alt\"" if alt else ""}><div class="wrap"><div class="sh"><div><span class="kicker">{kicker}</span>'
            f'<h2>{h2}</h2></div>{intro_html}</div>{body}</div></section>')


def facts(rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"


def pipe(steps):
    items = ""
    for i, (h, p, *flag) in enumerate(steps, 1):
        cls = ' class="chain"' if flag and flag[0] else ""
        items += f'<li{cls}><span class="n">{i:02d}</span><h3>{h}</h3><p>{p}</p></li>'
    return f'<ol class="pipe">{items}</ol>'


def card(icon, tag, title, text, href=None, go="Open"):
    inner = (f'<h3>{ico(icon)}<span>{title}</span></h3><span class="tag">{tag}</span><p>{text}</p>'
             + (f'<span class="go"><span>{go}</span><span>→</span></span>' if href else ""))
    if href:
        ext = ' rel="noopener"' if href.startswith("http") else ""
        return f'<a class="card" href="{href}"{ext}>{inner}</a>'
    return f'<div class="card">{inner}</div>'


def table(cap, cols, rows):
    th = "".join(f'<th scope="col">{c}</th>' for c in cols)
    tr = ""
    for r in rows:
        tr += f'<tr><th scope="row">{r[0]}</th>' + "".join(f"<td>{c}</td>" for c in r[1:]) + "</tr>"
    capt = f"<caption>{cap}</caption>" if cap else ""
    return f'<div class="tbl" role="region" aria-label="{cap or "Table"}" tabindex="0"><table>{capt}<thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'


# ---------------------------------------------------------------- hero figure
def hero_desktop():
    W, H = 1200, 480
    out = [f'<svg class="fig fig-d" viewBox="0 0 {W} {H}" role="group" aria-labelledby="fd-t fd-d" xmlns="http://www.w3.org/2000/svg">',
           '<title id="fd-t">The Autheo core stack and the Autheo Foundation</title>',
           '<desc id="fd-d">On the left, the core stack: Layer 0 DevHub at the base, then Marketplace, Layer 1 with Theo ID beside it, the MCP server, and two business applications on top, debook and Close Desk. On the right, the Autheo Foundation ring: Autheo Transportation (trust-it, AssetTrack) and associated projects (agent environment, RWA stack, chain security bot). Dashed lines show intended links, not live integrations: Foundation projects anchoring proofs on Layer 1 and the MCP server reading agent trust summaries. Every mark is a link to its page.</desc>']
    out.append('<a href="core.html"><text class="k lab-c" x="24" y="28" fill="#c3fa70">CORE STACK · WHAT AUTHEO BUILDS</text></a>')
    # rows top to bottom; a row is one full slab or two halves
    rows = [[("04 · BUSINESS APP", "debook", "Book a slot once", "debook.html"),
             ("04 · BUSINESS APP", "Close Desk", "Reconcile a raise before closing", "close-desk.html")],
            [("03 · INTERFACE", "MCP server", "Agent-facing read-only tools", "mcp.html")],
            [("02 · PROOF RAIL", "Layer 1", "Verification and settlement", "layer1.html"),
             ("02b · IDENTITY", "Theo ID", "Who signed, and was the key valid", "theo-id.html")],
            [("01b · PROVIDER SUPPLY", "Marketplace", "Provider offers and terms · not the scheduler", "marketplace.html")],
            [("01 · BASE LAYER", "Layer 0 · DevHub", "Hosting, deployments and workload placement", "devhub.html")]]
    y = 42
    for row in rows:
        w = 548 if len(row) == 1 else 268
        for i, (k, t, sub, href) in enumerate(row):
            base = href == "devhub.html"
            x = 24 + i * 280
            cls = "slab-r slab-base" if base else "slab-r"
            kk, tt, ss = ("kb", "tb", "sb") if base else ("k", "t", "s")
            out.append(f'<a href="{href}" aria-label="{t}: {sub}"><rect class="{cls}" x="{x}" y="{y}" width="{w}" height="78" rx="14"/>'
                       f'<text class="{kk}" x="{x+20}" y="{y+24}">{k}</text><text class="{tt}" x="{x+20}" y="{y+49}">{t}</text>'
                       f'<text class="{ss}" x="{x+20}" y="{y+67}">{sub}</text></a>')
        y += 86
    cx, cy, R = 905, 240, 165
    out.append(f'<circle class="ring" cx="{cx}" cy="{cy}" r="{R}"/>')
    # connectors
    out.append('<path class="link" d="M572 253 C 640 253 670 245 742 240"/>')
    out.append('<path class="link link2" d="M572 167 C 650 160 720 330 779 346"/>')
    out.append('<text class="lab" x="584" y="274" fill="#ffb454">PROOF ANCHORS</text>')
    out.append('<text class="lab lab-c" x="584" y="152" style="fill:#75dba8">TRUST SUMMARIES</text>')
    out.append(f'<a href="foundation.html" aria-label="Autheo Foundation overview"><circle class="hub" cx="{cx}" cy="{cy}" r="56"/>'
               f'<text class="core-t" x="{cx}" y="{cy-3}" text-anchor="middle">AUTHEO</text><text class="core-t" x="{cx}" y="{cy+13}" text-anchor="middle">FOUNDATION</text></a>')
    out.append(f'<text class="lab" x="{cx}" y="166" text-anchor="middle">TRANSPORTATION ↑</text>')
    out.append(f'<text class="lab" x="{cx}" y="332" text-anchor="middle">ASSOCIATED ↓</text>')

    def pos(deg):
        return cx + R * math.cos(math.radians(deg)), cy + R * math.sin(math.radians(deg))
    big = [(232, "trust-it", "trust-it.html", "Mark goods and trace their history, verified on-chain"),
           (308, "AssetTrack", "assettrack.html", "Shipment custody handoffs and delivery receipts")]
    for deg, name, href, label in big:
        x, y2 = pos(deg)
        out.append(f'<a href="{href}" aria-label="{name}: {label}"><circle class="node" cx="{x:.0f}" cy="{y2:.0f}" r="45"/>'
                   f'<text class="nl" x="{x:.0f}" y="{y2+5:.0f}" text-anchor="middle" style="font-size:14.5px">{name}</text></a>')
    small = [(140, "Agent environment", "agents.html", "Agent environment"),
             (90, "RWA stack", "rwa.html", "RWA stack"),
             (40, "Chain security bot", "associated.html#chain-security", "Chain security bot")]
    for deg, name, href, label in small:
        x, y2 = pos(deg)
        out.append(f'<a href="{href}" aria-label="{label}"><circle class="node sm" cx="{x:.0f}" cy="{y2:.0f}" r="34"/>'
                   f'<text class="nl sm" x="{x:.0f}" y="{y2+53:.0f}" text-anchor="middle">{name}</text></a>')
    out.append("</svg>")
    return "".join(out)


def hero_mobile():
    out = ['<svg class="fig fig-m" viewBox="0 0 360 600" role="group" aria-labelledby="fm-t" xmlns="http://www.w3.org/2000/svg">',
           '<title id="fm-t">The Autheo core stack and the Autheo Foundation</title>',
           '<a href="core.html"><text class="k lab-c" style="letter-spacing:.06em;font-size:13px" x="12" y="22" fill="#c3fa70">CORE STACK · WHAT AUTHEO BUILDS</text></a>']
    rows = [[("debook", "Book a slot once", "debook.html"), ("Close Desk", "Reconcile a raise", "close-desk.html")],
            [("MCP server", "Agent-facing read-only tools", "mcp.html")],
            [("Layer 1", "Proof and settlement", "layer1.html"), ("Theo ID", "Whose key signed", "theo-id.html")],
            [("Marketplace", "Provider offers and terms", "marketplace.html")],
            [("Layer 0 · DevHub", "Hosting and workload placement", "devhub.html")]]
    y = 32
    for row in rows:
        w = 336 if len(row) == 1 else 164
        for i, (t, sub, href) in enumerate(row):
            base = href == "devhub.html"
            x = 12 + i * 172
            cls = "slab-r slab-base" if base else "slab-r"
            tt, ss = ("tb", "sb") if base else ("t", "s")
            out.append(f'<a href="{href}" aria-label="{t}: {sub}"><rect class="{cls}" x="{x}" y="{y}" width="{w}" height="48" rx="12"/>'
                       f'<text class="{tt}" x="{x+14}" y="{y+22}" style="font-size:17px">{t}</text>'
                       f'<text class="{ss}" x="{x+14}" y="{y+39}" style="font-size:13.5px">{sub}</text></a>')
        y += 54
    out.append('<path class="link" d="M180 298 L180 316"/>')
    out.append('<a href="foundation.html"><text class="core-t" x="180" y="338" text-anchor="middle" style="letter-spacing:.06em;font-size:13px">AUTHEO FOUNDATION · BUILT AROUND IT</text></a>')
    out.append('<text class="lab" x="180" y="366" text-anchor="middle" style="letter-spacing:.06em;font-size:13px">TRANSPORTATION</text>')
    for x, name, href in [(110, "trust-it", "trust-it.html"), (250, "AssetTrack", "assettrack.html")]:
        out.append(f'<a href="{href}" aria-label="{name}"><circle class="node" cx="{x}" cy="414" r="40"/>'
                   f'<text class="nl" x="{x}" y="419" text-anchor="middle" style="font-size:13px">{name}</text></a>')
    out.append('<text class="lab" x="180" y="480" text-anchor="middle" style="letter-spacing:.06em;font-size:13px">ASSOCIATED</text>')
    for x, name, href in [(64, "Agent env", "agents.html"), (180, "RWA stack", "rwa.html"), (296, "Security bot", "associated.html#chain-security")]:
        out.append(f'<a href="{href}" aria-label="{name}"><circle class="node sm" cx="{x}" cy="522" r="26"/>'
                   f'<text class="nl sm" x="{x}" y="568" text-anchor="middle" style="font-size:13px">{name}</text></a>')
    out.append('<text class="lab" x="180" y="592" text-anchor="middle" style="letter-spacing:.06em;font-size:13px;fill:#ffb454">INTENDED LINKS · ANCHORS ON LAYER 1</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- pages
PAGES = {}


def page(slug, title, desc, stack, body, order=None):
    PAGES[slug] = (title, desc, stack, body, order)


# ----- home
home = f'''<div class="wrap hero">
<div class="eyebrow"><i></i>AUTHEO STACK <b>/</b> CORE <b>+</b> FOUNDATION</div>
<h1>Two stacks. One public map.</h1>
<p class="lede">The core stack is what Autheo builds, from hosting to business apps. The Autheo Foundation is the ring of projects around it. Most pieces are prototypes or plans; each page says which.</p>
<div class="fig-wrap">{hero_desktop()}{hero_mobile()}
<div class="fig-cap"><span>Public architecture map · prototypes and plans, not live services</span><span>Solid = core · amber = Foundation · dashed = intended link</span></div></div>
</div>
<section><div class="wrap"><div class="split">
<a class="stackcard core" href="core.html"><span class="tag">STACK 01 · CORE</span><h2>The Autheo core stack</h2>
<p>What Autheo itself builds: a place to run workloads, a market for the capacity, a proof rail to verify against, an identity registry, a tool surface for agents, and two business applications on top.</p>
<ul><li>Layer 0 · DevHub</li><li>Marketplace</li><li>Layer 1</li><li>Theo ID</li><li>MCP server</li><li>debook</li><li>Close Desk</li></ul><span class="go">Explore the core stack →</span></a>
<a class="stackcard found" href="foundation.html"><span class="tag">STACK 02 · FOUNDATION</span><h2>The Autheo Foundation</h2>
<p>Projects built around the core, led by Autheo Transportation: mark the goods, prove the handoff. Associated projects extend it to agents, assets and chain security.</p>
<ul><li>trust-it</li><li>AssetTrack</li><li>Agent environment</li><li>RWA stack</li><li>Chain security bot</li></ul><span class="go">Explore the Foundation →</span></a>
</div></div></section>
<section class="alt"><div class="wrap"><div class="sh"><div><span class="kicker">THE SHARED IDEA</span><h2>Make the handoff inspectable.</h2></div>
<p>Nobody trusts an order or an asset they did not watch being made. Both stacks answer with the same rule: every action carries provable authority, and proof comes before settlement.</p></div>
<div class="grid g3">
{card("devhub","CORE","Run it","DevHub is the hosting platform that places workloads (prototype); Marketplace is meant to bring the capacity and terms.", "devhub.html","Layer 0")}
{card("l1","CORE","Prove it","Layer 1 is a separate rail: anchor validated digests, never raw documents.", "layer1.html","Layer 1")}
{card("trust","FOUNDATION","Use it","Product cards and custody events, with bookings from debook, are the first things planned to anchor proofs there.", "foundation.html","Foundation")}
</div></div></section>
<section><div class="wrap"><div class="callout"><strong>Read this first.</strong> This is a map of the direction, not a claim of completion. Each project page says what exists, in which repository, and what it does not claim. See <a href="boundaries.html">What is real</a>. Repositories sit under different GitHub owners (autheo-os, SolutionsAsService, ThothDivision); each page names its repo.</div></div></section>'''
page("index.html", "Autheo Stack — core stack and Autheo Foundation",
     "A public map of the Autheo core stack (Layer 0 DevHub, Marketplace, Layer 1, Theo ID, MCP, debook, Close Desk) and the Autheo Foundation projects: trust-it, AssetTrack and associated work.",
     "home", home)

# ----- core overview
core_body = pagehead([("index.html", "Home"), (None, "Core stack")], "STACK 01 · CORE", "The platform Autheo itself builds.",
    "Seven pieces with distinct jobs. Layer 0 hosts and places workloads, Marketplace brings provider supply and terms, Layer 1 is the proof rail, Theo ID records whose keys signed what, and the MCP server gives agents read-only tools. debook and Close Desk are the business applications on top. They are not asserted to be automatically connected.",
    [("warn", "Mixed status: public repo, prototype, private repo, vision")], [("devhub.html", "Start with Layer 0", True), ("boundaries.html", "What is real", False)])
core_body += sec("01 / SYSTEM MAP", "One platform.<br><span>Distinct roles.</span>",
    "Marketplace coordinates provider offers and terms for Layer 0; DevHub deploys and places workloads. Layer 1 is a separate proof rail, not every event is a payment.",
    '''<div class="slabs">
<a class="slab" href="close-desk.html"><span class="tag">04 · BUSINESS APP</span><h3>Close Desk</h3><p>Reconciles an equity raise before closing, in the browser. It never moves money or issues units.</p></a>
<a class="slab" href="debook.html"><span class="tag">04 · BUSINESS APP</span><h3>debook</h3><p>Books a time slot once, with proof of the booking planned on Layer 1.</p></a>
<a class="slab" href="mcp.html"><span class="tag">03 · INTERFACE</span><h3>MCP server</h3><p>Agent-facing, read-only tools for DevHub, Marketplace, chain reads and trust summaries.</p></a>
<a class="slab" href="layer1.html"><span class="tag">02 · PROOF RAIL</span><h3>Layer 1</h3><p>An intended chain for verification and token settlement. Separate from provider placement.</p></a>
<a class="slab" href="theo-id.html"><span class="tag">02b · IDENTITY</span><h3>Theo ID</h3><p>A registry, designed as a Layer 1 module, of which post-quantum keys belong to an identity and when each was valid.</p></a>
<a class="slab" href="marketplace.html"><span class="tag">01b · PROVIDER SUPPLY</span><h3>Marketplace</h3><p>Provider profiles, offers and terms. Coordinates supply; it is not the scheduler.</p></a>
<div class="rail"><span>↑ tools · proof events</span><span>provider terms into L0 ↓</span></div>
<a class="slab base" href="devhub.html"><span class="tag">01 · BASE LAYER</span><h3>Layer 0 · DevHub</h3><p>Hosting, deployments and workload placement on a distributed, local-first fabric. It is where applications run, not the ledger where custody is decided.</p></a>
</div>''')
core_body += sec("02 / THE PIECES", "Each piece,<br><span>its own page.</span>", "Follow a card for what exists today, where the code lives and what it does not claim.",
    '<div class="grid g2">'
    + card("devhub", "PUBLIC REPO · SOURCE-AVAILABLE", "Layer 0 · DevHub", "A self-hosted, peer-to-peer cloud: serverless functions, containers and static sites on a mesh of your own machines.", "devhub.html", "Read more")
    + card("market", "PRIVATE REPO · PREVIEW", "Marketplace", "Compute offers and provider terms for L0 nodes. Verified bindings and preview listings are not asserted live.", "marketplace.html", "Read more")
    + card("l1", "INTEGRATION VISION", "Layer 1", "Anchor selected digests after validation; keep documents and telemetry off-chain.", "layer1.html", "Read more")
    + card("mcp", "PUBLIC REPO · READ-ONLY PROTOTYPE", "MCP server", "44 tools and 5 resources for agents to query the platform. No keys, no custody, no purchase.", "mcp.html", "Read more")
    + card("id", "PRIVATE REPO · TEST NETWORKS", "Theo ID", "Who signed this, and was their key valid at that moment? Post-quantum signatures only.", "theo-id.html", "Read more")
    + card("debook", "PUBLIC REPO · v0.2", "debook", "High-load booking service design with on-chain proofs of ownership. Go, PostgreSQL, Redis and Kafka.", "debook.html", "Read more")
    + card("close", "PUBLIC REPO · FREE TIER", "Close Desk", "Compares subscriptions, funding and approved allocations before a deal closes, and explains every difference.", "close-desk.html", "Read more")
    + '</div>', alt=True)
core_body += sec("03 / A WORKLOAD", "What moves through<br><span>the core stack?</span>", "One workload, four steps, each owned by a different piece.",
    pipe([("Source &amp; host", "Marketplace exposes provider offers and terms. DevHub keeps deployment and placement authority on Layer 0."),
          ("Ask with tools", "An agent queries the MCP server for DevHub, Marketplace and chain data. Tool access does not grant custody authority."),
          ("Verify", "Validated proof digests can be anchored on Layer 1. Documents and telemetry stay off-chain.", True),
          ("Settle", "Settlement follows valid proofs under an approved contract. Planned; the public site cannot do it.")]))
core_body += sec("04 / DOCUMENTATION", "Read the developer docs.", "The Autheo developer documentation is a static site with local search.",
    f'<div class="grid g2">{card("docs","PUBLIC SITE","Autheo developer documentation","Platform map, API reference and the hosting and verification guide. Plain HTML, no framework.","https://autheo-dev-docs.shadw.app/","Open the docs")}'
    f'{card("devhub","FOUNDATION","Projects built on the core","trust-it, AssetTrack and the associated projects use the core stack, mostly Layer 1.","foundation.html","See the Foundation")}</div>')
page("core.html", "Core stack — Autheo Stack",
     "The Autheo core stack: Layer 0 DevHub, Marketplace, Layer 1, Theo ID, the MCP server, debook and Close Desk, each with a distinct role and an honest status.",
     "core", core_body, CORE)

# ----- devhub
d = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "Layer 0 · DevHub")], "01 · BASE LAYER", "Layer 0: a cloud you can run on your own machines.",
    "DevHub brings projects, deployments and services onto a distributed, local-first hosting fabric. Its README describes the code as a Rust reverse-engineering of Hive and Fluid compute, wired into one node binary and a dashboard.",
    [("ok", "Public repo"), ("", "Open BSL, source-available"), ("warn", "Not a ledger")], [("https://github.com/autheo-os/L0_devhub_deploy", "autheo-os/L0_devhub_deploy", True)])
d += sec("AT A GLANCE", "What it is,<br><span>in one table.</span>", "", facts([
    ("Repository", '<a href="https://github.com/autheo-os/L0_devhub_deploy">autheo-os/L0_devhub_deploy</a>'),
    ("Language", "Rust"), ("Transport", "Iroh QUIC between nodes"), ("Isolation", "litebox or Firecracker microVM"),
    ("Licence", "Open BSL (per the repository description)"), ("Checked", ASOF)]))
d += sec("HOW IT WORKS", "From a git repo<br><span>to a running cell.</span>", "Two layers share one isolation backend, per the repository's architecture notes.",
    pipe([("Build (Hive)", "Turn a git repo into build output with a control plane and per-Hive API."),
          ("Place", "A scheduler, autoscaler and warm pools place the workload on a node in the mesh."),
          ("Isolate", "A cell runs as a litebox sandboxed kernel, or as a Firecracker microVM where KVM or PVM is available."),
          ("Serve", "Fluid compute serves functions, containers and static sites over the peer-to-peer mesh.")]), alt=True)
d += sec("BOUNDARIES", "What it is not.", "", '<div class="grid g2"><div class="callout"><strong>Not the ledger.</strong> DevHub is where applications and tooling run. Custody and settlement are decided on the proof rail, not here.</div><div class="callout"><strong>Not a live capacity guarantee.</strong> The public repository is software. This site does not claim a running network, public nodes or paid capacity.</div></div>')
page("devhub.html", "Layer 0 · DevHub — Autheo Stack", "Layer 0 DevHub: a self-hosted peer-to-peer cloud with Hive-style builds and Fluid compute, run on your own machines.", "core", d + pager("devhub.html", CORE), CORE)

# ----- marketplace
m = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "Marketplace")], "01b · PROVIDER SUPPLY", "Where provider capacity meets terms.",
    "Marketplace coordinates provider profiles, compute offers, THEO terms and provider-side reporting for L0 nodes. DevHub still deploys and places workloads.",
    [("warn", "Private repository"), ("warn", "Provider preview"), ("", "Not the scheduler")])
m += sec("AT A GLANCE", "What it is.", "", facts([("Repository", "autheo_marketplace_deploy (private)"), ("What it is", "Development build of a P2P marketplace for compute commodity trading"),
    ("Hands to", "Layer 0 · DevHub"), ("Checked", ASOF)]))
m += sec("ROLE", "Supply on one side,<br><span>placement on the other.</span>", "The split keeps one authority per decision.",
    pipe([("Provider profile", "A provider describes itself and its nodes."), ("Offer &amp; terms", "Compute offers carry terms, including THEO terms."),
          ("Into L0", "Provider terms flow into Layer 0; DevHub remains the deployer and placement authority."), ("Report", "Provider-side reporting covers L0 nodes; verification is not asserted live.")]), alt=True)
m += sec("BOUNDARIES", "What is not claimed.", "", '<div class="callout"><strong>Preview listings and node bindings are not live capacity guarantees.</strong> Verified bindings, preview listings and paid capacity are not asserted as live. The repository is private, so there is no public code link.</div>')
page("marketplace.html", "Marketplace — Autheo Stack", "Autheo Marketplace: provider profiles, compute offers and terms feeding Layer 0 DevHub. A provider preview, not live capacity.", "core", m + pager("marketplace.html", CORE), CORE)

# ----- layer 1
l = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "Layer 1")], "02 · PROOF RAIL", "A separate rail for proof and settlement.",
    "An intended blockchain rail for verification and token settlement. Documents and telemetry stay off-chain; selected digests and signer references are anchored only after validation. A receipt is not itself a release of funds.",
    [("warn", "Integration vision"), ("", "Not provider placement")])
l += sec("DESIGN RULES", "Three rules<br><span>for the rail.</span>", "",
    '<div class="grid g3">' + card("l1", "RULE 01", "Off-chain by default", "Keep documents and telemetry off-chain. Anchor digests and signer references only.")
    + card("trust", "RULE 02", "Validate, then anchor", "Nothing is anchored until its proof has been checked.")
    + card("rwa", "RULE 03", "Receipt is not payment", "Settlement needs verified signed proofs, an approved contract and controlled funds.") + "</div>")
l += sec("WHO POINTS AT IT", "Who is<br><span>pointing at it?</span>", "debook and the Foundation projects are the first consumers. The testnet endpoint and chain id appear in trust-it's public configuration.",
    table("Projects and their Layer 1 touch-points", ["Project", "What it anchors or reads", "Status"], [
        ('<a href="debook.html">debook</a>', "A BookingProof contract records proof of booking ownership", "In the repository; see the debook page for current scope"),
        ('<a href="trust-it.html">trust-it</a>', "A TrustItRegistry contract (v2) takes Merkle-batched product versions, paid by the producer's wallet", "Wallet-signed; testnet configuration (chain id 21270)"),
        ('<a href="assettrack.html">AssetTrack</a>', "Optional anchor of a delivery digest; read-only ownership check on debook's contract", "Optional and off unless configured"),
        ('<a href="rwa.html">RWA stack</a>', "Delivery-versus-payment settlement planned on Layer 1", "Plan; a walking skeleton on a local chain"),
        ('<a href="theo-id.html">Theo ID</a>', "An identity registry built as a module of the chain", "Runs on local test networks only")]), alt=True)
l += sec("POST-QUANTUM WORK", "Preparing the chain<br><span>for quantum computers.</span>", "Large quantum computers would break the elliptic-curve signatures most blockchains use today, so the chain is being moved to signature standards designed to resist them.",
    '<div class="two"><ul class="ticks"><li><strong>Validators:</strong> a development version of the chain has run on test networks with ML-DSA-65 validator keys, a NIST standard (FIPS 204).</li><li><strong>Accounts:</strong> moving existing accounts to new keys is built and being tested.</li><li><strong>Bridges and other chains</strong> still use elliptic curves, because those chains do.</li></ul>'
    f'<div class="callout"><strong>Test networks only.</strong> None of this is on the live network, the code is in a private repository, and it has not been audited. No date is given here. Checked {NEW}.</div></div>')
l += sec("TOOLING", "Read it through MCP.", "", f'<p class="note">The <a href="mcp.html">MCP server</a> exposes chain reads. See also the <a href="https://github.com/autheo-os/autheo-MCP">autheo-MCP repository</a>. This site does not sign, anchor or settle anything.</p>')
page("layer1.html", "Layer 1 — Autheo Stack", "Autheo Layer 1: the intended proof and settlement rail, with off-chain documents and anchored digests, which projects touch it, and the post-quantum work under way.", "core", l + pager("layer1.html", CORE), CORE)

# ----- mcp
mc = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "MCP server")], "03 · INTERFACE", "Tools for agents. Read-only.",
    "A Model Context Protocol surface for querying DevHub, Marketplace, chain data and trust summaries: 44 tools and 5 resources. Tool access does not grant custody authority or enable a purchase.",
    [("ok", "Public repo"), ("warn", "Read-only prototype"), ("", "Not connected to a live service")], [("https://github.com/autheo-os/autheo-MCP", "autheo-os/autheo-MCP", True)])
mc += sec("AT A GLANCE", "What it is.", "", facts([("Repository", '<a href="https://github.com/autheo-os/autheo-MCP">autheo-os/autheo-MCP</a>'), ("Surface", "44 tools / 5 resources"),
    ("Mode", "Read-only"), ("Website", '<a href="https://github.com/autheo-os/autheo-mcp-site">autheo-mcp-site</a> (catalog, workflows, setup)'), ("Checked", ASOF)]))
mc += sec("AGENT TRUST", "Inspect an agent,<br><span>never act as one.</span>", "Five optional read-only tools and the autheo://agent-trust resource verify a short-lived signed summary using an operator-pinned key.",
    '<div class="two"><ul class="ticks"><li><strong>Verifies,</strong> does not issue: no mandate issuance, approval override or payment.</li><li><strong>No keys:</strong> no private key or wallet custody lives in the server.</li><li><strong>Operator-pinned:</strong> the signing key is pinned by the operator.</li></ul>'
    f'<div class="callout ok">The sibling <a href="agents.html">Agent environment</a> owns identity, policy, simulated budgets and receipts. MCP only reads its public summary.</div></div>', alt=True)
mc += sec("BOUNDARIES", "What is not claimed.", "", '<div class="callout">The product website does not host the MCP server, request credentials or execute Autheo operations. The server is configured as a prototype and is not automatically connected to a live service.</div>')
page("mcp.html", "MCP server — Autheo Stack", "The Autheo MCP server: 44 read-only tools and 5 resources for DevHub, Marketplace, chain reads and agent trust inspection.", "core", mc + pager("mcp.html", CORE), CORE)

# ----- foundation overview
f = pagehead([("index.html", "Home"), (None, "Autheo Foundation")], "STACK 02 · AUTHEO FOUNDATION", "The ring of projects built around the core.",
    "Autheo Transportation leads it: mark the goods, prove the handoff. Associated projects extend the same idea to agents, tokenized assets and chain security. None of them is part of the platform itself.",
    [("warn", "Prototypes and plans"), ("", "Two transport projects"), ("", "Three associated projects")], [("trust-it.html", "Start with trust-it", True), ("boundaries.html", "What is real", False)])
f += sec("01 / AUTHEO TRANSPORTATION", "Mark it, then<br><span>prove the handoff.</span>", "Two projects that follow a load from label to receipt. Booking the slot is <a href=\"debook.html\">debook</a>, in the core stack. Each is designed to anchor proofs on Layer 1; that link is not asserted live.",
    '<div class="grid g2">'
    + card("trust", "PUBLIC REPO", "trust-it", "High-load traceability and marking service: public product cards, append-only history, on-chain verification.", "trust-it.html", "trust-it")
    + card("asset", "PRIVATE REPO · DEMO SITE", "AssetTrack", "Shipment and custody workspace: handoffs, receipts, signed node readings and dock booking.", "assettrack.html", "AssetTrack") + "</div>")
f += sec("02 / A SINGLE LOAD", "What would move<br><span>through the Foundation?</span>", "A brokered reefer load makes it concrete without pretending a demo generated real-world proof.",
    pipe([("Reserve", "A dock or delivery window is booked once, with an idempotency key. This is debook's pattern, from the core stack."),
          ("Mark &amp; trace", "A product card with a QR code and an append-only logistics history. trust-it's pattern."),
          ("Record custody", "AssetTrack models tender, pickup bill and seal, transit and a receiver-signed proof of delivery. Exceptions pause the clean path."),
          ("Verify, then settle", "Validated digests can be anchored on Layer 1; payment follows only authorised conditions. The public pilot does neither.", True)]), alt=True)
f += sec("03 / ASSOCIATED", "Related, but<br><span>not transport.</span>", "Autheo-associated projects that are not core and not part of the transport cluster.",
    '<div class="grid g3">'
    + card("agent", "LOCAL REFERENCE", "Agent environment", "Signed agent passports, scoped mandates, policy checks and receipts.", "agents.html", "Agent environment")
    + card("rwa", "PLAN · WALKING SKELETON", "RWA stack", "Non-custodial tokenization, DEX and cross-chain interop: pick an asset and a chain.", "rwa.html", "RWA stack")
    + card("bot", "EARLY PREVIEW", "Chain security bot", "A contract scanner and chain-invariant monitor for Cosmos and EVM chains.", "associated.html#chain-security", "Chain security bot") + "</div>")
f += sec("04 / HOW IT USES THE CORE", "Which core pieces<br><span>does each use?</span>", "",
    table("Foundation projects against the core stack", ["Project", "Layer 0 · DevHub", "Layer 1", "MCP"], [
        ('<a href="trust-it.html">trust-it</a>', "Static front end only; the API needs a container host", "TrustItRegistry (v2), testnet config", "—"),
        ('<a href="assettrack.html">AssetTrack</a>', "Own Next.js host", "Optional digest anchor; read-only booking check", "—"),
        ('<a href="agents.html">Agent environment</a>', "Planned Dev Portal / L0 integration", "Identity contracts (its Phase A)", "Public trust summary is read by MCP"),
        ('<a href="rwa.html">RWA stack</a>', "—", "DvP settlement (planned)", "Read-only order tools (planned)")]), alt=True)
page("foundation.html", "Autheo Foundation — Autheo Stack", "The Autheo Foundation: Autheo Transportation (trust-it, AssetTrack) and associated projects built around the Autheo core stack.", "foundation", f + pager("foundation.html", FOUND), FOUND)

# ----- debook
db = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "debook")], "04 · BUSINESS APP · BOOKING", "Book a slot once. Ownership proof is the goal.",
    "debook is a booking service design for time slots: list what is free, reserve one, check the owner. Its README plans asynchronous processing and ownership proof on the Autheo blockchain; the current API only offers health and readiness checks.",
    [("ok", "Public repo"), ("", "v0.2"), ("warn", "Early: read the status note")],
    [("https://github.com/SolutionsAsService/debook", "SolutionsAsService/debook", True), ("https://debook-nu.vercel.app", "Open the demo", False)])
db += sec("AT A GLANCE", "What it is.", "", facts([("Repository", '<a href="https://github.com/SolutionsAsService/debook">SolutionsAsService/debook</a>'),
    ("Stack", "Go, PostgreSQL, Redis, Kafka, ClickHouse"), ("Observability", "Prometheus, OpenTelemetry, Jaeger"), ("Front end", "React Load Lab"),
    ("On-chain", "Solidity BookingProof contract on Autheo"), ("Checked", NEW)]))
db += sec("HOW A BOOKING FLOWS", "Reserve, record,<br><span>then prove.</span>", "Each booking commits in one transaction, then an outbox carries it to the workers.",
    pipe([("Get slots", "Clients list available time slots for a resource and region."),
          ("Book", "One transaction: idempotency check, slot version, reserve, booking, stored request."),
          ("Outbox &amp; workers", "An outbox relay and workflow workers process the booking asynchronously through Kafka."),
          ("BookingProof", "A proof of ownership is recorded on Autheo; anyone can check the slot's owner.", True)]), alt=True)
db += sec("WHO IT IS FOR", "Limited slots,<br><span>unlimited demand.</span>", "",
    '<ul class="ticks"><li><strong>Transport and logistics:</strong> delivery windows, loading bays and EV charging slots.</li><li><strong>Healthcare:</strong> appointments, tests and procedures.</li><li><strong>Hospitality and rentals:</strong> rooms, equipment, vehicles.</li><li><strong>Events:</strong> timed tickets, tours, venues, traffic spikes when sales open.</li></ul>')
db += sec("STATUS", "What is real today.", "", '<div class="callout"><strong>Read the repository for current scope.</strong> The v0.2 README says the API serves health and readiness checks and is not yet connected to the storage services; the Docker environment, a React Load Lab for 1 to 1,000 sessions per second, migrations and a slot seeder are in place. Treat the booking flow above as the design.</div>', alt=True)
page("debook.html", "debook — Autheo Stack", "debook: a high-load booking service with on-chain proofs of ownership, built with Go, PostgreSQL, Redis and Kafka.", "core", db + pager("debook.html", CORE), CORE)

# ----- close desk
cd = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "Close Desk")], "04 · BUSINESS APP · CLOSING", "Find the mismatch before the deal closes.",
    "Close Desk reconciles an apartment equity raise. It compares what investors signed, what money cleared and what the sponsor approved, explains every difference, and exports a reviewed ownership register for the administrator.",
    [("ok", "Public repo"), ("", "Free tier, no account"), ("warn", "Not the legal register")], [("https://github.com/Lpierzina/Autheo-Close-Desk", "Lpierzina/Autheo-Close-Desk", True)])
cd += sec("AT A GLANCE", "What it is.", "", facts([("Repository", '<a href="https://github.com/Lpierzina/Autheo-Close-Desk">Lpierzina/Autheo-Close-Desk</a>'),
    ("Input", "Three CSV files: subscriptions, funding, approved allocations"), ("Output", "Reviewed ownership register and an exceptions list, as CSV"),
    ("Where data goes", "Records are processed in your browser"), ("Limits", "4 MB, 20,000 rows and 60 columns per file"), ("Checked", NEW)]))
cd += sec("HOW IT WORKS", "Three files in,<br><span>one register out.</span>", "Signed, cleared and approved amounts stay three separate numbers all the way through.",
    pipe([("Add the files", "Signed subscriptions, bank or escrow funding, and approved allocations. Columns are mapped and checked first."),
          ("Review matches", "Records match on subscription IDs or a linked reference, never on names or amounts."),
          ("Resolve exceptions", "A blocking exception needs corrected evidence. Writing a note does not clear it."),
          ("Export", "Confirm the reviewed snapshot, then download the register for the administrator.")]), alt=True)
cd += sec("PLANS", "What each tier has.", "From the repository's README.",
    table("Close Desk tiers", ["Tier", "What is in it", "Status"], [
        ("Free", "One workspace in memory, a sample deal, reconciliation, allocation review and CSV exports. No account", "Described as available"),
        ("Professional, $99 a month", "Up to 10 active deals in an encrypted browser vault, encrypted backups, branded PDFs and tokenization readiness checks", "Described as available; needs the account service"),
        ("Business, Enterprise, tokenization services", "Custom work with Autheo", "Coming soon")]))
cd += sec("BOUNDARIES", "What it does not do.", "", '<div class="callout"><strong>It never moves money, issues units or starts a refund.</strong> Its output is not the official legal register, and cleared amounts are as recorded, not independently confirmed. Tokenization readiness is a checklist, not a token.</div>', alt=True)
page("close-desk.html", "Close Desk — Autheo Stack", "Close Desk reconciles an equity raise before closing: subscriptions, funding and approved allocations compared in the browser, with a reviewed register export.", "core", cd + pager("close-desk.html", CORE), CORE)

# ----- theo id
ti = pagehead([("index.html", "Home"), ("core.html", "Core stack"), (None, "Theo ID")], "02b · IDENTITY", "Who signed this, and was their key valid then?",
    "Theo ID is a registry, built as a module of the Autheo chain, of which keys belong to an identity and when each one was valid. The full history is signed and kept in order, so anyone can check an old signature later.",
    [("warn", "Private repository"), ("warn", "Test networks only"), ("", "Not audited")])
ti += sec("AT A GLANCE", "What it is.", "", facts([("Repository", "PQCtheoID (private)"), ("Signatures", "ML-DSA-65 and ML-DSA-87 only (NIST FIPS 204)"),
    ("Name format", "did:theo:&lt;network&gt;:&lt;hash of the first record&gt;"), ("Checked by", "Two separate implementations and a shared set of test files"), ("Checked", NEW)]))
ti += sec("HOW IT WORKS", "One identity,<br><span>keys that can change.</span>", "The identity's name never changes when its keys do.",
    pipe([("Create", "The first signed record makes the identity. Its name is a hash of that record."),
          ("Add and retire keys", "Control keys change the record. Signing keys only sign things outside it."),
          ("Look back", "Ask whether a key was valid at a given block. Old answers do not change when a key is retired later."),
          ("Check it yourself", "A client library checks each answer against the chain, so it does not have to trust the node it asks.", True)]), alt=True)
ti += sec("THREE SAFEGUARDS", "When things<br><span>go wrong.</span>", "",
    '<div class="grid g3">' + card("id", "RECOVERY", "A stolen key", "A recovery key, kept offline, removes the thief's keys and puts in a new one. It has to be added beforehand.")
    + card("l1", "MOVING", "A new chain", "Identities keep working when the registry moves to a chain with a new ID.")
    + card("agent", "ACCOUNTS", "A linked account", "A chain account can be tied to an identity, and only if both agree.") + "</div>")
ti += sec("BOUNDARIES", "What is not claimed.", "", '<div class="callout"><strong>It is not on the live network.</strong> It runs on test networks, and nobody outside the project has reviewed its security. It proves which key signed; it does not prove who a person is.</div>', alt=True)
page("theo-id.html", "Theo ID — Autheo Stack", "Theo ID: a registry of post-quantum signing keys on the Autheo chain, with a signed history that shows whether a key was valid at a given moment.", "core", ti + pager("theo-id.html", CORE), CORE)

# ----- trust-it
t = pagehead([("index.html", "Home"), ("foundation.html", "Foundation"), (None, "trust-it")], "AUTHEO TRANSPORTATION · TRACEABILITY", "Scan the goods. A trustable history is the goal.",
    "trust-it marks products with a public card and QR code, keeps an append-only logistics history, and lets producers verify what they publish on-chain. Views are counted without IP addresses or user identifiers.",
    [("ok", "Public repo"), ("warn", "API needs a container host"), ("", "Wallet-signed publishing")], [("https://github.com/SolutionsAsService/trust-it", "SolutionsAsService/trust-it", True)])
t += sec("AT A GLANCE", "What it is.", "", facts([("Repository", '<a href="https://github.com/SolutionsAsService/trust-it">SolutionsAsService/trust-it</a>'),
    ("Backend", "Go API, PostgreSQL outbox, ClickHouse analytics"), ("Front end", "React, built to a static site"), ("On-chain", "TrustItRegistry v2 (Solidity), Merkle batches"),
    ("Wallets", "MetaMask; the backend holds no signing key"), ("Checked", ASOF)]))
t += sec("HOW IT WORKS", "From a product card<br><span>to a verified batch.</span>", "",
    pipe([("Create", "A producer creates a product; the API assigns an id and version, with an idempotency key."),
          ("Mark", "The public card at /i/{id} is what the QR code points to. Each read adds an anonymous view event."),
          ("Append history", "Merchants append logistics events. Ordinary operations cannot update or delete them."),
          ("Publish &amp; verify", "A producer signs one wallet transaction for up to 1,000 products; the registry takes a Merkle batch.", True)]), alt=True)
t += sec("DESIGN CHOICES", "Why the pieces<br><span>look like this.</span>", "",
    '<div class="grid g3">' + card("trust", "TRANSACTIONAL", "Outbox first", "Product, version, outbox event and idempotency record commit in one transaction; consumers retry with leases.")
    + card("l1", "NO CUSTODY", "Producers pay and sign", "No backend wallet or publisher key. The worker only reads the chain.")
    + card("bot", "PRIVACY", "Anonymous views", "View events hold an event id, product id and UTC time only. Views can be lost before persistence.") + "</div>")
t += sec("STATUS", "What is real today.", "", '<div class="callout"><strong>The static front end deploys separately from the API.</strong> The Go API, PostgreSQL, ClickHouse and the workers need a host that runs containers; on a static host the app opens and says the API is not reachable. The registry is configured for the Autheo testnet. The repository lists its own current limitations; read them before relying on it.</div>', alt=True)
page("trust-it.html", "trust-it — Autheo Foundation", "trust-it: a high-load traceability and marking service with public product cards, append-only history and on-chain verification.", "foundation", t + pager("trust-it.html", FOUND), FOUND)

# ----- assettrack
a = pagehead([("index.html", "Home"), ("foundation.html", "Foundation"), (None, "AssetTrack")], "AUTHEO TRANSPORTATION · CUSTODY", "Custody, not just location.",
    "AssetTrack is a shipment and asset-custody workspace: operator-scoped shipments, one-time carrier invitations, enforced lifecycle steps, hash-linked history and delivery receipts. It does not invent GPS or IoT feeds, contract deployments, identity sessions or payments.",
    [("warn", "Private repository"), ("ok", "Demo site, sample data"), ("", "Optional EVM anchor")], [("https://autheo-asset-track.shadw.app/", "Open the demo", True)])
a += sec("AT A GLANCE", "What it is.", "", facts([("App", "Next.js with a server-owned SQLite store"), ("Sign-in", "Clerk; fails closed without keys"),
    ("Anchor", "Optional EVM anchor, off unless configured"), ("Hardware", "ATN-01 truck/trailer RF node, signed readings"), ("Repository", "Private"), ("Checked", ASOF)]))
a += sec("THE CUSTODY CHAIN", "Every handoff<br><span>adds to one chain.</span>", "Each event digest includes its note and the previous digest, so the delivery digest commits to every earlier handoff.",
    pipe([("Tender", "A shipper creates a shipment and a one-time carrier invitation."), ("Pickup &amp; seal", "The carrier claims it; pickup records the bill of lading and seal."),
          ("Transit", "Signed node readings and exceptions are added to the chain. A reading never changes custody."), ("Delivery receipt", "Delivery needs a structured receipt; its sha256 goes into the delivery event.", True)]), alt=True)
a += sec("PROOFS", "Check a receipt<br><span>without trusting us.</span>", "",
    '<div class="two"><ul class="ticks"><li><strong>Receipts:</strong> stored as canonical JSON; downloadable by owner and carrier.</li><li><strong>Verify:</strong> the browser hashes the file locally; the server reports only which event committed to that hash and whether it is anchored.</li><li><strong>Hardware:</strong> ATN-01 nodes sign readings with secp256k1; replays are rejected and stale readings flagged.</li></ul>'
    '<ul class="ticks"><li><strong>Dock booking:</strong> debook\'s slot pattern ported to TypeScript and SQLite, with idempotent reservations.</li><li><strong>BookingProof:</strong> a read-only ownership check on debook\'s contract; this app never mints.</li><li><strong>Reefer pilot:</strong> 13 staged handoffs with exceptions, plainly labelled as samples.</li></ul></div>')
a += sec("BOUNDARIES", "What is not claimed.", "", '<div class="callout">Sample shipments and illustrative <span class="mono">did:</span> strings are not registered identities, signed documents, authenticated custody, chain evidence or payment. The local development personas are not authentication. Production needs one persistent SQLite volume on one instance, or a shared transactional database. The repository is private, so there is no code link.</div>', alt=True)
page("assettrack.html", "AssetTrack — Autheo Foundation", "AssetTrack: shipment and asset custody with hash-linked handoffs, delivery receipts, signed node readings and dock booking.", "foundation", a + pager("assettrack.html", FOUND), FOUND)

# ----- associated
s = pagehead([("index.html", "Home"), ("foundation.html", "Foundation"), (None, "Associated")], "AUTOHEO-ASSOCIATED · NOT CORE", "Related projects, one step out.",
    "Projects associated with Autheo that are neither part of the core stack nor of Autheo Transportation. Each has its own repository and status.", [("", "Three projects")])
s = s.replace("AUTOHEO-ASSOCIATED", "AUTHEO-ASSOCIATED")
s += sec("THE THREE", "Agents, assets,<br><span>chain security.</span>", "",
    '<div class="grid g3">' + card("agent", "LOCAL REFERENCE · v0.5", "Agent environment", "Signed agent passports, scoped mandates, policy checks and receipts.", "agents.html", "Open")
    + card("rwa", "PLAN · WALKING SKELETON", "RWA stack", "Tokenization, a two-tier DEX and cross-chain routes, non-custodial.", "rwa.html", "Open")
    + f'<div class="card" id="chain-security">{"<h3>" + ico("bot") + "<span>Chain security bot</span></h3>"}<span class="tag">EARLY PREVIEW · PRIVATE MAIN REPO</span><p>A contract scanner and chain-invariant monitor for Cosmos (CosmWasm, IBC) and EVM chains. The working name is not final.</p><span class="go"><a href="https://thothdivision.github.io/chain-security-bot-site/" style="color:inherit;text-decoration:none">Public preview site</a><span>→</span></span></div></div>')
s += sec("SELECTION", "Why these are<br><span>outside the core.</span>", "",
    '<ul class="ticks"><li><strong>They depend on the core;</strong> the core does not depend on them.</li><li><strong>They have their own owners and release cycles</strong> and their own repositories.</li><li><strong>Moving one into the core</strong> would need a decision, not a redraw.</li></ul>', alt=True)
page("associated.html", "Associated projects — Autheo Foundation", "Autheo-associated projects outside the core stack: the agent environment, the RWA stack and the chain security bot.", "foundation", s + pager("associated.html", FOUND), FOUND)

# ----- agents (content carried from the v1 page)
ag = pagehead([("index.html", "Home"), ("foundation.html", "Foundation"), (None, "Agent environment")], "ASSOCIATED · AGENT TRUST", "Agents propose. Humans sign. Receipts prove.",
    "The hard problem is trust in an order nobody watched being made. An agent may quote and build an order inside a signed mandate; only a person's own wallet signs; a receipt ties the two into the audit trail.",
    [("ok", "Public repo"), ("warn", "Local reference, v0.5"), ("", "No keys, no live authority")],
    [("https://github.com/SolutionsAsService/autheo-agent-environment", "SolutionsAsService/autheo-agent-environment", True), ("https://github.com/ThothDivision/autheo-agent-environment-site", "Explainer site source", False)])
ag += sec("THE RULE", "Four steps,<br><span>one boundary.</span>", "It rules out agents holding keys, agents approving their own escalations and any order without a mandate.",
    pipe([("Delegate", "A person's DID signs a mandate: what the agent may do, on which assets, per-action and total limits, and an expiry. Delegation only narrows; revocation is signed."),
          ("Quote &amp; build", "Read-only MCP tools verify the mandate chain offline and return an explained quote and an unsigned order. Expired, over-limit, revoked or unknown-status mandates are refused with the reason."),
          ("Human signs", "The person's own wallet shows the decoded order and signs it. The agent never signs; an escalation needs a human signature bound to that request."),
          ("Settle &amp; receipt", "Delivery-versus-payment under the asset's rules. A signed receipt links mandate, request and order hash into the audit chain.", True)]), alt=True)
ag += sec("THREAT MODEL", "What could go wrong<br><span>at the boundary.</span>", "STRIDE, with the planned guard for each.",
    table("Agent to order boundary", ["Threat", "Example", "Planned guard"], [
        ("Spoofing", "A forged mandate or agent key", "Every mandate chain is verified offline back to the person's pinned root DID"),
        ("Tampering", "A prompt-injected quote altered before signing", "Orders bind the EIP-712 domain and the wallet shows the decoded order; the signed order hash is in the receipt"),
        ("Repudiation", "&ldquo;My agent did it, not me&rdquo;", "Signed receipt links mandate, request digest and the human-signed order hash"),
        ("Information disclosure", "Identity data leaking on-chain", "Credentials travel as references with expiry; no personal data on-chain"),
        ("Elevation / replay", "A mandate reused, widened or used after revocation", "Short expiry, per-action and total limits, narrowing-only delegation; latest signed revocations checked; unknown status means refuse"),
        ("Denial of service", "Policy service down or flooded", "Fails closed: no explanation, no order")]))
ag += sec("OPEN QUESTIONS", "Who answers<br><span>to the people?</span>", "",
    '<p class="note">Under the TaaS plan\'s proposed decision <a href="https://github.com/ThothDivision/autheo-taas-plan/blob/main/docs/DECISIONS-AND-RISKS.md">D-11</a>, only the issuer or transfer agent, or the licensed venue, may freeze or lift a freeze, by a signed and logged action, never Autheo; holders get a reason within 1 business day and a decision within 10 (proposed; counsel to confirm). Still open and owned by counsel before Stage 4: who may claw back a token, who bears the loss from a wrong attestation or a harmful order built inside a mandate, the independent appeal route beyond D-11, and the first pilot\'s jurisdictions. Status: designed and being built against a local chain only. No agent can place a live order.</p>', alt=True)
page("agents.html", "Agent environment — Autheo Foundation", "The Autheo agent environment: signed passports, scoped mandates and receipts, with a STRIDE threat model for the agent-to-order boundary.", "foundation", ag + pager("agents.html", FOUND), FOUND)

# ----- rwa
r = pagehead([("index.html", "Home"), ("foundation.html", "Foundation"), (None, "RWA stack")], "ASSOCIATED · TOKENIZATION AND DEX", "Pick an asset and a chain. The plan: Autheo handles the rest.",
    "A planned non-custodial stack: tokenization-as-a-service and a two-tier DEX that settle delivery-versus-payment on Layer 1 and route across chains. Users sign with their own keys; Autheo services are designed never to hold them.",
    [("ok", "Public plans"), ("warn", "Private build, local chain"), ("", "No assets issued")],
    [("https://thothdivision.github.io/autheo-taas-plan/", "TaaS plan", True), ("https://thothdivision.github.io/autheo-dex-plan/", "DEX plan", False)])
r += sec("PILLARS", "Six things<br><span>in one stack.</span>", "From the TaaS plan.",
    '<div class="grid g3">' + card("rwa", "PILLAR", "Asset tokenization", "Bonds, equities, private credit, real estate, funds.")
    + card("l1", "PILLAR", "Institutional DEX", "Compliant secondary trading, liquidity access, programmable DvP settlement.")
    + card("market", "PILLAR", "Bank integration", "Core banking, custody and payment networks through enterprise APIs.")
    + card("trust", "PILLAR", "Embedded compliance", "KYC/AML, sanctions, jurisdictional rules and auditable execution.")
    + card("asset", "PILLAR", "Cross-chain", "Issue, manage and settle across chains through the L0 Mesh.")
    + card("agent", "PILLAR", "THEO utility", "Network and settlement fees and staking, where appropriate.") + "</div>", alt=True)
r += sec("THE DEX", "One venue,<br><span>two tiers.</span>", "",
    '<div class="two"><ul class="ticks"><li><strong>Open tier:</strong> permissionless, for crypto-native assets.</li><li><strong>Institutional tier:</strong> compliance-gated, for tokenized real-world assets issued through TaaS.</li></ul><ul class="ticks"><li><strong>Eligibility</strong> is enforced on every fill.</li><li><strong>Settlement</strong> is atomic on Layer 1, with cross-chain routes through the L0 Mesh.</li><li><strong>Lumenco</strong> optical features are planned to be scanned and attested against a token serial.</li></ul></div>')
r += sec("BOUNDARIES", "What is real today.", "", '<div class="callout">A walking skeleton on a local chain; no assets issued, no live venue. The plans are strategy and architecture documents, not an offer of securities or a regulated service. Regulated roles stay with licensed partners.</div>', alt=True)
page("rwa.html", "RWA stack — Autheo Foundation", "The Autheo RWA stack: non-custodial tokenization, a two-tier DEX and cross-chain interop, planned on Layer 1.", "foundation", r + pager("rwa.html", FOUND), FOUND)

# ----- roadmap
rm = pagehead([("index.html", "Home"), (None, "Roadmap")], "STAGES, NOT DATES", "Each stage ends in a test.",
    "Projects with a new chain, cross-chain routes and regulated assets usually overrun, so each stage is gated by a test anyone can rerun, not by a calendar. This roadmap covers the RWA stack and agents; the dependency map covers every piece.",
    [("warn", "Roadmap section carried over from a 2026-10-13 check, not re-verified on 2026-12-03")])
rm += sec("STAGES", "Six stages.", "Outside view from the TaaS build plan: M0 to M6 is 76 weeks inside view, 101 at P50 (x1.3) and 133 at P80 (x1.7). A tokenization-specific reference class is not yet assembled.",
    '''<ol class="pipe" style="flex-wrap:wrap">
<li class="chain" style="flex:1 1 30%"><span class="n">01 · NOW</span><h3>Walking skeleton</h3><p><b>Exit test</b> One scripted run (onboard, mint, DvP, audit-verify) passes in CI on every push; the policy engine explains 100% of its vectors.</p></li>
<li style="flex:1 1 30%"><span class="n">02 · NEXT · NO TESTNET</span><h3>Agents quote, humans sign</h3><p><b>Exit test</b> On a local chain an agent with a mandate gets an unsigned order; without one, expired, over limit or revoked it is refused with a reason; the receipt verifies offline.</p></li>
<li style="flex:1 1 30%"><span class="n">03 · THEN</span><h3>Policy service + L1 testnet</h3><p><b>Exit test</b> 200 or more policy vectors; p95 under 50 ms at 200 requests/s; supply and DvP invariants hold on testnet.</p></li>
<li style="flex:1 1 30%"><span class="n">04 · THEN</span><h3>Pilot issuance + venue</h3><p><b>Exit test</b> A design partner issues and pays a coupon on testnet; the first secondary trade settles DvP against tokenized deposits.</p></li>
<li style="flex:1 1 30%"><span class="n">05 · THEN</span><h3>Agent trading, audited</h3><p><b>Exit test</b> Adversarial tests find no bypass, self-approval, widened mandate, overspend or replay; a third party audits the mandates.</p></li>
<li style="flex:1 1 30%"><span class="n">06 · LATER</span><h3>Cross-chain</h3><p><b>Exit test</b> Rules intact and supply unchanged after 1,000 round trips.</p></li></ol>''', alt=True)
rm += sec("DEPENDENCIES", "What waits<br><span>on what.</span>", "Critical path: TaaS plan, RWA build, policy service, Layer 1 testnet, pilot issuance, institutional venue. Layer 1 testnet is the largest schedule risk.",
    table("Cross-project dependency map (carried over from 2026-10-13, not re-verified)", ["Piece", "Status", "Waits on", "Next exit test"], [
        ('<a href="https://thothdivision.github.io/autheo-taas-plan/">TaaS plan</a>', "Plan of record; milestones M0 to M6", "Partners (licences, cash leg)", "Letters of intent from a cash-leg bank, an issuer and a market maker"),
        ("RWA stack build", "Private repo; walking skeleton on a local chain", "TaaS plan, DEX plan", "Scripted onboard to audit-verify passes in CI"),
        ('<a href="https://thothdivision.github.io/autheo-dex-plan/">Autheo DEX</a>', "Phase 0, design", "TaaS policy engine, L1 testnet", "Market-structure spec reviewed with counsel and a venue partner"),
        ('<a href="agents.html">Agent environment</a>', "v0.5 local reference", "Autheo identity contracts", "Platform owners approve versioned contracts"),
        ('<a href="mcp.html">MCP server</a>', "Read-only prototype", "DevHub, Layer 1 reads", "Order tools return unsigned orders only"),
        ('<a href="layer1.html">Layer 1</a>', "Integration vision", "L1 testnet access", "Contracts pass supply and DvP invariants on testnet"),
        ("L0 Mesh", "Planned (cross-chain)", "Layer 1", "Rules intact after 1,000 round trips"),
        ('<a href="assettrack.html">AssetTrack</a>', "Pilot workflow; node concept", "Agent environment receipts (later)", "Custody events use the same receipt format"),
        ("Lumenco attestation", "Designed; no scanner integration", "Agreement on scan format and attesters", "A real scanner's signed attestation accepted against a token serial")]))
rm += sec("PARTNERS", "Where partners<br><span>come in.</span>", "", '<p class="note">Stage 3 needs Autheo L1 testnet access; Stage 4 needs a licensed custodian, venue operator, transfer agent and a cash-leg bank. Start with the <a href="https://thothdivision.github.io/autheo-taas-plan/">TaaS plan</a> and the <a href="https://thothdivision.github.io/autheo-dex-plan/">DEX plan</a>.</p>', alt=True)
page("roadmap.html", "Roadmap — Autheo Stack", "A staged roadmap where every stage ends in a test, with a dependency map across the core stack and the Foundation projects.", "home", rm + pager("roadmap.html", [("index.html", "Home"), ("roadmap.html", "Roadmap"), ("boundaries.html", "What is real")]))

# ----- boundaries
bd = pagehead([("index.html", "Home"), (None, "What is real")], "IMPLEMENTATION BOUNDARY", "A map of the direction. Not a claim of completion.",
    "This site illustrates how independently developed Autheo projects can fit together. This page says, project by project, what exists and what is not claimed.", [("", f"Checked {ASOF}"), ("", f"debook, Close Desk, Layer 1, Theo ID: {NEW}")])
bd += sec("PROJECT BY PROJECT", "Where each one<br><span>stands.</span>", "",
    table("Status and limits", ["Project", "Stack", "What exists", "Not claimed"], [
        ('<a href="devhub.html">Layer 0 · DevHub</a>', "Core", "Public Rust repository (Open BSL)", "A running network, public nodes or paid capacity"),
        ('<a href="marketplace.html">Marketplace</a>', "Core", "Private development build; provider preview", "Verified node bindings, live listings, paid capacity"),
        ('<a href="layer1.html">Layer 1</a>', "Core", "Integration vision; testnet configuration in project repos; a post-quantum version on test networks", "That any integration or the post-quantum version is live; this site signs or settles nothing"),
        ('<a href="mcp.html">MCP server</a>', "Core", "Public read-only prototype, 44 tools", "A connection to a live service; custody or purchase authority"),
        ('<a href="theo-id.html">Theo ID</a>', "Core", "Private repo; module, client library and test files; local test networks", "A live registry, an outside review, or proof of who a person is"),
        ('<a href="close-desk.html">Close Desk</a>', "Core", "Public repo: browser reconciliation, CSV exports, free tier", "A legal register; moving money or issuing units"),
        ('<a href="debook.html">debook</a>', "Core", "Public repo v0.2: environment, Load Lab, contract", "A full booking pipeline in production"),
        ('<a href="trust-it.html">trust-it</a>', "Foundation", "Public repo: API, front end, registry contract", "A hosted API; the static front end shows it unreachable"),
        ('<a href="assettrack.html">AssetTrack</a>', "Foundation", "Private repo; public demo; optional anchor", "Registered DIDs, real telemetry, chain evidence or payment from the demo"),
        ('<a href="agents.html">Agent environment</a>', "Associated", "Public local reference v0.5", "A production DID registry, live wallet or live authority"),
        ('<a href="rwa.html">RWA stack</a>', "Associated", "Public plans; private walking skeleton on a local chain", "Issued assets, a live venue; no agent can place a live order"),
        ('<a href="associated.html#chain-security">Chain security bot</a>', "Associated", "Early preview site; private main repo", "A released scanner or monitoring service")]), alt=True)
bd += sec("THE FINE PRINT", "Read this once.", "", '<div class="callout">Production DID registration, cross-product integration and automatic on-chain settlement require additional work and verification. Nothing here is an offer of securities; regulated roles stay with licensed partners. These components are not asserted to be automatically connected: arrows on the map show intended relationships.</div>')
page("boundaries.html", "What is real — Autheo Stack", "Project by project: what exists across the Autheo core stack and the Autheo Foundation, and what is not claimed.", "home", bd + pager("boundaries.html", [("index.html", "Home"), ("roadmap.html", "Roadmap"), ("boundaries.html", "What is real")]))

# ---------------------------------------------------------------- write
def main():
    SITE.mkdir(exist_ok=True)
    for old in SITE.glob("*.html"):
        old.unlink()
    for slug, (title, desc, stack, body, order) in PAGES.items():
        html = head_html(slug, title, desc, stack) + header_html(slug, stack) + body + footer_html()
        (SITE / slug).write_text(html, encoding="utf-8", newline="\n")
        print("built", slug)
    shutil.copy(ROOT / "styles.css", SITE / "styles.css")
    shutil.copy(ROOT / "favicon.svg", SITE / "favicon.svg")
    urls = "".join(f"<url><loc>{BASE}{'' if s == 'index.html' else s[:-5]}</loc></url>" for s in PAGES)
    (SITE / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8", newline="\n")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
