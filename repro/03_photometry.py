"""Step 3 - photometry of the two stars and the filament.

Inputs : repro/out/cutouts.npz (+02_cutouts.json), data/raw/lit/virac2_darkcloud_sources.csv
Outputs: repro/out/03_photometry.json, repro/out/masks.npz (star mask, spike mask)

What it does, in order (every threshold is a named constant below; none was adjusted to reach a paper value):
 a. point-source detection in F158 and F213 -> star mask;  straight streak in F158 -> diffraction-spike mask
 b. centroids of stars A and B, aperture sums at 3, 6, 10 and 30 px with pipeline + sky errors, NaN counts;
    the 30 px sum is also made with every other VIRAC2-catalogued star inside it masked (star B lies 27 px from A)
 c. ridge traced from the F213 image itself, row by row, starting west of star A; length with endpoint range
 d. 8 px ridge boxes every 8 rows; local backgrounds in three placements; boxes touching stars/spike rejected
 e. per-filter filament excess ("Table 1 equivalent"), colours as ratio of medians and median of per-box
    ratios with bootstrap intervals, for each background placement
 f. single extinction screen fitted jointly to F106..F213, against star A and against star B, under two per-box
    error models: the adopted one (larger of doubled pipeline error and empirical scatter) and the empirical
    star-free scatter alone, which is the stricter goodness-of-fit test
 g. Roman vs VVV flux scale on isolated field stars, band by band, and the fading of star A
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, pandas as pd, p1
from scipy.ndimage import median_filter, gaussian_filter, maximum_filter, map_coordinates
from scipy.optimize import minimize, brentq
from scipy.stats import chi2 as chi2dist

# ---- analysis choices -------------------------------------------------------------------------------
DET_FILTERS = ("f158", "f213")   # filters used to find point sources
DET_NSIG = 5.0                   # detection threshold, in robust sigma of the high-pass image in the dark cloud
DET_RING = 5                     # px; a point source must fall below DET_RING_FRAC of its peak everywhere on this ring
DET_RING_FRAC = 0.6
DET_RING_FRAC_SINGLE = 0.35      # a source found in only one of the two filters must be this compact to count as a star
DET_MATCH = 2.0                  # px; a source within this distance in both detection filters is a star
MASK_R0, MASK_RLOG, MASK_RMAX = 4.0, 3.0, 30.0    # star-mask radius = R0 + RLOG*log10(peak/threshold) px
SPIKE_HALF_WIDTH = 5             # px either side of the fitted streak
SPIKE_X = (285, 420)             # x-range over which the straight F158 streak is fitted
SPIKE_SKIP = 18                  # px either side of the ridge start column left out of the streak fit
APER_R = (3, 6, 10, 30)          # aperture radii in px (0.17", 0.33", 0.55", 1.65")
WIDE_R = 30                      # the wide ("all light") aperture
NEIGHBOUR_MASK_R = 10            # px (0.55"); disc masked around each other VIRAC2 star that the wide aperture reaches
BOX_H = 4                        # ridge/background boxes are 2*BOX_H = 8 px = 0.44" on a side
BOX_STEP = 8                     # rows between ridge boxes (boxes do not overlap)
TRACE_SIGMA = 1.5                # px Gaussian smoothing of F213 before tracing
TRACE_START_DY = -10             # first traced row relative to star A (just south of it)
TRACE_START_DX = (-45, -18)      # search window for the ridge in the first row, relative to star A (west)
TRACE_MAX_STEP = 2               # px the ridge may move per row
TRACE_FLANK = (14, 22)           # px either side used as the local level when testing a row
TRACE_STAR_AVOID = 18            # px (1.0"); the trace is not followed closer than this to star A or B (halo)
TRACE_MAX_GAP = 16              # rows of masked pixels the trace may bridge in a straight line
TRACE_PERSIST = 8               # the trace ends when this many consecutive rows fall below the threshold
TRACE_NSIG = (5.0, 3.0, 2.0)     # thresholds: conservative, adopted, generous -> endpoint range
BG_PLACEMENTS = {"ew14": ("ew", 14), "ew20": ("ew", 20), "perp14": ("perp", 14)}
PRIMARY = "ew14"                 # the placement used by the paper's revision (0.77" east and west)
MAX_MASKED_FRAC = 0.25           # a box with more masked pixels than this is rejected
FIL_AVOID = 8                    # px; a background box whose centre is this close to the traced ridge is rejected
CORR_FACTOR = 2.0                # resampled pixels are correlated (0.11" native -> 0.055"); inflates pipeline errors
N_BOOT = 4000
ISO_ARCSEC = 1.0                 # comparison stars: no VIRAC2 or Roman-detected neighbour inside this radius
ISO_PEAK_FRAC = 0.1              # ... counting Roman neighbours brighter than this fraction of the star's peak
CMP_DMAG = 2.5                   # comparison stars lie within this many mag of star A's VVV mean in that band
BANDS = {"j": "f129", "h": "f158", "ks": "f213"}

yy, xx = np.mgrid[0:2 * p1.HALF, 0:2 * p1.HALF]


def highpass(im, size=11):
    return im - median_filter(np.nan_to_num(im, nan=np.nanmedian(im)), size=size)


def detect(im):
    """Point sources: local maxima of the high-pass image that are compact in every direction."""
    hp = highpass(im); sm = gaussian_filter(hp, 1.0)
    dark = im < np.nanpercentile(im, 20); sig = p1.mad_sd(sm[dark]); thr = DET_NSIG * sig
    pk = (maximum_filter(sm, 7) == sm) & (sm > thr)
    ang = np.radians(np.arange(0, 360, 30)); out = []
    for y, x in zip(*np.nonzero(pk)):
        ry, rx = y + DET_RING * np.sin(ang), x + DET_RING * np.cos(ang)
        if rx.min() < 0 or ry.min() < 0 or rx.max() > im.shape[1] - 1 or ry.max() > im.shape[0] - 1: ring = 0.0
        else: ring = map_coordinates(sm, [ry, rx], order=1).max()
        if ring < DET_RING_FRAC * sm[y, x]:
            out.append((float(x), float(y), float(sm[y, x]), float(min(MASK_RMAX, MASK_R0 + MASK_RLOG * np.log10(sm[y, x] / thr))), float(ring / sm[y, x])))
    return np.array(out).reshape(-1, 5), float(thr)


def box_stat(im, mask, x, y, h=BOX_H):
    """Median of unmasked pixels in the 2h x 2h box [y-h:y+h, x-h:x+h]; also masked fraction."""
    x, y = int(round(x)), int(round(y))
    if x - h < 0 or y - h < 0 or x + h > im.shape[1] or y + h > im.shape[0]: return np.nan, 1.0
    v = im[y - h:y + h, x - h:x + h]; m = mask[y - h:y + h, x - h:x + h] | ~np.isfinite(v)
    return (float(np.median(v[~m])) if (~m).any() else np.nan), float(m.mean())


def main():
    sci, err, meta = p1.load_cutouts(); wcs = p1.CutWCS(meta); rng = np.random.default_rng(p1.SEED)
    out = {"config": {k: v for k, v in globals().items() if k.isupper() and isinstance(v, (int, float, str, tuple, dict))}}

    # ---- a. masks -----------------------------------------------------------------------------------
    dets = {f: detect(sci[f]) for f in DET_FILTERS}
    star_mask = np.zeros(sci["f213"].shape, bool); stars = []
    n_drop = 0
    for f, (d, thr) in dets.items():
        other = dets[[g for g in DET_FILTERS if g != f][0]][0]
        for x, y, pk, r, ringfrac in d:
            both = len(other) and np.min(np.hypot(other[:, 0] - x, other[:, 1] - y)) <= DET_MATCH
            if not both and ringfrac > DET_RING_FRAC_SINGLE: n_drop += 1; continue
            star_mask |= np.hypot(xx - x, yy - y) <= r; stars.append((x, y, pk, r, f))
    out["detection"] = {f: dict(n_peaks=int(len(d)), threshold=thr) for f, (d, thr) in dets.items()}
    out["detection"]["n_star_entries_kept"] = len(stars); out["detection"]["n_single_filter_peaks_dropped"] = n_drop
    ax, ay, okA = p1.centroid(sci["f213"], *p1.STAR_GUESS["A"]); bx, by, okB = p1.centroid(sci["f213"], *p1.STAR_GUESS["B"])
    assert okA and okB, "centroid of star A or B failed"
    # straight streak in F158: free line fit (no star assumed), then ask which bright star it points back to
    hp = highpass(sci["f158"], 25); hp[star_mask] = np.nan
    xs = np.arange(SPIKE_X[0], SPIKE_X[1] + 1.0); xs = xs[np.abs(xs - (ax + np.mean(TRACE_START_DX))) > SPIKE_SKIP]
    hp0 = np.nan_to_num(hp, nan=0.0); wgt = np.isfinite(hp).astype(float); best = (-np.inf, 0, 0); scores = []
    for slope in np.arange(-0.6, 0.6001, 0.005):
        for y330 in np.arange(330, 420.01, 0.5):
            ys = y330 + slope * (xs - 330)
            v = map_coordinates(hp0, [ys, xs], order=1); w = map_coordinates(wgt, [ys, xs], order=1)
            g = w > 0.99
            if g.sum() < 0.6 * len(xs): continue
            sc = float(np.median(v[g])); scores.append(sc)
            if sc > best[0]: best = (sc, float(slope), float(y330))
    sc, slope, y330 = best
    spike_mask = np.abs((yy - (y330 + slope * (xx - 330))) / np.sqrt(1 + slope ** 2)) <= SPIKE_HALF_WIDTH
    bright = sorted(stars, key=lambda s: -s[2])[:40]
    cand = [(abs(s[1] - (y330 + slope * (s[0] - 330))) / np.sqrt(1 + slope ** 2), s) for s in bright]
    dmin, src = min(cand, key=lambda c: c[0] if c[1][2] > 20 * dets["f158"][1] else 1e9)
    gx, gy = p1.SPIKE_STAR_GUESS
    out["spike"] = dict(slope_dy_dx=slope, y_at_x330=y330, score_MJysr=sc, score_z=float((sc - np.median(scores)) / p1.mad_sd(scores)),
                        position_angle_deg_from_east_axis=float(np.degrees(np.arctan(slope))), half_width_px=SPIKE_HALF_WIDTH,
                        nearest_bright_star_on_line=dict(x=src[0], y=src[1], offset_px=float(dmin), detected_in=src[4]),
                        offset_px_of_line_from_reviewer_star_495_375=float(abs(gy - (y330 + slope * (gx - 330))) / np.sqrt(1 + slope ** 2)))
    mask = star_mask | spike_mask
    np.savez_compressed(p1.OUT / "masks.npz", star=star_mask, spike=spike_mask,
                        stars=np.array([(s[0], s[1], s[2], s[3]) for s in stars]))

    # ---- b. stars A and B ---------------------------------------------------------------------------
    cat = pd.read_csv(p1.RAW / "lit/virac2_darkcloud_sources.csv")
    cat["x"], cat["y"] = wcs.sky2pix(cat.ra.values, cat.de.values)
    sx, sy = wcs.sky2pix(*p1.SPICY_62599)
    out["stars"] = {}
    for n, (cx, cy) in {"A": (ax, ay), "B": (bx, by)}.items():
        ra, dec = wcs.pix2sky(cx, cy)
        d = np.hypot(cat.x - cx, cat.y - cy) * p1.S; i = d.idxmin()
        ph = {r: {f: p1.aper(sci[f], err[f], cx, cy, r, r + 4, r + 8) for f in p1.FILTERS} for r in APER_R}
        rat = {r: {a + "_" + b: ph[r][a]["sum"] / ph[r][b]["sum"] for a, b in (("f158", "f129"), ("f184", "f158"), ("f213", "f158"))} for r in APER_R}
        rat_err = {r: {a + "_" + b: abs(ph[r][a]["sum"] / ph[r][b]["sum"]) * np.hypot(ph[r][a]["err"] / ph[r][a]["sum"], ph[r][b]["err"] / ph[r][b]["sum"])
                       for a, b in (("f158", "f129"), ("f184", "f158"), ("f213", "f158"))} for r in APER_R}
        out["stars"][n] = dict(x=cx, y=cy, ra=float(ra[0]), dec=float(dec[0]), aperture=ph, ratios=rat, ratios_err=rat_err,
                               flux_mJy={r: {f: ph[r][f]["sum"] * 1e9 * p1.PIX_SR for f in p1.FILTERS} for r in APER_R},
                               peak_MJysr={f: float(np.nanmax(sci[f][int(round(cy)) - 2:int(round(cy)) + 3, int(round(cx)) - 2:int(round(cx)) + 3])) for f in p1.FILTERS},
                               n_nan_r10=int(sum(ph[10][f]["n_nan"] for f in p1.FILTERS)),
                               sep_from_SPICY_62599_arcsec=float(np.hypot(sx[0] - cx, sy[0] - cy) * p1.S),
                               virac2=dict(sourceid=int(cat.sourceid[i]), sep_arcsec=float(d[i]), j=float(cat.phot_j_mean_mag[i]), h=float(cat.phot_h_mean_mag[i]),
                                           ks=float(cat.phot_ks_mean_mag[i]), parallax=float(cat.parallax[i]), parallax_error=float(cat.parallax_error[i])))
    out["stars"]["A_B_separation_arcsec"] = float(np.hypot(ax - bx, ay - by) * p1.S)
    A, B = out["stars"]["A"], out["stars"]["B"]
    # Wide aperture on star A with catalogued neighbours masked. VVV resolved these as separate sources, so their
    # light was not in star A's VVV magnitude and should not be in the Roman sum compared with it. Masked pixels
    # are left out (no fill), so this sum slightly undercounts star A's own halo under the discs.
    dA = np.hypot(cat.x - ax, cat.y - ay)
    nb = cat[(dA < WIDE_R + NEIGHBOUR_MASK_R) & (cat.sourceid != p1.VIRAC2_A)]
    nb_mask = np.zeros(sci["f213"].shape, bool); nb_list = []
    for q in nb.itertuples():
        qx, qy, okq = p1.centroid(sci["f213"], q.x, q.y)
        if not okq or np.hypot(qx - q.x, qy - q.y) > 4: qx, qy = float(q.x), float(q.y)
        if q.sourceid == p1.VIRAC2_B: qx, qy = bx, by          # star B: use the centroid already measured above
        nb_mask |= np.hypot(xx - qx, yy - qy) <= NEIGHBOUR_MASK_R
        nb_list.append(dict(sourceid=int(q.sourceid), x=qx, y=qy, sep_from_starA_arcsec=float(np.hypot(qx - ax, qy - ay) * p1.S), ks=float(q.phot_ks_mean_mag)))
    wm = {f: p1.aper(sci[f], err[f], ax, ay, WIDE_R, WIDE_R + 4, WIDE_R + 8, exclude=nb_mask) for f in p1.FILTERS}
    A["wide_masked"] = dict(radius_px=WIDE_R, neighbour_mask_radius_px=NEIGHBOUR_MASK_R, masked_neighbours=nb_list, aperture=wm,
                            flux_mJy={f: wm[f]["sum"] * 1e9 * p1.PIX_SR for f in p1.FILTERS},
                            fraction_of_aperture_masked=float(wm["f213"]["n_excluded"] / (wm["f213"]["n_excluded"] + wm["f213"]["n_pix"])),
                            starB_r10_flux_over_starA_unmasked_wide_flux={f: B["flux_mJy"][10][f] / A["flux_mJy"][WIDE_R][f] for f in p1.FILTERS})

    # ---- c. ridge trace on F213 ---------------------------------------------------------------------
    w = (~mask & np.isfinite(sci["f213"])).astype(float)
    sm = gaussian_filter(np.nan_to_num(sci["f213"]) * w, TRACE_SIGMA) / np.maximum(gaussian_filter(w, TRACE_SIGMA), 1e-6)
    sm[gaussian_filter(w, TRACE_SIGMA) < 0.3] = np.nan
    def contrast(x, y):
        x, y = int(round(x)), int(round(y))
        if y < 0 or y >= sm.shape[0] or x - TRACE_FLANK[1] < 0 or x + TRACE_FLANK[1] >= sm.shape[1]: return np.nan
        # a ridge must stand above BOTH sides; comparing with the brighter side stops the trace from
        # climbing a brightness gradient (the edge of the cloud) once the filament has faded
        wst, est = sm[y, x - TRACE_FLANK[1]:x - TRACE_FLANK[0] + 1], sm[y, x + TRACE_FLANK[0]:x + TRACE_FLANK[1] + 1]
        sides = [np.nanmedian(v) for v in (wst, est) if np.isfinite(v).sum() >= 3]
        return sm[y, x] - max(sides) if sides else np.nan
    # noise of that contrast statistic: same formula at star-free positions inside the dark cloud, away from the ridge
    lvl = median_filter(np.nan_to_num(sci["f158"], nan=np.nanmedian(sci["f158"])), size=41)
    dark = lvl < np.nanpercentile(lvl, 35)
    clear = gaussian_filter((~mask).astype(float), 8) > 0.98
    y0 = int(round(ay)) + TRACE_START_DY
    lo, hi = int(round(ax)) + TRACE_START_DX[0], int(round(ax)) + TRACE_START_DX[1]
    x0 = lo + int(np.nanargmax(sm[y0, lo:hi + 1]))
    def trace(direction):
        # rows hidden by the mask (spike crossing, a star) are bridged in a straight line for at most
        # TRACE_MAX_GAP rows; a longer masked stretch ends the trace (this is what stops it at star A/B)
        path, x, y, gap = [], x0, y0, 0
        while 0 < y < sm.shape[0] - 1 and len(path) <= 200:
            seg = sm[y, x - TRACE_MAX_STEP:x + TRACE_MAX_STEP + 1]
            if min(np.hypot(x - ax, y - ay), np.hypot(x - bx, y - by)) < TRACE_STAR_AVOID: break    # halo of A or B
            if not np.isfinite(sm[y, x]) or not np.isfinite(seg).any():
                gap += 1
                if gap > TRACE_MAX_GAP: path = path[:len(path) - (gap - 1)]; break
                path.append((x, y, np.nan)); y += direction; continue
            gap = 0
            x = x - TRACE_MAX_STEP + int(np.nanargmax(seg)); path.append((x, y, contrast(x, y))); y += direction
        return path
    down, up = trace(-1), trace(+1)[1:]
    far = np.ones(sm.shape, bool)
    for x, y, _ in down[:120] + up[:40]: far &= np.hypot(xx - x, yy - y) > 30
    ctrl_pos = [(x, y) for y in range(30, 630, 6) for x in range(30, 630, 6) if dark[y, x] and clear[y, x] and far[y, x]]
    cvals = np.array([contrast(x, y) for x, y in ctrl_pos]); sig_c = p1.mad_sd(cvals)
    def end_index(path, nsig):
        below = 0
        for i, (_, _, c) in enumerate(path):
            if np.isfinite(c): below = below + 1 if c < nsig * sig_c else 0      # masked rows are neutral
            if below >= TRACE_PERSIST:
                j = i - TRACE_PERSIST
                while j > 0 and not np.isfinite(path[j][2]): j -= 1            # do not end on a bridged row
                return j
        j = len(path) - 1
        while j > 0 and not (np.isfinite(path[j][2]) and path[j][2] >= nsig * sig_c): j -= 1
        return j
    ends = {ns: (end_index(down, ns), end_index(up, ns)) for ns in TRACE_NSIG}
    def plen(pts): return float(sum(np.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]) for i in range(len(pts) - 1)))
    def smooth_path(pts):          # 9-row running mean of x so that pixel-stepping does not inflate the length
        xs_ = np.array([p[0] for p in pts], float); k = np.ones(9) / 9
        xs_s = np.convolve(np.pad(xs_, 4, mode="edge"), k, mode="valid"); return [(xs_s[i], pts[i][1]) for i in range(len(pts))]
    tr = {}
    for ns, (ed, eu) in ends.items():
        pts = [(x, y) for x, y, _ in up[:max(eu, -1) + 1][::-1]] + [(x, y) for x, y, _ in down[:max(ed, 0) + 1]]
        L = plen(smooth_path(pts)); top, bot = pts[0], pts[-1]
        tr[str(ns)] = dict(n_rows=len(pts), top=top, bottom=bot, path_length_px=L, path_length_arcsec=L * p1.S,
                           gap_top_to_starA_px=float(np.hypot(top[0] - ax, top[1] - ay)),
                           straight_line_starA_to_bottom_px=float(np.hypot(bot[0] - ax, bot[1] - ay)),
                           total_from_starA_px=L + float(np.hypot(top[0] - ax, top[1] - ay)))
        tr[str(ns)]["total_from_starA_arcsec"] = tr[str(ns)]["total_from_starA_px"] * p1.S
    adopted = str(TRACE_NSIG[1]); ed, eu = ends[TRACE_NSIG[1]]
    path = [(x, y, c) for x, y, c in up[:max(eu, -1) + 1][::-1]] + down[:max(ed, 0) + 1]
    out["ridge"] = dict(start=(x0, y0), contrast_noise_MJysr=sig_c, n_control=int(len(cvals)), by_threshold=tr, adopted_threshold_sigma=TRACE_NSIG[1],
                        path=[(int(x), int(y), c, (c / sig_c if np.isfinite(c) else np.nan)) for x, y, c in path],
                        length_arcsec=tr[adopted]["path_length_arcsec"],
                        length_arcsec_range=sorted([tr[str(TRACE_NSIG[0])]["path_length_arcsec"], tr[str(TRACE_NSIG[2])]["path_length_arcsec"]]),
                        length_from_starA_arcsec=tr[adopted]["total_from_starA_arcsec"],
                        length_from_starA_arcsec_range=sorted([tr[str(TRACE_NSIG[0])]["total_from_starA_arcsec"], tr[str(TRACE_NSIG[2])]["total_from_starA_arcsec"]]))

    # ---- d. ridge boxes and backgrounds ----------------------------------------------------------------
    px = np.array([p[0] for p in path], float); py = np.array([p[1] for p in path], float)
    centres = [(int(px[i]), int(py[i])) for i in range(len(path)) if (int(py[i]) - y0) % BOX_STEP == 0]
    def normal(xc, yc):
        sel = np.abs(py - yc) <= 6
        if sel.sum() < 3: return 1.0, 0.0
        dxdy = np.polyfit(py[sel], px[sel], 1)[0]; t = np.array([dxdy, 1.0]) / np.hypot(dxdy, 1.0); return float(t[1]), float(-t[0])
    def flank_centres(xc, yc, kind, dist):
        if kind == "ew": return [(xc - dist, yc), (xc + dist, yc)]
        nx_, ny_ = normal(xc, yc); return [(int(round(xc - dist * nx_)), int(round(yc - dist * ny_))), (int(round(xc + dist * nx_)), int(round(yc + dist * ny_)))]
    def near_ridge(x, y): return bool(np.min(np.hypot(px - x, py - y)) < FIL_AVOID)
    keys = p1.FILTERS + ["f184_short", "f213_short"]
    # control triplets for the empirical noise of (box - mean of two flanks), per filter and placement
    ctrl = {}
    for name, (kind, dist) in BG_PLACEMENTS.items():
        ctrl[name] = {}
        pos = [(x, y) for (x, y) in ctrl_pos if all(box_stat(sci["f213"], mask, bx_, by_)[1] == 0 for bx_, by_ in [(x, y), (x - dist, y), (x + dist, y)])]
        for f in keys:
            v = [box_stat(sci[f], mask, x, y)[0] - 0.5 * (box_stat(sci[f], mask, x - dist, y)[0] + box_stat(sci[f], mask, x + dist, y)[0]) for x, y in pos]
            ctrl[name][f] = dict(sd=p1.mad_sd(v), n=len(v), median=float(np.median(v)))
    out["control_noise"] = ctrl
    boxes = {}
    for name, (kind, dist) in BG_PLACEMENTS.items():
        rows = []
        for xc, yc in centres:
            fl = flank_centres(xc, yc, kind, dist)
            _, mf = box_stat(sci["f213"], mask, xc, yc)
            _, sf = box_stat(sci["f213"], star_mask, xc, yc); _, kf = box_stat(sci["f213"], spike_mask, xc, yc)
            row = dict(x=xc, y=yc, masked_frac=mf, flanks=[], reject=None)
            if mf > MAX_MASKED_FRAC: row["reject"] = "ridge box on " + ("spike" if kf >= sf else "star")
            okf = []
            for fx, fy in fl:
                _, m_ = box_stat(sci["f213"], mask, fx, fy); _, s_ = box_stat(sci["f213"], star_mask, fx, fy); _, k_ = box_stat(sci["f213"], spike_mask, fx, fy)
                why = None
                if m_ > MAX_MASKED_FRAC: why = "spike" if k_ >= s_ else "star"
                elif near_ridge(fx, fy): why = "on filament"
                row["flanks"].append(dict(x=fx, y=fy, masked_frac=m_, reject=why)); okf.append(why is None)
            if row["reject"] is None and not any(okf): row["reject"] = "both backgrounds rejected"
            row["n_flanks"] = int(sum(okf))
            for f in keys:
                v, _ = box_stat(sci[f], mask, xc, yc)
                b = [box_stat(sci[f], mask, fx, fy)[0] for (fx, fy), ok in zip(fl, okf) if ok]
                x_, y_ = xc, yc; e = err[f][y_ - BOX_H:y_ + BOX_H, x_ - BOX_H:x_ + BOX_H]; n = e.size
                e_pipe = CORR_FACTOR * 1.2533 * float(np.sqrt(np.nanmean(e ** 2) / n)) * np.sqrt(1 + 1 / max(len(b), 1))
                e_emp = ctrl[name][f]["sd"] * (1.0 if len(b) == 2 else np.sqrt(4 / 3))
                row[f] = float(v - np.mean(b)) if b and np.isfinite(v) else np.nan
                row[f + "_err"] = float(max(e_pipe, e_emp)); row[f + "_err_pipeline"] = e_pipe; row[f + "_err_empirical"] = float(e_emp)
            rows.append(row)
        boxes[name] = rows
    out["boxes"] = boxes
    okp = [r for r in boxes[PRIMARY] if r["reject"] is None]
    out["error_models"] = dict(note="adopted per-box error = max(CORR_FACTOR x pipeline error, empirical star-free scatter); the ratio below shows which term sets it",
                               median_doubled_pipeline_over_empirical={f: float(np.median([r[f + "_err_pipeline"] / r[f + "_err_empirical"] for r in okp])) for f in p1.FILTERS},
                               n_boxes_where_empirical_is_larger={f: int(sum(r[f + "_err_empirical"] > r[f + "_err_pipeline"] for r in okp)) for f in p1.FILTERS})
    out["rejected_boxes"] = {name: [dict(x=r["x"], y=r["y"], why=r["reject"]) for r in rows if r["reject"]] +
                             [dict(x=fl["x"], y=fl["y"], why="background box: " + fl["reject"], ridge_box=(r["x"], r["y"])) for r in rows for fl in r["flanks"] if fl["reject"]]
                             for name, rows in boxes.items()}

    # ---- e. excess per filter and colours ----------------------------------------------------------
    PAIRS = (("f158", "f129"), ("f184", "f158"), ("f213", "f158"))
    def summarise(rows, filters=p1.FILTERS):
        ok = [r for r in rows if r["reject"] is None]
        if len(ok) < 3: return dict(n_boxes=len(ok))
        v = {f: np.array([r[f] for r in ok]) for f in filters}; e = {f: np.array([r[f + "_err"] for r in ok]) for f in filters}
        n = len(ok); idx = rng.integers(0, n, size=(N_BOOT, n))
        bs = {f: v[f][idx] + rng.normal(size=(N_BOOT, n)) * e[f][idx] for f in filters}
        med = {f: float(np.median(v[f])) for f in filters}; med_bs = {f: np.median(bs[f], axis=1) for f in filters}
        # median_excess_err: measurement error of the median (box errors only).
        # median_excess_spread: bootstrap spread, which also contains the real brightness change along the ridge.
        merr = {f: float(1.2533 * np.median(e[f]) / np.sqrt(n)) for f in filters}
        res = dict(n_boxes=n, median_excess=med, median_excess_err=merr, median_excess_spread={f: float(np.std(med_bs[f])) for f in filters},
                   snr_of_median={f: float(med[f] / merr[f]) for f in filters}, n_boxes_above_3sigma={f: int((v[f] > 3 * e[f]).sum()) for f in filters},
                   typical_box_err={f: float(np.median(e[f])) for f in filters}, ratio_of_medians={}, median_of_box_ratios={})
        for a, b in PAIRS:
            if a not in filters or b not in filters: continue
            r_bs = med_bs[a] / med_bs[b]; r_bs = r_bs[np.isfinite(r_bs)]
            res["ratio_of_medians"][a + "_" + b] = dict(value=med[a] / med[b], p16=float(np.percentile(r_bs, 16)), p84=float(np.percentile(r_bs, 84)),
                                                         frac_bootstrap_denominator_le0=float(np.mean(med_bs[b] <= 0)))
            good = (v[b] > 2 * e[b]) & np.isfinite(v[a])
            if good.sum() >= 3:
                pr = v[a][good] / v[b][good]; gi = np.nonzero(good)[0]; ii = rng.integers(0, len(gi), size=(N_BOOT, len(gi)))
                num = v[a][gi][ii] + rng.normal(size=ii.shape) * e[a][gi][ii]; den = v[b][gi][ii] + rng.normal(size=ii.shape) * e[b][gi][ii]
                m_bs = np.nanmedian(np.where(den > 0, num / den, np.nan), axis=1)
                res["median_of_box_ratios"][a + "_" + b] = dict(value=float(np.median(pr)), p16=float(np.nanpercentile(m_bs, 16)), p84=float(np.nanpercentile(m_bs, 84)),
                                                                n_boxes_denominator_gt_2sigma=int(good.sum()), min=float(pr.min()), max=float(pr.max()))
            else:
                res["median_of_box_ratios"][a + "_" + b] = dict(value=None, n_boxes_denominator_gt_2sigma=int(good.sum()))
        return res
    out["filament"] = {name: summarise(rows) for name, rows in boxes.items()}

    # ---- f. single extinction screen, all bands jointly --------------------------------------------------
    FITB = ["f106", "f129", "f158", "f184", "f213"]; kext = np.array([(p1.WL["f213"] / p1.WL[f]) ** p1.EXT_POWER for f in FITB])
    def screen(rows, star, r, errkey="_err"):
        """Every accepted box, every band F106..F213, fitted at once:
        box_i(band) = C_i x starflux(band) x 10^(-0.4 A213 k(band)); one A213 for all boxes, one scale C_i per box.
        Weights are the per-box errors. The star's own flux errors are common to all boxes and are instead
        explored by repeating the fit for the three aperture radii.
        errkey: "_err" = adopted per-box error (the larger of the doubled pipeline error and the empirical scatter);
        "_err_empirical" = scatter of the same statistic at star-free positions only (smaller, so a stricter test)."""
        ok = [q for q in rows if q["reject"] is None]
        d = np.array([[q[f] for f in FITB] for q in ok]); sg = np.array([[q[f + errkey] for f in FITB] for q in ok])
        s_ = np.array([star["aperture"][r][f]["sum"] for f in FITB])
        def model(a):
            t = s_ * 10 ** (-0.4 * a * kext); C = np.sum(d * t / sg ** 2, axis=1) / np.sum(t ** 2 / sg ** 2, axis=1); return C[:, None] * t[None, :]
        chi = lambda a: float(np.sum((d - model(a)) ** 2 / sg ** 2))
        grid = np.arange(-2.0, 6.001, 0.01); cg = np.array([chi(a) for a in grid]); a0 = grid[int(np.argmin(cg))]
        bestp = minimize(lambda p_: chi(p_[0]), [a0], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-9)); A213 = float(bestp.x[0]); c2 = float(bestp.fun)
        dof = d.size - len(ok) - 1; infl = max(1.0, c2 / dof)       # widen the interval if the model does not fit
        def bound(sign):
            try: return float(brentq(lambda a: chi(a) - c2 - infl, A213, A213 + sign * 6.0))
            except Exception: return None
        m = model(A213); pull = (d - m) / sg; i = {f: j for j, f in enumerate(FITB)}
        md, mm = np.median(d, axis=0), np.median(m, axis=0)
        band_pull = {f: float(np.sum(pull[:, i[f]]) / np.sqrt(len(ok))) for f in FITB}       # ~N(0,1) per band if the screen is right
        return dict(aperture_r_px=r, error_model="adopted" if errkey == "_err" else "empirical", n_boxes=len(ok), A213=A213, A213_lo=bound(-1), A213_hi=bound(+1), chi2=c2, dof=int(dof), p_value=float(chi2dist.sf(c2, dof)),
                    interval_inflated_by_chi2_per_dof=bool(infl > 1.0), band_pull_sigma=band_pull, chi2_by_band={f: float(np.sum(pull[:, i[f]] ** 2)) for f in FITB},
                    predicted={a + "_" + b: float(mm[i[a]] / mm[i[b]]) for a, b in PAIRS}, observed={a + "_" + b: float(md[i[a]] / md[i[b]]) for a, b in PAIRS},
                    predicted_star_colour_after_screen={a + "_" + b: float((s_[i[a]] / s_[i[b]]) * 10 ** (-0.4 * A213 * (kext[i[a]] - kext[i[b]]))) for a, b in PAIRS},
                    f129_pull_sigma=band_pull["f129"], f158_f129_consistent_within_2sigma=bool(abs(band_pull["f129"]) < 2))
    def screen_one_ratio(fil, star, r):      # the paper's test: fit A213 to F213/F158 only, predict the others
        k = lambda wl: (p1.WL["f213"] / wl) ** p1.EXT_POWER; a = star["ratios"][r]; fr = {x: v_["value"] for x, v_ in fil["ratio_of_medians"].items()}
        A213 = 2.5 * np.log10(fr["f213_f158"] / a["f213_f158"]) / (k(1.58) - 1)
        return dict(aperture_r_px=r, A213=float(A213), predicted_f158_f129=float(a["f158_f129"] * 10 ** (0.4 * A213 * (k(1.29) - k(1.58)))), observed_f158_f129=fr["f158_f129"],
                    predicted_f184_f158=float(a["f184_f158"] * 10 ** (0.4 * A213 * (k(1.58) - k(1.84)))), observed_f184_f158=fr["f184_f158"])
    out["screen"] = {}
    for name in BG_PLACEMENTS:
        fil = out["filament"][name]
        if "median_excess" not in fil: continue
        out["screen"][name] = {n: dict(joint={r: screen(boxes[name], st, r) for r in (3, 6, 10)},
                                       joint_empirical_errors={r: screen(boxes[name], st, r, "_err_empirical") for r in (3, 6, 10)}, one_ratio={r: screen_one_ratio(fil, st, r) for r in (3, 6, 10)})
                               for n, st in (("A", A), ("B", B))}

    # ---- g. Roman vs VVV on isolated stars; fading of star A -----------------------------------------------
    # Uses the wide (61.6") cutouts so that enough comparison stars exist, band by band:
    # VVV J vs F129, H vs F158, Ks vs F213. delta = (Roman magnitude on the VVV zero point) - (VVV mean magnitude).
    wsci, werr, off = p1.load_wide()
    wdet = {f: detect(wsci[f])[0] for f in DET_FILTERS}
    sxy = np.vstack([d[:, :3] for d in wdet.values()]); iso_px = ISO_ARCSEC / p1.S; edge = 45
    catw = cat.assign(xw=cat.x + off, yw=cat.y + off); nw = wsci["f213"].shape[0]
    fade = {}
    for band, filt in BANDS.items():
        col = f"phot_{band}_mean_mag"; mA = A["virac2"][band]; counts = {}
        sel = catw[np.isfinite(catw[col]) & catw.xw.between(edge, nw - edge) & catw.yw.between(edge, nw - edge)
                   & ~catw.sourceid.isin([p1.VIRAC2_A, p1.VIRAC2_B])]
        counts["virac2_with_band_in_wide_box"] = int(len(sel))
        sel = sel[np.abs(sel[col] - mA) <= CMP_DMAG]; counts["within_dmag_of_starA"] = int(len(sel))
        keep = []; n_cen = n_iso = n_bad = 0
        for s in sel.itertuples():
            cx, cy, ok = p1.centroid(wsci[filt], s.xw, s.yw)
            if not ok or np.hypot(cx - s.xw, cy - s.yw) > 4: n_cen += 1; continue
            dv = np.hypot(catw.xw - s.xw, catw.yw - s.yw); n_v = int(((dv < iso_px) & (catw.sourceid != s.sourceid)).sum())
            dr = np.hypot(sxy[:, 0] - cx, sxy[:, 1] - cy); me = sxy[dr < 3, 2].max() if (dr < 3).any() else np.nan
            n_r = int(((dr >= 3) & (dr < iso_px) & (sxy[:, 2] > ISO_PEAK_FRAC * me)).sum()) if np.isfinite(me) else 0
            if n_v or n_r: n_iso += 1; continue
            a = p1.aper(wsci[filt], werr[filt], cx, cy, 10, 14, 18)
            if a["n_nan"] or a["sum"] <= 0: n_bad += 1; continue
            keep.append(dict(sourceid=int(s.sourceid), x=cx - off, y=cy - off, mag_vvv=float(getattr(s, col)), hk=float(s.phot_h_mean_mag - s.phot_ks_mean_mag),
                             flux_mJy=a["sum"] * 1e9 * p1.PIX_SR, ferr_mJy=a["err"] * 1e9 * p1.PIX_SR,
                             delta=float(-2.5 * np.log10(a["sum"] * 1e9 * p1.PIX_SR / (p1.ZP_JY[band] * 1e3)) - getattr(s, col))))
        counts.update(rejected_centroid=n_cen, rejected_not_isolated=n_iso, rejected_nan_or_negative=n_bad, kept=len(keep))
        dl = np.array([k["delta"] for k in keep]); n = len(dl)
        res = dict(selection=counts, n_comparison=n, comparison_aperture_arcsec=10 * p1.S, starA_vvv_mean_mag=mA)
        dAB = {}
        for star, nm in ((A, "A"), (B, "B")):
            for r_ap in (10, 30):
                f_ = star["flux_mJy"][r_ap][filt]; mv = star["virac2"][band]
                dAB[(nm, r_ap)] = float(-2.5 * np.log10(f_ / (p1.ZP_JY[band] * 1e3)) - mv) if f_ > 0 and np.isfinite(mv) else np.nan
        eA = {r_ap: abs(A["aperture"][r_ap][filt]["err"] / A["aperture"][r_ap][filt]["sum"]) * 1.0857 for r_ap in (10, 30)}
        fWM = A["wide_masked"]["flux_mJy"][filt]; mvA = A["virac2"][band]
        dWM = float(-2.5 * np.log10(fWM / (p1.ZP_JY[band] * 1e3)) - mvA) if fWM > 0 and np.isfinite(mvA) else np.nan
        eWM = abs(A["wide_masked"]["aperture"][filt]["err"] / A["wide_masked"]["aperture"][filt]["sum"]) * 1.0857
        res.update(starA_delta_r10=dAB[("A", 10)], starA_delta_r30=dAB[("A", 30)], starA_delta_wide_masked=dWM, starA_phot_err_mag_wide_masked=eWM, starA_phot_err_mag_r10=eA[10], starA_phot_err_mag_r30=eA[30],
                   starA_flux_mJy_r10=A["flux_mJy"][10][filt], starA_vvv_flux_mJy=float(p1.ZP_JY[band] * 1e3 * 10 ** (-0.4 * mA)))
        if n >= 3:
            zp = float(np.median(dl)); sc_ = p1.mad_sd(dl); zpe = float(1.2533 * sc_ / np.sqrt(n))
            res.update(zero_point_offset=zp, scatter_mad=sc_, scatter_std=float(np.std(dl, ddof=1)), zero_point_err=zpe,
                       flux_ratio_roman_over_vvv=dict(median=float(10 ** (-0.4 * zp)), p16=float(10 ** (-0.4 * np.percentile(dl, 84))), p84=float(10 ** (-0.4 * np.percentile(dl, 16)))),
                       # star A is one star: its own uncertainty is the star-to-star scatter, plus the zero-point and photon terms
                       fading_mag=dAB[("A", 10)] - zp, fading_err_mag=float(np.sqrt(sc_ ** 2 + zpe ** 2 + eA[10] ** 2)),
                       # wide aperture, other VIRAC2 stars (star B) masked: the value to quote
                       fading_wide_neighbours_masked_mag=dWM - zp, fading_wide_neighbours_masked_err_mag=float(np.sqrt(sc_ ** 2 + zpe ** 2 + eWM ** 2)),
                       # comparison only: the earlier wide sum, which CONTAINS star B (1.49" from star A)
                       fading_all_light_within_1p65_mag=dAB[("A", 30)] - zp, fading_all_light_err_mag=float(np.sqrt(sc_ ** 2 + zpe ** 2 + eA[30] ** 2)),
                       fading_err_terms_mag=dict(star_to_star_scatter=sc_, zero_point=zpe, starA_photometric=eA[10]),
                       starB_minus_field_mag=(dAB[("B", 10)] - zp) if np.isfinite(dAB[("B", 10)]) else np.nan)
            if n >= 8:      # does the offset depend on brightness? (it does in Ks: brighter stars sit higher)
                mv = np.array([k["mag_vvv"] for k in keep]); cf, cov = np.polyfit(mv, dl, 1, cov=True)
                res["magnitude_trend"] = dict(slope_mag_per_mag=float(cf[0]), slope_err=float(np.sqrt(cov[0, 0])), offset_at_starA_vvv_mag=float(np.polyval(cf, mA)),
                                              fading_with_magnitude_trend_mag=float(dAB[("A", 10)] - np.polyval(cf, mA)),
                                              residual_scatter_mad=p1.mad_sd(dl - np.polyval(cf, mv)))
            hk = np.array([k["hk"] for k in keep]); g = np.isfinite(hk)
            if g.sum() >= 8:
                cf, cov = np.polyfit(hk[g], dl[g], 1, cov=True); hkA = A["virac2"]["h"] - A["virac2"]["ks"]
                res["colour_term"] = dict(slope_mag_per_mag_HK=float(cf[0]), slope_err=float(np.sqrt(cov[0, 0])), comparison_HK_range=[float(hk[g].min()), float(hk[g].max())],
                                          starA_HK=float(hkA), fading_with_colour_term_mag=float(dAB[("A", 10)] - np.polyval(cf, hkA)),
                                          extrapolated=bool(hkA > hk[g].max() or hkA < hk[g].min()))
        res["comparison_stars"] = keep
        fade[band + "_" + filt] = res
    out["fading"] = fade
    lc_col = {q: float(cat.loc[cat.sourceid == p1.VIRAC2_A, f"ks_p{q}"].iloc[0]) for q in (0, 5, 95, 100)}
    out["fading"]["starA_vvv_ks_percentiles_catalogue"] = lc_col
    out["fading"]["starA_vvv_ks_std"] = float(cat.loc[cat.sourceid == p1.VIRAC2_A, "phot_ks_std_mag"].iloc[0])

    p1.dump(out, "03_photometry.json")
    # ---- console summary ---------------------------------------------------------------------------
    print("03: stars detected", out["detection"]); print("03: spike", {k: v for k, v in out["spike"].items()})
    for n in "AB": print(f"03: star {n} px ({out['stars'][n]['x']:.2f},{out['stars'][n]['y']:.2f}) ratios r=6:", {k: round(v, 2) for k, v in out['stars'][n]['ratios'][6].items()}, "NaN px r<=10:", out['stars'][n]['n_nan_r10'])
    print("03: ridge start", (x0, y0), "noise", round(sig_c, 3), {k: (v["top"], v["bottom"], round(v["path_length_arcsec"], 2), round(v["total_from_starA_arcsec"], 2)) for k, v in tr.items()})
    for name in BG_PLACEMENTS:
        f_ = out["filament"][name]; print("03:", name, "boxes", f_.get("n_boxes"), "rejected", out["rejected_boxes"][name])
        if "median_excess" in f_:
            print("    median excess", {k: (round(v, 3), round(f_["median_excess_err"][k], 3)) for k, v in f_["median_excess"].items()})
            print("    ratio of medians", {k: (round(v["value"], 2), round(v["p16"], 2), round(v["p84"], 2)) for k, v in f_["ratio_of_medians"].items()})
            print("    median of ratios", {k: ((round(v["value"], 2), round(v["p16"], 2), round(v["p84"], 2), v["n_boxes_denominator_gt_2sigma"]) if v["value"] is not None else None) for k, v in f_["median_of_box_ratios"].items()})
            for n in "AB":
                for jk in ("joint", "joint_empirical_errors"):
                    j = out["screen"][name][n][jk][6]; print(f"    screen vs {n} (r=6, {j['error_model']} errors): A213={j['A213']:.2f} [{j['A213_lo']},{j['A213_hi']}] chi2={j['chi2']:.1f}/{j['dof']} p={j['p_value']:.3g} star colours after screen {({k_: round(v_, 2) for k_, v_ in j['predicted_star_colour_after_screen'].items()})} band pulls {({k_: round(v_, 1) for k_, v_ in j['band_pull_sigma'].items()})}")
    for k, q in fade.items():
        if not isinstance(q, dict) or "n_comparison" not in q: continue
        if "fading_mag" in q: print(f"03: fading {k} n={q['n_comparison']} zp={q['zero_point_offset']:.2f} scatter={q['scatter_mad']:.2f} A fades {q['fading_mag']:.2f} +- {q['fading_err_mag']:.2f} (1.65in aperture, neighbours masked: {q['fading_wide_neighbours_masked_mag']:.2f}; unmasked, includes star B: {q['fading_all_light_within_1p65_mag']:.2f}) B-field {q['starB_minus_field_mag']:.2f} colour-term:", q.get("colour_term", {}).get("fading_with_colour_term_mag"), q["selection"])
        else: print(f"03: fading {k} n={q['n_comparison']} (too few comparison stars)", q["selection"])

if __name__ == "__main__":
    main()
