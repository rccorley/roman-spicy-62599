"""Step 2 - VIRAC2 (VVV 2010-2018) sources for the chosen skycells, from the ESO catalogue TAP service.

NOT part of repro/run_all.py. Needs the network; was run once, on 2026-12-09.

One ADQL query per batch of skycells (boxes OR-ed together), Ks mean < KS_MAX, a few columns only: 8 queries for
the 87 skycells of fading/out/tiles.csv, about 320 MB of CSV in all (1.18 million rows).
Cached as <data>/fading_virac2_batchNN.csv ; never re-fetched; 3 s between queries.

Usage: python -I fading/02_fetch_virac.py [BATCH_NUMBER] [--data DIR]     (default DIR: data/raw in the repository)
"""
import sys, time, pathlib, urllib.request, urllib.parse
import pandas as pd
ROOT = pathlib.Path(__file__).resolve().parents[1]
args = sys.argv[1:]
DATA = ROOT / "data/raw"
if "--data" in args: i = args.index("--data"); DATA = pathlib.Path(args[i + 1]).resolve(); del args[i:i + 2]
TAP = "https://archive.eso.org/tap_cat/sync"
KS_MAX = 17.0
PER_BATCH = 11
MAXREC = 3000000
COLS = ("sourceid,ra,de,pmra,pmde,duplicate,uwe,phot_j_mean_mag,phot_j_std_mag,phot_j_n_epochs,phot_h_mean_mag,phot_h_std_mag,phot_h_n_epochs,"
        "phot_ks_mean_mag,phot_ks_std_mag,phot_ks_n_epochs,ks_n_obs,ks_n_det,ks_n_amb,ks_p0,ks_p1,ks_p5,ks_p50,ks_p95,ks_p99,ks_p100,ks_mad")

T = pd.read_csv(ROOT / "fading/out/tiles.csv")
only = int(args[0]) if args else None
for b in range(0, len(T), PER_BATCH):
    k = b // PER_BATCH
    if only is not None and k != only: continue
    out = DATA / f"fading_virac2_batch{k:02d}.csv"
    if out.exists(): print("cached", out.name); continue
    out.parent.mkdir(parents=True, exist_ok=True)
    boxes = " OR ".join(f"(ra BETWEEN {r.ra_min:.5f} AND {r.ra_max:.5f} AND de BETWEEN {r.dec_min:.5f} AND {r.dec_max:.5f})" for r in T.iloc[b:b + PER_BATCH].itertuples())
    q = f"SELECT {COLS} FROM safcat.VVVX_VIRAC_V2_SOURCES WHERE phot_ks_mean_mag < {KS_MAX} AND ({boxes})"
    data = urllib.parse.urlencode(dict(REQUEST="doQuery", LANG="ADQL", FORMAT="csv", MAXREC=MAXREC, QUERY=q)).encode()
    t0 = time.time()
    try:
        with urllib.request.urlopen(urllib.request.Request(TAP, data=data, headers={"User-Agent": "research-script"}), timeout=900) as r, open(out.with_suffix(".part"), "wb") as f:
            while (c := r.read(1 << 20)): f.write(c)
    except Exception as e:
        print("batch", k, "FAILED", repr(e)); time.sleep(3); continue
    head = open(out.with_suffix(".part")).readline()
    if not head.startswith("sourceid"):
        print("batch", k, "unexpected reply:", open(out.with_suffix(".part")).read(600)); continue
    out.with_suffix(".part").rename(out)
    n = sum(1 for _ in open(out)) - 1
    print("batch", k, n, "rows", f"{time.time() - t0:.0f}s", "TRUNCATED?" if n >= MAXREC else "")
    time.sleep(3)
