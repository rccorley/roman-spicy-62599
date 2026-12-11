"""Step 2 - cut the 36" box out of the eight Level 3 coadds and bin the F158 tile for the cloud silhouette.

Inputs : data/raw/mast/<the eight products named in p1.DEEP / p1.SHORT>  (about 3.9 GB)
Outputs: repro/out/cutouts.npz      sci_<key>, err_<key>, wht_<key>  (key = f062..f213, f184_short, f213_short)
         repro/out/cutouts_wide.npz 61.6" box in F129/F158/F213 (sci, err) for the field-star comparison
         repro/out/f158_cells.npz   median F158 surface brightness of the whole tile in 50 px (2.75") cells
         repro/out/02_cutouts.json  provenance: file, exposure times, origin pixel, WCS, NaN counts

If the raw coadds are absent but the outputs exist (a clone of the repository without the large files),
the step keeps the existing outputs and says so.
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import numpy as np, p1

CELL = 50      # px per silhouette cell (2.75")

def main():
    products = [(f, n, f) for f, n in p1.DEEP.items()] + [(f, n, f + "_short") for f, n in p1.SHORT.items()]
    missing = [n for _, n, _ in products if not (p1.RAW / "mast" / n).exists()]
    if missing:
        if (p1.OUT / "cutouts.npz").exists() and (p1.OUT / "cutouts_wide.npz").exists() and (p1.OUT / "f158_cells.npz").exists():
            print("02: raw coadds not on disk (%d missing); keeping existing repro/out/cutouts.npz" % len(missing)); return
        sys.exit("02: missing raw coadds and no cached cutouts: run 01_fetch.py --download\n  " + "\n  ".join(missing))
    import asdf
    from astropy.wcs import WCS
    arr, wide, meta = {}, {}, {"products": {}}
    for filt, name, key in products:
        with asdf.open(p1.RAW / "mast" / name) as af:
            r = af["roman"]; m = r["meta"]; wi = m["wcsinfo"]
            w = WCS(naxis=2); w.wcs.ctype = ["RA---TAN", "DEC--TAN"]; w.wcs.crval = [wi["ra_ref"], wi["dec_ref"]]
            w.wcs.crpix = [wi["x_ref"] + 1, wi["y_ref"] + 1]; w.wcs.cdelt = [wi["pixel_scale_ref"], wi["pixel_scale_ref"]]
            x, y = w.all_world2pix(p1.RA0, p1.DEC0, 0); x, y = int(round(float(x))), int(round(float(y)))
            sl = (slice(y - p1.HALF, y + p1.HALF), slice(x - p1.HALF, x + p1.HALF))
            arr["sci_" + key] = np.array(r["data"][sl], dtype=np.float32)
            arr["err_" + key] = np.array(r["err"][sl], dtype=np.float32)
            arr["wht_" + key] = np.array(r["weight"][sl], dtype=np.float32)
            if key in p1.WIDE_FILTERS:      # larger box for the comparison-star photometry of step 3g
                slw = (slice(y - p1.HALF_WIDE, y + p1.HALF_WIDE), slice(x - p1.HALF_WIDE, x + p1.HALF_WIDE))
                wide["sci_" + key] = np.array(r["data"][slw], dtype=np.float32); wide["err_" + key] = np.array(r["err"][slw], dtype=np.float32)
            wcs = dict(crval=[float(wi["ra_ref"]), float(wi["dec_ref"])], crpix_tile=[float(wi["x_ref"]) + 1, float(wi["y_ref"]) + 1],
                       cdelt=float(wi["pixel_scale_ref"]))
            origin = [x - p1.HALF, y - p1.HALF]
            if "wcs" in meta: assert meta["wcs"] == wcs and meta["origin"] == origin, "products are not on one grid"
            meta["wcs"], meta["origin"] = wcs, origin
            ci = m["coadd_info"]
            meta["products"][key] = dict(
                file=name, filter=filt, exposure_time=float(ci["exposure_time"]), max_exposure_time=float(ci["max_exposure_time"]),
                time_first=str(ci["time_first"]), time_last=str(ci["time_last"]), members=[str(s) for s in m["resample"]["members"]],
                software=f'{m["calibration_software_name"]} {m["calibration_software_version"]}',
                skymatch=str(m["cal_step"]["skymatch"]), n_nan=int(np.isnan(arr["sci_" + key]).sum()),
                n_zero_weight=int((arr["wht_" + key] == 0).sum()), median=float(np.nanmedian(arr["sci_" + key])))
            print("02:", key, "origin", origin, "exp %.0f s" % ci["exposure_time"], "NaN px", meta["products"][key]["n_nan"])
            if key == "f158":      # whole-tile cell medians for the Gaia silhouette (step 6)
                full = np.array(r["data"], dtype=np.float32); n = full.shape[0] // CELL
                cells = np.nanmedian(full[:n * CELL, :n * CELL].reshape(n, CELL, n, CELL).swapaxes(1, 2).reshape(n, n, -1), axis=2)
                cmean = np.nanmean(full[:n * CELL, :n * CELL].reshape(n, CELL, n, CELL).swapaxes(1, 2).reshape(n, n, -1), axis=2)
                frac = np.isfinite(full[:n * CELL, :n * CELL]).reshape(n, CELL, n, CELL).swapaxes(1, 2).reshape(n, n, -1).mean(axis=2)
                meta["cells"] = dict(cell_px=CELL, n=int(n), tile_shape=list(full.shape))
                del full
    p1.OUT.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(p1.OUT / "cutouts.npz", **arr)
    np.savez_compressed(p1.OUT / "cutouts_wide.npz", **wide)
    np.savez_compressed(p1.OUT / "f158_cells.npz", median=cells.astype(np.float32), mean=cmean.astype(np.float32), finite_frac=frac.astype(np.float32))
    old = p1.ROOT / "data/derived/darkcloud_cutouts.npz"          # regression check against the first analysis' cutouts
    if old.exists():
        o = np.load(old)
        meta["max_abs_diff_vs_darkcloud_cutouts_npz"] = {f: float(np.nanmax(np.abs(o[f] - arr["sci_" + f]))) for f in p1.FILTERS if f in o.files}
        print("02: max |difference| vs data/derived/darkcloud_cutouts.npz:", meta["max_abs_diff_vs_darkcloud_cutouts_npz"])
    p1.dump(meta, "02_cutouts.json")

if __name__ == "__main__":
    main()
