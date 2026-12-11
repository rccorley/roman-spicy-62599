"""Step 4 - does the filament repeat in the independent 60 s visits (F184, F213)?

Inputs : repro/out/03_photometry.json (ridge boxes, already measured on the short-visit cutouts too),
         repro/out/cutouts.npz, repro/out/02_cutouts.json (exposure provenance)
Output : repro/out/04_visits.json

Two measurements are reported:
 1. pipeline: median local-background excess over the accepted traced ridge boxes, deep stack vs 60 s visit,
    for each background placement, with the per-box differences;
 2. first-version method, as far as it can be recovered: 9 px boxes at the first version's ridge points minus
    the median of seven remote dark boxes (positions from the first analysis script, not in this repository). The paper's "six ridge
    positions" were never recorded, so every six-of-ten contiguous subset is listed instead of one number.
"""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, p1

LEGACY_BG = [(500, 560), (540, 600), (470, 610), (520, 520), (560, 560), (300, 420), (330, 470)]   # the first analysis script, not in this repository


def main():
    sci, err, meta = p1.load_cutouts(); ph = p1.load("03_photometry.json"); out = {"pipeline": {}, "provenance": {}}
    for k in ("f184", "f184_short", "f213", "f213_short"):
        m = meta["products"][k]
        out["provenance"][k] = {q: m[q] for q in ("file", "exposure_time", "time_first", "time_last", "members", "n_nan")}
    from astropy.time import Time
    for f in ("f184", "f213"):
        a, b = meta["products"][f + "_short"], meta["products"][f]
        out["provenance"][f + "_gap"] = dict(
            short_start_to_deep_start_s=float((Time(b["time_first"]) - Time(a["time_first"])).sec),
            short_end_to_deep_start_s=float((Time(b["time_first"]) - Time(a["time_last"])).sec),
            short_start_to_deep_end_s=float((Time(b["time_last"]) - Time(a["time_first"])).sec),
            detectors_short=sorted({s.split("_")[2] for s in a["members"]}), detectors_deep=sorted({s.split("_")[2] for s in b["members"]}))
    for name, rows in ph["boxes"].items():
        ok = [r for r in rows if r["reject"] is None]; res = {"n_boxes": len(ok)}
        for f in ("f184", "f213"):
            d = np.array([r[f] for r in ok]); s = np.array([r[f + "_short"] for r in ok])
            ed = np.array([r[f + "_err"] for r in ok]); es = np.array([r[f + "_short_err"] for r in ok])
            diff = s - d; n = len(ok)
            res[f] = dict(deep_median=float(np.median(d)), short_median=float(np.median(s)),
                          deep_median_err=float(1.2533 * np.median(ed) / np.sqrt(n)), short_median_err=float(1.2533 * np.median(es) / np.sqrt(n)),
                          median_box_difference_short_minus_deep=float(np.median(diff)), rms_box_difference=float(np.sqrt(np.mean(diff ** 2))),
                          expected_rms_from_box_errors=float(np.sqrt(np.mean(ed ** 2 + es ** 2))),
                          chi2_per_box=float(np.mean(diff ** 2 / (ed ** 2 + es ** 2))),
                          short_over_deep_ratio_of_medians=float(np.median(s) / np.median(d)),
                          boxes=[dict(x=r["x"], y=r["y"], deep=r[f], short=r[f + "_short"]) for r in ok])
        out["pipeline"][name] = res
    # first-version method
    pts_file = p1.ROOT / "data/derived/darkcloud_filament_colours.json"; leg = {}
    if pts_file.exists():
        P = [p[:2] for p in json.load(open(pts_file))["points"]]
        def box(im, x, y, lo, hi): return float(np.nanmedian(im[y - lo:y + hi, x - lo:x + hi]))
        for k in ("f184", "f184_short", "f213", "f213_short"):
            im = sci[k]; b = np.array([box(im, x, y, 6, 6) for x, y in LEGACY_BG]); bg = float(np.median(b))
            ex = [box(im, x, y, 4, 5) - bg for x, y in P]
            leg[k] = dict(background=bg, bg_scatter=float(1.4826 * np.median(np.abs(b - bg))), excess_at_ten_points=ex,
                          median_first_nine=float(np.median(ex[:9])), median_all_ten=float(np.median(ex)),
                          median_of_each_run_of_six={f"{i}-{i + 5}": float(np.median(ex[i:i + 6])) for i in range(5)})
        out["first_version_method"] = dict(points=P, note="six positions used by the paper were not recorded; see module docstring", **leg)
    p1.dump(out, "04_visits.json")
    for name, r in out["pipeline"].items():
        print(f"04: {name} n={r['n_boxes']}  F213 short {r['f213']['short_median']:.2f} vs deep {r['f213']['deep_median']:.2f};  F184 short {r['f184']['short_median']:.2f} vs deep {r['f184']['deep_median']:.2f}"
              f"  (chi2/box F213 {r['f213']['chi2_per_box']:.2f}, F184 {r['f184']['chi2_per_box']:.2f})")
    if leg:
        for k, v in leg.items(): print("04: first-version method", k, "runs of six:", {a: round(b, 2) for a, b in v["median_of_each_run_of_six"].items()}, "nine:", round(v["median_first_nine"], 2))
    print("04: timing", {k: v for k, v in out["provenance"].items() if k.endswith("_gap")})

if __name__ == "__main__":
    main()
