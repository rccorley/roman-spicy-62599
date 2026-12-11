"""Step 1 - choose Roman skycells and fetch their Level 3 source catalogues (no images).

NOT part of repro/run_all.py. This step needs the network and was run once, on 2026-12-09. Its output,
fading/out/tiles.csv, is committed and is the record of which skycells and catalogue files were used.

Two ways to run it:
  python -I fading/01_select_tiles.py --from-tiles --fetch
      Reproduce the committed selection: read fading/out/tiles.csv as it is and download the catalogue files it
      lists (169 files) plus the F129 catalogue of the SPICY 62599 skycell, 170 files and about 1.1 GB in all.
  python -I fading/01_select_tiles.py [--fetch]
      Redo the selection from scratch (rewrites tiles.csv). This needs two input tables that are not in the
      repository (see fading/README.md) and its result depends on which catalogues are already on disk, so it
      will not in general give the committed tiles.csv again.

How the committed selection was made: the 100 skycells whose catalogues were already on disk lay in the bulge
time-domain field (RA 267.5-268.8) and held only 28 of the 6,104 SPICY sources, and not SPICY 62599. So
catalogues were fetched for
  (a) the skycell of SPICY 62599 (267m27x35y50), and
  (b) the N_NEW skycells that together hold the most SPICY sources (greedy set cover, any class; fixed before any
      photometry was looked at), and
  (c) skycells already on disk that hold at least one SPICY source were kept as they were ("local" in tiles.csv).
Per skycell the F213 visit with the longest exposure is used, and the F158 catalogue of the same visit number.
Downloads: src/mast_get.py (cached in <data>/mast, never re-fetched, 2.5 s apart).

--data DIR   folder holding the raw inputs (default: data/raw in the repository)
"""
import sys, pathlib, glob, re
import numpy as np, pandas as pd
from matplotlib.path import Path
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import mast_get
OUT = ROOT / "fading/out"; OUT.mkdir(parents=True, exist_ok=True)
DATA = pathlib.Path(sys.argv[sys.argv.index("--data") + 1]).resolve() if "--data" in sys.argv else ROOT / "data/raw"
N_NEW = 60
TARGET_CELL = "267m27x35y50"
TARGET_F129 = "r01054_p_v04006001001018_267m27x35y50_f129_cat.parquet"      # J-band cross-check of SPICY 62599 in step 4


def fetch(T):
    if DATA != ROOT / "data/raw": sys.exit("--fetch downloads into data/raw/mast of the repository; do not combine it with --data")
    names = list(T.f213) + [x for x in T.f158 if isinstance(x, str) and x] + [TARGET_F129]
    for n in names:
        try: mast_get.get(n)                      # skips files already present; 2.5 s between requests
        except Exception as e: print(n, "FAILED", repr(e))
    print("fetched", len(names), "files (already present ones were skipped)")


if "--from-tiles" in sys.argv:
    T = pd.read_csv(OUT / "tiles.csv")
    print(len(T), "skycells in the committed tiles.csv;", len(T.f213) + int(T.f158.notna().sum()) + 1, "catalogue files")
    if "--fetch" in sys.argv: fetch(T)
    sys.exit(0)

m = pd.read_csv(DATA / "mast_1054.csv", low_memory=False)
m = m[m.calib_level == 3].copy()
m["cell"] = m.obs_id.str.extract(r"_(\d+[mp]\d+x\d+y\d+)_"); m["visit"] = m.obs_id.str.extract(r"_v\d{5}(\d+)_")
f213 = m[m.filters == "F213"].sort_values(["cell", "t_exptime", "obs_id"], ascending=[True, False, False]).drop_duplicates("cell").set_index("cell")
f158 = m[m.filters == "F158"]
s = pd.read_csv(DATA / "archive/spicy_mosaic.csv")
c0 = np.cos(np.radians(-29.0)); pts = np.c_[s.ra * c0, s.dec]
def poly(reg):
    v = np.array(reg.split()[1:], float).reshape(-1, 2); return v
inside = {}
for cell, r in f213.iterrows():
    v = poly(r.s_region); inside[cell] = set(np.nonzero(Path(np.c_[v[:, 0] * c0, v[:, 1]]).contains_points(pts))[0])
local = sorted({re.search(r"_(\d+[mp]\d+x\d+y\d+)_", g).group(1) for g in glob.glob(str(DATA / "mast/*_f213_cat.parquet"))} - {TARGET_CELL})
local_with = [c for c in local if c in inside and inside[c]]
chosen = [TARGET_CELL]; covered = set(inside[TARGET_CELL])
for c in local_with: covered |= inside[c]
cand = {c: v for c, v in inside.items() if c not in local and c != TARGET_CELL}
while len(chosen) < N_NEW + 1:
    best = max(cand, key=lambda c: (len(cand[c] - covered), c))
    if not cand[best] - covered: break
    chosen.append(best); covered |= cand.pop(best)
rows = []
for c in chosen + local_with:
    r = f213.loc[c]; origin = "new" if c in chosen else "local"
    if origin == "local":   # use the file already on disk
        g = sorted(glob.glob(str(DATA / f"mast/*_{c}_f213_cat.parquet")), key=lambda f: -pathlib.Path(f).stat().st_size)[0]
        n213 = pathlib.Path(g).name; vis = re.search(r"_v\d{5}(\d+)_", n213).group(1)
        g8 = glob.glob(str(DATA / f"mast/*{vis}_{c}_f158_cat.parquet")); n158 = pathlib.Path(g8[0]).name if g8 else ""
    else:
        n213 = r.obs_id + "_cat.parquet"; vis = r.visit
        h = f158[(f158.cell == c)]; hh = h[h.visit == vis]
        h = hh if len(hh) else h.sort_values("t_exptime", ascending=False)
        n158 = (h.obs_id.iloc[0] + "_cat.parquet") if len(h) else ""
    v = poly(r.s_region)
    rows.append(dict(cell=c, origin=origin, f213=n213, f158=n158, exptime_f213=r.t_exptime, n_spicy_in_polygon=len(inside[c]),
                     ra_min=v[:, 0].min(), ra_max=v[:, 0].max(), dec_min=v[:, 1].min(), dec_max=v[:, 1].max(), polygon=r.s_region))
T = pd.DataFrame(rows); T.to_csv(OUT / "tiles.csv", index=False)
print(len(T), "skycells;", (T.origin == "new").sum(), "to fetch;", len(covered), "of", len(s), "SPICY sources inside their polygons")
print(s.iloc[sorted(covered)]["class"].value_counts().to_dict())
if "--fetch" in sys.argv: fetch(T)
