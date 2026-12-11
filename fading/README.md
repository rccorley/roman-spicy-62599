# Is the fading of SPICY 62599 unusual among similar candidates?

A catalogue comparison of Roman (2026 October) with VVV (2010 to 2018) for young-star candidates and field
stars in 87 Roman sky cells. It is reported in Section 3.7 of [`paper/paper.md`](../paper/paper.md).

**This step is not part of `repro/run_all.py`.** It needs network downloads that are too large to commit, and
it was run once, on 2026 December 9. The small outputs of that run are committed in `fading/out/`. The four
scripts here were re-run from this folder against the same downloads and gave the committed outputs again,
byte for byte, except the figure file (same content, different file bytes).

Run the displayed commands from the repository root. For a complete rerun install `pyarrow` as well as the core
requirements, supply the SPICY footprint table, and verify 170 Roman catalogues and eight ESO batches before
building. The committed results describe the 87-cell run. The full comparison cannot be regenerated from this
checkout alone: the SPICY footprint table is not included (see below), a failed download is logged and
skipped, and the build skips sky cells whose catalogue is absent, so an incomplete download gives different
numbers without an error.

## The one quantity

delta Ks = (Roman F213 magnitude, put on the VVV scale with field stars) minus (VVV mean Ks, 2010 to 2018).
Positive means the star is fainter in Roman. delta H is the same with Roman F158 and VVV H.

## What the scripts download

| Step | Script | Downloads | Size |
| --- | --- | --- | --- |
| 1 | `01_select_tiles.py --from-tiles --fetch` | 170 Roman Level 3 source catalogues (`*_cat.parquet`, no images) from MAST: F213 for 87 sky cells, F158 for 82 of them, and F129 for the SPICY 62599 sky cell. One request per file, at least 2.5 s apart, never re-fetched. | 1.08 GB |
| 2 | `02_fetch_virac.py` | 8 queries to the ESO catalogue service (`archive.eso.org/tap_cat`, table `safcat.VVVX_VIRAC_V2_SOURCES`): VIRAC2 stars with mean Ks < 17 in the 87 sky-cell boxes, 1.18 million rows. 3 s apart, never re-fetched. | 0.32 GB |
| 3 | `03_build.py` | nothing | writes `out/stars.parquet`, 0.36 GB, not committed |
| 4 | `04_analyze.py` | nothing | |

In the original run 47 of the 170 catalogue files (0.39 GB) were already on disk from earlier work and 123
(0.69 GB) were fetched.

Two input tables are needed and are **not in this repository**:

- `data/raw/archive/spicy_mosaic.csv` (steps 1, 3 and 4): the 6,104 rows of the SPICY catalogue (Kuhn et al.
  2021, from IRSA) that fall in the Roman program 1054 footprint, with columns `spicy, ra, dec, l, b, class,
  alpha, mag3_6, mag4_5, mag5_8, mag8_0, grp, env`. The query that made it was not saved. To rebuild it, take
  the SPICY catalogue from IRSA (Kuhn et al. 2021, doi:10.26131/IRSA556) and keep the rows that fall inside the
  program 1054 sky-cell outlines; the outlines of the 87 cells used are in `out/tiles.csv`. A rebuilt table
  should have 6,104 rows for the full footprint, and 2,600 inside the 87 cells.
- `data/raw/mast_1054.csv` (step 1 without `--from-tiles` only): the MAST observation listing of program 1054
  (19 MB). It is not needed to reproduce the committed selection.

So steps 1 (with `--from-tiles`) and 2 can be re-run as they are, and steps 3 and 4 after supplying the SPICY
table. Steps 3 and 4 also need `pyarrow`, which is not in `requirements.txt`. The regenerated ESO batches
(`data/raw/fading_virac2_batch*.csv`) and Roman catalogues (`data/raw/mast/`) are ignored by git.

```
python -I fading/01_select_tiles.py --from-tiles --fetch   # 170 files, 1.08 GB; at least 7 minutes (2.5 s between requests)
python -I fading/02_fetch_virac.py                         # 8 queries, 0.32 GB
python -I fading/03_build.py                               # about 1 minute
python -I fading/04_analyze.py                             # about 1 minute
```

Each script takes `--data DIR` to read the raw inputs from another folder (default `data/raw/`). `--data`
cannot be combined with the Roman `--fetch` of step 1, which always downloads into `data/raw/mast/`.

## Method in brief

- **Sky cells.** The sky cell of SPICY 62599, 60 other cells chosen one at a time to add the most further
  SPICY sources of any class (chosen before any photometry was looked at), and 26 cells from earlier work that
  hold at least one SPICY source. `out/tiles.csv` lists them with the catalogue file used for each. F158
  catalogues exist for 82 of the 87 cells.
- **Roman flux.** The catalogue's 0.4″ aperture flux (`aper04_flux`). The PSF flux is carried as a
  cross-check.
- **Match.** VIRAC2 positions are moved to the Roman epoch with VIRAC2 proper motions, a median shift per sky
  cell is removed, and the nearest Roman source within 0.3″ is taken.
- **Calibration.** Clean non-SPICY stars with Ks 12 to 15.5 give a zero point per sky cell, a trend with
  magnitude and a linear H − Ks colour term per sky cell (`out/calib.json`).
- **"Clean".** Roman flags all zero, not flagged `is_extended`, neighbours within 1″ add under 10% of the
  star's light in both Roman and VIRAC2, more than 60 pixels from the catalogue edge, at least 20 VVV Ks
  epochs, not a VIRAC2 duplicate. The same rule is applied to SPICY and field stars.
- **Control.** We drew up to 20 comparison stars per candidate from the same cell within 0.25 mag of its VVV Ks
  (clean non-SPICY stars; fixed random seed). Fractions describe the selected catalogue matches. Incompleteness
  and crowding can bias them, and the Wilson intervals omit selection, repeated controls and cell-to-cell
  variation. The control rows are matched control draws, not distinct stars: a field star can be drawn again
  for another candidate, seven candidates of all classes had fewer than 20 available, and the draws for
  SPICY 62599 are included even where the candidate row leaves it out. Controls match sky cell and VVV Ks, not
  colour, nebulosity or variability.
- **Statistics** use VVV Ks 11.5 to 16. Intervals are 95% Wilson binomial intervals.

## Result in brief

All numbers are in `out/results.json`.

| Group (clean sample) | Stars or draws | Fainter by more than 1.0 mag | Fainter by more than 1.5 mag |
| --- | --- | --- | --- |
| SPICY Class I, SPICY 62599 left out | 63 | 2 = 3.2% (0.9 to 10.9%) | 1 = 1.6% (0.3 to 8.5%) |
| Matched control draws for the Class I stars | 1,280 | 1 = 0.08% (0.01 to 0.44%) | 0 = 0% (0 to 0.30%) |
| All SPICY, SPICY 62599 left out | 1,121 | 17 = 1.5% (0.9 to 2.4%) | 7 = 0.6% (0.3 to 1.3%) |
| Matched control draws for all SPICY stars | 22,405 | 35 = 0.16% (0.11 to 0.22%) | 9 = 0.04% (0.02 to 0.08%) |

- At the target's own change of 1.69 mag: 1 of 63 other Class I candidates, 0 of 1,280 Class I control draws,
  and 8 of 22,405 all-class control draws.
- Robust scatter of delta Ks for clean field stars with Ks 13 to 15: 0.077 mag (102,874 stars).
- SPICY 62599 by this route: delta Ks = +1.69, delta H = +2.65, delta J = +3.06 (J from 540 comparison stars
  with 0.31 mag scatter; +2.47 if a trend with J magnitude is fitted, so J is good to about half a magnitude).
  The image measurement in `repro/` gives 1.57 ± 0.11, 2.45 ± 0.15 and 3.13 ± 0.41.
- One of the 63 other clean Class I stars fades at least as much (SPICY 65651, +1.96), which puts SPICY 62599
  at the 98th percentile of that sample.
- Its Roman-equivalent Ks, 15.14, is 1.29 mag fainter than the faintest of its 315 VVV epochs (13.85). One of
  the other 1,121 clean SPICY stars lies further beyond its own faintest VVV epoch.

![Roman minus VVV for SPICY classes and field stars](out/fading_comparison.png)

## Caveats

- 64 clean Class I stars. "3.2%" is two stars.
- A star with no Roman catalogue source within 0.3″ is not counted: 36% of VIRAC2 field stars with Roman
  coverage and 18% of SPICY stars (382 stars, 30 of them Class I). A missing object can be a fader, a
  non-fader or a bad match, so the observed fraction is not a lower bound on how common such fades are.
- The `is_extended` cut was added after a first look at field stars (not at SPICY stars). 22% of otherwise
  clean field stars carry the flag and 9.2% of those come out more than 1 mag "fainter", against 0.08% of
  unflagged ones, with almost none brighter: a measurement artefact. The cut also removes 25 of 89 otherwise
  clean Class I stars, some of which may be real young stars with nebulosity. With no quality cuts at all, 8
  of 112 matched Class I stars (7.1%) fade by more than 1 mag, but the matched control draws then show 2.8%.
  That 112 is the 113 matched Class I stars of the statistics less SPICY 62599. The `samples` block of
  `results.json` counts 112 Class I and 1,775 stars of all classes where the statistics and `spicy_deltas.csv`
  have 113 and 1,776, because one matched Class I star, SPICY 63118, lies just outside the listed sky-cell
  outlines.
- 87 of about 2,250 sky cells, chosen for SPICY density, so the crowded inner region.
- One Roman epoch against an eight-year VVV mean. A star with a 1 mag amplitude in VVV can be 1 mag from its
  mean on one night with nothing new happening.
- F213 is not Ks and F158 is not H. The calibration removes a zero point, a magnitude trend and a linear
  colour term; very red or emission-line objects can still be off by 0.1 to 0.2 mag.
- The field-star control includes real variables as well as measurement artefacts.
- The SPICY-to-VIRAC2 match takes the nearest VIRAC2 star within 1″ of the Spitzer position, which in crowded
  places can be the wrong star. SPICY classes are catalogue classes from Spitzer colours.
- The Class I fraction does not say whether SPICY 62599 is young or evolved.

## Files in `out/`

| File | What |
| --- | --- |
| `results.json` | every number quoted above and in the note |
| `calib.json` | zero points, magnitude trend and colour terms per sky cell |
| `tiles.csv` | the 87 sky cells and the catalogue files used |
| `spicy_deltas.csv` | one row per matched SPICY star with VVV Ks 11.5 to 16 (1,776 stars), clean or not |
| `fading_comparison.png` | the figure |
| `top15_faders_clean.csv`, `top15_brighteners_clean.csv`, `top15_faders.csv`, `top15_brighteners.csv`, `top_tables.md` | the largest changes (see below) |

**The top-15 lists are unvetted leads, not findings.** Each row is a single catalogue measurement at one Roman
epoch; no image was inspected for any of them except SPICY 62599. Without the clean cut, 14 of the 15 largest
"faders" are flagged extended with aperture and PSF fluxes disagreeing by more than 1 mag.

## Data credits

Roman catalogues: program 1054, from MAST at STScI. VVV/VVVX VIRAC2: based on data obtained from the ESO Science
Archive Facility (doi:10.18727/archive/68). SPICY: Kuhn et al. (2021), from the NASA/IPAC Infrared Science
Archive. `spicy_deltas.csv` and the top-15 files combine rows of these three sources. Terms and full
acknowledgements: [`CREDITS.md`](../CREDITS.md).
