"""Step 7 - figures. Reads only repro/out/*; writes repro/out/figures/*.png.

 fig1_six_filters.png      six calibrated filters, north up / east left, stars A and B marked, filter names explicit
 fig2_boxes_audit.png      every ridge box and every background box on every filter, for each background placement,
                           with the star mask, the spike mask and the traced ridge (pixel axes: x increases EAST)
 fig3_ratio_map.png        F213/F158 ratio map and F213 - (star A ratio) x F158 residual
 fig4_variability.png      VVV Ks light curve, raw and nightly periodograms, spectral window
 fig5_visits.png           60 s visits vs deep stacks, with the per-box comparison
 fig6_gaia_silhouette.png  cloud silhouette cells and Gaia DR3 sources
 fig7_fading.png           Roman minus VVV offsets of isolated comparison stars, band by band, with star A
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, p1
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import median_filter

N = 2 * p1.HALF


def stretch(im, soft=0.02, lo=5, hi=99.5):
    bg = np.nanpercentile(im, lo); s = np.nanpercentile(im, hi) - bg
    return np.arcsinh((im - bg) / (soft * s))


def save(fig, name):
    p1.FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(p1.FIG / name, dpi=130, metadata={"Software": None}); plt.close(fig); print("07: wrote", name)


def main():
    sci, err, meta = p1.load_cutouts(); ph = p1.load("03_photometry.json"); masks = np.load(p1.OUT / "masks.npz")
    A, B = ph["stars"]["A"], ph["stars"]["B"]
    # ---- fig 1 ----
    fig, ax = plt.subplots(1, 6, figsize=(19, 3.7))
    for a, f in zip(ax, p1.FILTERS):                      # explicit filter list: titles cannot drift from the data
        a.imshow(stretch(sci[f], 0.01)[:, ::-1], origin="lower", cmap="gray", vmin=0, vmax=np.arcsinh(100))
        a.set_title(f"{f.upper()}  ({p1.WL[f]:.2f} um)", fontsize=10); a.set_xticks([]); a.set_yticks([])
        for nm, st, col, dx in (("A", A, "#ffb000", 22), ("B", B, "#5dd0ff", -34)):
            x = N - 1 - st["x"]; a.plot(x, st["y"], "o", mfc="none", mec=col, ms=9, mew=1.0); a.text(x + dx, st["y"] - 6, nm, color=col, fontsize=11, weight="bold")
        a.plot([20, 20 + 5 / p1.S], [20, 20], color="k", lw=4); a.plot([20, 20 + 5 / p1.S], [20, 20], color="w", lw=2)
        a.text(20, 40, '5"', color="w", fontsize=9, bbox=dict(facecolor="k", edgecolor="none", alpha=0.75, pad=1.5))
    ax[0].text(0.03, 0.95, "N up, E left", color="w", fontsize=8, transform=ax[0].transAxes, va="top", bbox=dict(facecolor="k", edgecolor="none", alpha=0.75, pad=1.5))
    fig.suptitle("Roman WFI skycell 267m27x35y50, 36 arcsec box. A = SPICY 62599 (near the filament), B = fan-nebula star", fontsize=10)
    fig.tight_layout(); save(fig, "fig1_six_filters.png")
    # ---- fig 2 ----
    names = list(ph["boxes"].keys()); x0, x1, y0, y1 = 295, 435, 295, 435
    path = np.array([p[:2] for p in ph["ridge"]["path"]])
    fig, ax = plt.subplots(len(names), 6, figsize=(21, 3.6 * len(names)))
    for i, nm in enumerate(names):
        for a, f in zip(ax[i], p1.FILTERS):
            sub = sci[f][y0:y1, x0:x1]
            a.imshow(stretch(sub, 0.03, 10, 99), origin="lower", cmap="gray", extent=[x0 - .5, x1 - .5, y0 - .5, y1 - .5], vmin=-0.3, vmax=np.arcsinh(40))
            a.contour(np.arange(N), np.arange(N), masks["star"].astype(float), levels=[0.5], colors="#ff5050", linewidths=0.5)
            a.contour(np.arange(N), np.arange(N), masks["spike"].astype(float), levels=[0.5], colors="#00d0d0", linewidths=0.6)
            a.plot(path[:, 0], path[:, 1], color="yellow", lw=0.6)
            for r in ph["boxes"][nm]:
                a.add_patch(plt.Rectangle((r["x"] - 4.5, r["y"] - 4.5), 8, 8, fill=False, ec="#40ff40" if r["reject"] is None else "#ff9000", lw=0.9, ls="-" if r["reject"] is None else "--"))
                for fl in r["flanks"]:
                    a.add_patch(plt.Rectangle((fl["x"] - 4.5, fl["y"] - 4.5), 8, 8, fill=False, ec="white" if fl["reject"] is None else "#ff40ff", lw=0.7, ls="-" if fl["reject"] is None else "--"))
            for s_, col in ((A, "#ffb000"), (B, "#5dd0ff")): a.plot(s_["x"], s_["y"], "+", color=col, ms=10, mew=1)
            a.set_xlim(x0, x1); a.set_ylim(y0, y1); a.set_title(f"{f.upper()}  background: {nm}", fontsize=9); a.tick_params(labelsize=6)
    fig.suptitle("Green: ridge boxes used. Orange dashed: ridge boxes rejected. White: background boxes used. Magenta dashed: background boxes rejected. "
                 "Red: star mask. Cyan: straight-streak mask. Yellow: traced ridge. + A (orange), B (blue). Pixel axes, x increases EAST.", fontsize=9)
    fig.tight_layout(); save(fig, "fig2_boxes_audit.png")
    # ---- fig 3 ----
    rA = A["ratios"]["6"]["f213_f158"]
    def local_bg(im): return median_filter(np.nan_to_num(im, nan=np.nanmedian(im)), size=61)
    dark = [(r["x"], r["y"]) for r in ph["boxes"][names[0]]]
    b158 = np.nanpercentile(sci["f158"][y0:y1, x0:x1], 10); b213 = np.nanpercentile(sci["f213"][y0:y1, x0:x1], 10)
    e158, e213 = sci["f158"] - b158, sci["f213"] - b213
    sn = ph["control_noise"][names[0]]["f158"]["sd"]
    ratio = np.where(e158 > 3 * sn, e213 / e158, np.nan)
    fig, ax = plt.subplots(1, 3, figsize=(17, 5.6))
    im0 = ax[0].imshow(stretch(sci["f213"][y0:y1, x0:x1], 0.03, 10, 99), origin="lower", cmap="gray", extent=[x0 - .5, x1 - .5, y0 - .5, y1 - .5]); ax[0].set_title("F213")
    im1 = ax[1].imshow(ratio[y0:y1, x0:x1], origin="lower", cmap="viridis", vmin=0, vmax=15, extent=[x0 - .5, x1 - .5, y0 - .5, y1 - .5])
    ax[1].set_title(f"F213 / F158 (each minus the 10th-percentile level of this panel). Display mask based on\nthree times the control-box scatter; pixel colours are illustrative. Star A aperture ratio = {rA:.1f}", fontsize=9); fig.colorbar(im1, ax=ax[1], fraction=0.046)
    res = e213 - rA * e158; v = np.nanpercentile(np.abs(res[y0:y1, x0:x1]), 97)
    im2 = ax[2].imshow(res[y0:y1, x0:x1], origin="lower", cmap="RdBu_r", vmin=-v, vmax=v, extent=[x0 - .5, x1 - .5, y0 - .5, y1 - .5])
    ax[2].set_title(f"F213 - {rA:.1f} x F158  (MJy/sr)", fontsize=9); fig.colorbar(im2, ax=ax[2], fraction=0.046)
    for a in ax:
        a.plot(path[:, 0], path[:, 1], color="w", lw=0.5, alpha=0.7); a.contour(np.arange(N), np.arange(N), masks["spike"].astype(float), levels=[0.5], colors="#00d0d0", linewidths=0.5)
        for s_, nm in ((A, "A"), (B, "B")): a.text(s_["x"] + 8, s_["y"] - 10, nm, color="w", fontsize=10, weight="bold", clip_on=True)   # below-right: B is 7 px from the top edge
        a.set_xlim(x0, x1); a.set_ylim(y0, y1)
    fig.suptitle("Pixel axes, x increases EAST. White line: traced ridge. Cyan: straight-streak mask.", fontsize=9); fig.tight_layout(); save(fig, "fig3_ratio_map.png")
    # ---- fig 4 ----
    v = p1.load("05_variability.json"); z = np.load(p1.OUT / "05_periodograms.npz"); per = 1 / z["freq"]
    fig, ax = plt.subplots(2, 2, figsize=(13, 7.5))
    for row, key, title in ((0, "A", "Star A = SPICY 62599 (VIRAC2 %d)" % p1.VIRAC2_A), (1, "spicy62589", "SPICY 62589 (VIRAC2 %d)" % p1.VIRAC2_62589)):
        a = ax[row, 0]; a.plot(z[key + "_t"], z[key + "_m"], ".", color="0.6", ms=3, label="single Ks measurements"); a.plot(z[key + "_tn"], z[key + "_mn"], "o", color="C3", ms=3.5, label="nightly medians")
        a.invert_yaxis(); a.set_xlabel("MJD"); a.set_ylabel("Ks (mag)"); a.set_title(title, fontsize=10); a.legend(fontsize=8)
        a = ax[row, 1]; a.semilogx(per, z[key + "_p_raw"], color="0.6", lw=0.8, label="all points"); a.semilogx(per, z[key + "_p_n"], color="C3", lw=1.0, label="nightly medians")
        a.semilogx(per, z[key + "_win"] * np.nanmax(z[key + "_p_n"]) / np.nanmax(z[key + "_win"]), color="C0", lw=0.7, ls=":", label="spectral window (scaled)")
        pk2 = sorted(v[key]["nightly"]["peaks"][:2], key=lambda q: q["period_d"])
        for pk, ha, pad in zip(pk2, ("right", "left"), ("{} d ", " {} d")):      # shorter period labelled to the left of its line, longer to the right: no overlap
            a.axvline(pk["period_d"], color="k", lw=0.4, ls="--"); a.text(pk["period_d"], a.get_ylim()[1] * 0.93, pad.format(f"{pk['period_d']:.0f}"), fontsize=8, ha=ha)
        a.axhline(v[key]["nightly"]["fap_shuffle_points"]["max_power_p99"], color="C2", lw=0.6, ls="-."); a.set_xlabel("period (days)"); a.set_ylabel("Lomb-Scargle power"); a.legend(fontsize=7, loc="upper left")
    fig.suptitle("Green dash-dot: 99th percentile of the highest peak when nightly magnitudes are shuffled (white-noise null)", fontsize=9); fig.tight_layout(); save(fig, "fig4_variability.png")
    # ---- fig 5 ----
    vis = p1.load("04_visits.json"); fig, ax = plt.subplots(2, 3, figsize=(13, 8.5))
    for row, f in enumerate(("f184", "f213")):
        lim = stretch(sci[f][y0:y1, x0:x1], 0.03, 10, 99)
        for col, key, lab in ((0, f, "deep stack"), (1, f + "_short", "60 s visit")):
            pr = meta["products"][key]; a = ax[row, col]
            a.imshow(stretch(sci[key][y0:y1, x0:x1], 0.03, 10, 99), origin="lower", cmap="gray", extent=[x0 - .5, x1 - .5, y0 - .5, y1 - .5], vmin=-0.3, vmax=np.arcsinh(40))
            a.set_title(f"{f.upper()} {lab}: {pr['exposure_time']:.0f} s, start {pr['time_first'][11:19]} UT", fontsize=9)
            for r in ph["boxes"][names[0]]:
                if r["reject"] is None: a.add_patch(plt.Rectangle((r["x"] - 4.5, r["y"] - 4.5), 8, 8, fill=False, ec="#40ff40", lw=0.7))
        a = ax[row, 2]; bx = vis["pipeline"][names[0]][f]["boxes"]; d = [b["deep"] for b in bx]; s = [b["short"] for b in bx]
        a.plot(d, s, "o", color="C3"); m = max(max(d), max(s)) * 1.1; a.plot([0, m], [0, m], "k:", lw=0.7); a.set_xlabel("deep-stack excess (MJy/sr)"); a.set_ylabel("60 s visit excess (MJy/sr)")
        a.set_title(f"{f.upper()}: ridge boxes, background {names[0]}", fontsize=9)
    fig.tight_layout(); save(fig, "fig5_visits.png")
    # ---- fig 6 ----
    g = p1.load("06_gaia.json"); sz = np.load(p1.OUT / "06_silhouette.npz"); cells = np.load(p1.OUT / "f158_cells.npz")["median"]
    fig, a = plt.subplots(figsize=(8, 8)); a.imshow(np.log10(np.clip(cells, 0.5, None)), origin="lower", cmap="gray")
    a.contour(sz["dark"].astype(float), levels=[0.5], colors="#5dd0ff", linewidths=0.4); a.contour(sz["on"].astype(float), levels=[0.5], colors="#ffb000", linewidths=1.0)
    a.plot(sz["gx"] - 0.5, sz["gy"] - 0.5, ".", color="#ff6060", ms=3); a.plot(sz["gx"][sz["good"]] - 0.5, sz["gy"][sz["good"]] - 0.5, "o", mfc="none", mec="#40ff40", ms=5, mew=0.6)
    a.plot(*[c for c in g["tile"]["nebula_cell"]], "*", color="w", ms=10)
    r = g["edge_connected"]; a.set_title(f"F158 median in 2.75\" cells (log scale); {r['on_area_arcmin2']:.2f} arcmin2 and {r['on_n']} Gaia sources inside the outline.\n"
                                           "Orange outline: adopted cloud boundary. Green rings: Gaia sources passing the parallax-quality cut.\n"
                                           "Blue: all darkest-12% cells. Red dots: Gaia DR3. White star: nebula. x increases EAST (west tile edge at left).", fontsize=8.5)
    fig.tight_layout(); save(fig, "fig6_gaia_silhouette.png")
    # ---- fig 7 ----
    fd = ph["fading"]; fig, ax = plt.subplots(1, 3, figsize=(15, 4.6))
    for a, (k, lab) in zip(ax, (("j_f129", "F129 vs VVV J"), ("h_f158", "F158 vs VVV H"), ("ks_f213", "F213 vs VVV Ks"))):
        q = fd[k]; cs = q["comparison_stars"]
        a.plot([c["mag_vvv"] for c in cs], [c["delta"] for c in cs], "o", color="0.4", ms=4, label=f"{len(cs)} isolated comparison stars")
        if "zero_point_offset" in q:
            a.text(0.02, q["zero_point_offset"], "calibration zero point", transform=a.get_yaxis_transform(), ha="left", va="bottom", fontsize=7, color="C0")
            a.axhline(q["zero_point_offset"], color="C0", lw=0.8); a.axhspan(q["zero_point_offset"] - q["scatter_mad"], q["zero_point_offset"] + q["scatter_mad"], color="C0", alpha=0.15)
            ttl = f"{lab}: A fainter by {q['fading_mag']:.2f} +- {q['fading_err_mag']:.2f} mag"
        else: ttl = f"{lab}: too few comparison stars"
        a.plot(q["starA_vvv_mean_mag"], q["starA_delta_r10"], "*", color="C3", ms=14, label="star A, 0.55\" aperture"); a.plot(q["starA_vvv_mean_mag"], q["starA_delta_wide_masked"], "*", mfc="none", mec="C3", ms=14, label="star A, 1.65\" aperture, star B masked")
        a.plot(q["starA_vvv_mean_mag"], q["starA_delta_r30"], "x", color="0.55", ms=7, label="same, star B not masked (earlier value)")
        a.set_xlabel("archival VVV mean magnitude"); a.set_ylabel("Roman minus VVV offset (mag)"); a.set_title(ttl, fontsize=9); a.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, frameon=False)
    fig.tight_layout(); save(fig, "fig7_fading.png")

if __name__ == "__main__":
    main()
