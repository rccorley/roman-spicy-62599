"""Step 8 - two audits of the pipeline's numbers.

Inputs : repro/out/0*.json, paper/paper.md
Outputs: paper1_numbers.json and paper1_numbers.md in the repository root

 Part A (current note): searches the note for N selected formatted pipeline results (N is printed in the output).
          Each selected value is formatted the way paper/paper.md prints it and looked for anywhere in that text.
          "found" means the string occurs somewhere in the note. It does not verify the claim around it, every
          occurrence, the figures, or the fading comparison of Section 3.7. The numbers in the search strings are
          built from the pipeline output; the words around them are copied from the note.
 Part B (earlier drafts): one row per quantity, pipeline value beside the value printed in the EARLIER drafts.

For Part B the "earlier drafts" column is transcribed from the EARLIER drafts of the note (the first
version and its post-review revision sections R1-R6, 2026-12-09), not from paper/paper.md, which was
written afterwards around the pipeline values. Those strings are the only hand-typed numbers in the pipeline: they are the
claims being tested, never inputs to a calculation.

Match rule (mechanical, no judgment):
  yes                 pipeline value, rounded to the precision the paper prints, equals the paper value
                      (for a paper range: the pipeline value or interval lies inside it)
  within uncertainty  not equal, but the difference is no larger than the pipeline's own 1-sigma uncertainty
  partly              pipeline interval and paper range overlap without one containing the other
  NO                  none of the above
"""
import sys, pathlib, re, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, p1

ROWS = []
CUR = []
RECIPE_TOL = 0.02     # MJy/sr: how closely the recovered first-version recipe reproduces the cached per-point values
NUM = re.compile(r"[-+]?\d+\.?\d*")


def fmt(v, nd=None):
    if v is None: return "n/a"
    if isinstance(v, str): return v
    if isinstance(v, (bool, np.bool_)): return "yes" if v else "no"
    if isinstance(v, (tuple, list)): return " to ".join(fmt(x, nd) for x in v)
    if isinstance(v, (int, np.integer)): return str(int(v))
    return f"{v:.{nd if nd is not None else 3}f}"


def R(section, quantity, value, paper, unc=None, note="", status="current", match=None, nd=None):
    """value: float | int | (lo, hi) | str.  paper: string exactly as printed."""
    nums = [n for n in NUM.findall(paper.replace("−", "-"))]
    prec = max((len(n.split(".")[1]) if "." in n else 0) for n in nums) if nums else 0
    pv = [float(n) for n in nums]
    if match is None:
        if value is None or isinstance(value, str) or not pv: match = "n/a"
        elif isinstance(value, (tuple, list)):
            lo, hi = float(min(value)), float(max(value))
            if len(pv) >= 2:
                plo, phi = min(pv[:2]), max(pv[:2])
                match = "yes" if (round(lo, prec) >= plo and round(hi, prec) <= phi) else ("partly" if (hi >= plo and lo <= phi) else "NO")
            else: match = "yes" if round(lo, prec) <= pv[0] <= round(hi, prec) else "NO"
        else:
            v = float(value)
            if len(pv) >= 2 and " to " in paper:
                plo, phi = min(pv[:2]), max(pv[:2]); d = 0.0 if plo <= round(v, prec) <= phi else min(abs(v - plo), abs(v - phi))
            else: d = 0.0 if round(v, prec) == round(pv[0], prec) else abs(v - pv[0])
            match = "yes" if d == 0 else ("within uncertainty" if (unc is not None and d <= unc) else "NO")
    ROWS.append(dict(section=section, quantity=quantity, pipeline=value, pipeline_text=fmt(value, nd if nd is not None else max(prec, 1) + (0 if isinstance(value, (int, np.integer)) else 1)),
                     uncertainty=unc, paper=paper, match=match, note=note, status=status))


def C(quantity, text, where=""):
    """Part A: is the pipeline value, formatted as the note prints it, present in paper/paper.md?"""
    CUR.append(dict(quantity=quantity, pipeline_as_printed=text, section=where, found=text in C.paper))


def esc(s):
    """Escape the column separator so a value containing '|' stays inside one Markdown table cell."""
    return str(s).replace("|", "\\|")


def um(v, nd):       # number with the typographic minus sign the note uses
    return f"{v:.{nd}f}".replace("-", "\u2212")


def main():
    C.paper = (p1.ROOT / "paper" / "paper.md").read_text(encoding="utf-8")
    ph = p1.load("03_photometry.json"); fv = p1.load("03b_first_version.json"); vis = p1.load("04_visits.json"); var = p1.load("05_variability.json")
    ga = p1.load("06_gaia.json"); ar = p1.load("06b_archive.json")
    A, B = ph["stars"]["A"], ph["stars"]["B"]; PR = ph["config"]["PRIMARY"]; fil = ph["filament"][PR]; names = list(ph["filament"])
    FV = "first version, still printed"
    # ---------------- Part B: the earlier draft's revision section and abstract (status "current" = that revision) ----------------
    S = "Abstract / R1"
    PIXDEG = p1.S / 3600      # one pixel; centroids are not better than this
    R(S, "Star A right ascension (deg)", A["ra"], "266.50696", nd=5, unc=PIXDEG); R(S, "Star A declination (deg)", A["dec"], "-28.59833", nd=5, unc=PIXDEG)
    R(S, "Star B right ascension (deg)", B["ra"], "266.50726", nd=5, unc=PIXDEG); R(S, "Star B declination (deg)", B["dec"], "-28.59800", nd=5, unc=PIXDEG)
    R(S, "Star A offset from SPICY 62599 position (arcsec)", A["sep_from_SPICY_62599_arcsec"], "0.27", note="recheck used a flat-sky pixel-to-sky shortcut; pipeline uses the tile's TAN projection")
    R(S, "Star A VIRAC2 source id", str(A["virac2"]["sourceid"]), str(p1.VIRAC2_A), match="yes" if A["virac2"]["sourceid"] == p1.VIRAC2_A else "NO")
    R(S, "Star A VIRAC2 mean Ks (mag)", A["virac2"]["ks"], "13.45"); R(S, "Star B VIRAC2 mean Ks (mag)", B["virac2"]["ks"], "16.40")
    R(S, "Separation of stars A and B (arcsec)", ph["stars"]["A_B_separation_arcsec"], "1.5")
    rg = ph["ridge"]; step = ph["config"]["TRACE_PERSIST"] * p1.S
    R("Abstract / R6", "Filament length traced on the F213 image (arcsec)", rg["length_arcsec"], "6",
      note=f"traced ridge {rg['length_arcsec']:.2f} arcsec ({rg['length_arcsec'] / p1.S:.0f} px), {rg['length_arcsec_range'][0]:.2f}-{rg['length_arcsec_range'][1]:.2f} for 5-2 sigma end thresholds; the stopping rule uses {ph['config']['TRACE_PERSIST']} rows ({step:.2f} arcsec), which is a stopping scale and not a standard error; "
           f"the nearest traced point is {rg['by_threshold'][str(ph['config']['TRACE_NSIG'][1])]['gap_top_to_starA_px'] * p1.S:.2f} arcsec from star A, and the images do not establish whether the ridge reaches the star. The earlier drafts said 'at least 6' / 'about 6'.")
    R("R1", "Ridge boxes used", fil["n_boxes"], "9", note=f"{len(ph['boxes'][PR])} boxes on the traced ridge, {len(ph['boxes'][PR]) - fil['n_boxes']} rejected (on the straight streak). The paper's nine were the first nine hand-placed points; two of those are off the ridge.")
    S = "R1 table"
    for key, lab, pap in (("f158_f129", "F158/F129", "3.5 to 5.8"), ("f184_f158", "F184/F158", "4.2 to 4.6"), ("f213_f158", "F213/F158", "10.6 to 13.2")):
        rm = fil["ratio_of_medians"][key]; mr = fil["median_of_box_ratios"][key]
        alt = "; ".join(f"{n}: {ph['filament'][n]['ratio_of_medians'][key]['value']:.2f}" for n in names if n != PR)
        R(S, f"Filament {lab}, ratio of medians ({PR})", rm["value"], pap, unc=0.5 * (rm["p84"] - rm["p16"]), note=f"68% bootstrap interval {rm['p16']:.2f}-{rm['p84']:.2f}; other backgrounds {alt}")
        if mr["value"] is not None:
            R(S, f"Filament {lab}, median of per-box ratios ({PR})", mr["value"], pap, unc=0.5 * (mr["p84"] - mr["p16"]), note=f"68% interval {mr['p16']:.2f}-{mr['p84']:.2f}; {mr['n_boxes_denominator_gt_2sigma']} boxes with denominator > 2 sigma")
        else:
            R(S, f"Filament {lab}, median of per-box ratios ({PR})", None, pap, note=f"only {mr['n_boxes_denominator_gt_2sigma']} box(es) have F129 above 2 sigma: not measurable", match="NO")
    for key, lab, pa, pb in (("f158_f129", "F158/F129", "2.8", "3.4"), ("f184_f158", "F184/F158", "2.7", "1.65"), ("f213_f158", "F213/F158", "5.5", "2.3")):
        spread = [A["ratios"][r][key] for r in ("3", "6", "10")]
        R(S, f"Star A {lab} (0.33 arcsec aperture)", A["ratios"]["6"][key], pa, note=f"0.17/0.33/0.55 arcsec apertures give {spread[0]:.2f}/{spread[1]:.2f}/{spread[2]:.2f}")
        R(S, f"Star B {lab} (0.33 arcsec aperture)", B["ratios"]["6"][key], pb)
    R("R1", "Filament median F129 excess (MJy/sr)", fil["median_excess"]["f129"], "0.05", unc=fil["median_excess_err"]["f129"], nd=3)
    S = "R2"
    j = ph["screen"][PR]["A"]["joint"]["6"]; o1 = ph["screen"][PR]["A"]["one_ratio"]["6"]
    allA = [ph["screen"][n]["A"]["joint"][r]["A213"] for n in names for r in ("3", "6", "10")]
    R(S, "Extra extinction at 2.13 um to redden star A to the filament, joint fit of F106-F213 (mag)", j["A213"], "1.1", unc=0.5 * (j["A213_hi"] - j["A213_lo"]),
      note=f"68% interval {j['A213_lo']:.2f}-{j['A213_hi']:.2f}; chi2 {j['chi2']:.1f} for {j['dof']} dof (p={j['p_value']:.2f}); range over 3 backgrounds x 3 star apertures {min(allA):.2f}-{max(allA):.2f}")
    je = ph["screen"][PR]["A"]["joint_empirical_errors"]["6"]; allE = [ph["screen"][n]["A"]["joint_empirical_errors"][r]["chi2"] for n in names for r in ("3", "6", "10")]
    R(S, "Same joint fit with the empirical (star-free scatter) box errors only: extinction (mag)", je["A213"], "not in earlier drafts", match="n/a", nd=2, unc=0.5 * (je["A213_hi"] - je["A213_lo"]),
      note=f"chi2 {je['chi2']:.1f} for {je['dof']} dof (p={je['p_value']:.1g}); band pulls (sigma): " + ", ".join(f"{k} {v:+.1f}" for k, v in je["band_pull_sigma"].items()) + f"; chi2 over 3 backgrounds x 3 star apertures {min(allE):.0f}-{max(allE):.0f}. "
           "The adopted box errors are about twice the empirical ones, so this is the stricter test, and the single screen fails it.")
    R(S, "Same, fitted to F213/F158 only as in the paper (mag)", o1["A213"], "1.1")
    R(S, "Screen-predicted F184/F158 (one-ratio fit)", o1["predicted_f184_f158"], "4.5", note=f"measured {o1['observed_f184_f158']:.2f}")
    R(S, "Screen-predicted F158/F129 (one-ratio fit)", o1["predicted_f158_f129"], "7.6", note=f"measured {o1['observed_f158_f129']:.2f}")
    R(S, "Is F158/F129 consistent with the jointly fitted screen? (F129 pull, sigma)", j["f129_pull_sigma"], "consistent ('uncertain')", match="yes" if j["f158_f129_consistent_within_2sigma"] else "NO", nd=2,
      note="band pulls (sigma): " + ", ".join(f"{k} {v:+.1f}" for k, v in j["band_pull_sigma"].items()) + "; F184 sits above the screen prediction")
    jb = ph["screen"][PR]["B"]["joint"]["6"]
    R(S, "Same joint fit against star B: extinction (mag) [paper: screen fails vs B]", jb["A213"], "not given", nd=2, match="n/a",
      note=f"chi2 {jb['chi2']:.1f} for {jb['dof']} dof (p={jb['p_value']:.2f}); F129 pull {jb['f129_pull_sigma']:+.1f} sigma. Star B is disfavoured in F129 but not excluded by chi2 alone.")
    S = "R4 / Abstract"
    fd = ph["fading"]; ks, hh, jj = fd["ks_f213"], fd["h_f158"], fd["j_f129"]
    R(S, "Field stars used for the Roman-VVV offsets (Ks/F213)", ks["n_comparison"], "59", note=f"isolated stars only, wide 62 arcsec box; H/F158: {hh['n_comparison']}, J/F129: {jj['n_comparison']}. The paper's 59 were not tested for isolation and were F213/Ks only.")
    for q, lab, p10, p30 in ((ks, "F213 vs Ks", "1.3", "0.9"), (hh, "F158 vs H", "2.2", "1.75"), (jj, "F129 vs J", "3.0", "2.5")):
        if "fading_mag" in q:
            extra = f"scatter of comparison stars {q['scatter_mad']:.2f} mag (n={q['n_comparison']})"
            if "magnitude_trend" in q: extra += f"; allowing for the brightness trend of the offsets: {q['magnitude_trend']['fading_with_magnitude_trend_mag']:.2f}"
            if "colour_term" in q: extra += f"; with H-Ks colour term: {q['colour_term']['fading_with_colour_term_mag']:.2f}"
            R(S, f"Star A fading, {lab}, 0.55 arcsec aperture (mag)", q["fading_mag"], p10, unc=q["fading_err_mag"], note=extra)
            R(S, f"Star A fading, {lab}, all light within 1.65 arcsec INCLUDING star B, as in the earlier drafts (mag)", q["fading_all_light_within_1p65_mag"], p30, unc=q["fading_all_light_err_mag"],
              note="kept for comparison only: this aperture contains star B, 1.49 arcsec from star A")
            R(S, f"Star A fading, {lab}, 1.65 arcsec aperture with star B masked (mag)", q["fading_wide_neighbours_masked_mag"], "not in earlier drafts", match="n/a", nd=2, unc=q["fading_wide_neighbours_masked_err_mag"],
              note="0.55 arcsec disc around each other VIRAC2 star inside the aperture left out; this is the value the current note quotes")
        else:
            R(S, f"Star A fading, {lab} (mag)", None, p10, note=f"only {q['n_comparison']} comparison stars", match="NO")
    R(S, "Star B relative to field, F213 vs Ks (mag)", abs(ks["starB_minus_field_mag"]), "0.1", unc=ks["scatter_mad"], note=f"signed value {ks['starB_minus_field_mag']:+.2f}; paper: 'agrees to 0.1 mag'",
      match="yes" if abs(ks["starB_minus_field_mag"]) <= 0.1 else None)
    R(S, "Star A VVV Ks range, faintest and brightest single measurement (mag)", (var["A"]["min"], var["A"]["max"]), "13.05 to 13.85", nd=2)
    R(S, "Non-finite pixels within 0.55 arcsec of star A, all six filters", A["n_nan_r10"], "0", note="paper: 'No pixels are flagged'. Only NaN pixels are checked; Level 2 data-quality flags are not in the coadds.")
    R("README", "Roman/VVV flux ratio of field stars, F213 vs Ks (median)", ks["flux_ratio_roman_over_vvv"]["median"], "0.85", unc=0.5 * (ks["flux_ratio_roman_over_vvv"]["p84"] - ks["flux_ratio_roman_over_vvv"]["p16"]),
      note="earlier value from the first re-check, whose file is not in this repository; current value: repro/out/03_photometry.json -> fading.ks_f213.flux_ratio_roman_over_vvv", nd=3)
    R("R6", "Periodogram peaks are one-year aliases of each other", var["A"]["alias"]["second_is_alias_of_strongest"], "yes", match="yes" if var["A"]["alias"]["second_is_alias_of_strongest"] else "NO",
      note=f"beat period of the two peaks {var['A']['alias']['beat_period_of_the_two_d']:.0f} d")
    R("R6", "Table 1 F184 excess rounds to (MJy/sr)", fv["table1"]["f184"]["excess"], "2.97", nd=3)
    # ---------------- Section 2-3 (first version) ----------------
    S = "2"
    ex = ar["roman_exposures"]; et = [ex[f]["exposure_time_s"] for f in p1.FILTERS]; mt = [ex[f]["max_exposure_time_s"] for f in p1.FILTERS]
    R(S, "Exposure per deep stack (s), deepest pixel", (min(mt), max(mt)), "120 to 180", status=FV, nd=0, note=f"mean exposure time in the header is {min(et):.0f}-{max(et):.0f} s")
    R(S, "Days on which the six filters were taken", ", ".join(sorted({ex[f]['date'] for f in p1.FILTERS})), "two different days", status=FV,
      match="yes" if len({ex[f]['date'][:10] for f in ("f106", "f129", "f158")} | set()) == 1 else "NO", note="F062/F184/F213 straddle midnight UT of Oct 7-8; F106/F129/F158 on Oct 12")
    S = "3.1"
    v1 = vis["pipeline"][PR]
    for f, pd_, ps in (("f213", "4.45", "4.41"), ("f184", "1.93", "1.94")):
        R(S, f"{f.upper()} filament excess, deep stack, traced ridge boxes (MJy/sr)", v1[f]["deep_median"], pd_, unc=v1[f]["deep_median_err"], status=FV, note="different boxes and local background, so a different number is expected; see next rows")
        R(S, f"{f.upper()} filament excess, 60 s visit, traced ridge boxes (MJy/sr)", v1[f]["short_median"], ps, unc=v1[f]["short_median_err"], status=FV)
        R(S, f"{f.upper()} 60 s visit / deep stack (ratio of medians)", v1[f]["short_over_deep_ratio_of_medians"], f"{float(ps) / float(pd_):.2f}", unc=float(np.hypot(v1[f]["short_median_err"] / v1[f]["short_median"], v1[f]["deep_median_err"] / v1[f]["deep_median"]) * v1[f]["short_over_deep_ratio_of_medians"]),
          status=FV, note=f"per-box chi2 {v1[f]['chi2_per_box']:.2f}; this is the actual test (does the feature repeat)")
        fm = vis.get("first_version_method", {})
        if fm:
            best = fm[f]["median_of_each_run_of_six"]["2-7"]; bs = fm[f + "_short"]["median_of_each_run_of_six"]["2-7"]
            R(S, f"{f.upper()} deep, first-version recipe, ridge points 3-8 of ten (MJy/sr)", best, pd_, status=FV, unc=RECIPE_TOL, note="uncertainty column = tolerance of the recovered recipe; " + "which six points the paper used was not recorded; points 3-8 is the run of six that comes closest (other runs: " + ", ".join(f"{k}: {v:.2f}" for k, v in fm[f]["median_of_each_run_of_six"].items() if k != "2-7") + ")")
            R(S, f"{f.upper()} 60 s, first-version recipe, ridge points 3-8 of ten (MJy/sr)", bs, ps, status=FV, unc=RECIPE_TOL)
    g = vis["provenance"]["f213_gap"]; g2 = vis["provenance"]["f184_gap"]
    R(S, "Start of 60 s visit to start of deep stack (minutes)", (min(g["short_start_to_deep_start_s"], g2["short_start_to_deep_start_s"]) / 60, max(g["short_start_to_deep_end_s"], g2["short_start_to_deep_end_s"]) / 60), "2 to 5", status=FV, nd=1,
      note=f"start-to-start {g['short_start_to_deep_start_s']:.0f} s and {g2['short_start_to_deep_start_s']:.0f} s; start of short to end of deep {g['short_start_to_deep_end_s']:.0f} s and {g2['short_start_to_deep_end_s']:.0f} s; detectors short {'/'.join(g['detectors_short'])}, deep {'/'.join(g['detectors_deep'])}")
    S = "3.2 Table 1"
    for f, pe, psn in (("f062", "-0.02", "-1.9"), ("f106", "0.08", "2.9"), ("f129", "0.23", "4.8"), ("f158", "0.81", "9.8"), ("f184", "2.98", "11.8"), ("f213", "7.58", "13.1")):
        R(S, f"{f.upper()} excess at the single Table 1 position (MJy/sr)", fv["table1"][f]["excess"], pe, status=FV); R(S, f"{f.upper()} excess / background scatter", fv["table1"][f]["excess_over_scatter"], psn, status=FV)
    for f in p1.FILTERS:
        R("3.2 (pipeline equivalent)", f"{f.upper()} median excess over traced ridge boxes, local background (MJy/sr)", fil["median_excess"][f], "not in paper", match="n/a", nd=3, unc=fil["median_excess_err"][f],
          note=f"S/N of the median {fil['snr_of_median'][f]:.1f}; {fil['n_boxes_above_3sigma'][f]} of {fil['n_boxes']} boxes above 3 sigma; other backgrounds " + "; ".join(f"{n}: {ph['filament'][n]['median_excess'][f]:.3f}" for n in names if n != PR))
    S = "3.3 Table 2"; t2 = fv["table2"]
    for key, lab, pf, ps_, pfan, psec in (("f158_f129", "F158/F129", "3.5", "3.5", "1.9", "2.8"), ("f184_f158", "F184/F158", "3.7", "1.7", "2.2", "1.8"), ("f213_f158", "F213/F158", "8.1", "2.4", "3.2", "2.9")):
        if "filament_median_of_ten" in t2[key]: R(S, f"Filament {lab}, median of ten first-version points", t2[key]["filament_median_of_ten"], pf, status=FV, note="recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly")
        R(S, f"'Base star' {lab} (this is star B)", t2[key]["star"], ps_, status=FV); R(S, f"Fan nebula {lab}", t2[key]["fan"], pfan, status=FV); R(S, f"Second nebula {lab}", t2[key]["second_nebula"], psec, status=FV)
    if "filament_min_of_ten" in t2["f213_f158"]:
        R("3.3", "F213/F158 range over the ten points", (t2["f213_f158"]["filament_min_of_ten"], t2["f213_f158"]["filament_max_of_ten"]), "7.4 to 19", status=FV, nd=1, note=f"first nine points: {t2['f213_f158']['filament_min_of_first_nine']:.1f} to {t2['f213_f158']['filament_max_of_first_nine']:.1f}")
        R("3.3", "Median F213 excess along the ridge, ten points (MJy/sr)", fv["median_f213_excess_ten"], "4.4", status=FV, note="the paper's 4.4 is the six-point value of Section 3.1")
        R("R6", "North-south span of the first version's measured boxes (arcsec)", fv["ten_points_north_south_span_arcsec"], "6", status="current")
    R("3.3", "Extra extinction needed, star B colours 2.4 -> 8.1 (mag)", ar["arithmetic"]["first_version_screen_A213_from_2p4_to_8p1"], "1.5", status=FV)
    R("3.3", "F158/F129 that screen would give", ar["arithmetic"]["first_version_screen_predicted_f158_f129"], "14", status=FV)
    # ---------------- Section 4 ----------------
    S = "4.3 Table 3"
    for row, pap in zip(ar["table3"], ("0.36 mJy", "2.8 mJy", "6.1 mJy", "14.8 mJy", "13.5 mJy", "0.16 Jy", "2.7 Jy", "2.4 Jy", "3.0 Jy", "16 Jy", "89 Jy", "89 Jy")):
        val = row["flux_Jy"] * (1e3 if "mJy" in pap else 1.0)
        R(S, f"{row['wl_um']} um, {row['survey']} ({pap.split()[1]})", val, pap.split()[0], status=FV, note=("Hi-GAL table lists the same WISE source at %.2f Jy; the value here uses W4 = %.3f mag and an 8.363 Jy zero point" % (row["also_in_higal_table_Jy"], row["mag"])) if "also_in_higal_table_Jy" in row else "")
    R("4.3", "Flux rise from 3.6 to 70 um (factor)", ar["sed_rise_3p6_to_70"], "2600", status=FV, nd=0, match="yes" if abs(ar["sed_rise_3p6_to_70"] - 2600) < 50 else "NO")
    R("4.3", "Hi-GAL dust temperature (K)", ar["higal"]["temp_K"], "17.6", status=FV); R("4.3", "Hi-GAL bolometric temperature (K)", ar["higal"]["t_bol_K"], "37", status=FV)
    R("4.2", "SPICY 62599 spectral index", ar["spicy"]["62599"]["alpha"], "2.18", status=FV); R("4.2", "SPICY 62589 spectral index", ar["spicy"]["62589"]["alpha"], "0.59", status=FV)
    R("4.1", "SPICY candidates in the cached 45 arcsec query", ar["spicy"]["n_within_query"], "5", status=FV)
    S = "4.4"; VA = var["A"]
    R(S, "Ks measurements of star A", VA["n_points"], "321", status=FV); R(S, "Nights", VA["n_nights"], "96", status=FV, note="night = integer part of MJD; the paper's night definition was not recorded")
    R(S, "Time span (yr)", VA["span_yr"], "8.0", status=FV); R(S, "Ks 5th-95th percentile range (mag)", (VA["p05"], VA["p95"]), "13.17 to 13.75", status=FV, nd=2)
    nb = VA["neighbours"]
    R(S, "Share of similar-brightness stars within 30 arcsec with a narrower Ks range (%)", nb["percent_of_neighbours_with_narrower_range"], "92", status=FV, nd=0,
      note=f"{nb['n']} VIRAC2 stars within +-{nb['dmag']} mag of star A; the paper's brightness window was not recorded")
    res = lambda P: P ** 2 / (VA["span_yr"] * 365.25)        # width of a periodogram peak (1 / time span), in days
    R(S, "Strongest periodogram peak, all points (d)", VA["raw"]["peaks"][0]["period_d"], "201", status=FV, nd=1, unc=res(201), note="uncertainty column = peak width set by the 8 yr span"); R(S, "Its Lomb-Scargle power, all points", VA["raw"]["peaks"][0]["power"], "0.61", status=FV)
    R(S, "Second peak, all points (d)", VA["raw"]["peaks"][1]["period_d"], "446", status=FV, nd=1, unc=res(446))
    pk = VA["nightly"]["peaks"]; fa = VA["nightly"]["fap_shuffle_points"]; fs = VA["nightly"]["fap_shuffle_seasons"]; sf = VA["alias"]["sinusoid_fit"]
    R(S, "Strongest peak, nightly medians (d)", pk[0]["period_d"], "201", status="current", nd=1, unc=res(201), note=f"power {pk[0]['power']:.2f}; sinusoid rms {sf[0]['rms_mag']:.3f} mag")
    R(S, "Second peak, nightly medians (d)", pk[1]["period_d"], "446", status="current", nd=1, unc=res(446), note=f"power {pk[1]['power']:.2f} ({100 * VA['alias']['power_ratio_second_over_strongest']:.0f}% of the strongest); sinusoid rms {sf[1]['rms_mag']:.3f} mag: the data do not choose between them")
    R(S, "False-alarm probability, nightly magnitudes shuffled", f"< {fa['fap_upper_limit_if_zero']:.4f}" if fa["n_ge_observed"] == 0 else f"{fa['fap']:.4f}", "not given", match="n/a",
      note=f"{fa['n_ge_observed']} of {fa['n']} shuffles reach the observed power (white-noise null). Shuffling whole observing seasons instead: {fs['fap']:.2f} - a peak this high is not unusual if the variation is slow and irregular.")
    R(S, "Strongest peak of the spectral window (d)", VA["window"]["peaks"][0]["period_d"], "365", status="current", nd=0, match="yes" if abs(VA["window"]["peaks"][0]["period_d"] - 365.25) < 10 else "NO", note="paper: 'one-year alias'")
    R(S, "SPICY 62589 Ks 5th-95th percentile range (mag)", var["spicy62589"]["range_p05_p95"], "0.8", status=FV)
    R(S, "Star A H - Ks (mag)", ar["arithmetic"]["h_minus_ks"], "1.36", status=FV); R(S, "Distance if a 200 d Mira (kpc)", ar["arithmetic"]["mira_distance_kpc"], "60", status=FV, nd=0, note=ar["arithmetic"]["mira_assumptions"] + " (assumptions not stated in the paper)")
    S = "4.5"; G = ga["edge_connected"]
    alt = "; ".join(f"{k.replace('_', ' ')}: {ga[k]['on_n']} in {ga[k]['on_area_arcmin2']:.2f}" for k in ("corner_connected", "edge_connected_cellmean", "corner_connected_cellmean"))
    R(S, "Silhouette area (arcmin2)", G["on_area_arcmin2"], "1.22", status=FV, note="other definitions (sources in area): " + alt)
    R(S, "Gaia sources on the silhouette", G["on_n"], "5", status=FV, note="individual rows in repro/out/06_gaia_on_cloud_rows.csv")
    R(S, "On-cloud density (per arcmin2)", G["on_density"], "4.1", status=FV); R(S, "Off-cloud density (per arcmin2)", G["off_density"], "20.4", status=FV, note=f"{G['off_n']} sources in {G['off_area_arcmin2']:.2f} arcmin2 (paper file: 378 in 18.49)")
    R(S, "Deficit on the cloud (%)", G["deficit_percent"], "80", status=FV, nd=0)
    R(S, "On-cloud stars with good parallax", G["on_good"], "4", status=FV)
    R(S, "Their distances (kpc)", ", ".join(f"{d:.2f}" for d in G["on_good_distances_kpc"]), "0.67, 0.72, 1.38, 1.97", status=FV,
      match="yes" if [round(d, 2) for d in G["on_good_distances_kpc"]] == [0.67, 0.72, 1.38, 1.97] else "NO", note="the 0.67 kpc star is not on the pipeline's silhouette")
    r138 = [q for q in G["on_good_rows"] if abs(q["dist_kpc"] - 1.38) < 0.02]
    if r138: R(S, "Parallax of the 1.38 kpc star (mas)", r138[0]["parallax"], "0.72", unc=r138[0]["parallax_error"], status=FV, note=f"error {r138[0]['parallax_error']:.2f} mas (paper 0.09)")
    cm = G["count_matching_distance_kpc"]
    R(S, "Count-matching distance (kpc)", cm["value"], "1.5", unc=0.5 * (cm["hi"] - cm["lo"]), status=FV, note=f"68% counting interval {cm['lo']:.2f}-{cm['hi']:.2f} (paper 1.2 to 2.0)")
    R(S, "Good-parallax stars expected on the silhouette if the cloud hid none", G["expected_on_good_if_cloud_behind_all"], "10", status=FV, nd=1)
    R(S, "Poisson probability of seeing this few or fewer (%)", 100 * G["poisson_p_le_observed"], "3", status=FV, nd=1, note=f"paper's own numbers (4 seen, 10 expected) give {100 * ar['arithmetic']['poisson_p_le4_given_10']:.1f}%")
    vp = ar["virac2_parallax"]
    R(S, "VIRAC2 parallax of star A (mas)", vp["A"]["parallax"], "3.6", status=FV, note=f"error {vp['A']['err']:.1f} (paper 1.4)"); R(S, "VIRAC2 parallax of SPICY 62589 (mas)", vp["spicy62589"]["parallax"], "5.4", status=FV, note=f"error {vp['spicy62589']['err']:.1f} (paper 2.5)")
    R(S, "Hi-GAL velocity (km/s)", ar["higal"]["vlsr"], "4.8", status=FV); R(S, "Hi-GAL kinematic distance (kpc)", ar["higal"]["dist_kpc"], "10.1", status=FV)
    R(S, "Clump luminosity at 1.5 kpc (Lsun)", ar["higal"]["l_bol_at_adopted_distance"], "220", status=FV, nd=0, match="yes" if abs(ar["higal"]["l_bol_at_adopted_distance"] - 220) <= 5 else "NO", note="paper rounds 216 to 'about 220'")
    R(S, "Clump mass at 1.5 kpc (Msun)", ar["higal"]["mass_at_adopted_distance"], "60", status=FV, nd=0, match="yes" if abs(ar["higal"]["mass_at_adopted_distance"] - 60) <= 2 else "NO")
    S = "5.0 / 5.3"; a_ = ar["arithmetic"]
    R(S, "10 arcsec at 1.5 kpc (pc)", a_["length_10arcsec_pc"], "0.07", status=FV); R(S, "Crossing time at 100 km/s (yr)", a_["crossing_time_yr_10arcsec_100kms"], "700", status=FV, nd=0, match="yes" if abs(a_["crossing_time_yr_10arcsec_100kms"] - 700) < 50 else "NO")
    R(S, "Proper motion at 100 km/s (mas/yr)", a_["pm_mas_per_yr_100kms"], "14", status=FV, nd=1); R(S, "Distance travelled in 200 d (au)", a_["travel_200d_au"], "11", status=FV, nd=1, note="rounds to 12")
    R(S, "Same in mas", a_["travel_200d_mas"], "8", status=FV, nd=1)
    # ---------------- new diagnostics with no paper counterpart ----------------
    sp = ph["spike"]
    R("new", "Straight streak in F158: slope dy/dx and significance", f"{sp['slope_dy_dx']:.3f} (z = {sp['score_z']:.1f})", "not in paper", match="n/a",
      note=f"masked +-{sp['half_width_px']} px. Its line passes {sp['offset_px_of_line_from_reviewer_star_495_375']:.0f} px from the bright star near (495,375), so it does not point back to that star inside this cutout; origin not established here.")

    # ---------------- Part A: pipeline values as quoted in the current paper/paper.md ----------------
    T = ph["ridge"]["by_threshold"][str(ph["config"]["TRACE_NSIG"][1])]
    C("Star A position (deg)", f"{A['ra']:.5f}, {um(A['dec'], 5)}", "3.1"); C("Star B position (deg)", f"{B['ra']:.5f}, {um(B['dec'], 5)}", "3.1")
    C("Star A offset from the SPICY position (arcsec)", f"{A['sep_from_SPICY_62599_arcsec']:.2f}\u2033 from the SPICY", "3.1")
    C("Separation of stars A and B (arcsec)", f"{ph['stars']['A_B_separation_arcsec']:.2f}\u2033 apart", "3.1")
    C("Traced filament length (arcsec)", f"spans {rg['length_arcsec']:.2f}\u2033", "3.1"); C("Traced filament length, abstract (arcsec)", f"traced for {rg['length_arcsec']:.2f}\u2033 near", "abstract")
    C("Traced length over stopping thresholds 2 to 5 (arcsec)", f"gives {rg['length_arcsec_range'][0]:.2f}\u2013{rg['length_arcsec_range'][1]:.2f}\u2033", "3.1")
    npers = ph["config"]["TRACE_PERSIST"]; C("Stopping scale of the trace, rows and arcsec (not an error)", f"{ {8: 'eight'}.get(npers, str(npers)) } rows ({step:.2f}\u2033)", "3.1")
    C("Nearest traced point to star A (arcsec)", f"{T['gap_top_to_starA_px'] * p1.S:.2f}\u2033 from the star", "3.1")
    C("Straight-line distance from star A to the southern end of the trace (arcsec)", f"{T['straight_line_starA_to_bottom_px'] * p1.S:.2f}\u2033", "3.1")
    for f in p1.FILTERS:
        C(f"{f.upper()} median excess and its error (MJy/sr)", f"{um(fil['median_excess'][f], 3)} \u00b1 {fil['median_excess_err'][f]:.3f}", "3.2")
    for key, lab in (("f158_f129", "F158/F129"), ("f184_f158", "F184/F158"), ("f213_f158", "F213/F158")):
        rm = fil["ratio_of_medians"][key]; C(f"Filament {lab} with 68% interval", f"{rm['value']:.2f} ({rm['p16']:.2f} to {rm['p84']:.2f}", "3.3")
        C(f"Star A and star B {lab}", f"| {A['ratios']['6'][key]:.2f} | {B['ratios']['6'][key]:.2f} |", "3.3")
    C("Extinction screen against star A, adopted errors (mag)", f"{j['A213']:.2f} \u00b1 {0.5 * (j['A213_hi'] - j['A213_lo']):.2f} mag", "abstract, 3.4")
    C("Its chi-square, adopted errors", f"{j['chi2']:.1f} for {j['dof']}", "abstract, 3.4"); C("Its chi-square, empirical errors", f"{je['chi2']:.1f} for {je['dof']}", "abstract, 3.4")
    C("F184 residual, adopted errors (sigma)", f"F184 +{j['band_pull_sigma']['f184']:.1f}", "3.4"); C("F184 residual, empirical errors (sigma)", f"F184 +{je['band_pull_sigma']['f184']:.1f}", "3.4")
    C("Extinction screen with empirical errors (mag)", f"{je['A213']:.2f} mag", "3.4")
    C("Screen against star B (mag)", f"{jb['A213']:.2f} mag", "3.4")
    ebox = [b[f + "_err"] / b[f + "_err_empirical"] for b in ph["boxes"][PR] if b["reject"] is None for f in p1.FILTERS]; emed = list(ph["error_models"]["median_doubled_pipeline_over_empirical"].values())
    C("Adopted over empirical box error, range over individual boxes", f"{min(ebox):.1f} to {max(ebox):.1f} times the empirical scatter", "2"); C("Same, range of the band medians", f"({min(emed):.1f} to {max(emed):.1f} for the band medians)", "2")
    drop = [100 * (1 - 10 ** (-0.4 * (q["starA_delta_wide_masked"] - q["starA_delta_r30"]))) for q in (ks, hh, jj)]
    C("Wide-aperture net flux removed by masking star B, F213 / F158 / F129 (%)", f"by {drop[0]:.0f}%, {drop[1]:.0f}% and {drop[2]:.0f}%", "3.6")
    for q, lab in ((ks, "F213 against Ks"), (hh, "F158 against H"), (jj, "F129 against J")):
        C(f"Fading, {lab}: 0.55 arcsec | 1.65 arcsec with star B masked | 1.65 arcsec with star B | comparison stars",
          f"| {q['fading_mag']:.2f} \u00b1 {q['fading_err_mag']:.2f} | {q['fading_wide_neighbours_masked_mag']:.2f} | {q['fading_all_light_within_1p65_mag']:.2f} | {q['n_comparison']} |", "3.6")
    C("Star B against the field at 2.1 um (mag)", f"{um(ks['starB_minus_field_mag'], 2)} \u00b1 {ks['scatter_mad']:.2f}", "3.6")
    for f in ("f213", "f184"):
        C(f"{f.upper()} 60 s visit and deep stack (MJy/sr)", f"| {v1[f]['short_median']:.3f} \u00b1 {v1[f]['short_median_err']:.3f} | {v1[f]['deep_median']:.3f} \u00b1 {v1[f]['deep_median_err']:.3f} |", "3.5")
    C("Start of 60 s visit before the deep stack, F184 and F213 (s)", f"{g2['short_start_to_deep_start_s']:.0f} s and {g['short_start_to_deep_start_s']:.0f} s", "3.5")
    C("VVV Ks measurements, nights, span", f"{VA['n_points']} Ks measurements on {VA['n_nights']} nights over {VA['span_yr']:.2f} years", "4.4")
    C("Periodogram peaks, nightly medians (d)", f"peaks at {pk[0]['period_d']:.0f} and {pk[1]['period_d']:.0f} days", "4.4"); C("Their baseline resolution scales (d; not errors)", f"about {res(pk[0]['period_d']):.0f} and {res(pk[1]['period_d']):.0f} days", "4.4")
    C("Trials reaching the observed power: nightly permutations, season resamplings", f"{fa['n_ge_observed']}/{fa['n']:,} nightly permutations and {fs['n_ge_observed']}/{fs['n']:,} season resamplings", "4.4")
    C("Silhouette area (arcmin2)", f"{G['on_area_arcmin2']:.2f} arcmin", "4.5"); C("Off-cloud Gaia density (per arcmin2)", f"{G['off_density']:.2f} per arcmin", "4.5")
    C("Gaia deficit on the cloud (%)", f"{G['deficit_percent']:.0f}%", "4.5"); C("Good-parallax stars expected on the silhouette", f"{G['expected_on_good_if_cloud_behind_all']:.1f} ", "4.5")
    C("Count-matching distance (kpc)", f"count-matching distance is {cm['value']:.2f} kpc", "4.5"); C("Its counting interval (kpc)", f"{cm['lo']:.2f}–{cm['hi']:.2f} kpc interval", "4.5")
    snr = [q["parallax_over_error"] for q in sorted(G["on_good_rows"], key=lambda q: q["dist_kpc"])]
    if len(snr) == 3: C("Parallax signal-to-noise of the three on-cloud stars (two best, then the third)", f"signal-to-noise ratios of {snr[0]:.1f} and {snr[1]:.1f}", "4.5"); C("Same, third star", f"the third has {snr[2]:.1f} (", "4.5")
    GS = G["strict_parallax_snr"]; cs = GS["count_matching_distance_kpc"]
    C("Off-cloud reference stars with parallax/error below 3", f"{G['off_good_n_parallax_snr_below_3']} of the {G['off_good']}", "4.5")
    C("Stricter repeat (parallax/error >= 3): expected, distance", f"{GS['expected_on_good_if_cloud_behind_all']:.1f} expected", "4.5"); C("Stricter repeat: count-matching distance (kpc)", f"{cs['value']:.1f} kpc ({cs['lo']:.1f} to {cs['hi']:.1f})", "4.5")
    C("Roman/VVV flux ratio of field stars, F213/Ks", f"{ks['flux_ratio_roman_over_vvv']['median']:.2f} \u00b1 {0.5 * (ks['flux_ratio_roman_over_vvv']['p84'] - ks['flux_ratio_roman_over_vvv']['p16']):.2f}", "7")
    n_found = sum(c["found"] for c in CUR)

    order = {"NO": 0, "partly": 1, "within uncertainty": 2, "yes": 3, "n/a": 4}
    counts = {k: sum(1 for r in ROWS if r["match"] == k) for k in order}
    (p1.ROOT / "paper1_numbers.json").write_text(json.dumps(json.loads(json.dumps(dict(current_note_check=dict(n=len(CUR), n_found=n_found, rows=CUR), counts_vs_earlier_drafts=counts, rows_vs_earlier_drafts=ROWS), default=lambda o: float(o) if isinstance(o, np.floating) else (int(o) if isinstance(o, np.integer) else (bool(o) if isinstance(o, np.bool_) else str(o))))), indent=1, sort_keys=True) + "\n")
    def line(r):
        u = f" ± {r['uncertainty']:.2g}" if r["uncertainty"] is not None else ""
        q, pt, pp, nt = esc(r["quantity"]), esc(r["pipeline_text"]), esc(r["paper"]), esc(r["note"])
        return f"| {r['section']} | {q} | {pt}{u} | {pp} | **{r['match']}** | {nt} |" if r["match"] in ("NO", "partly") else f"| {r['section']} | {q} | {pt}{u} | {pp} | {r['match']} | {nt} |"
    hdr = "| Section of the earlier draft | Quantity | Value from pipeline | Value in the earlier drafts | Match? | Note |\n|---|---|---|---|---|---|\n"
    md = ["# Pipeline numbers: audit tables", "",
          "Written by `repro/08_numbers.py`; do not edit by hand. Regenerate with `python -I repro/run_all.py`.", "",
          "This file holds two separate audits. **Part A** checks the current note, `paper/paper.md`, against the pipeline. "
          "**Part B** compares the pipeline with the *earlier drafts* (the first version and its post-review revision of 2026-12-09), "
          "which were written before the pipeline existed. The mismatches listed in Part B are differences from those superseded drafts. "
          "They are not errors in the current note, which quotes the pipeline values.", "",
          "## Part A. Current note against the pipeline", "",
          f"This part searches the note for {len(CUR)} selected formatted pipeline results. Found: **{n_found} of {len(CUR)}**. "
          "Each selected value is formatted the way the note prints it and looked for anywhere in the text of `paper/paper.md`. "
          "The search is literal, so a value that the note rounds differently would show as not found. A hit means that the string occurs in the note; "
          "it does not verify the claim around it, every occurrence of the number, the figures, or the comparison denominators. Numbers the pipeline does not compute "
          "(manual archive queries, cited values, the fading comparison under `fading/`) are not in this table.", "",
          "| Quantity | Pipeline value, as printed in the note | Section | In `paper/paper.md`? |\n|---|---|---|---|\n" + "\n".join(f"| {esc(c['quantity'])} | `{esc(' '.join(c['pipeline_as_printed'].strip('| ').split()))}` | {c['section']} | {'found' if c['found'] else '**NOT FOUND**'} |" for c in CUR), "",
          "## Part B. Pipeline against the earlier drafts (superseded)", "",
          "Match rule: **yes** = equal at the draft's printed precision (or inside the draft's range); **within uncertainty** = differs by no more than the pipeline's 1-sigma uncertainty; "
          "**partly** = intervals overlap; **NO** = the pipeline value differs from the earlier draft; n/a = nothing to compare.", "",
          "Counts: " + ", ".join(f"{k} {v}" for k, v in counts.items()), "",
          "### B1. Where the pipeline differs from the post-review revision of the earlier draft", "", hdr + "\n".join(line(r) for r in ROWS if r["status"] == "current" and r["match"] in ("NO", "partly")), "",
          "### B2. Where the pipeline differs from sections the earlier draft kept from the first version", "", hdr + "\n".join(line(r) for r in ROWS if r["status"] != "current" and r["match"] in ("NO", "partly")), "",
          "### B3. Full table", "", hdr + "\n".join(line(r) for r in ROWS), ""]
    (p1.ROOT / "paper1_numbers.md").write_text("\n".join(md))
    print("08: wrote paper1_numbers.json / paper1_numbers.md; earlier drafts:", counts, f"; current note: {n_found} of {len(CUR)} pipeline values found in paper/paper.md")
    for c in CUR:
        if not c["found"]: print("08: NOT FOUND in paper/paper.md:", c["quantity"], "->", repr(c["pipeline_as_printed"]))

if __name__ == "__main__":
    main()
