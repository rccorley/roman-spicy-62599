"""Step 3 - match Roman catalogue sources to VIRAC2, calibrate Roman onto the VVV scale, compute delta per star.

NOT part of repro/run_all.py. Reads the downloads of steps 1 and 2 (no network). Needs pyarrow in addition to
requirements.txt.

delta = (Roman magnitude put on the VVV scale with field stars) - (VVV 2010-2018 mean magnitude).  Positive = fainter in Roman.
Bands: Ks <- F213, H <- F158 (J <- F129 only exists for two skycells and is handled in 04 for SPICY 62599).

Choices (all fixed here, none adjusted after looking at the SPICY results):
 * Roman flux = aper04_flux (0.4" radius aperture; closest to the 0.55" aperture of repro/03_photometry.py).
   psf_flux is carried along as a cross-check.
 * Roman position = windowed centroid; VIRAC2 positions moved from 2014.0 to the Roman epoch with VIRAC2 proper motions;
   a per-skycell median shift is removed; match = nearest Roman source within MATCH_R.
 * "clean" (same rule for SPICY and field stars): Roman match, finite flux, all Roman flags 0, not flagged is_extended by the
   Roman pipeline, neighbours within 1.0" add < 10% (Roman and VIRAC2), > 60 px from the catalogue edge, >= 20 VVV Ks epochs,
   not a VIRAC2 duplicate.  The is_extended cut was added after the first field-star look: 22% of otherwise clean field stars
   carry that flag (median FWHM 0.56" in the reported Ks 11.5-16 sample, against 0.37" unflagged: results.json,
   extended_flag_field; an earlier note here said 1.4") and they alone produce a one-sided tail of false
   "faders" (37% at Ks 11.5-12, 0.5% at Ks 15.5-16); unflagged field stars show 0.1% at every magnitude.
 * Calibration stars = non-SPICY, clean, Ks 12-15.5.
   model = skycell zero point + global trend with magnitude (0.5 mag bins) + per-skycell linear colour (H-Ks) term.
Output: fading/out/stars.parquet (one row per VIRAC2 star with Ks < 16.5; 360 MB, not committed), fading/out/calib.json

Usage: python -I fading/03_build.py [--data DIR]     (default DIR: data/raw in the repository)
"""
import sys, json, pathlib, glob
import numpy as np, pandas as pd
import pyarrow.parquet as pq
from astropy.time import Time
from scipy.spatial import cKDTree
ROOT = pathlib.Path(__file__).resolve().parents[1]; OUT = ROOT / "fading/out"
DATA = pathlib.Path(sys.argv[sys.argv.index("--data") + 1]).resolve() if "--data" in sys.argv else ROOT / "data/raw"
ZP_JY = dict(ks=666.7, h=1024.0, j=1594.0)       # 2MASS/VISTA Vega zero points (repro/p1.py uses 667.0 for Ks; the difference is absorbed by the zero point)
MATCH_R = 0.30        # arcsec
KS_KEEP = 16.5
ISO_R = 1.0           # arcsec: VVV seeing-sized radius inside which a neighbour could have been merged into the VVV source
CONTAM_MAX = 0.10     # neighbours' Roman flux within ISO_R, as a fraction of the star's VVV-predicted flux
EDGE_PX = 60
MIN_EPOCHS = 20
RCOLS = ["ra", "dec", "ra_centroid_win", "dec_centroid_win", "x_centroid_win", "y_centroid_win", "aper04_flux", "aper04_flux_err", "psf_flux", "psf_flux_err",
         "segment_flux", "nn_distance", "warning_flags", "image_flags", "psf_flags", "is_extended", "sharpness", "fwhm"]

def load(name):
    f = DATA / "mast" / name
    d = pd.read_parquet(f, columns=RCOLS)
    ep = Time(pq.read_schema(f).metadata[b"roman.meta.coadd_info.time_mean"].decode()).jyear
    d["rra"] = d.ra_centroid_win.fillna(d.ra); d["rdec"] = d.dec_centroid_win.fillna(d.dec)
    return d[np.isfinite(d.rra) & np.isfinite(d.rdec)].reset_index(drop=True), ep

def xy(ra, dec, ra0, dec0):
    return np.c_[(np.asarray(ra) - ra0) * np.cos(np.radians(dec0)) * 3600.0, (np.asarray(dec) - dec0) * 3600.0]

def match_band(V, vxy, d, ra0, dec0, pref, band):
    """Nearest Roman source to each VIRAC2 star; removes the median shift first. Adds columns with prefix pref."""
    rxy = xy(d.rra, d.rdec, ra0, dec0); t = cKDTree(rxy)
    dd, j = t.query(vxy); g = dd < 0.5
    sh = np.median((rxy[j[g]] - vxy[g]), axis=0) if g.sum() > 50 else np.zeros(2)
    dd, j = t.query(vxy + sh)
    ok = dd < MATCH_R
    # keep only the closest VIRAC2 star for each Roman source
    o = np.argsort(dd); first = np.zeros(len(dd), bool); _, ui = np.unique(j[o], return_index=True); first[o[ui]] = True
    ok &= first
    r = d.iloc[j].reset_index(drop=True)
    V[pref + "sep"] = np.where(ok, dd, np.nan)
    for c in ("aper04_flux", "aper04_flux_err", "psf_flux", "nn_distance", "warning_flags", "image_flags", "psf_flags", "is_extended", "sharpness", "fwhm", "x_centroid_win", "y_centroid_win", "rra", "rdec"):
        V[pref + c] = np.where(ok, r[c].values.astype(float), np.nan)
    # coverage and neighbours
    V[pref + "n_roman_10as"] = t.query_ball_point(vxy + sh, 10.0, return_length=True)
    fl = np.nan_to_num(d.aper04_flux.values, nan=0.0).clip(0)
    nb = t.query_ball_point(vxy + sh, ISO_R)
    pred = ZP_JY[band] * 1e9 * 10 ** (-0.4 * V[f"phot_{band}_mean_mag"].values)       # nJy, before the zero-point offset (small)
    V[pref + "contam"] = np.array([fl[[i for i in idx if not (o_ and i == jj)]].sum() for idx, jj, o_ in zip(nb, j, ok)]) / pred
    xs, ys = d.x_centroid_win.values, d.y_centroid_win.values
    V[pref + "edge"] = np.where(ok, np.minimum.reduce([r.x_centroid_win.values - np.nanmin(xs), np.nanmax(xs) - r.x_centroid_win.values,
                                                       r.y_centroid_win.values - np.nanmin(ys), np.nanmax(ys) - r.y_centroid_win.values]), np.nan)
    with np.errstate(all="ignore"):
        V[pref + "mag"] = -2.5 * np.log10(V[pref + "aper04_flux"] * 1e-9 / ZP_JY[band])
        V[pref + "mag_psf"] = -2.5 * np.log10(V[pref + "psf_flux"] * 1e-9 / ZP_JY[band])
        V[pref + "mag_err"] = 1.0857 * V[pref + "aper04_flux_err"] / V[pref + "aper04_flux"]
    return float(np.hypot(*sh))

def main():
    T = pd.read_csv(OUT / "tiles.csv")
    Vall = pd.concat([pd.read_csv(f) for f in sorted(glob.glob(str(DATA / "fading_virac2_batch*.csv")))]).drop_duplicates("sourceid").reset_index(drop=True)
    S = pd.read_csv(DATA / "archive/spicy_mosaic.csv")
    print("VIRAC2 rows", len(Vall))
    parts = []; info = {}
    for r in T.itertuples():
        if not (DATA / "mast" / r.f213).exists(): print("missing", r.f213); continue
        d, ep = load(r.f213)
        ra0, dec0 = (r.ra_min + r.ra_max) / 2, (r.dec_min + r.dec_max) / 2
        V = Vall[Vall.ra.between(r.ra_min, r.ra_max) & Vall.de.between(r.dec_min, r.dec_max)].copy().reset_index(drop=True)
        dt = ep - 2014.0
        V["ra_ep"] = V.ra + V.pmra.fillna(0) * dt / 3.6e6 / np.cos(np.radians(V.de)); V["de_ep"] = V.de + V.pmde.fillna(0) * dt / 3.6e6
        vxy = xy(V.ra_ep, V.de_ep, ra0, dec0)
        # VIRAC2 neighbours: nearest other star, and summed Ks flux of others within ISO_R relative to the star
        tv = cKDTree(vxy); dd, _ = tv.query(vxy, k=2); V["v_nn"] = dd[:, 1]
        fk = 10 ** (-0.4 * V.phot_ks_mean_mag.values); nb = tv.query_ball_point(vxy, ISO_R)
        V["v_contam"] = np.array([fk[idx].sum() for idx in nb]) / fk - 1.0
        sh = match_band(V, vxy, d, ra0, dec0, "k_", "ks")
        has_h = isinstance(r.f158, str) and r.f158 and (DATA / "mast" / r.f158).exists()
        if has_h:
            d8, _ = load(r.f158); match_band(V, vxy, d8, ra0, dec0, "h_", "h")
        V["cell"] = r.cell; V["epoch"] = ep; V["exptime"] = r.exptime_f213
        info[r.cell] = dict(epoch=ep, n_roman_f213=len(d), n_virac=len(V), n_matched=int(V.k_sep.notna().sum()), shift_arcsec=sh, has_f158=bool(has_h))
        parts.append(V[V.phot_ks_mean_mag < KS_KEEP])
    A = pd.concat(parts, ignore_index=True)
    # a star seen in two overlapping skycells: keep the matched row farthest from the catalogue edge
    A["_q"] = A.k_edge.fillna(-1); A = A.sort_values("_q", ascending=False).drop_duplicates("sourceid").drop(columns="_q").reset_index(drop=True)

    # SPICY cross-match: nearest VIRAC2 star (2014.0 position) within 1.0"
    c0 = np.cos(np.radians(-29.0)); tA = cKDTree(np.c_[A.ra * c0, A.de] * 3600); dd, j = tA.query(np.c_[S.ra * c0, S.dec] * 3600)
    A["spicy"] = -1; A["spicy_class"] = ""; A["spicy_sep"] = np.nan
    o = np.argsort(-dd)                       # closest assigned last, so it wins
    for i in o:
        if dd[i] < 1.0: A.loc[j[i], ["spicy", "spicy_class", "spicy_sep"]] = [int(S.spicy[i]), S["class"][i], dd[i]]
    n15 = tA.query_ball_point(np.c_[A.ra * c0, A.de] * 3600, 1.5, return_length=True); A["v_n_within_1p5"] = n15 - 1

    # clean flags (identical for SPICY and field stars)
    A["hk"] = A.phot_h_mean_mag - A.phot_ks_mean_mag
    def clean(p, band):
        return (A[p + "sep"].notna() & np.isfinite(A[p + "mag"]) & (A[p + "warning_flags"] == 0) & (A[p + "image_flags"] == 0) & (A[p + "psf_flags"] == 0)
                & (A[p + "contam"] < CONTAM_MAX) & (A.v_contam < CONTAM_MAX) & (A[p + "edge"] > EDGE_PX) & (A[f"phot_{band}_n_epochs"] >= (MIN_EPOCHS if band == "ks" else 2))
                & (A.duplicate == 0) & (A[p + "is_extended"] == 0))
    A["k_clean"] = clean("k_", "ks")
    A["h_clean"] = clean("h_", "h") if "h_sep" in A else False

    # ---- calibration ---------------------------------------------------------------------------------
    calib = dict(tiles=info, bands={})
    for p, band, lo, hi in (("k_", "ks", 12.0, 15.5), ("h_", "h", 13.0, 17.0)):
        m = A[f"phot_{band}_mean_mag"].values
        for suffix in ("", "_psf"):
            raw = (A[p + "mag" + suffix] - m).values
            cal = A[p + "clean"].values & (A.spicy < 0).values & np.isfinite(raw) & (m > lo) & (m < hi)
            zp = pd.Series(raw[cal]).groupby(A.cell.values[cal]).median()
            res = raw - A.cell.map(zp).values
            edges = np.arange(9.5, 18.01, 0.5); cen = []; val = []; num = []
            allc = A[p + "clean"].values & (A.spicy < 0).values & np.isfinite(raw)
            for a, b in zip(edges[:-1], edges[1:]):
                k = allc & (m >= a) & (m < b)
                if k.sum() >= 30: cen.append((a + b) / 2); val.append(float(np.median(res[k]))); num.append(int(k.sum()))
            trend = np.interp(m, cen, val)
            res2 = res - trend
            # per-skycell linear colour term (two rounds of 3-sigma clipping); reference colour = 1.0
            slope = {}
            hk = A.hk.values
            for cell, idx in pd.Series(np.nonzero(cal & np.isfinite(hk))[0]).groupby(A.cell.values[cal & np.isfinite(hk)]):
                i = idx.values
                if len(i) < 100: continue
                x, y = hk[i] - 1.0, res2[i]; g = np.ones(len(i), bool)
                for _ in range(3):
                    cf = np.polyfit(x[g], y[g], 1); rr = y - np.polyval(cf, x); s = 1.4826 * np.median(np.abs(rr[g] - np.median(rr[g]))); g = np.abs(rr) < 3 * s
                slope[cell] = [float(cf[0]), float(cf[1])]
            gs = np.median([v[0] for v in slope.values()]) if slope else 0.0; gi = np.median([v[1] for v in slope.values()]) if slope else 0.0
            sl = A.cell.map(lambda c: slope.get(c, [gs, gi])[0]).values; ic = A.cell.map(lambda c: slope.get(c, [gs, gi])[1]).values
            colour = np.where(np.isfinite(hk), sl * (hk - 1.0) + ic, np.where(np.isfinite(hk), 0, sl * (np.nanmedian(hk[cal]) - 1.0) + ic))
            A[f"d{band}{suffix}"] = res2 - colour
            A[f"d{band}{suffix}_nocolour"] = res2
            if not suffix:
                calib["bands"][band] = dict(n_calibration_stars=int(cal.sum()), zero_point_by_cell={k: float(v) for k, v in zp.items()},
                                            magnitude_trend=dict(mag=cen, offset=val, n=num), colour_slope_by_cell=slope, colour_slope_median=float(gs),
                                            calibration_mag_range=[lo, hi])
    A["ks_roman"] = A.phot_ks_mean_mag + A.dks
    A.to_parquet(OUT / "stars.parquet", index=False)
    json.dump(calib, open(OUT / "calib.json", "w"), indent=1)
    print("stars", len(A), "matched F213", int(A.k_sep.notna().sum()), "clean", int(A.k_clean.sum()), "SPICY matched to VIRAC2", int((A.spicy >= 0).sum()))
    for b in calib["bands"]: print(b, "calibration stars", calib["bands"][b]["n_calibration_stars"], "median colour slope", round(calib["bands"][b]["colour_slope_median"], 3),
                                   "trend", dict(zip(calib["bands"][b]["magnitude_trend"]["mag"], np.round(calib["bands"][b]["magnitude_trend"]["offset"], 3))))

if __name__ == "__main__":
    main()
