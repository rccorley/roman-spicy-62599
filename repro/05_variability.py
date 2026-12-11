"""Step 5 - VVV/VIRAC2 Ks variability of star A (and SPICY 62589).

Inputs : data/raw/lit/virac2_darkcloud_lc.csv, data/raw/lit/virac2_darkcloud_sources.csv
Output : repro/out/05_variability.json (+ arrays for the figure in repro/out/05_periodograms.npz)

 - counts, time span, percentile ranges
 - Lomb-Scargle on the raw points (as the first version did) and on nightly medians (as the referee asked)
 - spectral window of the nightly sampling
 - the two strongest peaks, whether they are one-year aliases of each other, and sinusoid-fit chi2 at each
 - false-alarm probability by shuffling the nightly magnitudes among the observed nights (white-noise null;
   it does NOT test against correlated "red" noise, which a young star may well have) and by shuffling
   whole observing seasons (keeps within-season correlation, a harsher null)
 - how star A's Ks range compares with VIRAC2 stars of similar brightness within 30"
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, pandas as pd, p1
from astropy.timeseries import LombScargle

PMIN, PMAX, NFREQ = 20.0, 3000.0, 6000      # period grid (days), uniform in frequency
N_SHUFFLE = 2000
NEAR_ARCSEC, NEAR_DMAG = 30.0, 1.0          # "stars of similar brightness within 30 arcsec"
YEAR = 365.25
FREQ = np.linspace(1 / PMAX, 1 / PMIN, NFREQ)


def peaks(power, n=6, min_ratio=1.15):
    """Local maxima sorted by power; peaks whose periods are within min_ratio of a stronger one are dropped."""
    i = np.nonzero((power[1:-1] > power[:-2]) & (power[1:-1] > power[2:]))[0] + 1
    i = i[np.argsort(power[i])[::-1]]; keep = []
    for j in i:
        if all(max(FREQ[j] / FREQ[k], FREQ[k] / FREQ[j]) > min_ratio for k in keep): keep.append(j)
        if len(keep) == n: break
    return [dict(period_d=float(1 / FREQ[j]), power=float(power[j])) for j in keep]


def analyse(lc, rng):
    lc = lc[lc["filter"] == "Ks"].sort_values("mjdobs"); t, m, e = lc.mjdobs.values, lc.mag.values, lc.emag.values
    night = np.floor(t).astype(int); g = lc.assign(night=night).groupby("night")
    tn, mn = g.mjdobs.mean().values, g.mag.median().values
    en = (1.4826 * g.mag.apply(lambda v: np.median(np.abs(v - np.median(v)))) / np.sqrt(g.size())).values
    floor_e = float(np.median(g.emag.median().values / np.sqrt(g.size().values)))
    en = np.where(np.isfinite(en) & (en > 0), np.maximum(en, floor_e), floor_e)
    res = dict(n_points=int(len(t)), n_nights=int(len(tn)), span_yr=float((t.max() - t.min()) / YEAR), mjd_first=float(t.min()), mjd_last=float(t.max()),
               n_flagged=int((lc.phot_flag != 0).sum()), n_ambiguous=int((lc.ambiguous_match != 0).sum()),
               mean=float(m.mean()), median=float(np.median(m)), std=float(m.std(ddof=1)),
               p05=float(np.percentile(m, 5)), p95=float(np.percentile(m, 95)), min=float(m.min()), max=float(m.max()),
               nightly_p05=float(np.percentile(mn, 5)), nightly_p95=float(np.percentile(mn, 95)), nightly_min=float(mn.min()), nightly_max=float(mn.max()))
    res["range_p05_p95"] = res["p95"] - res["p05"]
    p_raw = LombScargle(t, m).power(FREQ); p_n = LombScargle(tn, mn).power(FREQ)
    win = LombScargle(tn, np.ones_like(tn), fit_mean=False, center_data=False).power(FREQ)
    res["raw"] = dict(peaks=peaks(p_raw)); res["nightly"] = dict(peaks=peaks(p_n)); res["window"] = dict(peaks=peaks(win, 4))
    # shuffles
    mx = np.array([LombScargle(tn, rng.permutation(mn)).power(FREQ).max() for _ in range(N_SHUFFLE)])
    season = np.floor((tn - tn.min() + 60) / YEAR).astype(int); ids = np.unique(season); mxs = []
    for _ in range(N_SHUFFLE):       # shuffle which season's set of magnitudes goes with which season's dates (lengths differ: resample within)
        perm = rng.permutation(ids); ms = np.empty_like(mn)
        for a, b in zip(ids, perm):
            src = mn[season == b]; k = (season == a).sum(); ms[season == a] = src[np.linspace(0, len(src) - 1, k).round().astype(int)]
        mxs.append(LombScargle(tn, ms).power(FREQ).max())
    mxs = np.array(mxs); top = res["nightly"]["peaks"][0]["power"]
    res["nightly"]["fap_shuffle_points"] = dict(n=N_SHUFFLE, n_ge_observed=int((mx >= top).sum()), fap=float((mx >= top).mean()),
                                                fap_upper_limit_if_zero=float(3.0 / N_SHUFFLE), max_power_p99=float(np.percentile(mx, 99)))
    res["nightly"]["fap_shuffle_seasons"] = dict(n=N_SHUFFLE, n_seasons=int(len(ids)), n_ge_observed=int((mxs >= top).sum()), fap=float((mxs >= top).mean()),
                                                 max_power_p99=float(np.percentile(mxs, 99)))
    # alias pair and sinusoid fits
    pk = res["nightly"]["peaks"]; p1_, p2_ = pk[0]["period_d"], pk[1]["period_d"]
    def sin_chi2(P):
        ph = 2 * np.pi * tn / P; X = np.c_[np.ones_like(tn), np.sin(ph), np.cos(ph)]; w = 1 / en
        c, *_ = np.linalg.lstsq(X * w[:, None], mn * w, rcond=None); r = mn - X @ c
        return dict(period_d=float(P), rms_mag=float(r.std()), chi2=float(np.sum((r / en) ** 2)), semi_amplitude_mag=float(np.hypot(c[1], c[2])))
    alias_of_top = sorted(1 / abs(1 / p1_ + s / YEAR) for s in (-1, 1))
    res["alias"] = dict(strongest=p1_, second=p2_, one_year_aliases_of_strongest=[float(a) for a in alias_of_top],
                        beat_period_of_the_two_d=float(1 / abs(1 / p1_ - 1 / p2_)),
                        second_is_alias_of_strongest=bool(min(abs(p2_ - a) / a for a in alias_of_top) < 0.03),
                        power_ratio_second_over_strongest=float(pk[1]["power"] / pk[0]["power"]),
                        sinusoid_fit=[sin_chi2(p1_), sin_chi2(p2_)], dof=int(len(tn) - 3))
    return res, dict(t=t, m=m, tn=tn, mn=mn, p_raw=p_raw, p_n=p_n, win=win)


def main():
    rng = np.random.default_rng(p1.SEED)
    lc = pd.read_csv(p1.RAW / "lit/virac2_darkcloud_lc.csv"); cat = pd.read_csv(p1.RAW / "lit/virac2_darkcloud_sources.csv")
    out, arrays = {"config": dict(PMIN=PMIN, PMAX=PMAX, NFREQ=NFREQ, N_SHUFFLE=N_SHUFFLE, night="floor(MJD)")}, {"freq": FREQ}
    for name, sid in (("A", p1.VIRAC2_A), ("spicy62589", p1.VIRAC2_62589)):
        r, a = analyse(lc[lc.sourceid == sid], rng); out[name] = r
        for k, v in a.items(): arrays[f"{name}_{k}"] = v
    # comparison with neighbours of similar brightness (catalogue percentiles)
    a = cat[cat.sourceid == p1.VIRAC2_A].iloc[0]
    d = np.hypot((cat.ra - a.ra) * np.cos(np.radians(a.de)), cat.de - a.de) * 3600
    nb = cat[(d < NEAR_ARCSEC) & (d > 0) & (np.abs(cat.phot_ks_mean_mag - a.phot_ks_mean_mag) <= NEAR_DMAG) & np.isfinite(cat.ks_p5) & np.isfinite(cat.ks_p95)]
    wA = float(a.ks_p95 - a.ks_p5); wn = (nb.ks_p95 - nb.ks_p5).values
    out["A"]["catalogue"] = dict(ks_mean=float(a.phot_ks_mean_mag), h_mean=float(a.phot_h_mean_mag), j_mean=float(a.phot_j_mean_mag), h_minus_ks=float(a.phot_h_mean_mag - a.phot_ks_mean_mag),
                                 ks_p5=float(a.ks_p5), ks_p95=float(a.ks_p95), ks_p0=float(a.ks_p0), ks_p100=float(a.ks_p100), ks_n_epochs=int(a.phot_ks_n_epochs))
    out["A"]["neighbours"] = dict(radius_arcsec=NEAR_ARCSEC, dmag=NEAR_DMAG, n=int(len(nb)), starA_range_p5_p95=wA,
                                  percent_of_neighbours_with_narrower_range=float(100 * np.mean(wn < wA)) if len(nb) else None,
                                  median_neighbour_range=float(np.median(wn)) if len(nb) else None)
    p1.dump(out, "05_variability.json"); np.savez_compressed(p1.OUT / "05_periodograms.npz", **arrays)
    A = out["A"]
    print(f"05: star A {A['n_points']} Ks points on {A['n_nights']} nights over {A['span_yr']:.2f} yr; p5-p95 {A['p05']:.2f}-{A['p95']:.2f}; min-max {A['min']:.2f}-{A['max']:.2f}")
    print("05: raw peaks    ", [(round(p['period_d'], 1), round(p['power'], 3)) for p in A['raw']['peaks'][:4]])
    print("05: nightly peaks", [(round(p['period_d'], 1), round(p['power'], 3)) for p in A['nightly']['peaks'][:4]])
    print("05: window peaks ", [(round(p['period_d'], 1), round(p['power'], 3)) for p in A['window']['peaks'][:4]])
    print("05: alias", {k: v for k, v in A['alias'].items() if k != 'sinusoid_fit'}); print("05: sinusoid fits", A['alias']['sinusoid_fit'])
    print("05: FAP", A['nightly']['fap_shuffle_points'], A['nightly']['fap_shuffle_seasons']); print("05: neighbours", A['neighbours'])
    S = out["spicy62589"]; print(f"05: SPICY 62589 p5-p95 range {S['range_p05_p95']:.2f}; nightly peaks", [(round(p['period_d'], 1), round(p['power'], 3)) for p in S['nightly']['peaks'][:3]], S['nightly']['fap_shuffle_points']['fap'])

if __name__ == "__main__":
    main()
