"""Has anything new been taken at the filament position? One MAST query per mission; run at most once a day.
Prints JWST and Roman observations whose footprint contains SPICY 62599, with status (planned vs executed)
and lists anything not seen on the previous run (state kept in data/derived/new_data_seen.json).
"Executed" is inferred from the listing (calib_level >= 0 and a positive start time); it is not a verified
scheduling-status field and does not mean that a public, downloadable product exists.
Usage (from the repository root; needs network access and astroquery): python -I tools/check_new_data.py
"""
import json, re, pathlib, time, warnings
import numpy as np
from matplotlib.path import Path
from astropy.coordinates import SkyCoord
import astropy.units as u
from astropy.time import Time
from astroquery.mast import Observations
warnings.simplefilter("ignore")
ROOT = pathlib.Path(__file__).resolve().parents[1]
RA, DEC = 266.50697, -28.59833
SEEN = ROOT / "data/derived/new_data_seen.json"

def contains(s_region):
    if not isinstance(s_region, str): return False
    for poly in re.findall(r"POLYGON\s*(?:ICRS)?\s*([-\d\.\sEe+]+)", s_region):
        v = np.array(poly.split(), float).reshape(-1, 2)
        if Path(v).contains_point((RA, DEC)): return True
    return False

seen = set(json.load(open(SEEN))) if SEEN.exists() else set()
now = {}
for mission in ("JWST", "ROMAN"):
    t = Observations.query_criteria(coordinates=SkyCoord(RA * u.deg, DEC * u.deg), radius=0.03 * u.deg, obs_collection=mission).to_pandas()
    time.sleep(2.5)
    t = t[[contains(s) for s in t.s_region]]
    for r in t.itertuples():
        done = r.calib_level >= 0 and r.t_min == r.t_min and r.t_min > 0
        now[f"{mission}:{r.obs_id}:{'done' if done else 'planned'}"] = dict(mission=mission, obs_id=r.obs_id, program=str(r.proposal_id), filters=r.filters, executed=bool(done),
                                                                            date=Time(r.t_min, format="mjd").iso[:10] if done else None, rights=r.dataRights)
new = {k: v for k, v in now.items() if k not in seen}
ex = [v for v in now.values() if v["executed"]]
print(f"{len(now)} observations cover the position; {len(ex)} executed; {len(new)} new since last run")
for v in sorted(new.values(), key=lambda v: (v["mission"], str(v["date"]))):
    print(" NEW" if seen else "    ", v["mission"], v["program"], v["filters"], "executed " + v["date"] if v["executed"] else "planned", v["rights"], v["obs_id"])
jw = [v for v in ex if v["mission"] == "JWST" and "F212N" in str(v["filters"])]
print("JWST F212N at this position:", "listed as executed -> check that a public product exists, then run the narrow-band test" if jw else "not listed as executed")
SEEN.parent.mkdir(parents=True, exist_ok=True)
json.dump(sorted(now), open(SEEN, "w"), indent=0)
