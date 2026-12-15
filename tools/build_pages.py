#!/usr/bin/env python3
"""Builds the static pages (index.html, lore.html, factions.html) from tools/site_data.py.
Run from the repository root: python3 tools/build_pages.py   (no other build step; the output is plain HTML)."""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from site_data import GAME_URL, MAJORS, RIVALS, CAST, ENEMIES, CLASSES, TILES, CAPITAL_TILES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = html.escape
BY = {m["slug"]: m for m in MAJORS}
YEAR = "2026"


def head(title, desc, page):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#05070d"><meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="https://homelancergame.com/assets/new-art/jellyfish.webp"><meta property="og:type" content="website">
<title>{E(title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800;900&family=Chakra+Petch:wght@500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="site.css"><script defer src="site.js"></script>
</head>
<body class="page-{page}">
<a class="skip" href="#main">Skip to content</a>
{header(page)}
<main id="main">
"""


NAV = [("home", "index.html", "Home"), ("play", GAME_URL, "Play Game"), ("lore", "lore.html", "Universe &amp; Lore"),
       ("factions", "factions.html", "Factions &amp; Fleets"), ("community", "help/", "Community")]


def header(page):
    links = "".join(
        f'<a href="{href}"{" aria-current=page" if key == page else ""}{" class=nav-play" if key == "play" else ""}>{label}</a>'
        for key, href, label in NAV)
    return f"""<header class="site-header"><div class="bar">
<a class="wordmark" href="index.html" aria-label="Homelancer home"><span class="mark" aria-hidden="true"></span><span>HOME<b>LANCER</b></span></a>
<nav class="main-nav" aria-label="Main">{links}</nav>
<a class="btn btn-play btn-small header-play" href="{GAME_URL}"><span class="tri" aria-hidden="true"></span>Play game</a>
<button class="menu-toggle" aria-expanded="false" aria-controls="mobile-menu" aria-label="Open menu"><span></span><span></span></button>
</div>
<nav id="mobile-menu" class="mobile-menu" aria-label="Mobile" hidden>{links}</nav>
</header>"""


def footer():
    links = "".join(f'<a href="{href}">{label}</a>' for _, href, label in NAV)
    return f"""</main>
<footer class="site-footer"><div class="wrap">
<div class="foot-top"><a class="wordmark" href="index.html"><span>HOME<b>LANCER</b></span></a>
<a class="btn btn-play" href="{GAME_URL}"><span class="tri" aria-hidden="true"></span>Play game</a></div>
<nav class="foot-nav" aria-label="Footer">{links}</nav>
<p class="foot-note">© {YEAR} Homelancer · Independent game in development. Concept art explores the wider universe; it is not a promise of the game's current visuals or features.</p>
</div></footer>
<dialog class="art-dialog" aria-label="Artwork"><button class="art-close" aria-label="Close">Close ×</button><img alt=""></dialog>
</body></html>
"""


def zoom(src, alt, w, h, cls="", thumb=None, lazy=True):
    t = thumb or src
    return (f'<a class="zoom {cls}" href="{src}" data-full="{src}" aria-label="View larger: {E(alt)}">'
            f'<img src="{t}" alt="{E(alt)}" width="{w}" height="{h}"{" loading=lazy" if lazy else ""} decoding="async"></a>')


def sec_head(over, title, intro="", id_=None):
    i = f' id="{id_}"' if id_ else ""
    p = f'<p class="intro">{intro}</p>' if intro else ""
    return f'<div class="sec-head"{i}><p class="over">{over}</p><h2>{title}</h2>{p}</div>'


# ---------------------------------------------------------------- home
def page_home():
    s = head("HOMELANCER — Fly, transform, fight for the galaxy",
             "Homelancer: a sci-fi universe of 121 star systems, eight great factions and the fleets that threaten them. "
             "Play free in your browser.", "home")
    s += f"""<section class="hero" aria-labelledby="hero-title">
<img class="hero-bg" src="assets/new-art/jellyfish.webp" width="1672" height="941" alt="" fetchpriority="high">
<div class="hero-shade"></div><div class="hud hud-tl" aria-hidden="true"></div><div class="hud hud-br" aria-hidden="true"></div>
<div class="wrap hero-inner">
<p class="over"><i class="dot"></i> Browser beta · free · no download</p>
<h1 id="hero-title">HOME<span>LANCER</span></h1>
<p class="hero-copy">A galaxy of 121 star systems. Eight great factions. Enemy fleets on every border. Fly for a faction, earn the abilities each one guards, and take your place in the war.</p>
<div class="hero-actions"><a class="btn btn-play btn-big" href="{GAME_URL}"><span class="tri" aria-hidden="true"></span>Play game</a>
<a class="btn btn-ghost" href="lore.html">Explore the universe</a></div>
<p class="hero-small">Phone or computer. On a phone, turn it sideways.</p>
</div>
<span class="art-tag">Universe concept art</span></section>
<div class="stats" role="list"><div role="listitem"><b>121</b><span>Star systems</span></div><div role="listitem"><b>8</b><span>Great factions</span></div><div role="listitem"><b>23</b><span>Enemy fleets</span></div><div role="listitem"><b>337</b><span>Worlds</span></div></div>
"""
    # factions
    cards = "".join(
        f'<a class="fcard" href="factions.html#{m["slug"]}" style="--c:{m["color"]}"><img src="assets/factions/{m["slug"]}.webp" width="1600" height="900" alt="{m["name"]} concept art" loading="lazy">'
        f'<span class="fcard-txt"><b>{m["name"]}</b><small>{m["title"]}</small></span></a>' for m in MAJORS)
    s += f"""<section class="section" aria-labelledby="h-fac"><div class="wrap">
{sec_head("01 / The great factions", "EIGHT FLAGS.<br><span>ONE GALAXY.</span>", "Every faction holds its own star systems, flies its own fleet and fields its own pilots. Choose one to meet them.", None).replace('<h2>', '<h2 id="h-fac">')}
<div class="fgrid">{cards}</div>
<div class="rivals"><p class="over">Rivals</p><ul>{"".join(f'<li style="--a:{BY[a]["color"]};--b:{BY[b]["color"]}"><span>{BY[a]["name"]}</span><i>vs</i><span>{BY[b]["name"]}</span></li>' for a, b in RIVALS)}</ul></div>
<a class="more" href="factions.html">Factions &amp; fleets <span aria-hidden="true">→</span></a>
</div></section>
"""
    # fleets teaser
    s += f"""<section class="section fleets-teaser" aria-labelledby="h-fleet"><div class="wrap split">
<div>{sec_head("02 / Fleets", "NINE SHIPS<br><span>TO A FLEET.</span>", "Capital ships, cruisers, destroyers, resupply ships, troop transports, frigates, escorts, scouts and bombers. Every great faction flies all nine, and 23 enemy fleets are out there with their own.").replace('<h2>', '<h2 id="h-fleet">')}
<a class="more" href="factions.html#enemies">See the enemy fleets <span aria-hidden="true">→</span></a></div>
<figure class="frame">{zoom("assets/fleets/imperium.webp", "The Imperium fleet: nine ships seen from above", 1237, 1171, thumb="assets/fleets/imperium-720.webp")}<figcaption>Imperium fleet lineup</figcaption></figure>
</div></section>
"""
    # story preview
    s += f"""<section class="story-band" aria-labelledby="h-story"><img src="assets/factions/imperium.webp" width="1600" height="900" alt="" loading="lazy"><div class="story-shade"></div>
<div class="wrap story-inner"><p class="over">03 / Story · Imperium</p><h2 id="h-story">ASHES OF<br>DOMINION</h2>
<p>Chapter one: <b>The Breach</b>. You are Unit 7447, a Geno Trooper aboard the Imperium capital ship <b>Valkyruzer</b>, in the Malachar system. Then the Liberators come through the cargo bay.</p>
<a class="more" href="lore.html#stories">Read the opening <span aria-hidden="true">→</span></a></div><span class="art-tag">Faction concept art</span></section>
"""
    # gameplay
    s += f"""<section class="section" aria-labelledby="h-play"><div class="wrap">
{sec_head("04 / In the game today", "YOUR SHIP.<br><span>YOUR WAR.</span>", "Take missions, earn credits and fit new weapons. Win a mech from the Cybermorphs and your ship can transform. These are real screenshots from the browser beta.").replace('<h2>', '<h2 id="h-play">')}
<div class="shots">
<figure>{zoom("a/play/mech_flight.webp", "Beta screenshot: a mech in flight near a station", 1280, 720, thumb="a/play/mech_flight-640.webp")}<figcaption>Transform and fly</figcaption></figure>
<figure>{zoom("a/play/loadout.webp", "Beta screenshot: the weapons and equipment dealer", 1280, 720, thumb="a/play/loadout-640.webp")}<figcaption>Fit your ship</figcaption></figure>
<figure>{zoom("a/play/mech_dealer.webp", "Beta screenshot: the mech dealer", 1280, 720, thumb="a/play/mech_dealer-640.webp")}<figcaption>Build your mech</figcaption></figure>
<figure>{zoom("a/play/galaxy_chart.webp", "Beta screenshot: the galaxy chart", 1280, 720, thumb="a/play/galaxy_chart-640.webp")}<figcaption>Chart the galaxy</figcaption></figure>
</div>
<div class="launch"><div><p class="over">Your next frontier starts here</p><p class="launch-big">Free to play. No download.</p><p class="launch-small">Early test build. Progress saves on your device.</p></div>
<a class="btn btn-play btn-big" href="{GAME_URL}"><span class="tri" aria-hidden="true"></span>Play game</a></div>
</div></section>
<section class="community-band" aria-labelledby="h-com"><div class="wrap"><p class="over">05 / Community</p><h2 id="h-com">HELP SHAPE<br><span>WHAT COMES NEXT.</span></h2>
<p>Report a bug, vote on what to fix, and see the latest patches.</p><a class="btn btn-ghost" href="help/">Feedback &amp; updates <span aria-hidden="true">→</span></a></div></section>
"""
    return s + footer()


# ---------------------------------------------------------------- lore
def galaxy_map():
    cols = "ABCDEFGHIJK"
    cells = []
    for r in range(1, 12):
        for c in cols:
            t = f"{c}{r}"
            k = TILES.get(t, "enemy")
            cap = CAPITAL_TILES.get(t)
            if k in BY:
                style = f' style="--c:{BY[k]["color"]}"'
                label = f'{BY[k]["name"]}{" capital: " + cap if cap else ""}'
                cls = "m" + (" cap" if cap else "")
            else:
                style, cls = "", k
                label = {"enemy": "Enemy space", "neutral": "Neutral", "uncharted": "Uncharted", "void": "Void",
                         "heart": "The Heart"}[k]
            cells.append(f'<span class="t {cls}"{style} title="{t}: {E(label)}"></span>')
    legend = "".join(f'<li style="--c:{m["color"]}"><i></i>{m["name"]}</li>' for m in MAJORS)
    legend += '<li class="lg-enemy"><i></i>Enemy space</li><li class="lg-neutral"><i></i>Neutral</li><li class="lg-void"><i></i>Uncharted / void</li><li class="lg-heart"><i></i>The Heart</li>'
    return f"""<figure class="gmap"><div class="grid" role="img" aria-label="The 11 by 11 galaxy chart: the eight great factions' territory, enemy space, neutral systems and the Heart at the centre">{"".join(cells)}</div>
<figcaption><ul class="legend">{legend}</ul><p>Each square is one star system. Rings mark faction capitals.</p></figcaption></figure>"""


def page_lore():
    s = head("Universe & Lore — HOMELANCER",
             "The Homelancer universe: the galaxy, its factions and rivalries, star systems and worlds, fleets, characters and stories.",
             "lore")
    s += """<section class="page-hero" style="--img:url('assets/new-art/memory-cathedral.webp')"><div class="wrap">
<p class="over">Universe &amp; Lore</p><h1>THE <span>GALAXY</span></h1>
<p class="lead">One hundred and twenty-one star systems, eight great factions, and enemies pressing in from every side. Here is what is known.</p></div></section>
<nav class="subnav" aria-label="On this page"><div class="wrap">
<a href="#galaxy">Galaxy</a><a href="#scales">Scales of war</a><a href="#factions">Factions</a><a href="#systems">Systems &amp; worlds</a><a href="#fleets">Fleets</a><a href="#characters">Characters</a><a href="#stories">Stories</a></div></nav>
"""
    # galaxy
    s += f"""<section class="section" id="galaxy" aria-labelledby="h-gal"><div class="wrap split">
<div>{sec_head("01 / The galaxy", "121 STAR<br><span>SYSTEMS.</span>").replace('<h2>', '<h2 id="h-gal">')}
<p>The galaxy is charted as an 11 by 11 map, one star system to a square. The eight great factions hold 38 systems between them. Enemy powers hold 61. The rest is neutral ground, uncharted space and empty void, and at the centre lies <b>the Heart</b>.</p>
<p>Across it all: 337 worlds and 321 space stations.</p>
<h3 class="h3">Getting around</h3>
<dl class="defs">
<div><dt>Space lanes</dt><dd>Man-made freeways and trade-route rings inside a star system.</dd></div>
<div><dt>Warp gates</dt><dd>Physical gates for standard travel from one star system to the next.</dd></div>
<div><dt>Jump gates</dt><dd>Longer-range routes that must be discovered and activated. They can skip several systems at once.</dd></div>
<div><dt>Rift gates</dt><dd>Extreme-range transfers that cross huge stretches of the galaxy.</dd></div>
</dl></div>
{galaxy_map()}
</div></section>
"""
    # scales
    s += """<section class="section alt" id="scales" aria-labelledby="h-sc"><div class="wrap">
""" + sec_head("02 / Scales of war", "PILOT. MECH.<br><span>SHIP. FLEET.</span>", "One war, fought at several sizes at once. A fight can move from corridors to cockpits to capital ships.").replace('<h2>', '<h2 id="h-sc">') + """
<div class="cards4">
<article class="card"><span class="num">01</span><h3>Pilot</h3><p>On foot: personal combat, ship and station interiors, infiltration, boarding and exploration.</p></article>
<article class="card"><span class="num">02</span><h3>Mech</h3><p>Piloted machines, not worn armour. A light mech stands about three times a person's height, a standard one four, a heavy one five. Mobile suits are the worn kind.</p></article>
<article class="card"><span class="num">03</span><h3>Ship</h3><p>Dogfights, fleet actions, gate approaches and station fights. Win or buy a mech and your ship can transform into it.</p></article>
<article class="card"><span class="num">04</span><h3>Capital</h3><p>Capital ships and fortress stations are strategic assets and whole battlegrounds, with mech bays, reactors and command decks inside.</p></article>
</div></div></section>
"""
    # factions
    rows = "".join(
        f'<article class="lfac" style="--c:{m["color"]}"><img src="assets/factions/{m["slug"]}.webp" width="1600" height="900" alt="{m["name"]} concept art" loading="lazy">'
        f'<div><h3>{m["name"]} <small>{m["title"]}</small></h3><p>{m["line"]}</p>'
        f'<p class="meta"><span>Capital · {m["capital"]}</span><span>Rival · {BY[m["rival"]]["name"]}</span><span class="ab">Ability · {m["ability"]}</span></p></div></article>' for m in MAJORS)
    s += f"""<section class="section" id="factions" aria-labelledby="h-lf"><div class="wrap">
{sec_head("03 / Factions &amp; rivalries", "THE GREAT<br><span>FACTIONS.</span>", "Eight powers hold the civilised systems. Each has a rival close enough to reach.").replace('<h2>', '<h2 id="h-lf">')}
<div class="rivals big"><ul>{"".join(f'<li style="--a:{BY[a]["color"]};--b:{BY[b]["color"]}"><span>{BY[a]["name"]}</span><i>vs</i><span>{BY[b]["name"]}</span></li>' for a, b in RIVALS)}</ul></div>
<div class="lfacs">{rows}</div>
<h3 class="h3">What each faction guards</h3><p class="small">New pilots start with flight, warp and a basic gun. Every other power is earned, and you keep it for good.</p>
<ul class="abilities">{"".join(f'<li style="--c:{m["color"]}"><b>{m["ability"]}</b><span>{m["name"]}</span><small>{m["ability_line"]}</small></li>' for m in MAJORS)}<li style="--c:#e04656"><b>Mechs and transform</b><span>Cybermorphs</span><small>Nobody starts with a mech. Buy one, or win one on the Cybermorph mission.</small></li><li style="--c:#c35bff"><b>Flash</b><span>Phenom</span><small>A lightning dash forward or sideways, earned by beating the Phenom story.</small></li></ul>
<div class="note-box"><p>Beyond them: 23 enemy factions. The fourteen older powers, among them the Solrath, the Gadversee, the Cybermorphs and the Kaijurai, hold whole regions. Nine new fleets have just claimed homes in the unknown.</p><a class="more" href="factions.html#enemies">Meet the enemy <span aria-hidden="true">→</span></a></div>
</div></section>
"""
    # systems
    trs = "".join(f'<tr style="--c:{m["color"]}"><th scope="row"><i></i>{m["name"]}</th><td>{m["capital"]}</td><td>{m["world"]}</td><td>{m["city"]}</td><td>{", ".join(x for x in m["systems"] if x != m["capital"])}</td><td>{m["worlds"]}</td></tr>' for m in MAJORS)
    s += f"""<section class="section alt" id="systems" aria-labelledby="h-sys"><div class="wrap">
{sec_head("04 / Star systems &amp; worlds", "CAPITALS<br><span>AND COLONIES.</span>", "Every faction rules from one capital system. Every system's main world holds its capital city.").replace('<h2>', '<h2 id="h-sys">')}
<div class="table-wrap"><table class="systems"><thead><tr><th scope="col">Faction</th><th scope="col">Capital system</th><th scope="col">Capital world</th><th scope="col">Capital city</th><th scope="col">Other systems</th><th scope="col">Worlds</th></tr></thead><tbody>{trs}</tbody></table></div>
<div class="cards4 worlds">
<article class="card"><h3>Livable</h3><p>Terran, city, jungle, forest and ocean worlds. Open-air capitals, cities and towns.</p></article>
<article class="card"><h3>Harsh</h3><p>Desert, ice, crystal, machine and toxic worlds. People live under oxygen domes.</p></article>
<article class="card"><h3>Barren</h3><p>Dead and lava worlds. Domed colonies, few and small.</p></article>
<article class="card"><h3>Gas giants</h3><p>No ground at all. Their people live on stations and moons.</p></article>
</div>
<div class="gallery">
<figure>{zoom("a/st/veranthos_senate.webp", "A Unity station in the Veranthos system (in-game model)", 1600, 900, thumb="a/st/veranthos_senate-800.webp")}<figcaption>Veranthos · Unity</figcaption></figure>
<figure>{zoom("a/st/aurelion_citadel.webp", "An Elyza station in the Aurelion system (in-game model)", 1600, 900, thumb="a/st/aurelion_citadel-800.webp")}<figcaption>Aurelion · Elyza</figcaption></figure>
<figure>{zoom("a/st/savagers_asteroid.webp", "A Savagers station built into an asteroid (in-game model)", 1600, 900, thumb="a/st/savagers_asteroid-800.webp")}<figcaption>Savagers space</figcaption></figure>
</div><p class="small">Station models from the game.</p>
</div></section>
"""
    # fleets
    cl = "".join(f'<li><b>{n}</b><span>{r}</span></li>' for n, r in CLASSES)
    s += f"""<section class="section" id="fleets" aria-labelledby="h-fl"><div class="wrap split">
<div>{sec_head("05 / Fleets &amp; ship classes", "THE<br><span>LINE OF BATTLE.</span>").replace('<h2>', '<h2 id="h-fl">')}
<p>Every great faction flies the same nine classes, each in its own style. The capital ship leads as the fleet's flagship.</p>
<ol class="classes">{cl}</ol>
<p class="small">Enemy fleets fly seven of the nine: no cruisers and no resupply ships.</p>
<a class="more" href="factions.html">Every fleet, faction by faction <span aria-hidden="true">→</span></a></div>
<figure class="frame">{zoom("assets/fleets/unity.webp", "The Unity fleet: nine ships seen from above", 1199, 1234, thumb="assets/fleets/unity-720.webp")}<figcaption>Unity fleet lineup</figcaption></figure>
</div></section>
"""
    # characters
    leads = "".join(
        f'<a class="lead-card" href="factions.html#{m["slug"]}" style="--c:{m["color"]}"><img src="assets/cast/{m["slug"]}-6.webp" width="256" height="256" alt="{E(CAST[m["slug"]][5][1])}" loading="lazy"><b>{E(CAST[m["slug"]][5][1])}</b><small>{m["name"]} · {E(CAST[m["slug"]][5][2])}</small></a>'
        for m in MAJORS if m["slug"] in CAST and os.path.exists(os.path.join(ROOT, f'assets/cast/{m["slug"]}-6.webp')))
    s += f"""<section class="section alt" id="characters" aria-labelledby="h-ch"><div class="wrap">
{sec_head("06 / Characters", "THE PEOPLE<br><span>BEHIND THE GUNS.</span>", "Each faction fields six: a commander, three named pilots and two soldiers, a trooper and an elite guard. These are the commanders.").replace('<h2>', '<h2 id="h-ch">')}
<div class="leads">{leads}</div>
<a class="more" href="factions.html">Meet every pilot <span aria-hidden="true">→</span></a>
</div></section>
"""
    # stories
    s += """<section class="section" id="stories" aria-labelledby="h-st"><div class="wrap split">
<div>""" + sec_head("07 / Stories", "ASHES OF<br><span>DOMINION.</span>").replace('<h2>', '<h2 id="h-st">') + """
<p class="over">Imperium · Chapter one · The Breach</p>
<p>You are <b>Unit 7447</b>, a Geno Trooper serving aboard the Imperium capital ship <b>Valkyruzer</b> in the Malachar system, the heart of the Imperium.</p>
<p>A Liberator strike team ambushes Cargo Bay 1. What starts as a firefight becomes a fight to survive: hull breaches, decompression, corridors and ventilation shafts, and a stealthy run toward the Reactor Core.</p>
<p>The rest is yours to play.</p></div>
<figure class="frame">""" + zoom("assets/factions/imperium.webp", "Imperium concept art: crimson banners over a battleship", 1600, 900) + """<figcaption>Imperium concept art</figcaption></figure>
</div></section>
"""
    return s + footer()


# ---------------------------------------------------------------- factions & fleets
def cast_row(key):
    if key not in CAST: return ""
    figs = "".join(
        f'<figure class="pilot{" leader" if r == 6 else ""}"><img src="assets/cast/{key}-{r}.webp" width="256" height="256" alt="{E(n)}" loading="lazy"><figcaption><b>{E(n)}</b><small>{"Commander · " if r == 6 else ""}{E(role)}</small></figcaption></figure>'
        for r, n, role in CAST[key])
    return f'<div class="cast"><p class="over">Pilots &amp; crew</p><div class="cast-row">{figs}</div></div>'


def page_factions():
    s = head("Factions & Fleets — HOMELANCER",
             "The eight great factions of Homelancer and the 23 enemy fleets: banners, pilots, capital systems and every ship in the line.",
             "factions")
    jump = "".join(f'<a href="#{m["slug"]}" style="--c:{m["color"]}">{m["name"]}</a>' for m in MAJORS) + '<a href="#enemies" class="enemy-jump">Enemy fleets</a>'
    s += f"""<section class="page-hero" style="--img:url('assets/new-art/orion-lava.webp')"><div class="wrap">
<p class="over">Factions &amp; Fleets</p><h1>FLAGS <span>AND FLEETS</span></h1>
<p class="lead">Eight great factions, their pilots and their nine-ship fleets. Then the 23 enemy fleets that hunt them.</p></div></section>
<nav class="subnav" aria-label="Factions"><div class="wrap">{jump}</div></nav>
"""
    for i, m in enumerate(MAJORS):
        r = BY[m["rival"]]
        others = ", ".join(x for x in m["systems"] if x != m["capital"])
        s += f"""<section class="faction{' alt' if i % 2 else ''}" id="{m['slug']}" style="--c:{m['color']}" aria-labelledby="h-{m['slug']}"><div class="wrap">
<div class="f-top"><div class="f-art">{zoom(f"assets/factions/{m['slug']}.webp", f"{m['name']} concept art", 1600, 900)}</div>
<div class="f-txt"><p class="over">{i + 1:02d} / {m['title']}</p><h2 id="h-{m['slug']}">{m['name'].upper()}</h2><p class="f-line">{m['line']}</p>
<dl class="facts"><div><dt>Capital</dt><dd>{m['capital']} · {m['world']}</dd></div><div><dt>Also holds</dt><dd>{others}</dd></div><div><dt>Rival</dt><dd><a href="#{r['slug']}">{r['name']}</a></dd></div><div><dt>Ability</dt><dd><b>{m['ability']}</b>. {m['ability_line']}</dd></div></dl></div></div>
{cast_row(m['slug'])}
<div class="fleet"><p class="over">The {m['name']} fleet</p><figure class="fleet-sheet">{zoom(f"assets/fleets/{m['fleet'] if 'fleet' in m else m['slug']}.webp", f"The {m['name']} fleet: capital ship, cruiser, destroyer, resupply ship, troop transport, frigate, escort, scout and bomber", 1600, 900, thumb=f"assets/fleets/{m['slug']}-720.webp")}</figure></div>
</div></section>
"""
    # enemies
    def ecard(e):
        img = f"assets/fleets/{e['fleet']}"
        tall = e.get("banner") in ("voidborn", "nexus", "exiles")
        banner = (f'<img class="e-banner{"" if tall else " wide"}" src="assets/factions/{e["banner"]}.webp" alt="{E(e["name"])} concept art" loading="lazy">' if e.get("banner") else "")
        title = f'<small>{E(e["title"])}</small>' if e.get("title") else ""
        line = f'<p>{E(e["line"])}</p>' if e.get("line") else ""
        crew = ""
        if e.get("cast") in CAST:
            crew = '<div class="e-crew">' + "".join(
                f'<img src="assets/cast/{e["cast"]}-{r}.webp" width="64" height="64" alt="{E(n)}" title="{E(n)} · {E(role)}" loading="lazy">' for r, n, role in CAST[e["cast"]]) + '</div>'
        return (f'<article class="ecard" id="{e["fleet"]}" style="--c:{e["color"]}">'
                f'{zoom(img + ".webp", "The " + e["name"] + " fleet lineup", 1672, 880, thumb=img + "-720.webp")}'
                f'<div class="e-txt">{banner}<h3>{E(e["name"])} {title}</h3>{line}<p class="meta"><span>Home · {E(e["home"])}</span></p>{crew}</div></article>')
    old = "".join(ecard(e) for e in ENEMIES if not e.get("new"))
    new = "".join(ecard(e) for e in ENEMIES if e.get("new"))
    s += f"""<section class="section enemies" id="enemies" aria-labelledby="h-en"><div class="wrap">
{sec_head("Enemy fleets", "TWENTY-THREE<br><span>WAYS TO DIE.</span>", "Hostile powers with fleets of their own. Fight their scouts, bombers, escorts and frigates for credits and loot. Their capital ships are another matter.").replace('<h2>', '<h2 id="h-en">')}
<h3 class="h3">The fourteen powers</h3><div class="egrid">{old}</div>
<h3 class="h3">Nine new fleets in the unknown</h3><p class="small">Placed on the galaxy chart in December 2026, each with a home system of its own.</p><div class="egrid">{new}</div>
</div></section>
"""
    return s + footer()


for name, fn in [("index.html", page_home), ("lore.html", page_lore), ("factions.html", page_factions)]:
    open(os.path.join(ROOT, name), "w").write(fn())
    print("wrote", name)
