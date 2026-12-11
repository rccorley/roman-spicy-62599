"""Share cards -> figures/cards/card1..7.png (1080 x 1350, one idea per card, large type for phone screens).
1 NASA's whole released image with the spot marked (hook); 2 calibrated close-up; 3-5 NASA's colour image, zooming back out to the whole image; 6 what was measured; 7 the readings and the test.
Numbers are the same dictionaries as tools/make_infographic.py (pipeline values); locator pixel bookkeeping as in tools/make_locator.py.
Run from the repo root: python -I tools/make_cards.py
"""
import json, pathlib, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parents[1]; SRC = ROOT / "figures/locator_src"; OUT = ROOT / "figures/cards"; OUT.mkdir(exist_ok=True)
plt.rcParams["font.family"] = "sans-serif"; plt.rcParams["font.sans-serif"] = ["Helvetica", "Arial", "DejaVu Sans"]
BG, FG, MUT, Y, C, LINE = "#0e1016", "#f2f2f2", "#a9afbd", "#ffd43b", "#78e6ff", "#3a4050"
M = dict(length=4.56, gap=1.96, ratio_fil=8.6, ratio_A=5.5)                                  # repro/out/03_photometry.json
FADE = dict(n=63, k_as=1, c_n="1,280", c_as=0)                                              # fading/out/results.json
ODDS = [(40, "#f59f00", "Young star:\nlit wall of an\noutflow cavity\n40%"), (15, "#c97a00", "Young\nstar: lit\ndust lane\n15%"),
        (30, "#4dabf7", "Young star:\nglowing gas (jet),\nalone or mixed\n30%"), (15, "#868e96", "Evolved\n(old) star\n15%")]
NASA = "\nImage: NASA, STScI, Caltech/IPAC; Image Processing: A. Pagan, J. DePasquale, D. Fadda (STScI), R. Hurt (Caltech/IPAC), M. Rizzo (NASA-GSFC)."
ROMAN = "Roman WFI data (program 1054) from MAST at STScI."
REPO = "A candidate; not peer reviewed · github.com/rccorley/roman-spicy-62599"
m = json.load(open(SRC / "meta.json")); W, H, nat = m["W"], m["H"], m["arcsec_per_px"]

def card(n, title, sub, credit, labels="Labels added by the author. "):
    fig = plt.figure(figsize=(5.4, 6.75), dpi=200, facecolor=BG)
    fig.text(.06, .965, title, fontsize=17, color=FG, fontweight="bold", va="top", linespacing=1.12)
    if sub: fig.text(.06, .965 - .043 * (title.count("\n") + 1) - .012, sub, fontsize=9.6, color=MUT, va="top", linespacing=1.3)
    fig.text(.06, .022, (labels + credit if credit else "") + ("\n" if credit else "") + REPO, fontsize=5.6, color=MUT, va="bottom", linespacing=1.45)
    fig._n = n; return fig
def save(fig): fig.savefig(OUT / f"card{fig._n}.png", facecolor=BG); plt.close(fig); print(f"saved figures/cards/card{fig._n}.png")
def img_ax(fig, top=.80, bottom=.075):
    h = top - bottom; w = h * 6.75 / 5.4                      # square image area
    w = min(w, .88); h = w * 5.4 / 6.75
    ax = fig.add_axes([.5 - w / 2, top - h, w, h]); ax.axis("off"); return ax

# 1. hook: calibrated F213 close-up
fig = card(2, "Zoom in: a curved streak of light\nnear a fading star", "Roman Space Telescope, infrared (2.1 µm), calibrated data.\nNorth up, east left.", ROMAN)
im = np.load(ROOT / "repro/out/cutouts.npz")["sci_f213"][290:450, 300:460][:, ::-1]; fx = lambda x: 460 - x - 1
bg = np.nanpercentile(im, 5); s = np.nanpercentile(im, 99.6) - bg
ax = img_ax(fig); ax.imshow(np.arcsinh((im - bg) / (0.012 * s)), origin="lower", cmap="inferno")
ax.annotate("star", xy=(fx(385) - 3, 117 + 4), xytext=(fx(385) - 42, 117 + 30), color=C, fontsize=15, fontweight="bold", arrowprops=dict(arrowstyle="-", color=C, lw=1.6))
ax.annotate("streak", xy=(fx(356) + 4, 82), xytext=(fx(356) + 20, 82 + 42), color=Y, fontsize=15, fontweight="bold", arrowprops=dict(arrowstyle="-", color=Y, lw=1.6))
ax.plot([8, 8 + 2 / 0.055], [7, 7], color="w", lw=2.2); ax.text(8, 10.5, "2 arcseconds", color="w", fontsize=10)
ax.text(152, 7, f"streak: {M['length']:.1f} arcseconds long,\n{M['gap']:.0f} arcseconds from the star", color="w", fontsize=9, ha="right", va="bottom", linespacing=1.3)
save(fig)

# 2. NASA colour image, close (same crop as tools/make_locator.py)
fig = card(3, "The same spot in NASA's\nreleased colour image", f"{450 * nat:.0f} arcseconds across: about 1/36 of the full Moon's width.", NASA, "Crop, box and labels added by the author. ")
close = Image.open(SRC / "close.jpg").crop((195, 230, 645, 680)).resize((900, 900), Image.LANCZOS)
ax = img_ax(fig); ax.imshow(close)
ax.plot([445, 445], [477, 540], color=Y, lw=2); ax.text(445, 548, "curved red streak", color=Y, fontsize=11, fontweight="bold", ha="center", va="top")
ax.plot([484, 484], [426, 362], color=C, lw=2); ax.text(496, 372, "star SPICY 62599", color=C, fontsize=11, fontweight="bold", ha="left", va="center")
save(fig)

# 3. zoom out: 53 arcminutes
midnat = 900 * 32
fig = card(4, "Zoom back out: a dark dust cloud\nin front of the Galactic centre", f"{midnat * nat / 60:.0f} arcminutes across: a little under two full Moons.", NASA, "Crop, box and labels added by the author. ")
ax = img_ax(fig); ax.imshow(Image.open(SRC / "mid.jpg"))
mx, my, b = 450 + (420 - 450) / 32, 450 + (455 - 450) / 32, 450 / 32 / 2
ax.add_patch(Rectangle((mx - b, my - b), 2 * b, 2 * b, fill=False, ec=Y, lw=1.6))
ax.annotate("previous image\nfits in this box", xy=(mx + b, my - b), xytext=(mx + 95, my - 120), color=Y, fontsize=11, fontweight="bold", arrowprops=dict(arrowstyle="-", color=Y, lw=1.4))
save(fig)

# 4. zoom out: the whole released image
full = Image.open(SRC / "full.jpg"); hw = midnat / W * full.width / 2; hh = midnat / H * full.height / 2
fig = card(1, "One spot in NASA's image\nof 300 million stars", f"NASA's Roman telescope image of the Milky Way's centre is {W * nat / 3600:.0f} degrees wide:\ntwo fingers held at arm's length. The spot is about 1/1000th of that width.", NASA, "Marker and label added by the author. ")
ax = img_ax(fig); ax.imshow(full); ax.set_aspect("equal")
fx0, fy0, g, L = m["fx"], m["fy"], 9, 46                     # crosshair: four ticks that stop short of the position
for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)): ax.plot([fx0 + dx * g, fx0 + dx * L], [fy0 + dy * g, fy0 + dy * L], color=Y, lw=2.2)
ax.text(fx0 + L + 12, fy0, "the spot is here,\nfar smaller than this mark", color=Y, fontsize=11, fontweight="bold", ha="left", va="center", linespacing=1.25)
save(fig)

# 5. zoom back out to the whole released image, with the previous card's field boxed
fig = card(5, "Zoom out again: back to NASA's\nwhole image of the Milky Way's centre", f"{W * nat / 3600:.0f} degrees wide, about 300 million stars. The streak is about\n1/2,300 of the image's width.", NASA, "Box and label added by the author. ")
ax = img_ax(fig); ax.imshow(full); ax.set_aspect("equal")
ax.add_patch(Rectangle((m["fx"] - hw, m["fy"] - hh), 2 * hw, 2 * hh, fill=False, ec=Y, lw=1.8))
ax.annotate("previous image\nfits in this box", xy=(m["fx"] + hw, m["fy"] - hh), xytext=(m["fx"] + hw + 60, m["fy"] - hh - 110), color=Y, fontsize=11, fontweight="bold", arrowprops=dict(arrowstyle="-", color=Y, lw=1.4))
save(fig)

# 5. what was measured
fig = card(6, "What the measurements say", "Plain answers; the numbers and code are in the repository.", "")
rows = [("How long is the streak?", f"About {M['length']:.1f} arcseconds: roughly 6,800 times\nthe Earth–Sun distance, if it is 4,900 light-years away"),
        ("Does it touch the star?", f"Not shown. The traced part ends {M['gap']:.0f} arcseconds\nfrom the star"),
        ("Is it the star's own light?", "Redder than the star, as starlight looks after\npassing through dust"),
        ("Does dust alone explain it?", "Mostly: one filter is brighter than dust\nalone predicts"),
        ("Did the star change?", "About 3 to 4 times fainter in 2026 than its\n2010–18 average"),
        ("How unusual is that?", f"Rare: {FADE['k_as']} of {FADE['n']} similar stars faded as much;\nnone of {FADE['c_n']} matched ordinary stars did"),
        ("Already known?", "No entry for this streak in the catalogues searched")]
y = .85
for q, a in rows:
    fig.add_artist(plt.Line2D([.06, .94], [y + .012, y + .012], color=LINE, lw=.6))
    fig.text(.06, y, q, fontsize=9.2, color=MUT, va="top"); fig.text(.06, y - .027, a, fontsize=11.6, color=FG, fontweight="bold", va="top", linespacing=1.25)
    y -= .027 + .031 * (a.count("\n") + 1) + .026
save(fig)

# 6. readings and the test
fig = card(7, "What could it be?", "The author's personal judgments, not a measurement;\nassuming the streak is real and belongs to the star.", "")
ax = fig.add_axes([.06, .70, .88, .125]); ax.set_xlim(0, 100); ax.set_ylim(0, 1); ax.axis("off"); x = 0
for wd, col, lab in ODDS:
    ax.add_patch(Rectangle((x + .4, 0), wd - .8, 1, color=col)); ax.text(x + wd / 2, .5, lab, ha="center", va="center", fontsize=8.6 if wd > 20 else 7.2, color="#101010", fontweight="bold", linespacing=1.25); x += wd
fig.text(.06, .682, "55%: a young star with starlight bouncing off dust", fontsize=10.5, color="#f59f00", fontweight="bold", va="top")
fig.text(.06, .625, "Why the estimate moved from 60% jet to 30%", fontsize=13, color=FG, fontweight="bold", va="top")
CHK = [("Wrong comparison star.", f"The first analysis compared the streak with a neighbour\n1.5 arcseconds away. Against the right star: the streak is {M['ratio_fil']} times\nbrighter at 2.13 than at 1.58 microns, the star {M['ratio_A']} times."),
       ("Dust accounts for most of that gap.", "Dimming the star's own light with 0.6 magnitudes of extra\ndust predicts 9.1 times. One filter still runs brighter than that."),
       ("No gas detection on record.", "A 2013 survey that maps glowing hydrogen (UWISH2) lists\nnothing at this position."),
       ("No visible join.", f"Traced from the image, the streak ends {M['gap']:.0f} arcseconds from the\nstar, and a straight line along its near end misses the star.")]
y = .582
for hd, tx in CHK:
    fig.text(.06, y, hd, fontsize=9.4, color=FG, fontweight="bold", va="top"); fig.text(.06, y - .0235, tx, fontsize=8.6, color=MUT, va="top", linespacing=1.35)
    y -= .0235 + .0215 * (tx.count("\n") + 1) + .016
fig.text(.06, y - .012, "The test that would help most", fontsize=13, color=FG, fontweight="bold", va="top")
fig.text(.06, y - .050, "The Webb telescope has a planned image of this spot in a narrow\nfilter where hydrogen gas glows. If the streak stands out there, that\npoints to gas. If not, reflected starlight stays the best reading.\nA spectrum would make it much clearer.", fontsize=8.6, color=MUT, va="top", linespacing=1.35)
save(fig)
