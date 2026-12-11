"""Step 4 - validation, statistics, lists, figure. Reads fading/out/stars.parquet; writes results.json, top lists, figure.

NOT part of repro/run_all.py. No network. Needs pyarrow in addition to requirements.txt.

delta_Ks = (Roman F213 magnitude on the VVV scale) - (VVV 2010-2018 mean Ks). Positive = fainter in Oct 2026.

Usage: python -I fading/04_analyze.py [--data DIR]     (default DIR: data/raw in the repository)
"""
import sys, json, pathlib, glob
import numpy as np, pandas as pd
from scipy.spatial import cKDTree
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = pathlib.Path(__file__).resolve().parents[1]; OUT = ROOT / "fading/out"
DATA = pathlib.Path(sys.argv[sys.argv.index("--data") + 1]).resolve() if "--data" in sys.argv else ROOT / "data/raw"
STAR_A = 62599; VIRAC_A = 13497304013962
IMAGE_ROUTE = dict(ks=1.57, h=2.45, j=3.1)       # from repro/03_photometry.py (image cutouts, 0.55" aperture); used only as a label and a dotted line
N_CTRL = 20; CTRL_DMAG = 0.25; SEED = 1
KS_RANGE = (11.5, 16.0)                           # magnitude range of the statistics (fixed from the field-star floor table)
CLASSES = ["ClassI", "FS", "ClassII", "ClassIII", "uncertain"]

def wilson(k, n, z=1.96):
    if n == 0: return [None, None]
    p = k / n; d = 1 + z * z / n; c = (p + z * z / (2 * n)) / d; h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [float(max(0, c - h)), float(min(1, c + h))]
def mad(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return float(1.4826 * np.median(np.abs(x - np.median(x)))) if len(x) else np.nan
def frac(d, n=None):
    d = np.asarray(d, float); d = d[np.isfinite(d)]; n = len(d); o = dict(n=int(n))
    for name, k in (("fade_gt_1.0", (d > 1.0).sum()), ("fade_gt_1.5", (d > 1.5).sum()), ("brighten_gt_1.0", (d < -1.0).sum()), ("brighten_gt_1.5", (d < -1.5).sum()),
                    ("abs_gt_0.5", (np.abs(d) > 0.5).sum()), ("abs_gt_1.0", (np.abs(d) > 1.0).sum()), ("abs_gt_1.5", (np.abs(d) > 1.5).sum())):
        o[name] = dict(k=int(k), frac=float(k / n) if n else None, ci95=wilson(int(k), n))
    if n: o.update(median=float(np.median(d)), scatter_mad=mad(d), p16=float(np.percentile(d, 16)), p84=float(np.percentile(d, 84)))
    return o

A = pd.read_parquet(OUT / "stars.parquet"); T = pd.read_csv(OUT / "tiles.csv"); S = pd.read_csv(DATA / "archive/spicy_mosaic.csv")
R = {}
inr = A.phot_ks_mean_mag.between(*KS_RANGE)
A["matched"] = A.k_sep.notna() & np.isfinite(A.dks)
field = A.spicy < 0; sp = A.spicy >= 0

# ---- 1. samples ----------------------------------------------------------------------------------------
from matplotlib.path import Path
c0 = np.cos(np.radians(-29.0)); pts = np.c_[S.ra * c0, S.dec]; ins = np.zeros(len(S), bool)
for r in T.itertuples():
    if not (DATA / "mast" / r.f213).exists(): continue
    v = np.array(r.polygon.split()[1:], float).reshape(-1, 2); ins |= Path(np.c_[v[:, 0] * c0, v[:, 1]]).contains_points(pts)
S["in_tiles"] = ins
samp = {}
for c in CLASSES + ["all"]:
    kS = ins & ((S["class"] == c) if c != "all" else True); ids = set(S.spicy[kS])
    a = A[A.spicy.isin(ids)]
    samp[c] = dict(in_footprint_catalogue=int(((S["class"] == c) if c != "all" else np.ones(len(S), bool)).sum()), in_chosen_skycells=int(kS.sum()),
                   with_virac2_ks_lt_16p5_within_1as=int(len(a)), roman_coverage=int((a.k_n_roman_10as > 0).sum()), roman_f213_match=int(a.matched.sum()),
                   in_ks_range_matched=int((a.matched & a.phot_ks_mean_mag.between(*KS_RANGE)).sum()),
                   clean_in_ks_range=int((a.matched & a.k_clean & a.phot_ks_mean_mag.between(*KS_RANGE)).sum()),
                   clean_with_H=int((a.matched & a.k_clean & a.h_clean & np.isfinite(a.dh) & a.phot_ks_mean_mag.between(*KS_RANGE)).sum()))
R["samples"] = samp; R["n_skycells"] = int(A.cell.nunique()); R["ks_range"] = KS_RANGE
print(pd.DataFrame(samp).T.to_string())

# ---- 2. noise floor from ordinary field stars -------------------------------------------------------------
floor = []
for lo in np.arange(10.0, 16.5, 0.5):
    k = field & A.matched & (A.phot_ks_mean_mag >= lo) & (A.phot_ks_mean_mag < lo + 0.5)
    kc = k & A.k_clean
    if kc.sum() < 20: continue
    d = A.dks[kc].values; dp = A.dks_psf[kc].values; da = A.dks[k].values
    kh = kc & A.h_clean & np.isfinite(A.dh)
    floor.append(dict(ks_lo=float(lo), n_clean=int(kc.sum()), median=float(np.median(d)), scatter_mad=mad(d), half_width_16_84=float((np.percentile(d, 84) - np.percentile(d, 16)) / 2),
                      frac_abs_gt_0p5=float((np.abs(d) > 0.5).mean()), frac_abs_gt_1=float((np.abs(d) > 1).mean()), frac_abs_gt_1p5=float((np.abs(d) > 1.5).mean()),
                      scatter_mad_psf_flux=mad(dp), n_all_matched=int(k.sum()), scatter_mad_all_matched=mad(da), frac_abs_gt_1_all_matched=float((np.abs(da) > 1).mean()),
                      roman_match_rate_all_virac2_stars=float(k.sum() / max(1, (field & (A.k_n_roman_10as > 0) & (A.phot_ks_mean_mag >= lo) & (A.phot_ks_mean_mag < lo + 0.5)).sum())),
                      n_H=int(kh.sum()), scatter_mad_H=mad(A.dh[kh]) if kh.sum() > 20 else None))
R["noise_floor_field"] = floor
# what the Roman is_extended flag does to field stars (all other clean criteria met): the reason it is part of "clean"
A["k_clean_but_extended"] = (A.k_sep.notna() & (A.k_warning_flags == 0) & (A.k_image_flags == 0) & (A.k_psf_flags == 0) & (A.k_contam < 0.10) & (A.v_contam < 0.10)
                             & (A.k_edge > 60) & (A.phot_ks_n_epochs >= 20) & (A.duplicate == 0) & (A.k_is_extended == 1))
ke = field & A.matched & inr & A.k_clean_but_extended; kn = field & A.matched & inr & A.k_clean
R["extended_flag_field"] = dict(n_flagged=int(ke.sum()), n_unflagged=int(kn.sum()), frac_fade_gt_1_flagged=float((A.dks[ke] > 1).mean()), frac_fade_gt_1_unflagged=float((A.dks[kn] > 1).mean()),
                                frac_brighten_gt_1_flagged=float((A.dks[ke] < -1).mean()), frac_brighten_gt_1_unflagged=float((A.dks[kn] < -1).mean()),
                                median_fwhm_arcsec_flagged=float(A.k_fwhm[ke].median()), median_fwhm_arcsec_unflagged=float(A.k_fwhm[kn].median()))
ks_ = sp & A.matched & inr
R["extended_flag_spicy"] = {c: dict(n_otherwise_clean=int((ks_ & (A.k_clean | A.k_clean_but_extended) & (A.spicy_class == c)).sum()), n_flagged_extended=int((ks_ & A.k_clean_but_extended & (A.spicy_class == c)).sum())) for c in CLASSES}
print(pd.DataFrame(floor).round(3).to_string())
fl = pd.DataFrame(floor)
k1315 = field & A.matched & A.k_clean & A.phot_ks_mean_mag.between(13, 15)
R["floor_ks_13_15"] = dict(n=int(k1315.sum()), scatter_mad=mad(A.dks[k1315]), std=float(A.dks[k1315].std()), frac_abs_gt_1=float((A.dks[k1315].abs() > 1).mean()))
A["floor"] = np.interp(A.phot_ks_mean_mag, fl.ks_lo + 0.25, fl.scatter_mad)
by_cell = A[k1315].groupby("cell").dks.agg(mad).describe()
R["floor_ks_13_15_by_skycell"] = {k: float(v) for k, v in by_cell.items()}

# ---- 3. SPICY 62599 from the catalogue route --------------------------------------------------------------
a = A[A.sourceid == VIRAC_A]
va = {}
if len(a):
    a = a.iloc[0]
    va = dict(found=True, spicy_id_assigned=int(a.spicy), cell=a.cell, ks_vvv=float(a.phot_ks_mean_mag), h_vvv=float(a.phot_h_mean_mag), j_vvv=float(a.phot_j_mean_mag),
              delta_ks=float(a.dks), delta_ks_no_colour_term=float(a.dks_nocolour), delta_ks_psf_flux=float(a.dks_psf), delta_h=float(a.dh), delta_h_no_colour_term=float(a.dh_nocolour), delta_h_psf_flux=float(a.dh_psf),
              k_clean=bool(a.k_clean), h_clean=bool(a.h_clean), k_contam=float(a.k_contam), v_contam=float(a.v_contam), k_sep=float(a.k_sep), local_floor=float(a.floor),
              vvv_ks_std=float(a.phot_ks_std_mag), vvv_ks_min=float(a.ks_p0), vvv_ks_max=float(a.ks_p100), vvv_ks_n_epochs=int(a.phot_ks_n_epochs), ks_roman_equiv=float(a.ks_roman), image_route=IMAGE_ROUTE)
    # J band: F129 catalogue exists for this skycell; zero point + linear magnitude trend from clean field stars of the same skycell
    f = glob.glob(str(DATA / f"mast/*_{a.cell}_f129_cat.parquet"))
    if f:
        d = pd.read_parquet(f[0]); d["rra"] = d.ra_centroid_win.fillna(d.ra); d["rdec"] = d.dec_centroid_win.fillna(d.dec); d = d[np.isfinite(d.rra)]
        V = A[(A.cell == a.cell) & np.isfinite(A.phot_j_mean_mag)].copy()
        t = cKDTree(np.c_[d.rra * c0, d.rdec] * 3600); dd, j = t.query(np.c_[V.k_rra.fillna(V.ra) * c0, V.k_rdec.fillna(V.de)] * 3600)
        with np.errstate(all="ignore"): V["dj_raw"] = -2.5 * np.log10(d.aper04_flux.values[j] * 1e-9 / 1594.0) - V.phot_j_mean_mag
        V.loc[(dd > 0.3) | (d.warning_flags.values[j] != 0), "dj_raw"] = np.nan
        cal = V.k_clean & (V.spicy < 0) & np.isfinite(V.dj_raw) & (V.phot_j_n_epochs >= 2) & (np.abs(V.phot_j_mean_mag - a.phot_j_mean_mag) < 2.5)
        x, y = V.phot_j_mean_mag[cal].values, V.dj_raw[cal].values
        zp = np.median(y); cf = np.polyfit(x, y, 1) if len(x) >= 8 else [0, zp]
        me = V.dj_raw[V.sourceid == VIRAC_A].iloc[0]
        va.update(delta_j=float(me - zp), delta_j_with_magnitude_trend=float(me - np.polyval(cf, a.phot_j_mean_mag)), j_n_comparison=int(cal.sum()), j_scatter_mad=mad(y - zp))
else:
    va = dict(found=False)
R["spicy_62599"] = va
print(json.dumps(va, indent=1))

# ---- 4. class statistics and matched control ----------------------------------------------------------------
rng = np.random.default_rng(SEED)
def control(sel, clean_only):
    """N_CTRL field stars per SPICY star: same skycell, VVV Ks within CTRL_DMAG, same quality cut; drawn without replacement."""
    pool = A[field & A.matched & inr & (A.k_clean if clean_only else True)]
    groups = {c: g for c, g in pool.groupby("cell")}; out = []; short = 0
    for r in A[sel].itertuples():
        g = groups.get(r.cell)
        if g is None: short += 1; continue
        cand = g.index[np.abs(g.phot_ks_mean_mag.values - r.phot_ks_mean_mag) < CTRL_DMAG]
        if len(cand) < N_CTRL: short += 1
        out.extend(rng.choice(cand, min(N_CTRL, len(cand)), replace=False))
    return A.loc[out], short
stats = {}
for tag, clean_only in (("clean", True), ("all_matched", False)):
    base = sp & A.matched & inr & (A.k_clean if clean_only else True)
    st = {}
    for c in CLASSES + ["all_spicy"]:
        k = base & ((A.spicy_class == c) if c != "all_spicy" else True)
        st[c] = frac(A.dks[k])
        ctrl, short = control(k, clean_only)
        st[c + "_control"] = frac(ctrl.dks); st[c + "_control"]["spicy_stars_with_fewer_than_20_controls"] = int(short)
        if c in ("ClassI", "all_spicy") and va.get("found"):
            st[c + "_excluding_62599"] = frac(A.dks[k & (A.sourceid != VIRAC_A)])
            d = A.dks[k & (A.sourceid != VIRAC_A)].values; me = va["delta_ks"]
            st[c]["spicy_62599_percentile"] = dict(n_others=int(len(d)), n_fading_at_least_as_much=int((d >= me).sum()), n_abs_change_at_least_as_much=int((np.abs(d) >= abs(me)).sum()),
                                                   percentile_of_delta=float(100 * (d < me).mean()), percentile_of_abs_delta=float(100 * (np.abs(d) < abs(me)).mean()),
                                                   control_frac_fading_at_least_as_much=float((ctrl.dks >= me).mean()), control_n=int(len(ctrl)))
    stats[tag] = st
R["stats"] = stats
for tag in stats:
    print(tag); print(pd.DataFrame({c: {k: (f"{v['k']}/{s['n']} = {100 * v['frac']:.1f}% [{100 * v['ci95'][0]:.1f}-{100 * v['ci95'][1]:.1f}]" if isinstance(v, dict) and "k" in v and s["n"] else v)
                                        for k, v in s.items() if k.startswith(("fade", "bright", "abs", "n", "scatter"))} for c, s in stats[tag].items()}).T.to_string())

# ---- 5. colour behaviour and past VVV range ------------------------------------------------------------------
base = sp & A.matched & inr & A.k_clean
col = {}
for name, k in (("spicy_faders_gt_1.0", base & (A.dks > 1.0)), ("spicy_faders_gt_0.5", base & (A.dks > 0.5)),
                ("field_faders_gt_1.0", field & A.matched & inr & A.k_clean & (A.dks > 1.0)), ("field_faders_gt_0.5", field & A.matched & inr & A.k_clean & (A.dks > 0.5))):
    kk = k & A.h_clean & np.isfinite(A.dh) & (A.sourceid != VIRAC_A); x = (A.dh - A.dks)[kk]
    col[name] = dict(n_faders=int(k.sum()), n_with_H=int(kk.sum()), n_H_fade_larger_than_Ks_fade=int((x > 0).sum()), n_H_fade_larger_by_gt_0p3=int((x > 0.3).sum()),
                     n_H_fade_larger_by_gt_0p5=int((x > 0.5).sum()), median_dH_minus_dKs=float(x.median()) if len(x) else None)
if va.get("found"): col["spicy_62599_dH_minus_dKs"] = va["delta_h"] - va["delta_ks"]
R["colour"] = col
rngs = {}
def past(k):
    a_ = A[k]; n = len(a_)
    fa = a_.ks_roman > a_.ks_p100; br = a_.ks_roman < a_.ks_p0
    fa3 = a_.ks_roman > a_.ks_p100 + 3 * a_.floor; br3 = a_.ks_roman < a_.ks_p0 - 3 * a_.floor
    sig = np.hypot(a_.phot_ks_std_mag, a_.floor); z = a_.dks / sig
    return dict(n=int(n), fainter_than_faintest_vvv_epoch=dict(k=int(fa.sum()), frac=float(fa.mean()), ci95=wilson(int(fa.sum()), n)),
                brighter_than_brightest_vvv_epoch=dict(k=int(br.sum()), frac=float(br.mean()), ci95=wilson(int(br.sum()), n)),
                fainter_than_faintest_by_3x_floor=dict(k=int(fa3.sum()), frac=float(fa3.mean()), ci95=wilson(int(fa3.sum()), n)),
                brighter_than_brightest_by_3x_floor=dict(k=int(br3.sum()), frac=float(br3.mean()), ci95=wilson(int(br3.sum()), n)),
                abs_delta_gt_5x_quadsum_of_vvv_std_and_floor=dict(k=int((np.abs(z) > 5).sum()), frac=float((np.abs(z) > 5).mean()), ci95=wilson(int((np.abs(z) > 5).sum()), n)),
                median_vvv_std=float(a_.phot_ks_std_mag.median()), median_vvv_range=float((a_.ks_p100 - a_.ks_p0).median()))
for c in CLASSES + ["all_spicy"]:
    k = base & ((A.spicy_class == c) if c != "all_spicy" else True); rngs[c] = past(k)
ctrl, _ = control(base, True); rngs["all_spicy_control"] = past(A.index.isin(ctrl.index) & True)
if va.get("found"):
    a = A[A.sourceid == VIRAC_A].iloc[0]
    rngs["spicy_62599"] = dict(ks_roman_equiv=float(a.ks_roman), vvv_faintest_epoch=float(a.ks_p100), mag_beyond_faintest=float(a.ks_roman - a.ks_p100),
                               in_units_of_floor=float((a.ks_roman - a.ks_p100) / a.floor), delta_over_vvv_std=float(a.dks / a.phot_ks_std_mag))
    d_ = A[base & (A.sourceid != VIRAC_A)]; ex = (d_.ks_roman - d_.ks_p100)
    rngs["spicy_62599"]["n_spicy_further_beyond_faintest_vvv_epoch"] = int((ex >= rngs["spicy_62599"]["mag_beyond_faintest"]).sum()); rngs["spicy_62599"]["n_spicy_compared"] = int(len(d_))
R["past_range"] = rngs

# ---- 6. top lists ------------------------------------------------------------------------------------------
def marks(r):
    m = []
    if r.k_contam >= 0.10 or r.v_contam >= 0.10 or r.v_nn < 1.0: m.append("blend")
    if r.phot_ks_mean_mag < 12.0: m.append("bright/saturation?")
    if r.k_warning_flags != 0 or r.k_image_flags != 0 or r.k_psf_flags != 0: m.append("flag")
    if r.k_edge < 60: m.append("edge")
    if r.k_is_extended == 1: m.append("extended")
    if r.phot_ks_n_epochs < 20: m.append("few VVV epochs")
    if r.k_sep > 0.15: m.append("offset>0.15\"")
    if r.duplicate != 0: m.append("VIRAC2 duplicate")
    if r.spicy_sep > 0.6: m.append("SPICY-VVV sep>0.6\"")
    if np.isfinite(r.dks_psf) and abs(r.dks_psf - r.dks) > 0.4: m.append("aperture/PSF disagree")
    return "; ".join(m) if m else "none found"
allsp = A[sp & A.matched & inr].copy(); allsp["artefact_marks"] = [marks(r) for r in allsp.itertuples()]
cols = ["spicy", "spicy_class", "ra", "de", "phot_ks_mean_mag", "phot_ks_std_mag", "ks_p0", "ks_p100", "phot_ks_n_epochs", "dks", "dks_psf", "dh", "hk", "k_clean", "h_clean",
        "k_warning_flags", "k_psf_flags", "k_nn_distance", "v_nn", "k_contam", "v_contam", "k_sep", "k_edge", "cell", "sourceid", "artefact_marks"]
top_f = allsp.sort_values("dks", ascending=False).head(15)[cols]; top_b = allsp.sort_values("dks").head(15)[cols]
top_f.to_csv(OUT / "top15_faders.csv", index=False); top_b.to_csv(OUT / "top15_brighteners.csv", index=False)
allsp[cols].sort_values("dks", ascending=False).to_csv(OUT / "spicy_deltas.csv", index=False)
cl = allsp[allsp.k_clean].sort_values("dks", ascending=False)
cl.head(15)[cols].to_csv(OUT / "top15_faders_clean.csv", index=False); cl.tail(15)[::-1][cols].to_csv(OUT / "top15_brighteners_clean.csv", index=False)
def md(t):
    L = ["| SPICY | class | RA | Dec | VVV Ks | VVV Ks range (min-max) | delta Ks | delta Ks (PSF flux) | delta H | Roman flags | nearest Roman / VVV neighbour (arcsec) | clean | marks |", "|" + "---|" * 13]
    for r in t.itertuples():
        dh = f"{r.dh:+.2f}{'' if r.h_clean else ' (not clean)'}" if np.isfinite(r.dh) else "no H"
        L.append(f"| {r.spicy} | {r.spicy_class} | {r.ra:.5f} | {r.de:.5f} | {r.phot_ks_mean_mag:.2f} | {r.ks_p0:.2f}-{r.ks_p100:.2f} | {r.dks:+.2f} | {r.dks_psf:+.2f} | {dh} | {int(r.k_warning_flags)}/{int(r.k_psf_flags)} | {r.k_nn_distance:.2f} / {r.v_nn:.2f} | {'yes' if r.k_clean else 'no'} | {r.artefact_marks} |")
    return "\n".join(L)
open(OUT / "top_tables.md", "w").write("# Largest changes among matched SPICY stars: unvetted leads, not findings\n\n"
    "Written by `fading/04_analyze.py`. Each row is one catalogue measurement at one Roman epoch. No image was inspected for any star here except SPICY 62599.\n\n"
    "## Top 15 faders, clean sample\n\n" + md(cl.head(15)) + "\n\n## Top 15 brighteners, clean sample\n\n" + md(cl.tail(15)[::-1])
    + "\n\n## Top 15 faders, every matched SPICY star (mostly artefacts)\n\n" + md(top_f) + "\n\n## Top 15 brighteners, every matched SPICY star\n\n" + md(top_b) + "\n")
pd.set_option("display.width", 300); pd.set_option("display.max_columns", 40)
show = ["spicy", "spicy_class", "ra", "de", "phot_ks_mean_mag", "dks", "dks_psf", "dh", "k_nn_distance", "v_nn", "k_clean", "artefact_marks"]
print(top_f[show].round(3).to_string()); print(top_b[show].round(3).to_string())
R["top_lists"] = dict(n_faders_top15_with_no_artefact_mark=int((top_f.artefact_marks == "none found").sum()), n_brighteners_top15_with_no_artefact_mark=int((top_b.artefact_marks == "none found").sum()))
# SPICY stars with VVV photometry and Roman coverage but no Roman catalogue source within 0.3": cannot be measured here
un = A[sp & inr & ~A.matched & (A.k_n_roman_10as > 0)]
R["unmatched_spicy"] = dict(n=int(len(un)), by_class=un.spicy_class.value_counts().to_dict(),
                            field_unmatched_fraction=float((field & inr & ~A.matched & (A.k_n_roman_10as > 0)).sum() / (field & inr & (A.k_n_roman_10as > 0)).sum()),
                            spicy_unmatched_fraction=float(len(un) / (sp & inr & (A.k_n_roman_10as > 0)).sum()))
json.dump(R, open(OUT / "results.json", "w"), indent=1, default=float)

# ---- 7. figure -----------------------------------------------------------------------------------------------
st = stats["clean"]; base = sp & A.matched & inr & A.k_clean
ctrl, _ = control(base, True)
series = [("Field stars (matched control draws)", ctrl.dks.values, "#555555", "--"), ("SPICY Class I (incl. 62599)", A.dks[base & (A.spicy_class == "ClassI")].values, "#D55E00", "-"),
          ("SPICY flat-spectrum", A.dks[base & (A.spicy_class == "FS")].values, "#E69F00", "-"), ("SPICY Class II", A.dks[base & (A.spicy_class == "ClassII")].values, "#0072B2", "-"),
          ("SPICY uncertain", A.dks[base & (A.spicy_class == "uncertain")].values, "#009E73", "-")]
fig, ax = plt.subplots(1, 2, figsize=(12.5, 5.2))
bins = np.arange(-3, 3.01, 0.2)
for name, d, colr, ls in series:
    d = d[np.isfinite(d)]
    ax[0].hist(np.clip(d, -2.99, 2.99), bins=bins, histtype="step", density=True, color=colr, ls=ls, lw=1.6, label=f"{name} (n={len(d)})")
    x = np.sort(np.abs(d)); ax[1].step(x, 1 - np.arange(len(x)) / len(x), where="post", color=colr, ls=ls, lw=1.6, label=name)
ax[0].set_yscale("log"); ax[0].set_xlabel("delta Ks = Roman F213 (on VVV scale) - VVV 2010-2018 mean  [mag]\npositive = fainter in Oct 2026"); ax[0].set_ylabel("stars per mag (normalised)")
ax[1].set_yscale("log"); ax[1].set_xlim(0, 3); ax[1].set_ylim(3e-4, 1.2); ax[1].set_xlabel("|delta Ks|  [mag]  (size of change, fading or brightening)"); ax[1].set_ylabel("fraction of stars that changed by more than this")
if va.get("found"):
    for a_, v in ((ax[0], va["delta_ks"]), (ax[1], abs(va["delta_ks"]))):
        a_.axvline(v, color="k", lw=1.2); a_.text(v, 0.97, f" SPICY 62599\n {va['delta_ks']:+.2f} (catalogue)", transform=a_.get_xaxis_transform(), va="top", ha="left", fontsize=9)
    ax[0].axvline(IMAGE_ROUTE["ks"], color="k", lw=0.8, ls=":"); ax[0].text(IMAGE_ROUTE["ks"], 0.80, f"image route \n{IMAGE_ROUTE['ks']:+.2f} (dotted) ", transform=ax[0].get_xaxis_transform(), va="top", ha="right", fontsize=8)
for v in (1.0, 1.5): ax[1].axvline(v, color="0.8", lw=0.8, zorder=0)
h_, l_ = ax[0].get_legend_handles_labels(); fig.legend(h_, l_, fontsize=9, loc="lower center", ncol=5, frameon=False); ax[0].set_title("Distribution of the change, by catalogue class", fontsize=11); ax[1].set_title("How often a change this large occurs (either direction)", fontsize=11)
fig.suptitle(f"Roman (Oct 2026) minus VVV (2010-2018) in Ks: SPICY young-star candidates vs field stars; VVV Ks {KS_RANGE[0]}-{KS_RANGE[1]}, isolated and unflagged, {A.cell.nunique()} skycells", fontsize=10.5)
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig(OUT / "fading_comparison.png", dpi=160, metadata={"Software": None})
print("wrote fading/out/fading_comparison.png")
