"""Step 6 - Gaia DR3 star counts against the cloud silhouette (distance argument of Section 4.5).

Inputs : repro/out/f158_cells.npz (median F158 of the whole skycell in 2.75" cells, from step 2),
         repro/out/02_cutouts.json (tile WCS), data/raw/archive/gaia_6arcmin.csv (cached Gaia DR3 cone)
Output : repro/out/06_gaia.json, repro/out/06_gaia_on_cloud_rows.csv (the individual Gaia rows used)

Method, as described in the paper: silhouette = the darkest 12% of 2.75" cells of the tile, keeping the connected
region that contains the nebula; "off cloud" = every cell of the tile outside the darkest 12%; good parallax =
parallax_error < 0.35 mas and RUWE < 1.4. The connectivity rule (edge-sharing or also corner-sharing cells) was
not recorded in the first version, nor whether a cell's brightness was its median or its mean, so all four
combinations are computed; median cells with edge-sharing connectivity (scipy's default) is the primary result.

Known weaknesses, reported in the output and not corrected in the primary numbers:
 * "good parallax" is a cut on the parallax ERROR only. It keeps low signal-to-noise and negative parallaxes; the
   count of such stars is reported, and the primary case is repeated with parallax/error >= SNR_STRICT.
 * the cell-mean variant is biased: a Gaia star brightens the mean of its own cell and so removes itself from the
   darkest cells. It is kept as a record of the alternative, not as an independent check.
 * distances are 1/parallax.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, pandas as pd, p1
from scipy.ndimage import label, binary_dilation
from scipy.stats import poisson

DARK_PERCENT = 12.0
PLX_ERR_MAX, RUWE_MAX = 0.35, 1.4
MIN_FINITE = 0.5          # a cell needs this fraction of finite pixels to be used at all
SNR_STRICT = 3.0          # parallax/error threshold of the stricter repeat of the primary case


def main():
    meta = p1.load("02_cutouts.json"); z = np.load(p1.OUT / "f158_cells.npz"); med, frac = z["median"], z["finite_frac"]
    cell = meta["cells"]["cell_px"]; n = meta["cells"]["n"]; cell_arcmin2 = (cell * p1.S / 60) ** 2
    from astropy.wcs import WCS
    w = WCS(naxis=2); w.wcs.ctype = ["RA---TAN", "DEC--TAN"]; w.wcs.crval = meta["wcs"]["crval"]; w.wcs.crpix = meta["wcs"]["crpix_tile"]
    w.wcs.cdelt = [meta["wcs"]["cdelt"]] * 2
    g = pd.read_csv(p1.RAW / "archive/gaia_6arcmin.csv")
    g["xt"], g["yt"] = w.all_world2pix(g.ra.values, g.dec.values, 0)
    g["ix"], g["iy"] = np.floor(g.xt / cell).astype(int), np.floor(g.yt / cell).astype(int)
    intile = g.ix.between(0, n - 1) & g.iy.between(0, n - 1)
    # is the whole tile inside the cached cone?  (cone radius = largest distance of any cached row from its centre)
    c_ra, c_dec = g.ra.mean(), g.dec.mean(); rad = (np.hypot((g.ra - c_ra) * np.cos(np.radians(c_dec)), g.dec - c_dec) * 60).max()
    cy, cx = np.mgrid[0:n, 0:n]; cra, cdec = w.all_pix2world((cx + 0.5) * cell, (cy + 0.5) * cell, 0)
    cell_r = np.hypot((cra - c_ra) * np.cos(np.radians(c_dec)), cdec - c_dec) * 60
    covered = cell_r < rad - 0.05
    valid = (frac >= MIN_FINITE) & np.isfinite(med)
    dark_by = {st: valid & (z[st] <= np.nanpercentile(z[st][valid], DARK_PERCENT)) for st in ("median", "mean")}
    thr = float(np.nanpercentile(med[valid], DARK_PERCENT)); darkc = dark_by["median"]
    ax, ay = p1.load("03_photometry.json")["stars"]["A"]["x"], p1.load("03_photometry.json")["stars"]["A"]["y"]
    acx, acy = int((ax + meta["origin"][0]) // cell), int((ay + meta["origin"][1]) // cell)
    out = dict(config=dict(DARK_PERCENT=DARK_PERCENT, PLX_ERR_MAX=PLX_ERR_MAX, RUWE_MAX=RUWE_MAX, cell_arcsec=cell * p1.S),
               tile=dict(n_cells=int(valid.sum()), cell_arcmin2=cell_arcmin2, dark_threshold_MJysr=thr, n_dark_cells=int(darkc.sum()),
                         gaia_rows_in_cache=int(len(g)), gaia_rows_in_tile=int(intile.sum()), cache_cone_radius_arcmin=float(rad),
                         fraction_of_tile_cells_inside_cached_cone=float(covered[valid].mean()), nebula_cell=[acx, acy],
                         nebula_cell_is_dark=bool(darkc[acy, acx])))
    gt = g[intile].copy(); gt["good"] = (gt.parallax_error < PLX_ERR_MAX) & (gt.ruwe < RUWE_MAX) & np.isfinite(gt.parallax)
    gt["dist_kpc"] = np.where(gt.parallax > 0, 1 / gt.parallax, np.nan)
    for name, struct in (("edge_connected", None), ("corner_connected", np.ones((3, 3)))):
        for stat in ("median", "mean"):
            darkc = dark_by[stat]
            lab, _ = label(darkc, structure=struct)
            # the nebula sits in a locally bright cell (the fan and star A); use the nearest dark cell's component
            d2 = np.where(lab > 0, (cx - acx) ** 2 + (cy - acy) ** 2, 1e9); k = lab.flat[int(np.argmin(d2))]
            on = lab == k; off = valid & ~darkc
            # does the silhouette run into the edge of the tile or of the valid data? (then its true extent is unknown)
            touches_edge = bool(on[0, :].any() or on[-1, :].any() or on[:, 0].any() or on[:, -1].any() or (binary_dilation(on) & ~valid).any())
            for restrict in (False, True):
                on_c, off_c = (on & covered, off & covered) if restrict else (on, off)
                s_on = gt[on_c[gt.iy, gt.ix]]; s_off = gt[off_c[gt.iy, gt.ix]]
                a_on, a_off = on_c.sum() * cell_arcmin2, off_c.sum() * cell_arcmin2
                gon, goff = s_on[s_on.good], s_off[s_off.good]
                expect = len(goff) * a_on / a_off
                r = dict(nearest_dark_cell_offset_cells=float(np.sqrt(d2.min())), on_cells=int(on_c.sum()), on_area_arcmin2=float(a_on), on_n=int(len(s_on)), on_density=float(len(s_on) / a_on),
                         off_cells=int(off_c.sum()), off_area_arcmin2=float(a_off), off_n=int(len(s_off)), off_density=float(len(s_off) / a_off),
                         deficit_percent=float(100 * (1 - (len(s_on) / a_on) / (len(s_off) / a_off))),
                         on_good=int(len(gon)), off_good=int(len(goff)), on_good_distances_kpc=sorted(float(v) for v in gon.dist_kpc if np.isfinite(v)),
                         on_good_rows=[dict(source_id=str(q.source_id), parallax=float(q.parallax), parallax_error=float(q.parallax_error), ruwe=float(q.ruwe),
                                            g=float(q.phot_g_mean_mag), dist_kpc=float(q.dist_kpc), parallax_over_error=float(q.parallax / q.parallax_error),
                                            dist_kpc_1sigma_range=[float(1 / (q.parallax + q.parallax_error)), float(1 / (q.parallax - q.parallax_error)) if q.parallax > q.parallax_error else None], f158_cell_MJysr=float(z[stat][q.iy, q.ix])) for q in gon.sort_values("dist_kpc").itertuples()],
                         expected_on_good_if_cloud_behind_all=float(expect), poisson_p_le_observed=float(poisson.cdf(len(gon), expect)))
                # distance at which the cumulative off-cloud good-parallax density equals the on-cloud one
                doff = np.sort(goff.dist_kpc[np.isfinite(goff.dist_kpc)].values); cum = np.arange(1, len(doff) + 1) / a_off
                def match(nstars): return float(np.interp(nstars / a_on, cum, doff)) if len(doff) and a_on > 0 else np.nan
                lo, hi = poisson.ppf(0.16, max(len(gon), 1e-9)), poisson.ppf(0.84, len(gon))
                # central 68% interval for the Poisson mean given the observed count (Garwood)
                from scipy.stats import chi2
                mlo = 0.5 * chi2.ppf(0.16, 2 * len(gon)) if len(gon) else 0.0; mhi = 0.5 * chi2.ppf(0.84, 2 * len(gon) + 2)
                r["count_matching_distance_kpc"] = dict(value=match(len(gon)), lo=match(mlo), hi=match(mhi), on_count_interval=[float(mlo), float(mhi)])
                snr_off = (goff.parallax / goff.parallax_error).values
                r["silhouette_touches_tile_or_data_edge"] = touches_edge
                r["off_good_n_nonpositive_parallax"] = int((goff.parallax <= 0).sum()); r["off_good_n_parallax_snr_below_%g" % SNR_STRICT] = int((snr_off < SNR_STRICT).sum())
                # stricter repeat: the same count matching using only stars with parallax/error >= SNR_STRICT, on and off the cloud
                gon_s, goff_s = gon[gon.parallax / gon.parallax_error >= SNR_STRICT], goff[goff.parallax / goff.parallax_error >= SNR_STRICT]
                exp_s = len(goff_s) * a_on / a_off; doff_s = np.sort(goff_s.dist_kpc.values); cum_s = np.arange(1, len(doff_s) + 1) / a_off
                def match_s(nstars): return float(np.interp(nstars / a_on, cum_s, doff_s)) if len(doff_s) and a_on > 0 else np.nan
                ml, mh = (0.5 * chi2.ppf(0.16, 2 * len(gon_s)) if len(gon_s) else 0.0), 0.5 * chi2.ppf(0.84, 2 * len(gon_s) + 2)
                r["strict_parallax_snr"] = dict(snr_min=SNR_STRICT, on_good=int(len(gon_s)), off_good=int(len(goff_s)), on_good_distances_kpc=sorted(float(v) for v in gon_s.dist_kpc),
                                                expected_on_good_if_cloud_behind_all=float(exp_s), poisson_p_le_observed=float(poisson.cdf(len(gon_s), exp_s)),
                                                count_matching_distance_kpc=dict(value=match_s(len(gon_s)), lo=match_s(ml), hi=match_s(mh)))
                out[name + ("" if stat == "median" else "_cellmean") + ("_inside_cone" if restrict else "")] = r
                if not restrict and name == "edge_connected" and stat == "median":
                    cols = ["source_id", "ra", "dec", "parallax", "parallax_error", "ruwe", "phot_g_mean_mag", "bp_rp", "pmra", "pmdec", "good", "dist_kpc"]
                    s_on.sort_values("dist_kpc")[cols].to_csv(p1.OUT / "06_gaia_on_cloud_rows.csv", index=False, float_format="%.8g")
                    np.savez_compressed(p1.OUT / "06_silhouette.npz", on=on, dark=darkc, valid=valid, gx=gt.xt.values / cell, gy=gt.yt.values / cell, good=gt.good.values)
    p1.dump(out, "06_gaia.json")
    print("06: tile", out["tile"])
    r = out["edge_connected"]; print("06: primary case: silhouette touches edge:", r["silhouette_touches_tile_or_data_edge"], "; off-cloud 'good' stars with parallax <= 0:", r["off_good_n_nonpositive_parallax"],
                                     "; with parallax/error < 3:", r["off_good_n_parallax_snr_below_3"], "of", r["off_good"], "; strict repeat:", r["strict_parallax_snr"])
    for k in ("edge_connected", "corner_connected", "edge_connected_cellmean", "corner_connected_cellmean"):
        r = out[k]; print(f"06: {k}: on {r['on_n']} in {r['on_area_arcmin2']:.2f} arcmin2 ({r['on_density']:.1f}/arcmin2); off {r['off_n']} in {r['off_area_arcmin2']:.2f} ({r['off_density']:.1f}); "
                          f"good on/off {r['on_good']}/{r['off_good']}; d = {[round(v, 2) for v in r['on_good_distances_kpc']]}; expect {r['expected_on_good_if_cloud_behind_all']:.1f}, P<=obs {r['poisson_p_le_observed']:.3f}; match {r['count_matching_distance_kpc']}")
    print(open(p1.OUT / "06_gaia_on_cloud_rows.csv").read())

if __name__ == "__main__":
    main()
