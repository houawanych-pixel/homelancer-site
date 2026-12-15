"""Homelancer website content. Every line here comes from an owner source, never invented:
- Master Bible (Google Doc 1RvmfhpB1HdBptH4fAPB0LpNdd0ICk6oqPVFCdabrvbw): scales, travel network, Imperium arc opening.
- Galaxy Atlas (Google Doc 1KF5DUWNvEDWwyvTFIvyYdgwFg53IFcztTuabW-yQCi8, 14 Dec 2026): systems, capitals, rivals, worlds.
- The game's own faction / cast page (homelancer-digital site/factions.html): titles, taglines, pilot names and ranks.
- The game's fleet catalog (docs/V1.2_BUILD.md v13.357-v13.389): the nine ship classes and their roles.
Spoilers, open questions and internal notes from those sources are left out on purpose."""

GAME_URL = "https://houawanych-pixel.github.io/homelancer-digital/"

# The eight great factions, in the Bible's relationship-wheel order.
MAJORS = [
    dict(slug="elyza", name="Elyza", title="The Crystal Frontier", color="#2fbf8c",
         line="Elves of the sky cities, in white, emerald and gold. Nature, harmony, a higher sky.",
         capital="Aurelion", world="Aurelion Prime", city="Sereleaf", rival="covenant",
         systems=["Aurelion", "Selenvar", "Velanthos", "Crystara", "Zillance Major"], worlds=15),
    dict(slug="unity", name="Unity", title="The Human Alliance", color="#4c7fe0",
         line="Many worlds, one future. White, navy and gold; diplomats and defenders of the alliance.",
         capital="Veranthos", world="Veranthos Prime", city="Harmonyville", rival="imperium",
         systems=["Veranthos", "Keldrix", "Aurentum", "Solara", "Federis"], worlds=13),
    dict(slug="solarion", name="Solarion", title="Children of the Sun", color="#e9b949",
         line="The Golden Exchange. Trade connects worlds, peoples and futures.",
         capital="Synthari Capital", world="Synthari", city="Ledger Mint", rival="orion",
         systems=["Synthari Capital", "Techanis", "Kellova", "Nexarion", "Crossma Major"], worlds=15),
    dict(slug="imperium", name="Imperium", title="The Iron Dominion", color="#d6343d",
         line="Order conquers farther. Discipline, authority and crimson banners.",
         capital="Malachar", world="Malachar Prime", city="Ordograd", rival="unity",
         systems=["Malachar", "Vorreth", "Shadenvex", "Empire Major", "Obsidrath"], worlds=14),
    dict(slug="covenant", name="Covenant", title="The Sacred Reach", color="#9a7cf0",
         line="A cathedral of higher knowledge: faith, science and the light of the stars.",
         capital="Sepheron", world="Sepheron", city="Sacra Rest", rival="elyza",
         systems=["Sepheron", "Valdris", "Sanctum Major"], worlds=9),
    dict(slug="orion", name="Orion", title="The Pathfinder Nations", color="#3fae6a",
         line="The Exploration Corps: pioneers, scientists and a many-species crew charting the unknown.",
         capital="Dreadholm", world="Dreadholm", city="Chart Base", rival="solarion",
         systems=["Dreadholm", "Korrath", "Battlespire", "Ironvast", "Vortegan", "Omicron Major"], worlds=17),
    dict(slug="savagers", name="Savagers", title="Scrapworld Rebels", color="#c8642c",
         line="No masters, no borders. Scavenge, survive, stay free.",
         capital="Raptian Major", world="Raptian Major", city="Ravage Maw", rival="liberator",
         systems=["Raptian Major", "Plundros", "Scavaris", "Derelicta", "Ravage Major"], worlds=13),
    dict(slug="liberator", name="Liberator", title="The Free Systems", color="#ff8a2a",
         line="Resist, liberate, rebuild together. Freedom fighters of the free worlds.",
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
    dict(fleet="solrath", name="Solrath", title="The Void Dominion", home="Void System", banner="solrath", cast="solrath", color="#e0304a",
         line="From the void, we claim. Worlds fall; silence endures."),
    dict(fleet="gadversee", name="Gadversee", title="The Sporemother Dominion", home="Cynthara", banner="gadversee", cast="gadversee", color="#a6d640",
         line="The hive grows. Spores, roots and a mother who remembers every world."),
    dict(fleet="arctides", name="Arctides", title="The Frozen Houses", home="Kronos", banner="arctides", cast="arctides", color="#8fc8ff",
         line="Frozen resolve, endless night. Ice houses that endure."),
    dict(fleet="cybermorph", name="Cybermorphs", title="The Machine Ascendancy", home="Cybernet", banner="cybermorphs", cast="cybermorphs", color="#e04656",
         line="Steel minds, endless evolution. Machines that adapt, upgrade and dominate."),
    dict(fleet="phenom", name="Phenom", title="The Ascendant Houses", home="Noctyra", banner="phenom", cast="phenom", color="#c35bff",
         line="Push beyond. Pale houses of phase and ultraviolet light."),
    dict(fleet="kaijurai", name="Kaijurai", title="Keepers of the Behemoths", home="Genesis", banner="kaijurai", cast="kaijurai", color="#ff6a22",
         line="Where titans awaken. They bind, hunt and ride the great beasts."),
    dict(fleet="nexus-collective", name="Nexus Collective", title="Connecting Realities", home="Nexus Prime", banner="nexus", color="#4fb8ff",
         line="Scientists of every world. Discovery without limits."),
    dict(fleet="unknown", name="The Unknown", home="The Unseen", color="#a879ff"),
    dict(fleet="exiled-fleet", name="The Exiled Fleet", title="Still Here", home="Exile's Rest", banner="exiles", color="#d39a4a",
         line="Ruins are not the end. A harbour for strangers and second chances."),
    dict(fleet="celestine-choir", name="The Celestine Choir", home="Celestia", color="#c9b6ff"),
    dict(fleet="zard-brood", name="The Zard Brood-Lords", home="Zardos", color="#c8d43a"),
    dict(fleet="voidborn", name="The Voidborn", title="We Are the Between", home="Voidmaw", banner="voidborn", color="#b45cff",
         line="Mystics of the space between stars. Some places are not found; they find you."),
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
