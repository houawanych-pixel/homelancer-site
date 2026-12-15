"""Homelancer website content. Every line here comes from an owner source, never invented:
- Master Bible (Google Doc 1RvmfhpB1HdBptH4fAPB0LpNdd0ICk6oqPVFCdabrvbw): scales, travel network, Imperium arc opening.
- Galaxy Atlas (Google Doc 1KF5DUWNvEDWwyvTFIvyYdgwFg53IFcztTuabW-yQCi8, 14 Dec 2026): systems, capitals, rivals, worlds.
- Bible faction updates: section 4 themes, the 16 Oct 2026 Faction Style Guide (Orion = Exploration Corps), the 14 Dec
  2026 rival pairs and the 15 Dec 2026 faction abilities.
- The game's own faction / cast page (homelancer-digital site/factions.html): pilot names and ranks only.
- The game's fleet catalog (docs/V1.2_BUILD.md v13.357-v13.389): the nine ship classes and their roles.
Spoilers, open questions and internal notes from those sources are left out on purpose."""

GAME_URL = "https://houawanych-pixel.github.io/homelancer-digital/"

# The eight great factions, in the Bible's relationship-wheel order.
MAJORS = [
    dict(slug="elyza", name="Elyza", title="Nature · Ancient Energy", color="#2fbf8c", ability="Star Jump",
         ability_line="Fly into a star and jump to any other star you have unlocked.",
         line="Elves in long white and emerald cloaks over gold-trimmed armour, set with glowing teal crystals and touches of living nature.",
         capital="Aurelion", world="Aurelion Prime", city="Sereleaf", rival="covenant",
         systems=["Aurelion", "Selenvar", "Velanthos", "Crystara", "Zillance Major"], worlds=15),
    dict(slug="unity", name="Unity", title="Law · Order · Diplomacy", color="#4c7fe0", ability="Super Beam",
         ability_line="A rare artifact that only Unity can unlock. Not every pilot will ever hold it.",
         line="Humans and allied species in white armour and long royal-blue and gold coats under the star-and-wings. Clean, diplomatic, military.",
         capital="Veranthos", world="Veranthos Prime", city="Harmonyville", rival="imperium",
         systems=["Veranthos", "Keldrix", "Aurentum", "Solara", "Federis"], worlds=13),
    dict(slug="solarion", name="Solarion", title="Trade · Tech", color="#e9b949", ability="Shield and Heat Shield",
         ability_line="The Sun Keepers guard the most powerful shield, and the heat shield that lets you fly close to a star.",
         line="The Sun Keepers of the Golden Exchange: traders in white and bright gold robes under a sun-compass emblem. Wealthy and welcoming.",
         capital="Synthari Capital", world="Synthari", city="Ledger Mint", rival="orion",
         systems=["Synthari Capital", "Techanis", "Kellova", "Nexarion", "Crossma Major"], worlds=15),
    dict(slug="imperium", name="Imperium", title="Control · Authority", color="#d6343d", ability="Nukes",
         ability_line="Sold only at the Imperium, and only to pilots who finish its story, rise high in its favour and reach pilot rank 10.",
         line="The empire: black armour, crimson capes and banners, a gold winged emblem. Disciplined and imperial.",
         capital="Malachar", world="Malachar Prime", city="Ordograd", rival="unity",
         systems=["Malachar", "Vorreth", "Shadenvex", "Empire Major", "Obsidrath"], worlds=14),
    dict(slug="covenant", name="Covenant", title="Knowledge · Secrets", color="#9a7cf0", ability="Cloak",
         ability_line="An ancient relic, found on a Covenant mission.",
         line="A very ancient holy order in white and silver robes with a deep violet glow, halo rings and cathedral-like ornament.",
         capital="Sepheron", world="Sepheron", city="Sacra Rest", rival="elyza",
         systems=["Sepheron", "Valdris", "Sanctum Major"], worlds=9),
    dict(slug="orion", name="Orion", title="Exploration Corps", color="#3fae6a", ability="Run",
         ability_line="Orion's own special ability.",
         line="The Pathfinder Nations: explorers in white coats with forest-green cloaks, compass-star patches and glowing star maps. Humans, elves, aliens and beast-folk crew ships with spearhead hulls, rotating habitat rings and observation domes.",
         capital="Dreadholm", world="Dreadholm", city="Chart Base", rival="solarion",
         systems=["Dreadholm", "Korrath", "Battlespire", "Ironvast", "Vortegan", "Omicron Major"], worlds=17),
    dict(slug="savagers", name="Savagers", title="Chaos · Salvage", color="#c8642c", ability="Cutter",
         ability_line="The Savagers' own tool of war.",
         line="Scrapworld rebels in rust-brown and dirty red scrap armour, torn cloth, chains, fur and skulls.",
         capital="Raptian Major", world="Raptian Major", city="Ravage Maw", rival="liberator",
         systems=["Raptian Major", "Plundros", "Scavaris", "Derelicta", "Ravage Major"], worlds=13),
    dict(slug="liberator", name="Liberator", title="Freedom · Survival", color="#ff8a2a", ability="Sword",
         ability_line="A blade you can throw like a boomerang.",
         line="The free systems: clean white armour with bright orange panels and practical gear.",
         capital="Vantara", world="Vantara", city="Patriot Commune", rival="savagers",
         systems=["Vantara", "Kiral", "Exodus Point", "Republic Major"], worlds=11),
]
RIVALS = [("unity", "imperium"), ("elyza", "covenant"), ("solarion", "orion"), ("savagers", "liberator")]

# Six per faction: [rank, name, role]. Rank 6 leads.
CAST = {
    "covenant": [[1, "Covenant Acolyte", "Common Covenant Officer"], [2, "Nerea Solis", "Recon Pilot"], [3, "Kael Varis", "Squadron Leader"], [4, "Lyra Shan", "Celestial Priest / Elite Pilot"], [5, "Hierarch Guard", "Elite Pilot / Sacred Guard"], [6, "Archon Selen", "High Council Commander"]],
    "imperium": [[1, "Imperium Trooper", "Common Dominion Soldier"], [2, "Vexa Drak", "Strike Pilot"], [3, "Garrik Rend", "Veteran Pilot"], [4, "Nyx Dar'Kesh", "Assassin / Elite Pilot"], [5, "Dominion Guard", "Elite Soldier / Command Guard"], [6, "Lord Kraeg", "Faction Commander"]],
    "solarion": [[1, "Solarion Trooper", "Common Solarion Soldier"], [2, "Lira Suntide", "Recon Pilot"], [3, "Taron Kael", "Veteran Pilot"], [4, "Seraph Nova", "Ace Pilot"], [5, "Solarion Guard", "Elite Soldier"], [6, "Valen Aurex", "Solarion High Commander"]],
    "unity": [[1, "Alliance Trooper", "Common Alliance Soldier"], [2, "Mira Dane", "Academy Pilot"], [3, "Rowan Hale", "Specialist Pilot"], [4, "Selene Ward", "Elite Ace Pilot"], [5, "Unity Elite Guard", "Elite Military Guard"], [6, "Commander Elara Voss", "Alliance Commander"]],
    "elyza": [[1, "Elyza Security Trooper", "Common Security Soldier"], [2, "Serin Vale", "Vanguard Pilot"], [3, "Cael Rhyn", "Bounty / Pursuit Specialist"], [4, "Lyra Vey", "Ace Specialist"], [5, "Elyza Elite Guard", "Elite Military Guard"], [6, "Aurelia Voss", "House Captain / Faction Commander"]],
    "orion": [[1, "Orion Survey Trooper", "Exploration Infantry / Common Soldier"], [2, "Ryan Solace", "Explorer Pilot"], [3, "Syra N'Tel", "Xenologist / Pilot"], [4, "Korvax", "Science Officer"], [5, "Orion Vanguard", "Elite Exploration Guard"], [6, "Admiral Caleb Rynn", "Expedition Commander"]],
    "liberator": [[1, "Liberator Trooper", "Common Freedom Fighter"], [2, "Lena Torres", "Tactical Officer"], [3, "Brok Tal", "Chief Engineer"], [4, "Kai Mori", "Recon Pilot"], [5, "Liberator Vanguard", "Elite Guard"], [6, "Marcus Vale", "Fleet Commander"]],
    "phenom": [[1, "Aurelian Guard", "Common House Soldier"], [2, "Vyrela", "Skyblade Pilot"], [3, "Thalen", "Void Strategist"], [4, "Isara", "Echo Seer"], [5, "Ascendant Guard", "House Elite"], [6, "Xerathion", "House Primarch"]],
    "kaijurai": [[1, "Containment Trooper", "Common Containment Soldier"], [2, "Zhara Keth", "Beast-Handler / Pilot"], [3, "Drakk Vorn", "Warden"], [4, "Syrak Nem", "Containment Scientist / Pilot"], [5, "Cradle Guard", "Elite Containment Guard"], [6, "Vorrax Kael", "Supreme Keeper"]],
    "cybermorphs": [[1, "UNIT-01", "Standard Frame"], [2, "VX-RAID", "Assault Frame"], [3, "ORION-K", "Recon Frame"], [4, "NEX-M7", "Transformation Frame"], [5, "AX-9", "Guardian Frame"], [6, "PRIME-NEXUS", "Command Frame"]],
    "solrath": [[1, "Void Trooper", "Common Solrath Soldier"], [2, "Velkira Syth", "Void Raider / Pursuit Pilot"], [3, "Kharvek", "Void Hunter"], [4, "Nyssara Veil", "Void Assassin / Infiltration Pilot"], [5, "Void Enforcer", "Elite Soldier / Command Guard"], [6, "Azrath Vhol", "Void Commander / Rift Lord"]],
    "gadversee": [[1, "Hive Thrall Trooper", "Common Infected Soldier"], [2, "Mireya Bloom", "Seed Carrier Pilot"], [3, "Grath Vorn", "Veteran Heavy"], [4, "Vesha Mycel", "Spore Witch Ace"], [5, "Elite Spore Guard", "Elite Hive Soldier"], [6, "Mother Sera", "Sporemother Commander"]],
    "arctides": [[1, "Ice Guard", "Common Soldier"], [2, "Seryn Vail", "Frostblade Pilot"], [3, "Kaldren", "Glacier Hunter"], [4, "Lysara", "Shadow Scout"], [5, "House Warden", "Elite Guard"], [6, "Vorstane", "House Lord / Faction Commander"]],
    "savagers": [[1, "Soldier", "Common Soldier"], [2, "Jackal", "Raider"], [3, "Razor", "Assault Raider"], [4, "Veil", "Ace Pilot"], [5, "Brakk", "Enforcer Lieutenant"], [6, "Dreadmaw", "Savager Boss"]],
}

# Enemy powers. fleet = assets/fleets/<fleet>.webp; banner / cast keys where that art exists.
ENEMIES = [
    # the fourteen that hold space
    dict(fleet="solrath", name="Solrath", title="Void lords", home="Void System", banner="solrath", cast="solrath", color="#e0304a",
         line="Black, jagged, spiked armour on stone-grey, with blood-red glowing veins, white hair and chains."),
    dict(fleet="gadversee", name="Gadversee", title="Fungal hive", home="Cynthara", banner="gadversee", cast="gadversee", color="#a6d640",
         line="Dark armour with glowing green and purple bio-lines, overgrown with fungus and vines."),
    dict(fleet="arctides", name="Arctides", title="Ice elves", home="Kronos", banner="arctides", cast="arctides", color="#8fc8ff",
         line="White and ice-blue armour with silver trim, white fur mantles and ice crystals."),
    dict(fleet="cybermorph", name="Cybermorphs", title="Machines", home="Cybernet", banner="cybermorphs", cast="cybermorphs", color="#e04656",
         line="White armour plating over black frames, glowing lights, sharp mech forms. Win a mech on the Cybermorph mission and you can transform."),
    dict(fleet="phenom", name="Phenom", title="Phenom", home="Noctyra", banner="phenom", cast="phenom", color="#c35bff",
         line="Pale skin, white hair, black armour with glowing magenta-pink light. Beat their story to earn Flash, a lightning-fast dash."),
    dict(fleet="kaijurai", name="Kaijurai", title="Titan tamers", home="Genesis", banner="kaijurai", cast="kaijurai", color="#ff6a22",
         line="Humans in black, blood red and lava orange, with fur mantles, scars and chains, who ride titan beasts."),
    dict(fleet="nexus-collective", name="Nexus Collective", title="Scientists", home="Nexus Prime", banner="nexus", color="#4fb8ff",
         line="White lab coats over black techwear, electric-blue holograms and drones."),
    dict(fleet="unknown", name="The Unknown", home="The Unseen", color="#a879ff"),
    dict(fleet="exiled-fleet", name="The Exiled Fleet", title="Refugees", home="Exile's Rest", banner="exiles", color="#d39a4a",
         line="Torn grey, black and white cloth wraps, worn straps and salvaged gear."),
    dict(fleet="celestine-choir", name="The Celestine Choir", home="Celestia", color="#c9b6ff"),
    dict(fleet="zard-brood", name="The Zard Brood-Lords", home="Zardos", color="#c8d43a"),
    dict(fleet="voidborn", name="The Voidborn", title="Mystics", home="Voidmaw", banner="voidborn", color="#b45cff",
         line="Black robes with a deep violet void glow and stars in the fabric, small horns and pointed ears."),
    dict(fleet="nether-court", name="The Nether Court", home="Netherhold", color="#3fd69a"),
    dict(fleet="yezer-dominion", name="The Yezer Dominion", home="Yezeroth", color="#ff4fb8"),
    # the nine new fleets, placed 14 Dec 2026
    dict(fleet="corsair-pirates", name="Corsair Pirates", home="Cinder Shoals", color="#c4553a", new=True),
    dict(fleet="creators", name="Creators", home="Ninefold Drift", color="#e8c56a", new=True),
    dict(fleet="drift-tamers", name="Drift Tamers", home="Driftmother", color="#ff9f45", new=True),
    dict(fleet="enforcer-syndicate", name="Enforcer Syndicate", home="Gloamwake", color="#3f9a6a", new=True),
    dict(fleet="heart-wardens", name="Heart Wardens", home="The Quiet Maw", color="#6ab8ff", new=True),
    dict(fleet="hollow-requiem", name="Hollow Requiem", home="The Broken Choir", color="#9fe0c0", new=True),
    dict(fleet="hollowfang", name="Hollowfang", home="Umbral Tide", color="#4f8dff", new=True),
    dict(fleet="iron-halo", name="Iron Halo", home="Sable Expanse", color="#e0b030", new=True),
    dict(fleet="rogue-drones", name="Rogue Drones", home="Vesper Null", color="#5fd0ff", new=True),
]

CLASSES = [
    ("Capital", "Fleet flagship"), ("Cruiser", "Heavy line ship"), ("Destroyer", "Attack ship"),
    ("Resupply", "Logistics and supply"), ("Troop transport", "Carries troops"), ("Frigate", "Mid-size warship"),
    ("Escort", "Fleet escort"), ("Scout", "Small, fast recon ship"), ("Bomber", "Strike bomber"),
]

# 11 x 11 chart (Galaxy Atlas, 14 Dec 2026). Hidden squares are drawn as void on purpose (no spoilers).
TILES = {}
for slug, tiles in dict(covenant="H8 J8 I10", elyza="B2 D2 C3 B4 D4", imperium="I5 H6 J6 I7 K7", liberator="C5 B6 D6 C7",
                        orion="F8 E9 G9 F10 E11 G11", savagers="B8 D8 C9 B10 D10", solarion="H2 J2 I3 H4 J4",
                        unity="F1 E2 F3 G3 F4").items():
    for t in tiles.split(): TILES[t] = slug
for t in "A1 J1 F2 A3 K3 G5 K5 E7 G7 A10 K10 C11".split(): TILES[t] = "neutral"
for t in "D3 F7".split(): TILES[t] = "uncharted"
for t in "I1 A2 A7 K9 D11 K1 A11".split(): TILES[t] = "void"
TILES["F6"] = "heart"
CAPITAL_TILES = dict(F4="Veranthos", D4="Aurelion", H4="Synthari Capital", H6="Malachar", H8="Sepheron", F8="Dreadholm", D8="Raptian Major", D6="Vantara")
