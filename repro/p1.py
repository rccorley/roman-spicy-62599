"""Shared constants and helpers for the paper-1 reproduction pipeline (repro/NN_*.py).

Everything a step needs to know about the field lives here so that no step carries hand-typed results.
Positions are in *cutout pixels*: the 660 x 660 px (36.3") box cut by 02_cutouts.py from Roman skycell
267m27x35y50; x increases to the EAST, y to the NORTH, 0.055"/px.
"""
import json, pathlib, warnings
import numpy as np

warnings.filterwarnings("ignore")                      # asdf warns about uninstalled Roman schema packages

ROOT = pathlib.Path(__file__).resolve().parents[1]     # the folder that becomes the repository root
RAW = ROOT / "data" / "raw"
OUT = ROOT / "repro" / "out"
FIG = OUT / "figures"

# ---- field definition (inputs, not results) -------------------------------------------------------
SKYCELL = "267m27x35y50"
RA0, DEC0 = 266.5060, -28.5995        # cutout centre (same as the first analysis)
HALF = 330                            # half-size in px
HALF_WIDE = 560                       # half-size of the wide box used only for comparison stars (61.6")
WIDE_FILTERS = ("f129", "f158", "f213")
S = 0.055                             # arcsec per px (coadd pixel scale)
PIX_SR = (S / 206264.806) ** 2        # steradian per px
FILTERS = ["f062", "f106", "f129", "f158", "f184", "f213"]
WL = dict(f062=0.62, f106=1.06, f129=1.29, f158=1.58, f184=1.84, f213=2.13)   # nominal wavelengths, um

# MAST product names (program 1054, Level 3 skycell coadds). "deep" = visit 018, "short" = 60 s visit 017.
DEEP = {
    "f062": "r01054_p_v03003001001018_267m27x35y50_f062_coadd.asdf",
    "f106": "r01054_p_v04005001001018_267m27x35y50_f106_coadd.asdf",
    "f129": "r01054_p_v04006001001018_267m27x35y50_f129_coadd.asdf",
    "f158": "r01054_p_v04007001001018_267m27x35y50_f158_coadd.asdf",
    "f184": "r01054_p_v03008001001018_267m27x35y50_f184_coadd.asdf",
    "f213": "r01054_p_v03009001001018_267m27x35y50_f213_coadd.asdf",
}
SHORT = {
    "f184": "r01054_p_v03008001001017_267m27x35y50_f184_coadd.asdf",
    "f213": "r01054_p_v03009001001017_267m27x35y50_f213_coadd.asdf",
}

# Catalogue identifications (inputs)
VIRAC2_A = 13497304013962             # star A = SPICY 62599 = SSTGC 584613 (near the filament)
VIRAC2_B = 13497304005907             # star B = fan-nebula star
VIRAC2_62589 = 13497304004569         # SPICY 62589 (second nebula)
SPICY_62599 = (266.506905, -28.598272)
STAR_GUESS = {"A": (385, 407), "B": (402, 428)}       # integer starting guesses for centroiding
SPIKE_STAR_GUESS = (495, 375)         # bright star whose diffraction spike crosses the field (visual review)

# Vega zero points (Jy) used only to turn VVV magnitudes into mJy for the absolute flux-scale check
ZP_JY = dict(j=1594.0, h=1024.0, ks=667.0)
EXT_POWER = 2.1                       # A(lambda) ~ lambda^-2.1 near-infrared extinction law
SEED = 20261209                       # all random draws use this seed -> identical output on every run


def load_cutouts():
    """Returns (data, err, meta): dicts keyed by filter (deep) and 'f184_short'/'f213_short'."""
    z = np.load(OUT / "cutouts.npz")
    data = {k[4:]: z[k] for k in z.files if k.startswith("sci_")}
    err = {k[4:]: z[k] for k in z.files if k.startswith("err_")}
    return data, err, json.load(open(OUT / "02_cutouts.json"))


def load_wide():
    """Wide (61.6") cutouts for comparison-star photometry. Wide pixel = cutout pixel + (HALF_WIDE - HALF)."""
    z = np.load(OUT / "cutouts_wide.npz")
    return {k[4:]: z[k] for k in z.files if k.startswith("sci_")}, {k[4:]: z[k] for k in z.files if k.startswith("err_")}, HALF_WIDE - HALF


class CutWCS:
    """Exact TAN projection of the skycell, expressed in cutout pixels (0-based)."""
    def __init__(self, meta):
        from astropy.wcs import WCS
        w = WCS(naxis=2); m = meta["wcs"]
        w.wcs.ctype = ["RA---TAN", "DEC--TAN"]; w.wcs.crval = m["crval"]
        w.wcs.crpix = [m["crpix_tile"][0] - meta["origin"][0], m["crpix_tile"][1] - meta["origin"][1]]
        w.wcs.cdelt = [m["cdelt"], m["cdelt"]]          # +x = east: Roman skycells are not mirrored
        self.w = w
    def sky2pix(self, ra, dec):
        x, y = self.w.all_world2pix(np.atleast_1d(ra), np.atleast_1d(dec), 0); return x, y
    def pix2sky(self, x, y):
        ra, dec = self.w.all_pix2world(np.atleast_1d(x), np.atleast_1d(y), 0); return ra, dec


def centroid(im, x0, y0, h=4):
    """Background-subtracted, positive-clipped first-moment centroid in a (2h+1)^2 window.
    Returns (x, y, ok). ok=False (and the input guess is returned) if the window leaves the image,
    or the clipped sum is zero or non-finite."""
    x0, y0 = int(round(x0)), int(round(y0)); ny, nx = im.shape
    if x0 - 12 < 0 or y0 - 12 < 0 or x0 + 13 > nx or y0 + 13 > ny: return float(x0), float(y0), False
    big = im[y0 - 12:y0 + 13, x0 - 12:x0 + 13]
    if not np.isfinite(big).any(): return float(x0), float(y0), False
    st = np.clip(np.nan_to_num(im[y0 - h:y0 + h + 1, x0 - h:x0 + h + 1] - np.nanpercentile(big, 20), nan=0.0), 0, None)
    tot = st.sum()
    if not np.isfinite(tot) or tot <= 0: return float(x0), float(y0), False
    gy, gx = np.mgrid[-h:h + 1, -h:h + 1]
    return float(x0 + (st * gx).sum() / tot), float(y0 + (st * gy).sum() / tot), True


def aper(im, err, cx, cy, r, rin, rout, exclude=None):
    """Circular-aperture sum minus median-annulus sky. Returns dict(sum, err, n_nan, sky, sky_sd).
    exclude: optional boolean image; True pixels are left out of both the aperture sum and the sky annulus
    (they count as zero excess; n_excluded reports how many aperture pixels were dropped).
    Units: (image unit) x px. err = quadrature of pipeline per-pixel errors in the aperture and the
    sky-level uncertainty (annulus robust scatter / sqrt(n_annulus)) times the aperture area.
    Non-finite pixels inside the aperture are counted in n_nan (they are NOT silently ignored by callers)."""
    ny, nx = im.shape; yy, xx = np.mgrid[0:ny, 0:nx]; d = np.hypot(xx - cx, yy - cy)
    a = d <= r; ann = (d > rin) & (d <= rout) & np.isfinite(im); n_excl = 0
    if exclude is not None: n_excl = int((a & exclude).sum()); a = a & ~exclude; ann = ann & ~exclude
    sky = np.nanmedian(im[ann]); sd = 1.4826 * np.nanmedian(np.abs(im[ann] - sky))
    good = a & np.isfinite(im)
    e2 = np.nansum(err[good] ** 2) + (good.sum() * sd / np.sqrt(max(ann.sum(), 1))) ** 2
    return dict(sum=float(np.sum(im[good] - sky)), err=float(np.sqrt(e2)), n_nan=int(a.sum() - good.sum()),
                n_pix=int(a.sum()), sky=float(sky), sky_sd=float(sd), n_excluded=n_excl)


def mad_sd(x):
    x = np.asarray(x, float); x = x[np.isfinite(x)]
    return float(1.4826 * np.median(np.abs(x - np.median(x)))) if len(x) else float("nan")


def dump(obj, name):
    """Write JSON deterministically (sorted keys, floats rounded to 10 significant figures)."""
    def clean(o):
        if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
        if isinstance(o, (list, tuple)): return [clean(v) for v in o]
        if isinstance(o, (np.bool_, bool)): return bool(o)
        if isinstance(o, (np.integer, int)): return int(o)
        if isinstance(o, (np.floating, float)):
            o = float(o); return None if not np.isfinite(o) else float(f"{o:.10g}")
        if isinstance(o, np.ndarray): return clean(o.tolist())
        return o
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / name
    p.write_text(json.dumps(clean(obj), indent=1, sort_keys=True) + "\n")
    return p


def load(name):
    return json.load(open(OUT / name))
