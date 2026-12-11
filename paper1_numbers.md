# Pipeline numbers: audit tables

Written by `repro/08_numbers.py`; do not edit by hand. Regenerate with `python -I repro/run_all.py`.

This file holds two separate audits. **Part A** checks the current note, `paper/paper.md`, against the pipeline. **Part B** compares the pipeline with the *earlier drafts* (the first version and its post-review revision of 2026-12-09), which were written before the pipeline existed. The mismatches listed in Part B are differences from those superseded drafts. They are not errors in the current note, which quotes the pipeline values.

## Part A. Current note against the pipeline

This part searches the note for 55 selected formatted pipeline results. Found: **55 of 55**. Each selected value is formatted the way the note prints it and looked for anywhere in the text of `paper/paper.md`. The search is literal, so a value that the note rounds differently would show as not found. A hit means that the string occurs in the note; it does not verify the claim around it, every occurrence of the number, the figures, or the comparison denominators. Numbers the pipeline does not compute (manual archive queries, cited values, the fading comparison under `fading/`) are not in this table.

| Quantity | Pipeline value, as printed in the note | Section | In `paper/paper.md`? |
|---|---|---|---|
| Star A position (deg) | `266.50697, −28.59833` | 3.1 | found |
| Star B position (deg) | `266.50726, −28.59801` | 3.1 | found |
| Star A offset from the SPICY position (arcsec) | `0.29″ from the SPICY` | 3.1 | found |
| Separation of stars A and B (arcsec) | `1.49″ apart` | 3.1 | found |
| Traced filament length (arcsec) | `spans 4.56″` | 3.1 | found |
| Traced filament length, abstract (arcsec) | `traced for 4.56″ near` | abstract | found |
| Traced length over stopping thresholds 2 to 5 (arcsec) | `gives 4.56–4.63″` | 3.1 | found |
| Stopping scale of the trace, rows and arcsec (not an error) | `eight rows (0.44″)` | 3.1 | found |
| Nearest traced point to star A (arcsec) | `1.96″ from the star` | 3.1 | found |
| Straight-line distance from star A to the southern end of the trace (arcsec) | `5.11″` | 3.1 | found |
| F062 median excess and its error (MJy/sr) | `−0.003 ± 0.017` | 3.2 | found |
| F106 median excess and its error (MJy/sr) | `0.018 ± 0.020` | 3.2 | found |
| F129 median excess and its error (MJy/sr) | `0.051 ± 0.021` | 3.2 | found |
| F158 median excess and its error (MJy/sr) | `0.215 ± 0.023` | 3.2 | found |
| F184 median excess and its error (MJy/sr) | `0.874 ± 0.046` | 3.2 | found |
| F213 median excess and its error (MJy/sr) | `1.849 ± 0.063` | 3.2 | found |
| Filament F158/F129 with 68% interval | `4.25 (2.52 to 6.12` | 3.3 | found |
| Star A and star B F158/F129 | `2.83 \| 3.40` | 3.3 | found |
| Filament F184/F158 with 68% interval | `4.06 (3.46 to 4.73` | 3.3 | found |
| Star A and star B F184/F158 | `2.68 \| 1.65` | 3.3 | found |
| Filament F213/F158 with 68% interval | `8.59 (7.04 to 10.30` | 3.3 | found |
| Star A and star B F213/F158 | `5.54 \| 2.28` | 3.3 | found |
| Extinction screen against star A, adopted errors (mag) | `0.62 ± 0.07 mag` | abstract, 3.4 | found |
| Its chi-square, adopted errors | `33.4 for 31` | abstract, 3.4 | found |
| Its chi-square, empirical errors | `156.5 for 31` | abstract, 3.4 | found |
| F184 residual, adopted errors (sigma) | `F184 +2.7` | 3.4 | found |
| F184 residual, empirical errors (sigma) | `F184 +5.3` | 3.4 | found |
| Extinction screen with empirical errors (mag) | `0.64 mag` | 3.4 | found |
| Screen against star B (mag) | `1.74 mag` | 3.4 | found |
| Adopted over empirical box error, range over individual boxes | `1.6 to 2.5 times the empirical scatter` | 2 | found |
| Same, range of the band medians | `(1.7 to 2.4 for the band medians)` | 2 | found |
| Wide-aperture net flux removed by masking star B, F213 / F158 / F129 (%) | `by 14%, 29% and 24%` | 3.6 | found |
| Fading, F213 against Ks: 0.55 arcsec \| 1.65 arcsec with star B masked \| 1.65 arcsec with star B \| comparison stars | `1.57 ± 0.11 \| 1.27 \| 1.10 \| 106` | 3.6 | found |
| Fading, F158 against H: 0.55 arcsec \| 1.65 arcsec with star B masked \| 1.65 arcsec with star B \| comparison stars | `2.45 ± 0.15 \| 2.11 \| 1.74 \| 57` | 3.6 | found |
| Fading, F129 against J: 0.55 arcsec \| 1.65 arcsec with star B masked \| 1.65 arcsec with star B \| comparison stars | `3.13 ± 0.41 \| 2.76 \| 2.45 \| 16` | 3.6 | found |
| Star B against the field at 2.1 um (mag) | `−0.02 ± 0.11` | 3.6 | found |
| F213 60 s visit and deep stack (MJy/sr) | `2.086 ± 0.094 \| 1.849 ± 0.063` | 3.5 | found |
| F184 60 s visit and deep stack (MJy/sr) | `0.835 ± 0.068 \| 0.874 ± 0.046` | 3.5 | found |
| Start of 60 s visit before the deep stack, F184 and F213 (s) | `105 s and 102 s` | 3.5 | found |
| VVV Ks measurements, nights, span | `321 Ks measurements on 94 nights over 8.05 years` | 4.4 | found |
| Periodogram peaks, nightly medians (d) | `peaks at 202 and 449 days` | 4.4 | found |
| Their baseline resolution scales (d; not errors) | `about 14 and 68 days` | 4.4 | found |
| Trials reaching the observed power: nightly permutations, season resamplings | `0/2,000 nightly permutations and 377/2,000 season resamplings` | 4.4 | found |
| Silhouette area (arcmin2) | `1.08 arcmin` | 4.5 | found |
| Off-cloud Gaia density (per arcmin2) | `20.95 per arcmin` | 4.5 | found |
| Gaia deficit on the cloud (%) | `87%` | 4.5 | found |
| Good-parallax stars expected on the silhouette | `9.1` | 4.5 | found |
| Count-matching distance (kpc) | `count-matching distance is 1.36 kpc` | 4.5 | found |
| Its counting interval (kpc) | `1.00–2.12 kpc interval` | 4.5 | found |
| Parallax signal-to-noise of the three on-cloud stars (two best, then the third) | `signal-to-noise ratios of 6.1 and 8.3` | 4.5 | found |
| Same, third star | `the third has 2.4 (` | 4.5 | found |
| Off-cloud reference stars with parallax/error below 3 | `64 of the 157` | 4.5 | found |
| Stricter repeat (parallax/error >= 3): expected, distance | `5.4 expected` | 4.5 | found |
| Stricter repeat: count-matching distance (kpc) | `1.2 kpc (0.9 to 2.0)` | 4.5 | found |
| Roman/VVV flux ratio of field stars, F213/Ks | `0.89 ± 0.10` | 7 | found |

## Part B. Pipeline against the earlier drafts (superseded)

Match rule: **yes** = equal at the draft's printed precision (or inside the draft's range); **within uncertainty** = differs by no more than the pipeline's 1-sigma uncertainty; **partly** = intervals overlap; **NO** = the pipeline value differs from the earlier draft; n/a = nothing to compare.

Counts: NO 39, partly 1, within uncertainty 15, yes 83, n/a 13

### B1. Where the pipeline differs from the post-review revision of the earlier draft

| Section of the earlier draft | Quantity | Value from pipeline | Value in the earlier drafts | Match? | Note |
|---|---|---|---|---|---|
| Abstract / R1 | Star A offset from SPICY 62599 position (arcsec) | 0.295 | 0.27 | **NO** | recheck used a flat-sky pixel-to-sky shortcut; pipeline uses the tile's TAN projection |
| Abstract / R6 | Filament length traced on the F213 image (arcsec) | 4.56 | 6 | **NO** | traced ridge 4.56 arcsec (83 px), 4.56-4.63 for 5-2 sigma end thresholds; the stopping rule uses 8 rows (0.44 arcsec), which is a stopping scale and not a standard error; the nearest traced point is 1.96 arcsec from star A, and the images do not establish whether the ridge reaches the star. The earlier drafts said 'at least 6' / 'about 6'. |
| R1 | Ridge boxes used | 8 | 9 | **NO** | 10 boxes on the traced ridge, 2 rejected (on the straight streak). The paper's nine were the first nine hand-placed points; two of those are off the ridge. |
| R1 table | Filament F158/F129, median of per-box ratios (ew14) | n/a | 3.5 to 5.8 | **NO** | only 1 box(es) have F129 above 2 sigma: not measurable |
| R1 table | Filament F213/F158, ratio of medians (ew14) | 8.59 ± 1.6 | 10.6 to 13.2 | **NO** | 68% bootstrap interval 7.04-10.30; other backgrounds ew20: 8.64; perp14: 8.44 |
| R1 table | Filament F213/F158, median of per-box ratios (ew14) | 8.84 ± 1.1 | 10.6 to 13.2 | **NO** | 68% interval 7.90-10.14; 8 boxes with denominator > 2 sigma |
| R2 | Extra extinction at 2.13 um to redden star A to the filament, joint fit of F106-F213 (mag) | 0.62 ± 0.071 | 1.1 | **NO** | 68% interval 0.55-0.69; chi2 33.4 for 31 dof (p=0.35); range over 3 backgrounds x 3 star apertures 0.48-0.68 |
| R2 | Same, fitted to F213/F158 only as in the paper (mag) | 0.54 | 1.1 | **NO** |  |
| R2 | Screen-predicted F184/F158 (one-ratio fit) | 3.47 | 4.5 | **NO** | measured 4.06 |
| R2 | Screen-predicted F158/F129 (one-ratio fit) | 4.66 | 7.6 | **NO** | measured 4.25 |
| R4 / Abstract | Field stars used for the Roman-VVV offsets (Ks/F213) | 106 | 59 | **NO** | isolated stars only, wide 62 arcsec box; H/F158: 57, J/F129: 16. The paper's 59 were not tested for isolation and were F213/Ks only. |
| R4 / Abstract | Star A fading, F213 vs Ks, 0.55 arcsec aperture (mag) | 1.57 ± 0.11 | 1.3 | **NO** | scatter of comparison stars 0.11 mag (n=106); allowing for the brightness trend of the offsets: 1.45; with H-Ks colour term: 1.63 |
| R4 / Abstract | Star A fading, F213 vs Ks, all light within 1.65 arcsec INCLUDING star B, as in the earlier drafts (mag) | 1.10 ± 0.11 | 0.9 | **NO** | kept for comparison only: this aperture contains star B, 1.49 arcsec from star A |
| R4 / Abstract | Star A fading, F158 vs H, 0.55 arcsec aperture (mag) | 2.45 ± 0.15 | 2.2 | **NO** | scatter of comparison stars 0.15 mag (n=57); allowing for the brightness trend of the offsets: 2.30; with H-Ks colour term: 2.51 |

### B2. Where the pipeline differs from sections the earlier draft kept from the first version

| Section of the earlier draft | Quantity | Value from pipeline | Value in the earlier drafts | Match? | Note |
|---|---|---|---|---|---|
| 3.1 | F213 filament excess, deep stack, traced ridge boxes (MJy/sr) | 1.849 ± 0.063 | 4.45 | **NO** | different boxes and local background, so a different number is expected; see next rows |
| 3.1 | F213 filament excess, 60 s visit, traced ridge boxes (MJy/sr) | 2.086 ± 0.094 | 4.41 | **NO** |  |
| 3.1 | F213 60 s visit / deep stack (ratio of medians) | 1.128 ± 0.064 | 0.99 | **NO** | per-box chi2 0.64; this is the actual test (does the feature repeat) |
| 3.1 | F184 filament excess, deep stack, traced ridge boxes (MJy/sr) | 0.874 ± 0.046 | 1.93 | **NO** | different boxes and local background, so a different number is expected; see next rows |
| 3.1 | F184 filament excess, 60 s visit, traced ridge boxes (MJy/sr) | 0.835 ± 0.068 | 1.94 | **NO** |  |
| 3.2 Table 1 | F184 excess at the single Table 1 position (MJy/sr) | 2.975 | 2.98 | **NO** |  |
| 3.3 Table 2 | Filament F158/F129, median of ten first-version points | 3.43 | 3.5 | **NO** | recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly |
| 3.3 Table 2 | Filament F184/F158, median of ten first-version points | 3.83 | 3.7 | **NO** | recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly |
| 3.3 Table 2 | Filament F213/F158, median of ten first-version points | 8.27 | 8.1 | **NO** | recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly |
| 3.3 | F213/F158 range over the ten points | 5.1 to 19.4 | 7.4 to 19 | **partly** | first nine points: 7.7 to 19.4 |
| 3.3 | Median F213 excess along the ridge, ten points (MJy/sr) | 5.41 | 4.4 | **NO** | the paper's 4.4 is the six-point value of Section 3.1 |
| 4.3 Table 3 | 5.8 um, GLIMPSE II (mJy) | 13.44 | 13.5 | **NO** |  |
| 4.3 Table 3 | 22 um, AllWISE (Jy) | 2.16 | 2.4 | **NO** | Hi-GAL table lists the same WISE source at 2.40 Jy; the value here uses W4 = 1.469 mag and an 8.363 Jy zero point |
| 4.4 | Nights | 94 | 96 | **NO** | night = integer part of MJD; the paper's night definition was not recorded |
| 4.4 | Share of similar-brightness stars within 30 arcsec with a narrower Ks range (%) | 98 | 92 | **NO** | 41 VIRAC2 stars within +-1.0 mag of star A; the paper's brightness window was not recorded |
| 4.4 | Its Lomb-Scargle power, all points | 0.541 | 0.61 | **NO** |  |
| 4.5 | Silhouette area (arcmin2) | 1.076 | 1.22 | **NO** | other definitions (sources in area): corner connected: 3 in 1.15; edge connected cellmean: 0 in 0.87; corner connected cellmean: 0 in 1.07 |
| 4.5 | Gaia sources on the silhouette | 3 | 5 | **NO** | individual rows in repro/out/06_gaia_on_cloud_rows.csv |
| 4.5 | On-cloud density (per arcmin2) | 2.79 | 4.1 | **NO** |  |
| 4.5 | Off-cloud density (per arcmin2) | 20.95 | 20.4 | **NO** | 387 sources in 18.48 arcmin2 (paper file: 378 in 18.49) |
| 4.5 | Deficit on the cloud (%) | 87 | 80 | **NO** |  |
| 4.5 | On-cloud stars with good parallax | 3 | 4 | **NO** |  |
| 4.5 | Their distances (kpc) | 0.72, 1.38, 1.97 | 0.67, 0.72, 1.38, 1.97 | **NO** | the 0.67 kpc star is not on the pipeline's silhouette |
| 4.5 | Good-parallax stars expected on the silhouette if the cloud hid none | 9.1 | 10 | **NO** |  |
| 4.5 | Poisson probability of seeing this few or fewer (%) | 1.9 | 3 | **NO** | paper's own numbers (4 seen, 10 expected) give 2.9% |
| 5.0 / 5.3 | Distance travelled in 200 d (au) | 11.6 | 11 | **NO** | rounds to 12 |

### B3. Full table

| Section of the earlier draft | Quantity | Value from pipeline | Value in the earlier drafts | Match? | Note |
|---|---|---|---|---|---|
| Abstract / R1 | Star A right ascension (deg) | 266.50697 ± 1.5e-05 | 266.50696 | within uncertainty |  |
| Abstract / R1 | Star A declination (deg) | -28.59833 ± 1.5e-05 | -28.59833 | yes |  |
| Abstract / R1 | Star B right ascension (deg) | 266.50726 ± 1.5e-05 | 266.50726 | yes |  |
| Abstract / R1 | Star B declination (deg) | -28.59801 ± 1.5e-05 | -28.59800 | within uncertainty |  |
| Abstract / R1 | Star A offset from SPICY 62599 position (arcsec) | 0.295 | 0.27 | **NO** | recheck used a flat-sky pixel-to-sky shortcut; pipeline uses the tile's TAN projection |
| Abstract / R1 | Star A VIRAC2 source id | 13497304013962 | 13497304013962 | yes |  |
| Abstract / R1 | Star A VIRAC2 mean Ks (mag) | 13.452 | 13.45 | yes |  |
| Abstract / R1 | Star B VIRAC2 mean Ks (mag) | 16.401 | 16.40 | yes |  |
| Abstract / R1 | Separation of stars A and B (arcsec) | 1.49 | 1.5 | yes |  |
| Abstract / R6 | Filament length traced on the F213 image (arcsec) | 4.56 | 6 | **NO** | traced ridge 4.56 arcsec (83 px), 4.56-4.63 for 5-2 sigma end thresholds; the stopping rule uses 8 rows (0.44 arcsec), which is a stopping scale and not a standard error; the nearest traced point is 1.96 arcsec from star A, and the images do not establish whether the ridge reaches the star. The earlier drafts said 'at least 6' / 'about 6'. |
| R1 | Ridge boxes used | 8 | 9 | **NO** | 10 boxes on the traced ridge, 2 rejected (on the straight streak). The paper's nine were the first nine hand-placed points; two of those are off the ridge. |
| R1 table | Filament F158/F129, ratio of medians (ew14) | 4.25 ± 1.8 | 3.5 to 5.8 | yes | 68% bootstrap interval 2.52-6.12; other backgrounds ew20: 3.98; perp14: 3.98 |
| R1 table | Filament F158/F129, median of per-box ratios (ew14) | n/a | 3.5 to 5.8 | **NO** | only 1 box(es) have F129 above 2 sigma: not measurable |
| R1 table | Filament F184/F158, ratio of medians (ew14) | 4.06 ± 0.63 | 4.2 to 4.6 | within uncertainty | 68% bootstrap interval 3.46-4.73; other backgrounds ew20: 4.36; perp14: 4.02 |
| R1 table | Filament F184/F158, median of per-box ratios (ew14) | 4.06 ± 0.49 | 4.2 to 4.6 | within uncertainty | 68% interval 3.74-4.72; 8 boxes with denominator > 2 sigma |
| R1 table | Filament F213/F158, ratio of medians (ew14) | 8.59 ± 1.6 | 10.6 to 13.2 | **NO** | 68% bootstrap interval 7.04-10.30; other backgrounds ew20: 8.64; perp14: 8.44 |
| R1 table | Filament F213/F158, median of per-box ratios (ew14) | 8.84 ± 1.1 | 10.6 to 13.2 | **NO** | 68% interval 7.90-10.14; 8 boxes with denominator > 2 sigma |
| R1 table | Star A F158/F129 (0.33 arcsec aperture) | 2.83 | 2.8 | yes | 0.17/0.33/0.55 arcsec apertures give 2.69/2.83/2.82 |
| R1 table | Star B F158/F129 (0.33 arcsec aperture) | 3.40 | 3.4 | yes |  |
| R1 table | Star A F184/F158 (0.33 arcsec aperture) | 2.68 | 2.7 | yes | 0.17/0.33/0.55 arcsec apertures give 2.44/2.68/2.89 |
| R1 table | Star B F184/F158 (0.33 arcsec aperture) | 1.648 | 1.65 | yes |  |
| R1 table | Star A F213/F158 (0.33 arcsec aperture) | 5.54 | 5.5 | yes | 0.17/0.33/0.55 arcsec apertures give 5.14/5.54/6.09 |
| R1 table | Star B F213/F158 (0.33 arcsec aperture) | 2.28 | 2.3 | yes |  |
| R1 | Filament median F129 excess (MJy/sr) | 0.051 ± 0.021 | 0.05 | yes |  |
| R2 | Extra extinction at 2.13 um to redden star A to the filament, joint fit of F106-F213 (mag) | 0.62 ± 0.071 | 1.1 | **NO** | 68% interval 0.55-0.69; chi2 33.4 for 31 dof (p=0.35); range over 3 backgrounds x 3 star apertures 0.48-0.68 |
| R2 | Same joint fit with the empirical (star-free scatter) box errors only: extinction (mag) | 0.64 ± 0.07 | not in earlier drafts | n/a | chi2 156.5 for 31 dof (p=1e-18); band pulls (sigma): f106 +2.3, f129 +1.4, f158 -1.7, f184 +5.3, f213 -3.1; chi2 over 3 backgrounds x 3 star apertures 101-190. The adopted box errors are about twice the empirical ones, so this is the stricter test, and the single screen fails it. |
| R2 | Same, fitted to F213/F158 only as in the paper (mag) | 0.54 | 1.1 | **NO** |  |
| R2 | Screen-predicted F184/F158 (one-ratio fit) | 3.47 | 4.5 | **NO** | measured 4.06 |
| R2 | Screen-predicted F158/F129 (one-ratio fit) | 4.66 | 7.6 | **NO** | measured 4.25 |
| R2 | Is F158/F129 consistent with the jointly fitted screen? (F129 pull, sigma) | 0.58 | consistent ('uncertain') | yes | band pulls (sigma): f106 +1.0, f129 +0.6, f158 -0.7, f184 +2.7, f213 -1.2; F184 sits above the screen prediction |
| R2 | Same joint fit against star B: extinction (mag) [paper: screen fails vs B] | 1.74 | not given | n/a | chi2 36.2 for 31 dof (p=0.24); F129 pull +2.7 sigma. Star B is disfavoured in F129 but not excluded by chi2 alone. |
| R4 / Abstract | Field stars used for the Roman-VVV offsets (Ks/F213) | 106 | 59 | **NO** | isolated stars only, wide 62 arcsec box; H/F158: 57, J/F129: 16. The paper's 59 were not tested for isolation and were F213/Ks only. |
| R4 / Abstract | Star A fading, F213 vs Ks, 0.55 arcsec aperture (mag) | 1.57 ± 0.11 | 1.3 | **NO** | scatter of comparison stars 0.11 mag (n=106); allowing for the brightness trend of the offsets: 1.45; with H-Ks colour term: 1.63 |
| R4 / Abstract | Star A fading, F213 vs Ks, all light within 1.65 arcsec INCLUDING star B, as in the earlier drafts (mag) | 1.10 ± 0.11 | 0.9 | **NO** | kept for comparison only: this aperture contains star B, 1.49 arcsec from star A |
| R4 / Abstract | Star A fading, F213 vs Ks, 1.65 arcsec aperture with star B masked (mag) | 1.27 ± 0.11 | not in earlier drafts | n/a | 0.55 arcsec disc around each other VIRAC2 star inside the aperture left out; this is the value the current note quotes |
| R4 / Abstract | Star A fading, F158 vs H, 0.55 arcsec aperture (mag) | 2.45 ± 0.15 | 2.2 | **NO** | scatter of comparison stars 0.15 mag (n=57); allowing for the brightness trend of the offsets: 2.30; with H-Ks colour term: 2.51 |
| R4 / Abstract | Star A fading, F158 vs H, all light within 1.65 arcsec INCLUDING star B, as in the earlier drafts (mag) | 1.739 ± 0.15 | 1.75 | within uncertainty | kept for comparison only: this aperture contains star B, 1.49 arcsec from star A |
| R4 / Abstract | Star A fading, F158 vs H, 1.65 arcsec aperture with star B masked (mag) | 2.11 ± 0.15 | not in earlier drafts | n/a | 0.55 arcsec disc around each other VIRAC2 star inside the aperture left out; this is the value the current note quotes |
| R4 / Abstract | Star A fading, F129 vs J, 0.55 arcsec aperture (mag) | 3.13 ± 0.41 | 3.0 | within uncertainty | scatter of comparison stars 0.39 mag (n=16); allowing for the brightness trend of the offsets: 2.65; with H-Ks colour term: 2.91 |
| R4 / Abstract | Star A fading, F129 vs J, all light within 1.65 arcsec INCLUDING star B, as in the earlier drafts (mag) | 2.45 ± 0.41 | 2.5 | yes | kept for comparison only: this aperture contains star B, 1.49 arcsec from star A |
| R4 / Abstract | Star A fading, F129 vs J, 1.65 arcsec aperture with star B masked (mag) | 2.76 ± 0.41 | not in earlier drafts | n/a | 0.55 arcsec disc around each other VIRAC2 star inside the aperture left out; this is the value the current note quotes |
| R4 / Abstract | Star B relative to field, F213 vs Ks (mag) | 0.02 ± 0.11 | 0.1 | yes | signed value -0.02; paper: 'agrees to 0.1 mag' |
| R4 / Abstract | Star A VVV Ks range, faintest and brightest single measurement (mag) | 13.05 to 13.85 | 13.05 to 13.85 | yes |  |
| R4 / Abstract | Non-finite pixels within 0.55 arcsec of star A, all six filters | 0 | 0 | yes | paper: 'No pixels are flagged'. Only NaN pixels are checked; Level 2 data-quality flags are not in the coadds. |
| README | Roman/VVV flux ratio of field stars, F213 vs Ks (median) | 0.887 ± 0.095 | 0.85 | within uncertainty | earlier value from the first re-check, whose file is not in this repository; current value: repro/out/03_photometry.json -> fading.ks_f213.flux_ratio_roman_over_vvv |
| R6 | Periodogram peaks are one-year aliases of each other | yes | yes | yes | beat period of the two peaks 367 d |
| R6 | Table 1 F184 excess rounds to (MJy/sr) | 2.975 | 2.97 | yes |  |
| 2 | Exposure per deep stack (s), deepest pixel | 120 to 180 | 120 to 180 | yes | mean exposure time in the header is 102-147 s |
| 2 | Days on which the six filters were taken | 2026-10-07, 2026-10-08, 2026-10-12 | two different days | yes | F062/F184/F213 straddle midnight UT of Oct 7-8; F106/F129/F158 on Oct 12 |
| 3.1 | F213 filament excess, deep stack, traced ridge boxes (MJy/sr) | 1.849 ± 0.063 | 4.45 | **NO** | different boxes and local background, so a different number is expected; see next rows |
| 3.1 | F213 filament excess, 60 s visit, traced ridge boxes (MJy/sr) | 2.086 ± 0.094 | 4.41 | **NO** |  |
| 3.1 | F213 60 s visit / deep stack (ratio of medians) | 1.128 ± 0.064 | 0.99 | **NO** | per-box chi2 0.64; this is the actual test (does the feature repeat) |
| 3.1 | F213 deep, first-version recipe, ridge points 3-8 of ten (MJy/sr) | 4.450 ± 0.02 | 4.45 | yes | uncertainty column = tolerance of the recovered recipe; which six points the paper used was not recorded; points 3-8 is the run of six that comes closest (other runs: 0-5: 4.09, 1-6: 4.09, 3-8: 5.41, 4-9: 5.99) |
| 3.1 | F213 60 s, first-version recipe, ridge points 3-8 of ten (MJy/sr) | 4.419 ± 0.02 | 4.41 | within uncertainty |  |
| 3.1 | F184 filament excess, deep stack, traced ridge boxes (MJy/sr) | 0.874 ± 0.046 | 1.93 | **NO** | different boxes and local background, so a different number is expected; see next rows |
| 3.1 | F184 filament excess, 60 s visit, traced ridge boxes (MJy/sr) | 0.835 ± 0.068 | 1.94 | **NO** |  |
| 3.1 | F184 60 s visit / deep stack (ratio of medians) | 0.956 ± 0.092 | 1.01 | within uncertainty | per-box chi2 0.20; this is the actual test (does the feature repeat) |
| 3.1 | F184 deep, first-version recipe, ridge points 3-8 of ten (MJy/sr) | 1.939 ± 0.02 | 1.93 | within uncertainty | uncertainty column = tolerance of the recovered recipe; which six points the paper used was not recorded; points 3-8 is the run of six that comes closest (other runs: 0-5: 1.84, 1-6: 1.84, 3-8: 2.25, 4-9: 2.53) |
| 3.1 | F184 60 s, first-version recipe, ridge points 3-8 of ten (MJy/sr) | 1.950 ± 0.02 | 1.94 | within uncertainty |  |
| 3.1 | Start of 60 s visit to start of deep stack (minutes) | 1.7 to 4.5 | 2 to 5 | yes | start-to-start 102 s and 105 s; start of short to end of deep 264 s and 270 s; detectors short wfi10/wfi11, deep wfi11/wfi12/wfi14/wfi15 |
| 3.2 Table 1 | F062 excess at the single Table 1 position (MJy/sr) | -0.021 | -0.02 | yes |  |
| 3.2 Table 1 | F062 excess / background scatter | -1.85 | -1.9 | yes |  |
| 3.2 Table 1 | F106 excess at the single Table 1 position (MJy/sr) | 0.083 | 0.08 | yes |  |
| 3.2 Table 1 | F106 excess / background scatter | 2.92 | 2.9 | yes |  |
| 3.2 Table 1 | F129 excess at the single Table 1 position (MJy/sr) | 0.225 | 0.23 | yes |  |
| 3.2 Table 1 | F129 excess / background scatter | 4.75 | 4.8 | yes |  |
| 3.2 Table 1 | F158 excess at the single Table 1 position (MJy/sr) | 0.810 | 0.81 | yes |  |
| 3.2 Table 1 | F158 excess / background scatter | 9.77 | 9.8 | yes |  |
| 3.2 Table 1 | F184 excess at the single Table 1 position (MJy/sr) | 2.975 | 2.98 | **NO** |  |
| 3.2 Table 1 | F184 excess / background scatter | 11.83 | 11.8 | yes |  |
| 3.2 Table 1 | F213 excess at the single Table 1 position (MJy/sr) | 7.580 | 7.58 | yes |  |
| 3.2 Table 1 | F213 excess / background scatter | 13.12 | 13.1 | yes |  |
| 3.2 (pipeline equivalent) | F062 median excess over traced ridge boxes, local background (MJy/sr) | -0.003 ± 0.017 | not in paper | n/a | S/N of the median -0.2; 0 of 8 boxes above 3 sigma; other backgrounds ew20: -0.005; perp14: -0.000 |
| 3.2 (pipeline equivalent) | F106 median excess over traced ridge boxes, local background (MJy/sr) | 0.018 ± 0.02 | not in paper | n/a | S/N of the median 0.9; 0 of 8 boxes above 3 sigma; other backgrounds ew20: 0.029; perp14: 0.021 |
| 3.2 (pipeline equivalent) | F129 median excess over traced ridge boxes, local background (MJy/sr) | 0.051 ± 0.021 | not in paper | n/a | S/N of the median 2.4; 0 of 8 boxes above 3 sigma; other backgrounds ew20: 0.057; perp14: 0.058 |
| 3.2 (pipeline equivalent) | F158 median excess over traced ridge boxes, local background (MJy/sr) | 0.215 ± 0.023 | not in paper | n/a | S/N of the median 9.4; 6 of 8 boxes above 3 sigma; other backgrounds ew20: 0.226; perp14: 0.229 |
| 3.2 (pipeline equivalent) | F184 median excess over traced ridge boxes, local background (MJy/sr) | 0.874 ± 0.046 | not in paper | n/a | S/N of the median 19.1; 8 of 8 boxes above 3 sigma; other backgrounds ew20: 0.984; perp14: 0.921 |
| 3.2 (pipeline equivalent) | F213 median excess over traced ridge boxes, local background (MJy/sr) | 1.849 ± 0.063 | not in paper | n/a | S/N of the median 29.1; 8 of 8 boxes above 3 sigma; other backgrounds ew20: 1.953; perp14: 1.934 |
| 3.3 Table 2 | Filament F158/F129, median of ten first-version points | 3.43 | 3.5 | **NO** | recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly |
| 3.3 Table 2 | 'Base star' F158/F129 (this is star B) | 3.45 | 3.5 | yes |  |
| 3.3 Table 2 | Fan nebula F158/F129 | 1.93 | 1.9 | yes |  |
| 3.3 Table 2 | Second nebula F158/F129 | 2.78 | 2.8 | yes |  |
| 3.3 Table 2 | Filament F184/F158, median of ten first-version points | 3.83 | 3.7 | **NO** | recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly |
| 3.3 Table 2 | 'Base star' F184/F158 (this is star B) | 1.65 | 1.7 | yes |  |
| 3.3 Table 2 | Fan nebula F184/F158 | 2.25 | 2.2 | yes |  |
| 3.3 Table 2 | Second nebula F184/F158 | 1.80 | 1.8 | yes |  |
| 3.3 Table 2 | Filament F213/F158, median of ten first-version points | 8.27 | 8.1 | **NO** | recovered recipe reproduces the cached per-point values to about 0.01 MJy/sr, not exactly |
| 3.3 Table 2 | 'Base star' F213/F158 (this is star B) | 2.38 | 2.4 | yes |  |
| 3.3 Table 2 | Fan nebula F213/F158 | 3.15 | 3.2 | yes |  |
| 3.3 Table 2 | Second nebula F213/F158 | 2.87 | 2.9 | yes |  |
| 3.3 | F213/F158 range over the ten points | 5.1 to 19.4 | 7.4 to 19 | **partly** | first nine points: 7.7 to 19.4 |
| 3.3 | Median F213 excess along the ridge, ten points (MJy/sr) | 5.41 | 4.4 | **NO** | the paper's 4.4 is the six-point value of Section 3.1 |
| R6 | North-south span of the first version's measured boxes (arcsec) | 5.94 | 6 | yes |  |
| 3.3 | Extra extinction needed, star B colours 2.4 -> 8.1 (mag) | 1.51 | 1.5 | yes |  |
| 3.3 | F158/F129 that screen would give | 13.99 | 14 | yes |  |
| 4.3 Table 3 | 1.25 um, VVV (VIRAC2 mean) (mJy) | 0.359 | 0.36 | yes |  |
| 4.3 Table 3 | 2.15 um, VVV (VIRAC2 mean) (mJy) | 2.77 | 2.8 | yes |  |
| 4.3 Table 3 | 3.6 um, GLIMPSE II (mJy) | 6.14 | 6.1 | yes |  |
| 4.3 Table 3 | 4.5 um, GLIMPSE II (mJy) | 14.83 | 14.8 | yes |  |
| 4.3 Table 3 | 5.8 um, GLIMPSE II (mJy) | 13.44 | 13.5 | **NO** |  |
| 4.3 Table 3 | 12 um, AllWISE (Jy) | 0.156 | 0.16 | yes |  |
| 4.3 Table 3 | 21 um, MSX (Jy) | 2.71 | 2.7 | yes |  |
| 4.3 Table 3 | 22 um, AllWISE (Jy) | 2.16 | 2.4 | **NO** | Hi-GAL table lists the same WISE source at 2.40 Jy; the value here uses W4 = 1.469 mag and an 8.363 Jy zero point |
| 4.3 Table 3 | 24 um, MIPSGAL (via Hi-GAL clump table) (Jy) | 2.97 | 3.0 | yes |  |
| 4.3 Table 3 | 70 um, Hi-GAL (Jy) | 15.96 | 16 | yes |  |
| 4.3 Table 3 | 160 um, Hi-GAL (Jy) | 88.69 | 89 | yes |  |
| 4.3 Table 3 | 250 um, Hi-GAL (Jy) | 88.66 | 89 | yes |  |
| 4.3 | Flux rise from 3.6 to 70 um (factor) | 2600 | 2600 | yes |  |
| 4.3 | Hi-GAL dust temperature (K) | 17.60 | 17.6 | yes |  |
| 4.3 | Hi-GAL bolometric temperature (K) | 37.22 | 37 | yes |  |
| 4.2 | SPICY 62599 spectral index | 2.181 | 2.18 | yes |  |
| 4.2 | SPICY 62589 spectral index | 0.588 | 0.59 | yes |  |
| 4.1 | SPICY candidates in the cached 45 arcsec query | 5 | 5 | yes |  |
| 4.4 | Ks measurements of star A | 321 | 321 | yes |  |
| 4.4 | Nights | 94 | 96 | **NO** | night = integer part of MJD; the paper's night definition was not recorded |
| 4.4 | Time span (yr) | 8.05 | 8.0 | yes |  |
| 4.4 | Ks 5th-95th percentile range (mag) | 13.17 to 13.75 | 13.17 to 13.75 | yes |  |
| 4.4 | Share of similar-brightness stars within 30 arcsec with a narrower Ks range (%) | 98 | 92 | **NO** | 41 VIRAC2 stars within +-1.0 mag of star A; the paper's brightness window was not recorded |
| 4.4 | Strongest periodogram peak, all points (d) | 200.6 ± 14 | 201 | yes | uncertainty column = peak width set by the 8 yr span |
| 4.4 | Its Lomb-Scargle power, all points | 0.541 | 0.61 | **NO** |  |
| 4.4 | Second peak, all points (d) | 453.6 ± 68 | 446 | within uncertainty |  |
| 4.4 | Strongest peak, nightly medians (d) | 201.9 ± 14 | 201 | within uncertainty | power 0.55; sinusoid rms 0.114 mag |
| 4.4 | Second peak, nightly medians (d) | 448.6 ± 68 | 446 | within uncertainty | power 0.48 (89% of the strongest); sinusoid rms 0.122 mag: the data do not choose between them |
| 4.4 | False-alarm probability, nightly magnitudes shuffled | < 0.0015 | not given | n/a | 0 of 2000 shuffles reach the observed power (white-noise null). Shuffling whole observing seasons instead: 0.19 - a peak this high is not unusual if the variation is slow and irregular. |
| 4.4 | Strongest peak of the spectral window (d) | 365 | 365 | yes | paper: 'one-year alias' |
| 4.4 | SPICY 62589 Ks 5th-95th percentile range (mag) | 0.81 | 0.8 | yes |  |
| 4.4 | Star A H - Ks (mag) | 1.356 | 1.36 | yes |  |
| 4.4 | Distance if a 200 d Mira (kpc) | 60 | 60 | yes | M_K = -7, (H-Ks)_0 = 0.20, A ~ lambda^-2.1 (assumptions not stated in the paper) |
| 4.5 | Silhouette area (arcmin2) | 1.076 | 1.22 | **NO** | other definitions (sources in area): corner connected: 3 in 1.15; edge connected cellmean: 0 in 0.87; corner connected cellmean: 0 in 1.07 |
| 4.5 | Gaia sources on the silhouette | 3 | 5 | **NO** | individual rows in repro/out/06_gaia_on_cloud_rows.csv |
| 4.5 | On-cloud density (per arcmin2) | 2.79 | 4.1 | **NO** |  |
| 4.5 | Off-cloud density (per arcmin2) | 20.95 | 20.4 | **NO** | 387 sources in 18.48 arcmin2 (paper file: 378 in 18.49) |
| 4.5 | Deficit on the cloud (%) | 87 | 80 | **NO** |  |
| 4.5 | On-cloud stars with good parallax | 3 | 4 | **NO** |  |
| 4.5 | Their distances (kpc) | 0.72, 1.38, 1.97 | 0.67, 0.72, 1.38, 1.97 | **NO** | the 0.67 kpc star is not on the pipeline's silhouette |
| 4.5 | Parallax of the 1.38 kpc star (mas) | 0.723 ± 0.087 | 0.72 | yes | error 0.09 mas (paper 0.09) |
| 4.5 | Count-matching distance (kpc) | 1.36 ± 0.56 | 1.5 | within uncertainty | 68% counting interval 1.00-2.12 (paper 1.2 to 2.0) |
| 4.5 | Good-parallax stars expected on the silhouette if the cloud hid none | 9.1 | 10 | **NO** |  |
| 4.5 | Poisson probability of seeing this few or fewer (%) | 1.9 | 3 | **NO** | paper's own numbers (4 seen, 10 expected) give 2.9% |
| 4.5 | VIRAC2 parallax of star A (mas) | 3.59 | 3.6 | yes | error 1.4 (paper 1.4) |
| 4.5 | VIRAC2 parallax of SPICY 62589 (mas) | 5.37 | 5.4 | yes | error 2.5 (paper 2.5) |
| 4.5 | Hi-GAL velocity (km/s) | 4.80 | 4.8 | yes |  |
| 4.5 | Hi-GAL kinematic distance (kpc) | 10.09 | 10.1 | yes |  |
| 4.5 | Clump luminosity at 1.5 kpc (Lsun) | 216 | 220 | yes | paper rounds 216 to 'about 220' |
| 4.5 | Clump mass at 1.5 kpc (Msun) | 61 | 60 | yes |  |
| 5.0 / 5.3 | 10 arcsec at 1.5 kpc (pc) | 0.073 | 0.07 | yes |  |
| 5.0 / 5.3 | Crossing time at 100 km/s (yr) | 711 | 700 | yes |  |
| 5.0 / 5.3 | Proper motion at 100 km/s (mas/yr) | 14.1 | 14 | yes |  |
| 5.0 / 5.3 | Distance travelled in 200 d (au) | 11.6 | 11 | **NO** | rounds to 12 |
| 5.0 / 5.3 | Same in mas | 7.7 | 8 | yes |  |
| new | Straight streak in F158: slope dy/dx and significance | -0.330 (z = 12.1) | not in paper | n/a | masked +-5 px. Its line passes 52 px from the bright star near (495,375), so it does not point back to that star inside this cutout; origin not established here. |
