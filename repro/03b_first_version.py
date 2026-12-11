"""Step 3b - recompute the FIRST version's Tables 1 and 2, which the paper still prints in Sections 3.2-3.3.

The code that produced data/derived/darkcloud_sed.json and darkcloud_filament_colours.json was never saved.
The recipes below were recovered by matching those files against the pixels (see REPRODUCE.md); they are kept
only so that the printed tables have code behind them. They are NOT the recommended measurement: the "star"
is star B, the backgrounds are 8-14" away, and the tenth ridge point sits on star A.

Inputs : repro/out/cutouts.npz ; positions from the first analysis script, not in this repository and data/derived/darkcloud_filament_colours.json
Output : repro/out/03b_first_version.json
"""
import sys, pathlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, p1

BG = [(500, 560), (540, 600), (470, 610), (520, 520), (560, 560), (300, 420), (330, 470)]     # the first analysis script, not in this repository: seven dark 12 px boxes
MEAS = {"filament": (357, 371), "fan": (392, 440), "second_nebula": (200, 112)}                # the first analysis script, not in this repository: 12 px boxes
STAR_PX, STAR_R = (402, 428), 3            # recovered: mean inside r <= 3 px (0.17") at this integer pixel = star B
PAIRS = (("f158", "f129"), ("f184", "f158"), ("f213", "f158"))


def main():
    sci, _, _ = p1.load_cutouts(); yy, xx = np.mgrid[0:660, 0:660]
    def box(im, x, y, h=6): return float(np.nanmedian(im[y - h:y + h, x - h:x + h]))
    pts_file = p1.ROOT / "data/derived/darkcloud_filament_colours.json"
    P = [p[:2] for p in json.load(open(pts_file))["points"]] if pts_file.exists() else []
    out = {"table1": {}, "values": {}, "ten_points": []}
    ten = {f: [] for f in p1.FILTERS}
    for f in p1.FILTERS:
        im = sci[f]; b = np.array([box(im, x, y) for x, y in BG]); bg = float(np.median(b)); sd = float(1.4826 * np.median(np.abs(b - bg)))
        v = {k: box(im, x, y) - bg for k, (x, y) in MEAS.items()}
        v["star"] = float(np.nanmean(im[np.hypot(xx - STAR_PX[0], yy - STAR_PX[1]) <= STAR_R]) - bg)
        out["values"][f] = dict(background=bg, bg_scatter=sd, **v)
        out["table1"][f] = dict(wavelength_um=p1.WL[f], excess=v["filament"], excess_over_scatter=v["filament"] / sd)
        ten[f] = [float(np.nanmedian(im[y - 4:y + 5, x - 4:x + 5]) - bg) for x, y in P]     # recovered: 9 px boxes
    out["ten_points"] = [dict(x=x, y=y, **{f: ten[f][i] for f in p1.FILTERS}) for i, (x, y) in enumerate(P)]
    out["table2"] = {}
    for a, b in PAIRS:
        k = a + "_" + b
        out["table2"][k] = dict(star=out["values"][a]["star"] / out["values"][b]["star"], fan=out["values"][a]["fan"] / out["values"][b]["fan"],
                                second_nebula=out["values"][a]["second_nebula"] / out["values"][b]["second_nebula"],
                                filament_at_table1_position=out["values"][a]["filament"] / out["values"][b]["filament"])
        if P:
            r = np.array(ten[a]) / np.array(ten[b])
            out["table2"][k].update(filament_median_of_ten=float(np.median(r)), filament_min_of_ten=float(r.min()), filament_max_of_ten=float(r.max()),
                                    filament_median_of_first_nine=float(np.median(r[:9])), filament_min_of_first_nine=float(r[:9].min()), filament_max_of_first_nine=float(r[:9].max()))
    if P:
        out["median_f213_excess_ten"] = float(np.median(ten["f213"])); out["median_f213_excess_first_nine"] = float(np.median(ten["f213"][:9]))
        ys = [p[1] for p in P]; out["ten_points_north_south_span_arcsec"] = float((max(ys) - min(ys)) * p1.S)
    # first version's extinction arithmetic (star B colours)
    k = lambda wl: (2.13 / wl) ** p1.EXT_POWER; t2 = out["table2"]
    if P:
        A213 = 2.5 * np.log10(t2["f213_f158"]["filament_median_of_ten"] / t2["f213_f158"]["star"]) / (k(1.58) - 1)
        out["first_version_screen"] = dict(A213=float(A213), predicted_f158_f129=float(t2["f158_f129"]["star"] * 10 ** (0.4 * A213 * (k(1.29) - k(1.58)))))
    p1.dump(out, "03b_first_version.json")
    print("03b: Table 1", {f: (round(v["excess"], 3), round(v["excess_over_scatter"], 1)) for f, v in out["table1"].items()})
    print("03b: Table 2", {k: {a: round(b, 2) for a, b in v.items()} for k, v in out["table2"].items()})

if __name__ == "__main__":
    main()
