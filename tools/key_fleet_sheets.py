"""Fleet sheets -> website images: green screen keyed onto the site's dark background, header strip
(faction banner + 'Tripo ready' production note) cropped off. Art itself is not changed."""
import sys, os, glob, numpy as np
from PIL import Image
SRC, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
BG = np.array([7, 10, 16], float)
TOP = {"unity": 78, "imperium": 100}
SPLIT = dict(arctides=400, celestine_choir=405, corsair_pirates=415, covenant=455, creators=385, cybermorph=405,
             drift_tamers=410, elyza=430, enforcer_syndicate=425, exiled_fleet=375, gadversee=405, heart_wardens=410,
             hollow_requiem=415, hollowfang=405, iron_halo=400, kaijurai=410, liberator=482, nether_court=425,
             nexus_collective=430, orion=385, phenom=385, rogue_drones=410, savagers=435, solarion=430, solrath=360,
             unknown=395, voidborn=395, yezer_dominion=400, zard_brood=400)
SPLIT = {k.replace("_", "-"): v for k, v in SPLIT.items()}        # black TopDown sheets: drop the title only
for f in sorted(glob.glob(SRC + "/*.png")):
    n = os.path.basename(f)[:-4]
    if n.endswith("_dossier_v1"): continue
    a = np.asarray(Image.open(f).convert("RGB")).astype(float)
    if n in TOP:
        out = a[TOP[n]:]
    else:
        r, g, b = a[..., 0], a[..., 1], a[..., 2]
        d = np.sqrt(r ** 2 + (g - 250) ** 2 + b ** 2)
        al = np.clip((d - 60) / 80, 0, 1)[..., None]          # 0 = screen, 1 = ship
        c = a.copy()
        m = np.maximum(r, b)                                     # green spill out near the screen only
        from scipy.ndimage import binary_dilation
        edge = binary_dilation(al[..., 0] < 0.5, iterations=3)
        spill = edge & (g > m)
        c[..., 1] = np.where(spill, np.minimum(g, m + 6), g)
        # header banner: keep the faction name plaque, remove the production-note plaque ("ship lineup (Tripo
        # ready)") to its right. SPLIT = where that plaque's "//" starts, read off each sheet (per mille of width).
        from scipy.ndimage import label
        lab, _ = label(al[..., 0] > 0.3)
        ban = np.isin(lab, list(set(np.unique(lab[0:3])) - {0}))
        cover = ban[:160].mean(1)
        hb = max(y for y in range(160) if cover[y] > 0.3) + 3
        x0 = int(SPLIT[n] / 1000 * a.shape[1]) - 6
        kill = ban.copy(); kill[hb + 10:] = False; kill[:, :x0] = False
        kill = binary_dilation(kill, iterations=2); kill[hb + 12:] = False; kill[:, :x0 - 2] = False
        al = np.where(kill[..., None], 0.0, al)
        out = c * al + BG * (1 - al)

    im = Image.fromarray(out.clip(0, 255).astype(np.uint8))
    im.save(f"{OUT}/{n}.webp", quality=84, method=6)
    print(n, im.size, os.path.getsize(f"{OUT}/{n}.webp") // 1024, "KB")
