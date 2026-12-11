"""Step 6b - numbers that come straight from cached catalogue rows, plus the paper's simple arithmetic.

Inputs : data/raw/archive/irsa_*.csv, data/raw/lit/spicy_darkcloud.csv, data/raw/lit/virac2_darkcloud_sources.csv,
         repro/out/02_cutouts.json, repro/out/03b_first_version.json
Output : repro/out/06b_archive.json

Covers Table 3 (spectral energy distribution), the SPICY classes, the VIRAC2 parallaxes, the Hi-GAL clump
properties rescaled to 1.5 kpc, exposure times and dates of the Roman coadds, and the arithmetic of Sections
3.3, 4.4, 5.0 and 5.3 (extinction example, Mira distance, physical sizes, crossing time, proper motion).
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, pandas as pd, p1
from scipy.stats import poisson

D_KPC = 1.5                         # adopted distance
ZP_WISE_JY = dict(w3=31.674, w4=8.363)        # Jarrett et al. 2011 zero points (Vega)
AU_PER_PC, KM_PER_AU, S_PER_YR = 206264.806, 1.495978707e8, 3.15576e7


def sep(ra1, dec1, ra2, dec2): return float(np.hypot((ra1 - ra2) * np.cos(np.radians(dec2)), dec1 - dec2) * 3600)


def main():
    A = p1.RAW / "archive"; out = {}
    ra0, dec0 = p1.SPICY_62599
    g = pd.read_csv(A / "irsa_glimpse2_v2arc.csv").iloc[0]; w = pd.read_csv(A / "irsa_allwise_p3as_psd.csv").iloc[0]
    m = pd.read_csv(A / "irsa_msxc6.csv").iloc[0]; h = pd.read_csv(A / "irsa_higal360clump.csv").iloc[0]; t = pd.read_csv(A / "irsa_fp_psc.csv").iloc[0]
    v = pd.read_csv(p1.RAW / "lit/virac2_darkcloud_sources.csv"); va = v[v.sourceid == p1.VIRAC2_A].iloc[0]; vb = v[v.sourceid == p1.VIRAC2_62589].iloc[0]
    out["table3"] = [
        dict(wl_um=1.25, survey="VVV (VIRAC2 mean)", flux_Jy=p1.ZP_JY["j"] * 10 ** (-0.4 * va.phot_j_mean_mag), mag=float(va.phot_j_mean_mag)),
        dict(wl_um=2.15, survey="VVV (VIRAC2 mean)", flux_Jy=p1.ZP_JY["ks"] * 10 ** (-0.4 * va.phot_ks_mean_mag), mag=float(va.phot_ks_mean_mag)),
        dict(wl_um=3.6, survey="GLIMPSE II", flux_Jy=g.f3_6 / 1e3, offset_arcsec=sep(g.ra, g.dec, ra0, dec0)),
        dict(wl_um=4.5, survey="GLIMPSE II", flux_Jy=g.f4_5 / 1e3), dict(wl_um=5.8, survey="GLIMPSE II", flux_Jy=g.f5_8 / 1e3),
        dict(wl_um=12, survey="AllWISE", flux_Jy=ZP_WISE_JY["w3"] * 10 ** (-0.4 * w.w3mpro), mag=float(w.w3mpro), offset_arcsec=sep(w.ra, w.dec, ra0, dec0)),
        dict(wl_um=21, survey="MSX", flux_Jy=float(m.e), offset_arcsec=sep(m.ra, m.dec, ra0, dec0)),
        dict(wl_um=22, survey="AllWISE", flux_Jy=ZP_WISE_JY["w4"] * 10 ** (-0.4 * w.w4mpro), mag=float(w.w4mpro), also_in_higal_table_Jy=float(h.f22)),
        dict(wl_um=24, survey="MIPSGAL (via Hi-GAL clump table)", flux_Jy=float(h.f24)),
        dict(wl_um=70, survey="Hi-GAL", flux_Jy=float(h.f70)), dict(wl_um=160, survey="Hi-GAL", flux_Jy=float(h.f160)), dict(wl_um=250, survey="Hi-GAL", flux_Jy=float(h.f250))]
    out["sed_rise_3p6_to_70"] = float(h.f70 / (g.f3_6 / 1e3))
    out["twomass"] = dict(designation=str(t.designation), j=float(t.j_m), h=float(t.h_m), k=float(t.k_m), offset_arcsec=sep(t.ra, t.dec, ra0, dec0))
    s = pd.read_csv(p1.RAW / "lit/spicy_darkcloud.csv").set_index("spicy")
    out["spicy"] = {str(k): dict(cls=str(s.loc[k, "class"]), alpha=float(s.loc[k, "alpha"])) for k in (62599, 62589)}; out["spicy"]["n_within_query"] = int(len(s))
    out["higal"] = dict(designation=str(h.designation), dist_kpc=float(h.dist), vlsr=float(h.vlsr), temp_K=float(h.temp), t_bol_K=float(h.t_bol), l_bol=float(h.l_bol), mass=float(h.mass),
                        l_bol_at_adopted_distance=float(h.l_bol * (D_KPC / h.dist) ** 2), mass_at_adopted_distance=float(h.mass * (D_KPC / h.dist) ** 2), evol_flag=int(h.evol_flag))
    out["virac2_parallax"] = {"A": dict(parallax=float(va.parallax), err=float(va.parallax_error), inverse_pc=float(1000 / va.parallax)),
                              "spicy62589": dict(parallax=float(vb.parallax), err=float(vb.parallax_error), inverse_pc=float(1000 / vb.parallax))}
    meta = p1.load("02_cutouts.json")["products"]
    out["roman_exposures"] = {k: dict(exposure_time_s=q["exposure_time"], max_exposure_time_s=q["max_exposure_time"], date=q["time_first"][:10], n_members=len(q["members"]), software=q["software"]) for k, q in meta.items()}
    # arithmetic
    k = lambda wl: (2.13 / wl) ** p1.EXT_POWER
    hk = float(va.phot_h_mean_mag - va.phot_ks_mean_mag); AK = (hk - 0.20) / ((2.15 / 1.65) ** p1.EXT_POWER - 1); mu = va.phot_ks_mean_mag + 7 - AK
    out["arithmetic"] = dict(
        first_version_screen_A213_from_2p4_to_8p1=float(2.5 * np.log10(8.1 / 2.4) / (k(1.58) - 1)),
        first_version_screen_predicted_f158_f129=float(3.5 * 10 ** (0.4 * (2.5 * np.log10(8.1 / 2.4) / (k(1.58) - 1)) * (k(1.29) - k(1.58)))),
        h_minus_ks=hk, mira_AK=float(AK), mira_distance_kpc=float(10 ** ((mu + 5) / 5) / 1e3), mira_assumptions="M_K = -7, (H-Ks)_0 = 0.20, A ~ lambda^-2.1",
        au_per_arcsec=D_KPC * 1e3, length_10arcsec_au=10 * D_KPC * 1e3, length_10arcsec_pc=10 * D_KPC * 1e3 / AU_PER_PC, fan_3arcsec_au=3 * D_KPC * 1e3,
        crossing_time_yr_10arcsec_100kms=float(10 * D_KPC * 1e3 * KM_PER_AU / 100 / S_PER_YR), pm_mas_per_yr_100kms=float(100 / (4.74047 * D_KPC)),
        travel_200d_au=float(100 * 200 * 86400 / KM_PER_AU), travel_200d_mas=float(100 * 200 * 86400 / KM_PER_AU / D_KPC),
        poisson_p_le4_given_10=float(poisson.cdf(4, 10)))
    p1.dump(out, "06b_archive.json")
    print("06b: Table 3", [(r["wl_um"], round(r["flux_Jy"], 4)) for r in out["table3"]]); print("06b:", out["higal"]); print("06b:", out["arithmetic"])

if __name__ == "__main__":
    main()
