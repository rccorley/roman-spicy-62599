"""Step 1 - inputs: what the paper needs, what is already cached, what would be downloaded.

Usage:  python -I repro/01_fetch.py              list only; nothing is downloaded (the default, and what run_all.py does)
        python -I repro/01_fetch.py --download   fetch missing MAST products (one-off, cached, >= 2.5 s apart)
        python -I repro/01_fetch.py --write-expected   record sizes and SHA-256 of the present inputs as the reference
        add --no-hash to skip SHA-256 of the large coadds (saves about 10 s)

Outputs: repro/out/01_fetch.json  (status of every input, the list of files a download would fetch)

MAST products are fetched by exact file name through src/mast_get.py (the function that made the existing cache).
Catalogue tables are small and are meant to be committed with the repository; they are NOT re-queried by this
script. Their queries are recorded below. Where the original session did not save the query text the entry is
marked reconstructed=True: the cone/box was recovered from the cached rows themselves.
"""
import sys, pathlib, hashlib, json
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import p1

MAST_URL = "https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/"
CATALOGUES = [
    dict(path="data/raw/archive/gaia_6arcmin.csv", used_by="06", service="ESA Gaia archive TAP (gea.esac.esa.int/tap-server/tap)", reconstructed=True,
         query="SELECT source_id, ra, dec, parallax, parallax_error, phot_g_mean_mag, bp_rp, ruwe, pmra, pmdec FROM gaiadr3.gaia_source "
               "WHERE 1 = CONTAINS(POINT('ICRS', ra, dec), CIRCLE('ICRS', 266.5069, -28.5990, 0.1))",
         note="6 arcmin cone; centre recovered from the cached rows (smallest enclosing circle: 266.50689, -28.59898, r = 5.997 arcmin)"),
    dict(path="data/raw/lit/virac2_darkcloud_sources.csv", used_by="03, 05, 06b", service="ESO catalogue TAP (archive.eso.org/tap_cat)", reconstructed=True,
         query="SELECT * FROM safcat.VVVX_VIRAC_V2_SOURCES WHERE ra BETWEEN 266.49642 AND 266.51556 AND de BETWEEN -28.60790 AND -28.59116",
         note="60 arcsec box centred on 266.5060, -28.5995 (470 rows)"),
    dict(path="data/raw/lit/virac2_darkcloud_lc.csv", used_by="05", service="ESO catalogue TAP (archive.eso.org/tap_cat)", reconstructed=True,
         query="VIRAC2 light-curve table, rows with sourceid IN (13497304013962, 13497304004569); columns sourceid, mjdobs, filter, mag, emag, phot_flag, seeing, chi, ambiguous_match",
         note="the light-curve table name was not recorded by the original session"),
    dict(path="data/raw/lit/spicy_darkcloud.csv", used_by="06b", service="IRSA TAP, table spicy", reconstructed=True, query="cone, 45 arcsec around 266.5069, -28.5983", note="5 rows"),
    dict(path="data/raw/archive/irsa_glimpse2_v2arc.csv", used_by="06b", service="IRSA TAP, table glimpse2_v2arc", reconstructed=True, query="cone, 3 arcsec around 266.506905, -28.598272", note=""),
    dict(path="data/raw/archive/irsa_allwise_p3as_psd.csv", used_by="06b", service="IRSA TAP, table allwise_p3as_psd", reconstructed=True, query="cone, 3 arcsec around 266.506905, -28.598272", note=""),
    dict(path="data/raw/archive/irsa_msxc6.csv", used_by="06b", service="IRSA TAP, table msxc6", reconstructed=True, query="cone around 266.506905, -28.598272", note="radius not recorded"),
    dict(path="data/raw/archive/irsa_higal360clump.csv", used_by="06b", service="IRSA TAP, table higal360clump", reconstructed=True, query="cone around 266.506905, -28.598272", note="radius not recorded"),
    dict(path="data/raw/archive/irsa_fp_psc.csv", used_by="06b", service="IRSA TAP, table fp_psc (2MASS)", reconstructed=True, query="cone, 3 arcsec around 266.506905, -28.598272", note=""),
]
OPTIONAL = [   # outputs of the first version's unsaved code; read only to recompute the tables that version printed
    dict(path="data/derived/darkcloud_filament_colours.json", used_by="03b, 04", note="ten hand-placed ridge points of the first version"),
    dict(path="data/derived/darkcloud_cutouts.npz", used_by="02 (regression check only)", note="cutouts made by the first analysis (not in this repository; identical to sci_* in repro/out/cutouts.npz)"),
]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while (b := f.read(1 << 22)): h.update(b)
    return h.hexdigest()


def main():
    args = set(sys.argv[1:]); do_hash = "--no-hash" not in args
    exp_file = p1.ROOT / "repro" / "expected_inputs.json"; expected = json.load(open(exp_file)) if exp_file.exists() else {}
    items = [dict(path=f"data/raw/mast/{n}", kind="mast", filter=f, visit=v, url=MAST_URL + n, used_by="02") for v, d in (("deep", p1.DEEP), ("short", p1.SHORT)) for f, n in d.items()]
    items += [dict(kind="catalogue", **c) for c in CATALOGUES] + [dict(kind="optional", **c) for c in OPTIONAL]
    if "--download" in args:
        sys.path.insert(0, str(p1.ROOT / "src")); import mast_get
        for it in items:
            if it["kind"] == "mast" and not (p1.ROOT / it["path"]).exists():
                print("01: downloading", it["path"]); mast_get.get(pathlib.Path(it["path"]).name)
    would, problems = [], []
    for it in items:
        f = p1.ROOT / it["path"]; it["present"] = f.exists()
        if it["present"]:
            it["size"] = f.stat().st_size
            if do_hash: it["sha256"] = sha256(f)
            e = expected.get(it["path"])
            if e:
                it["matches_expected"] = bool(e["size"] == it["size"] and (not do_hash or e.get("sha256") in (None, it["sha256"])))
                if not it["matches_expected"]: problems.append(it["path"])
        elif it["kind"] == "mast": would.append(dict(file=pathlib.Path(it["path"]).name, url=it["url"]))
    cut_ok = all((p1.OUT / n).exists() for n in ("cutouts.npz", "cutouts_wide.npz", "f158_cells.npz", "02_cutouts.json"))
    missing_cat = [it["path"] for it in items if it["kind"] == "catalogue" and not it["present"]]
    out = dict(items=items, would_download=would, would_download_total=len(would), cutouts_already_made=cut_ok, missing_catalogues=missing_cat, differs_from_expected=problems,
               policy="MAST downloads: one request per file, cached, >= 2.5 s apart (src/mast_get.py). Catalogue services are not contacted by this pipeline.")
    if "--write-expected" in args:
        exp_file.write_text(json.dumps({it["path"]: dict(size=it["size"], sha256=it.get("sha256")) for it in items if it["present"]}, indent=1, sort_keys=True) + "\n")
        print("01: wrote", exp_file.relative_to(p1.ROOT))
    p1.dump(out, "01_fetch.json")
    n_m = sum(1 for it in items if it["kind"] == "mast"); n_c = sum(1 for it in items if it["kind"] == "catalogue")
    print(f"01: MAST coadds {n_m - len(would)}/{n_m} cached ({sum(it.get('size', 0) for it in items if it['kind'] == 'mast') / 1e9:.2f} GB); catalogue tables {n_c - len(missing_cat)}/{n_c} cached")
    for w in would: print("01: would download", w["file"])
    if problems: print("01: WARNING, differs from repro/expected_inputs.json:", problems)
    if missing_cat: sys.exit("01: missing catalogue tables (they belong in the repository): " + ", ".join(missing_cat))
    if would and not cut_ok: sys.exit("01: raw coadds missing and no cutouts in repro/out: run  python -I repro/01_fetch.py --download")

if __name__ == "__main__":
    main()
