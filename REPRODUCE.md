# Reproducing the numbers

The image measurements in `paper/paper.md` are computed by the numbered scripts in `repro/`. The last step
writes `paper1_numbers.md`, which holds two audits. Part A searches the note for a set of selected formatted
pipeline results (the count is printed in the file). Part B compares against historical drafts. Archive
statements and the separate fading comparison have different provenance. The manifest hashes the original
inputs listed in it.

In more detail: Part A formats each selected pipeline value the way the current note prints it and looks for
that string anywhere in the text of `paper/paper.md`. A hit does not verify the claim around the number, every
occurrence of it, the figures, or the comparison denominators, and a missing string is printed without making
the run fail. Part B puts the pipeline value next to the value printed in the **earlier drafts** of the note
(the first version and its post-review revision), with a mechanical match flag. Nothing in the pipeline was
adjusted to hit a draft value; where the two differ Part B says so, and the current note uses the pipeline
value.

Section 3.7 of the note (how common such a fade is among other candidates) comes from a separate set of
scripts in `fading/`. They need about 1.4 GB of downloads, were run once, and are **not** part of the command
below; see [`fading/README.md`](fading/README.md).

## One command

```
python -I repro/run_all.py
```

Run it from the repository root. `python` here stands for a Python 3.12 that has the packages in
`requirements.txt`; if you made the virtual environment described below, type `.venv/bin/python` in its
place. `-I` keeps the run isolated from your environment. The run uses no network. Exit code 0 means every
step finished.

- Run time: about 2.5 minutes on an Apple-silicon desktop (most of it is the 2 x 2000 periodogram shuffles).
- Deterministic: all random draws use the fixed seed in `repro/p1.py`; repeated runs give a byte-identical
  `paper1_numbers.json`. PNG figures can differ in their bytes on another system (fonts, library versions).
- Run single steps with `python -I repro/run_all.py 3 8` (step numbers) or call a script directly.
- All paths are relative to the repository root; the folder name does not matter.

## From scratch

1. Make an environment with plain Python: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt`
   (or, if you use `uv`: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt`).
2. Optional: `.venv/bin/python -I repro/01_fetch.py --download` fetches the eight Roman coadds (3.8 GB) from
   MAST into `data/raw/mast/` (ignored by git): one request per file, never re-fetched, at least 2.5 s apart.
   Without `--download` the step only lists what is cached and what it would fetch (`repro/out/01_fetch.json`).
   After a download, step 2 rebuilds the cutouts and `repro/out/02_cutouts.json` loses one regression-check
   entry, so `git status` will show that file as changed.
3. `.venv/bin/python -I repro/run_all.py`
4. Optional: `.venv/bin/python -I tools/make_infographic.py` and `.venv/bin/python -I tools/make_locator.py`
   rebuild the two images in `figures/`. They use Helvetica or Arial if installed and fall back to DejaVu
   Sans, so the text can look slightly different on another system.

The repository carries `repro/out/cutouts.npz`, `cutouts_wide.npz` and `f158_cells.npz` (62 MB). With them step 2
can be skipped: `02_cutouts.py` notices the coadds are absent and keeps the existing cutouts, and steps 3–8 run
from them. The small catalogue tables under `data/raw/archive/` and `data/raw/lit/` are committed; the pipeline
never contacts a catalogue service.

`repro/expected_inputs.json` holds the size and SHA-256 of the original inputs listed in it, as used on
2026-12-09; step 1 warns if a present file differs. It does not cover every committed cutout that the offline
route reads. (It also lists `data/derived/darkcloud_cutouts.npz`, the first analysis' cutouts, which
are not in this repository; they were verified identical to the `sci_*` arrays in `repro/out/cutouts.npz`, and
step 2 skips that regression check when the file is absent.)

## Steps

| Step | Script | Reads | Writes (under `repro/out/` unless noted) |
|---|---|---|---|
| 1 | `01_fetch.py` | file system | `01_fetch.json`: status, sizes, hashes, files a download would fetch, the catalogue queries |
| 2 | `02_cutouts.py` | 8 coadds in `data/raw/mast/`, if present | `cutouts.npz` (36" box, six filters + two 60 s visits; science, error, weight), `cutouts_wide.npz` (62" box, F129/F158/F213), `f158_cells.npz` (whole tile in 2.75" cells), `02_cutouts.json` |
| 3 | `03_photometry.py` | cutouts, VIRAC2 source table | `03_photometry.json`, `masks.npz` |
| 3b | `03b_first_version.py` | cutouts, the first draft's ridge points | `03b_first_version.json` (the first draft's Tables 1 and 2, recomputed) |
| 4 | `04_visits.py` | step 3, cutouts | `04_visits.json` |
| 5 | `05_variability.py` | VIRAC2 light curves and source table | `05_variability.json`, `05_periodograms.npz` |
| 6 | `06_gaia_distance.py` | `f158_cells.npz`, Gaia cone | `06_gaia.json`, `06_gaia_on_cloud_rows.csv`, `06_silhouette.npz` |
| 6b | `06b_archive.py` | cached IRSA/SPICY/VIRAC2 rows | `06b_archive.json` (SED table, clump properties, the note's arithmetic) |
| 7 | `07_figures.py` | all of the above | `figures/fig1..fig7_*.png` |
| 8 | `08_numbers.py` | all JSON outputs | `paper1_numbers.json`, `paper1_numbers.md` in the top folder |

`repro/p1.py` holds the field definition (product names, cutout centre, catalogue identifiers, seed) and the
shared helpers (exact TAN pixel/sky conversion, guarded centroid, aperture photometry with errors).

### What step 3 does, and the choices it makes

All thresholds are named constants at the top of `03_photometry.py` and are echoed into `03_photometry.json`.

- **Masks.** Point sources are found in F158 and F213 (compact local maxima) and masked with a radius that
  grows with brightness. A straight streak that crosses the filament in F158 is fitted as a free straight line
  and masked 5 px either side. The fitted line does not pass through the bright star near pixel (495, 375) (it
  misses it by about 52 px), so its origin as a diffraction spike of that star is not confirmed.
- **Ridge.** Traced row by row on the smoothed F213 image, starting in a prescribed window south-west of
  star A, following the peak and bridging masked rows; a row counts as "on the ridge" if the peak stands
  3 sigma above the brighter of its two sides, and the trace stops after eight rows (0.44") below the
  threshold. That 0.44" is a stopping scale, not an error on the length. The nearest traced point is 1.96"
  from star A; the output also stores that gap and the sum of gap and length, but the images do not establish
  that the ridge continues to the star.
- **Boxes.** 0.44" boxes every 8 rows along the trace. Background in three placements: 0.77" east and west
  (`ew14`, the default), 1.1" east and west (`ew20`), 0.77" perpendicular to the ridge (`perp14`). A box with
  more than 25% masked pixels is rejected and listed under `rejected_boxes`;
  `repro/out/figures/fig2_boxes_audit.png` shows every box on every filter.
- **Uncertainties.** Per box: the larger of the calibration pipeline's error (inflated x2 for correlated
  resampled pixels) and the scatter of the same box-minus-flanks statistic at several hundred star-free
  positions in the dark cloud. In practice the doubled pipeline error is always the larger, by a factor of
  1.6 to 2.5 across individual boxes and 1.7 to 2.4 for the band medians (`error_models` in
  `03_photometry.json`). Colour ratios: bootstrap over boxes with noise added.
- **Extinction screen.** One extra extinction A(2.13 um) with A proportional to wavelength^-2.1, fitted to
  all accepted boxes in F106 to F213 at once (one brightness scale per box), against star A and against
  star B, for three star apertures. The fit is run twice: with the adopted errors (`joint`) and with the
  empirical star-free scatter alone (`joint_empirical_errors`), which is the stricter goodness-of-fit test.
  A single-ratio version is computed as well.
- **Fading of star A.** Comparison stars are VIRAC2 stars within 2.5 mag of star A's VVV mean in that band,
  with no VIRAC2 or Roman-detected neighbour within 1", measured in the same 0.55" aperture. J vs F129,
  H vs F158 and Ks vs F213 are done separately. Star A is also summed in a 1.65" aperture with a 0.55" disc
  masked around every other VIRAC2 star the aperture reaches (only star B); the unmasked sum used by earlier
  drafts is kept in the output as a labelled comparison. The quoted uncertainty is the star-to-star scatter (star A
  is one star), plus zero-point and photon terms. A brightness trend and an H-Ks colour term are fitted and
  reported as alternatives. Roman filters are not the VVV filters; no colour transformation beyond that is made.

## Inputs and sources

| Data | Where it came from | Cached at |
|---|---|---|
| Roman WFI Level 3 coadds, program 1054, skycell 267m27x35y50 (six filters, plus the 60 s visits in F184 and F213); RomanCAL 1.0.2 | MAST (STScI), `https://mast.stsci.edu/api/v0.1/Download/file?uri=mast:ROMAN/product/<name>`; exact names in `repro/p1.py` | `data/raw/mast/` (not committed); cutouts in `repro/out/` |
| Gaia DR3 cone, 6' (CC BY-NC 3.0 IGO, credit: ESA, Gaia DPAC; non-commercial) | ESA Gaia archive (TAP) | `data/raw/archive/gaia_6arcmin.csv`; rows also in `repro/out/06_gaia_on_cloud_rows.csv` |
| VVV VIRAC2 sources and light curves (Smith et al. 2025) | ESO Science Archive catalogue TAP (`archive.eso.org/tap_cat`, `safcat.VVVX_VIRAC_V2_SOURCES`) | `data/raw/lit/virac2_darkcloud_*.csv` |
| GLIMPSE II, AllWISE, MSX, Hi-GAL clump catalogue, 2MASS, SPICY (Kuhn et al. 2021) | NASA/IPAC Infrared Science Archive (TAP) | `data/raw/archive/irsa_*.csv`, `data/raw/lit/spicy_darkcloud.csv` |

These cached extracts are third-party data. They keep their providers' terms and are not covered by this
repository's MIT or CC BY licences. Credits and terms: `CREDITS.md`.

The exact query text of the catalogue downloads was not saved by the original session. `01_fetch.py` records a
reconstruction of each (cone or box recovered from the cached rows) and marks it as such.

## Not reproducible by code

These statements in the note rest on reading, searching or judgment. The query results behind them were
inspected by hand and are not included in this repository.

| Statement | Why not |
|---|---|
| "We found no entry identifying this streak as a nebula or outflow in the catalogues searched"; web searches on every identifier | manual literature and web searches; background in `paper/literature_review.md` |
| SIMBAD: 14 papers linked to nine objects within 45"; nothing typed HH/outflow within 108" | counts read off query results by hand |
| An et al. (2011): source in the sample table with status "no" | read from the paper |
| Spitzer IRS spectrum (CASSIS, AOR 23974400): "rising from near zero at 8 um to about 3 Jy at 25 um and 5 Jy at 35 um" | read off the archive's plot by eye |
| UWISH2: tile and date, 69 features within 3 degrees, 32 jets, nearest 7.3'; MHO: 984 objects, none within 8.9 degrees; Yusef-Zadeh et al. (2009): nearest entry 4.3' | VizieR query results inspected by hand |
| Molecular-hydrogen line would be several times the UWISH2 limit | order-of-magnitude estimate, not a measured local limit. Formula and assumptions are in Section 5.2 of the note: a 3 MJy/sr F213 excess taken to be all line emission, 35 to 55% of it in the S(1) line, a 0.3" filament blurred to 0.8" seeing, giving 4.9 to 7.7 times the survey's 5-sigma limit; scaled by 1.85/3 to the pipeline's median excess, about 3 to 5 times |
| No Hubble data; JWST program 10678 observations listed as planned in the author's 9 December 2026 archive query; 803 ESO images; ALMA ACES coverage; no X-ray source within 10"/15" | archive listings inspected by hand (`tools/check_new_data.py` repeats the JWST/Roman part) |
| 30,951 MAST products; mosaic of about 10 square degrees | archive listing and press material |
| Morphology: "curved", fan-shaped nebula, second nebula with a streak | visual description; see `repro/out/figures/fig1_six_filters.png` |
| "Gaia DR3 has no source within 3 arcsec of the star" | not scripted; checkable from `data/raw/archive/gaia_6arcmin.csv` |
| Probabilities (young star with scattered light 55%, young star with jet or mixed emission 30%, evolved star 15%; the 40%/15% split of the first on the infographic) | the author's personal judgments, assuming the feature is real and belongs to star A; defined in Section 5.1 of the note; not a measurement |
| Section 3.7 and its figure (fading of other SPICY candidates and field stars) | computed by `fading/`, run once with about 1.4 GB of downloads; not part of `run_all.py`; two input tables are not in the repository |
| "about 2,250 sky cells" in the survey | count from the MAST listing of program 1054, not recomputed here |
| Reference list checked against Crossref | lookup |

## Where the first draft's numbers came from

`paper1_numbers.md` also recomputes the first draft's tables (step 3b). The code behind them was never saved;
recipes were recovered by matching the cached values against the pixels. These are historical references, not
current dependencies: the first-analysis script, its original cutouts (`data/derived/darkcloud_cutouts.npz`),
`data/derived/darkcloud_sed.json`, `darkcloud_recheck.json` and the full referee reports are not in this
repository. The current field flux ratio that Part B sets beside the first re-check's value is
`repro/out/03_photometry.json` → `fading.ks_f213.flux_ratio_roman_over_vvv`.

- First-draft Table 1 and the fan / second-nebula columns of Table 2: 12 px boxes, seven remote backgrounds.
  Reproduced exactly.
- "Base star" of Table 2: the mean inside 3 px of integer pixel (402, 428) minus the remote background.
  Reproduced exactly. That pixel is star B, which is the error the reviews caught.
- Ten ridge points (`data/derived/darkcloud_filament_colours.json`): median of a 9 x 9 px box minus the remote
  background. Reproduces the cached F213 values to 0.001 MJy/sr and F158 to about 0.012 MJy/sr, so the medians
  of ratios come out 3.43 / 3.83 / 8.27 against the printed 3.5 / 3.7 / 8.1.
- Six-position 60 s comparison: the positions were not recorded. Ridge points 3 to 8 of the ten give
  4.45 / 4.42 (F213 deep / 60 s) and 1.94 / 1.95 (F184) against the printed 4.45 / 4.41 and 1.93 / 1.94.
- Gaia silhouette: not recovered. The pipeline's implementation of the described method gives a smaller
  silhouette with three Gaia stars instead of five.
