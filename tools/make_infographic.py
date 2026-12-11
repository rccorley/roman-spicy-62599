"""Shareable one-image summary -> figures/infographic.png (1600 x 2260 px).
Inputs: figures/where_in_image.jpg, repro/out/cutouts.npz, data/raw/lit/virac2_darkcloud_lc.csv.
The measured values quoted on the image are typed in below (M, FADE) from paper1_numbers.md and
fading/out/results.json: update them if those change. ODDS are the author's subjective estimates as defined in
paper/paper.md Section 5.1. Run from the repo root: python -I tools/make_infographic.py
"""
import pathlib, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.sans-serif"] = ["Helvetica", "Arial", "DejaVu Sans"]      # first one installed is used
CAPTION_H = 64        # credit strip at the bottom of the locator image (tools/make_locator.py); cropped here, credit is in the footer
BG, FG, MUT, Y, C, CARD, LINE = "#0e1016", "#f2f2f2", "#a9afbd", "#ffd43b", "#78e6ff", "#181c26", "#3a4050"
# values from paper1_numbers.md (pipeline)
# length = (traced length, stopping scale of the tracing rule: not an error); gap = nearest traced point to the star; pred = F213/F158 the joint dust fit predicts
M = dict(length=(4.56, 0.44), gap=1.96, ratio_fil=(8.6, 7.0, 10.3), ratio_A=(5.5, 5.1, 6.1), ratio_B=(2.3, 2.3, 2.3), pred=9.1,
         screen=(0.62, 0.07), chi2=(33.4, 156.5, 31), dK=(1.57, 0.11), ncmp=(106, 57, 16), dK_wide=1.27, dH=(2.45, 0.15), dJ=(3.13, 0.41), ks_mean=13.45, nights=94)
# fading/out/results.json, clean sample, SPICY 62599 left out. n = other Class I stars; k1 = of those, more than 1 mag fainter than their VVV mean;
# k_as = at least as much fainter as the target by the catalogue route (thr mag); c_n, c_k1, c_as = the same for control draws matched to Class I;
# all_n, all_as = control draws matched to all SPICY classes that reach thr. Control numbers count draws, not distinct stars.
FADE = dict(n=63, k1=2, k_as=1, thr=1.69, c_n="1,280", c_k1=1, c_as=0, all_n="22,405", all_as=8)
ODDS = [(40, "#f59f00", "Young star: lit wall of\nan outflow cavity  40%"), (15, "#c97a00", "Young star:\nlit dust lane  15%"),
        (30, "#4dabf7", "Young star: glowing gas\n(jet), alone or mixed  30%"), (15, "#868e96", "Evolved (old)\nstar  15%")]
fig = plt.figure(figsize=(8, 11.3), dpi=200, facecolor=BG)
def T(x, y, s, size=10, color=FG, weight="normal", **k): return fig.text(x, y, s, fontsize=size, color=color, fontweight=weight, ha=k.pop("ha", "left"), va="top", **k)
T(.05, .982, "A curved streak of light beside a fading star", 20, weight="bold")
T(.05, .953, "A curved infrared streak near the young-star candidate SPICY 62599, in the Roman Space Telescope's first-light image\nof the Galactic centre. The images leave a gap between the star and the streak. A candidate; not peer reviewed.", 9.2, MUT)
loc = Image.open(ROOT / "figures/where_in_image.jpg"); w, h = loc.size
ax = fig.add_axes([.05, .672, .90, .232]); ax.imshow(loc.crop((0, 0, w, h - CAPTION_H))); ax.axis("off")
# close-up
im = np.load(ROOT / "repro/out/cutouts.npz")["sci_f213"][290:450, 310:450][:, ::-1]   # flipped: east left
bg = np.nanpercentile(im, 5); s = np.nanpercentile(im, 99.6) - bg
ax = fig.add_axes([.05, .412, .32, .212]); ax.imshow(np.arcsinh((im - bg) / (0.012 * s)), origin="lower", cmap="inferno"); ax.axis("off")
fx = lambda x: 450 - x - 1
ax.annotate("star", xy=(fx(385) - 3, 407 - 290 + 4), xytext=(fx(385) - 40, 407 - 290 + 28), color=C, fontsize=8.5, fontweight="bold", arrowprops=dict(arrowstyle="-", color=C, lw=1))
ax.annotate("streak", xy=(fx(356) + 4, 372 - 290), xytext=(fx(356) + 18, 372 - 290 + 40), color=Y, fontsize=8.5, fontweight="bold", arrowprops=dict(arrowstyle="-", color=Y, lw=1))
ax.plot([8, 8 + 2 / 0.055], [6, 6], color="w", lw=1.5); ax.text(8, 9, '2 arcsec', color="w", fontsize=6.5)
ax.set_title("Roman F213 filter (2.13 µm), calibrated. North up, east left\n(rotated relative to the strip above)", color=MUT, fontsize=6.6, loc="left", pad=4)
T(.05, .400, f"The nearest traced point of the streak is {M['gap']} arcsec\nfrom the star. The images do not establish whether\nthe streak reaches the star or is lit by it.", 6.9, MUT)
# measurements table
T(.41, .655, "What we measured", 12, weight="bold"); T(.60, .6518, "plain answer in bold, the numbers underneath", 7.5, MUT)
rows = [("How long is the streak?", f"About {M['length'][0]:.1f} arcseconds", f"{M['length'][0]} arcsec traced (stopping scale {M['length'][1]} arcsec; ends unknown).\nAt the illustrative distance of 4,900 light-years, the traced length\nis about 6,800 Earth–Sun distances"),
        ("Is it the star's own light?", "Redder than the star, as starlight\nlooks after passing through dust", f"red-to-blue brightness ratio (2.13 µm ÷ 1.58 µm):\nstreak {M['ratio_fil'][0]} (range {M['ratio_fil'][1]:.1f}–{M['ratio_fil'][2]}), star {M['ratio_A'][0]}"),
        ("Does dust alone explain it?", "Mostly: one filter is brighter\nthan dust alone predicts", f"{M['screen'][0]} ± {M['screen'][1]} mag of extra dust roughly follows the colours; the fit\npasses one noise test, fails the stricter (chi-squared {M['chi2'][0]}, {M['chi2'][1]})"),
        ("Did the star change?", "About 3 to 4 times fainter in 2026\nthan in 2010–18", f"{M['dK'][0]} ± {M['dK'][1]} mag at 2.1 µm; more in bluer light ({M['dH'][0]}, {M['dJ'][0]}), as dust\nwould give. Comparison stars at 2.1, 1.6 and 1.3 µm: {M['ncmp'][0]}, {M['ncmp'][1]} and {M['ncmp'][2]}"),
        ("How unusual is that?", f"Rare: {FADE['k_as']} of {FADE['n']} similar stars faded as much;\n{'none' if FADE['c_as'] == 0 else FADE['c_as']} of {FADE['c_n']} matched ordinary stars did",
         f"“As much” = {FADE['thr']} mag, the catalogue comparison. More than 1 mag:\n{FADE['k1']} of {FADE['n']} similar stars, {FADE['c_k1']} of {FADE['c_n']} matched comparisons. At {FADE['thr']} mag:\n{FADE['all_as']} of {FADE['all_n']} comparisons across all classes"),
        ("Already known?", "No entry for this streak in the catalogues searched", "SIMBAD, UWISH2 H₂ survey, MHO jet catalogue (2010) and\nYusef-Zadeh et al. (2009). The star and dust clump are catalogued")]
y = .629
LH = .0113      # line height of the table, in figure fractions
for name, val, note in rows:
    fig.add_artist(plt.Line2D([.41, .95], [y + .006, y + .006], color=LINE, lw=.6))
    T(.41, y, name, 7.6, MUT); T(.585, y, val, 8.2, FG, weight="bold"); nv = val.count("\n") + 1
    T(.585, y - LH * nv - .001, note, 6.9, MUT); y -= max(LH * (nv + note.count("\n") + 1), LH * (name.count("\n") + 1)) + .0075
# odds bar
T(.05, .312, "What could it be?", 12, weight="bold"); T(.275, .3088, "the author's personal judgments, not a measurement; assuming the feature is real and belongs to the star", 7.4, MUT)
ax = fig.add_axes([.05, .247, .90, .045]); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(-.35, 1); x = 0
for wd, col, lab in ODDS:
    ax.add_patch(Rectangle((x + .3, 0), wd - .6, 1, color=col)); ax.text(x + wd / 2, .5, lab, ha="center", va="center", fontsize=7.6, color="#101010", fontweight="bold"); x += wd
sc = ODDS[0][0] + ODDS[1][0]
ax.plot([.3, .3, sc - .3, sc - .3], [-.08, -.2, -.2, -.08], color="#f59f00", lw=1)
ax.text(sc / 2, -.2, f"  young star, scattered starlight: {sc}%  ", ha="center", va="center", fontsize=7.5, color="#f59f00", backgroundcolor=BG)
def style(ax):
    ax.tick_params(colors=MUT, labelsize=6.5, length=2); [sp.set_color(LINE) for sp in ax.spines.values()]
# panel 1: light curve
T(.05, .222, "The star faded", 10.5, weight="bold")
lc = pd.read_csv(ROOT / "data/raw/lit/virac2_darkcloud_lc.csv"); k = lc[(lc.sourceid == 13497304013962) & (lc["filter"].str.lower().str.startswith("k"))]
n = k.groupby(np.floor(k.mjdobs).astype(int)).mag.median()      # night = integer part of MJD, as in repro/05_variability.py
assert len(n) == M["nights"], f"night count {len(n)} differs from the label {M['nights']}"; yr = 2000 + (n.index - 51544.5) / 365.25
ax = fig.add_axes([.10, .088, .30, .108], facecolor=CARD); style(ax)
ax.plot(yr, n.values, "o", ms=2.3, color=C, alpha=.9)
ax.errorbar([2026.78], [M["ks_mean"] + M["dK"][0]], yerr=M["dK"][1], color=Y, lw=1, capsize=2); ax.plot([2026.78], [M["ks_mean"] + M["dK"][0]], "*", ms=11, color=Y)
ax.plot([2026.78], [M["ks_mean"] + M["dK_wide"]], "o", ms=5, mfc="none", color=Y)
ax.text(2017.6, 15.05, "Roman 2026\nstar: 0.55″ aperture\nring: 1.65″, neighbour masked", color=Y, fontsize=6, va="center")
ax.text(2010.2, 12.98, f"VVV ground survey, {M['nights']} nights", color=C, fontsize=6.3, va="bottom")
ax.set_ylim(15.6, 12.7); ax.set_xlim(2009.5, 2028); ax.set_xticks([2010, 2014, 2018, 2022, 2026])
ax.set_ylabel("brightness at 2.1 µm\n(magnitudes; up = brighter)", color=MUT, fontsize=6.5); ax.set_xlabel("year", color=MUT, fontsize=6.5, labelpad=1)
# panel 2: colour comparison
T(.47, .222, "Whose light is it?", 10.5, weight="bold")
ax = fig.add_axes([.535, .088, .16, .092], facecolor=CARD); style(ax)
pts = [("star B", M["ratio_B"], "#868e96"), ("star A", M["ratio_A"], C), ("streak", M["ratio_fil"], Y)]
for i, (lab, (v, lo, hi), col) in enumerate(pts):
    ax.errorbar([i], [v], yerr=[[v - lo], [hi - v]], fmt="o", ms=5, color=col, lw=1.2, capsize=3)
pred = M["pred"]      # the joint five-filter fit's prediction (repro/out/03_photometry.json, screen.ew14.A.joint.6.predicted.f213_f158)
ax.annotate("", xy=(1.9, pred), xytext=(1.1, M["ratio_A"][0]), arrowprops=dict(arrowstyle="->", color=MUT, lw=.8, ls="--"))
ax.text(-.38, 11.1, f"dashed: star A + {M['screen'][0]} mag\nof dust; the joint fit\npredicts {M['pred']} versus\n{M['ratio_fil'][0]} measured", color=MUT, fontsize=5.2, ha="left", va="top")
ax.set_xticks(range(3)); ax.set_xticklabels([p[0] for p in pts], fontsize=6.3)
T(.47, .2045, "A = SPICY 62599 (its bar: range over\napertures); B = neighbour 1.5″ away", 5.8, MUT); ax.set_xlim(-.5, 2.5); ax.set_ylim(0, 11.5)
ax.set_ylabel("how red: brightness at\n2.13 µm ÷ 1.58 µm", color=MUT, fontsize=6.5)
# panel 3: method, caveats, test
x0 = .715
T(x0, .222, "Method and review", 10.5, weight="bold")
T(x0, .204, "Photometry on public calibrated images; one\ncommand reproduces the image numbers. AI\nreferees caught a wrong comparison star.", 6.4, MUT)
T(x0, .168, "Caveats", 10.5, weight="bold")
T(x0, .150, "No spatially resolved spectrum or velocity of\nthe filament. No period is established for the\nstar. The distance is illustrative (1.5 kpc;\nthree Gaia stars). Not peer reviewed.", 6.4, MUT)
T(x0, .105, "The test that would help most", 9.4, weight="bold")
T(x0, .088, "Webb F212N (2.12 µm; listed as planned in the\nauthor's 9 December 2026 archive query). An\nexcess over the streak's local continuum would\nsupport H₂ emission; continuum alone would fit\nscattered light. A same-epoch continuum filter\nor a spectrum would make it much clearer.", 6.4, MUT)
fig.text(.05, .006, "SPICY 62599 · RA 17h46m01.67s Dec −28°35′54″ (J2000) · Independent analysis with AI assistance (Claude; reviewed by GPT and Gemini). Not peer reviewed. Code and note: github.com/rccorley/roman-spicy-62599\n"
         "Top image: NASA, STScI, Caltech/IPAC; Image Processing: A. Pagan, J. DePasquale, D. Fadda (STScI), R. Hurt (Caltech/IPAC), M. Rizzo (NASA-GSFC). Close-up: Roman WFI data (program 1054) from MAST at STScI.\n"
         "Light curve: based on data obtained from the ESO Science Archive Facility (doi:10.18727/archive/68).", fontsize=5.2, color=MUT, va="bottom", linespacing=1.35)
fig.savefig(ROOT / "figures/infographic.png", facecolor=BG); print("saved figures/infographic.png")
