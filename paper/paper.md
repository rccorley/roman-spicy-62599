# A Curved Red Filament near a Fading Young-Star Candidate in Roman First-Light Imaging

Ryan Corley · 2026 December 9 · Draft research note, **not peer reviewed**

The image measurements below are produced by `repro/run_all.py`. Part A of
[`paper1_numbers.md`](../paper1_numbers.md) searches this note for a set of selected formatted pipeline results
(the count is printed there); Part B compares the pipeline against historical drafts. Archive statements and
the separate fading comparison have different provenance: Section 3.7 comes from
[`fading/`](../fading/README.md) (run once, not part of `run_all.py`), and other statements are attributed to a
cited source or to a manual archive query (Section 7 lists which). Values marked "(arithmetic)" are simple
conversions of pipeline values made in the text.

## Abstract

We report a curved red ridge (filament) in public first-light near-infrared imaging from the Nancy Grace Roman
Space Telescope. It is traced for 4.56″ near the point source SPICY 62599 = SSTGC 584613
(α = 266.50697°, δ = −28.59833°, J2000; l = 0.335°, b = +0.100°), a Class I young-star candidate projected on the
dust clump BGPS G000.338+00.097. Its nearest traced point is 1.96″ from the star. The images do not establish
whether the ridge reaches the star or is illuminated by it. A fainter star 1.5″ to the north-east of
SPICY 62599 carries a separate fan-shaped nebula. The filament is detected in calibrated F158, F184 and F213
images and recurs in short-visit and deeper coadds. It is redder than the star: its F213/F158 flux ratio is 8.6
(68% interval 7.0 to 10.3) against 5.5 for the star. A reddened copy of the star's aperture fluxes, with one
extra extinction screen of 0.62 ± 0.07 mag at 2.13 µm, approximately follows the filament's colours across five
filters. Its nominal goodness of fit is acceptable with the doubled pipeline errors (χ² = 33.4 for 31 degrees
of freedom) and poor with the blank-region scatter, which is about half as large (χ² = 156.5 for 31); F184
shows the largest coherent positive residual (2.7σ or 5.3σ). These fits do not identify the emission
mechanism, and the broadband data neither require nor exclude line emission. If the ridge is associated with
the star, starlight scattered off a dusty structure, such as an outflow-cavity wall, seen through extra dust is
one plausible reading. A shocked molecular-hydrogen jet is not excluded; the absence of an entry in the UWISH2
survey catalogue (observed here in 2013) weakly disfavours a persistent, predominantly molecular-hydrogen
feature. Separately, SPICY 62599 was 1.57 ± 0.11 mag fainter at 2.1 µm in 2026 October than its archival VVV
mean (Ks and H observations from 2010 to 2018, J from 2010 to 2019), measured in a 0.55″ aperture
against 106 isolated field stars in the same image (1.27 mag in a 1.65″ aperture with the neighbouring star
masked), and fainter by more at 1.6 and 1.3 µm (2.45 ± 0.15 and 3.13 ± 0.41 mag, against 57 and 16 stars). In a
catalogue comparison over 87 Roman sky cells, among 63 other well-measured candidates of the same class, two
were more than one magnitude fainter than their earlier average. One was at least as faint relative to its
average as SPICY 62599 was in the catalogue comparison. Among 1,280 field-star comparisons matched to this
class, one exceeded one magnitude and none matched the target's 1.69-magnitude change. A fade this large
appears to be uncommon among similar candidates, but not unique. We found no entry identifying this streak as
a nebula or outflow in the catalogues searched. The object is a candidate; JWST narrow-band imaging listed as
planned in the author's 9 December 2026 archive query could test for a 2.12 µm excess.

## 1. Introduction

Roman's first public Galactic-centre image is a mosaic of about 10 square degrees, released on 2026 December 7
from commissioning program 1054. The calibrated data behind it are public in the Mikulski Archive for Space
Telescopes (MAST): 30,951 products at the time of our query, including stacked sky tiles at 0.055″ per pixel.
Roman's Wide Field Instrument combines sharp, wavelength-dependent resolution (coarser than the 0.055″ coadd
sampling, most of all at 2.1 µm) with a very wide field, so compact nebulae that ground-based surveys blur away
can be found by inspection.

This note describes one such feature, found while inspecting a dark cloud in the mosaic, and collects what
earlier surveys and papers record about the nearby star SPICY 62599. It is one object examined closely, by a
non-specialist working with an AI assistant (Section 9). The first draft of this note called the feature a
candidate protostellar jet; that reading did not survive review (Section 5.4).

![Where the object is in NASA's released image](../figures/where_in_image.jpg)

**Figure 1.** Location of the object in the released Roman image, in three zoom steps (display image, used for
orientation only; its orientation differs from the north-up figures below). Image: NASA, STScI, Caltech/IPAC;
Image Processing: Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), Dario Fadda
(STScI), Maxime Rizzo (NASA-GSFC). Crops, boxes and labels added by the author.

## 2. Data and methods

**Roman imaging.** We use the Level 3 stacked images (coadds) of sky tile 267m27x35y50 in six filters, F062,
F106, F129, F158, F184 and F213 (calibration software RomanCAL 1.0.2), plus separate 60 s visits in F184 and
F213. The deepest pixels have 120 to 180 s of exposure. F062, F184 and F213 were taken on 2026 October 7–8 and
F106, F129 and F158 on October 12. Surface brightness is in the pipeline's calibrated units, MJy/sr. All
measurements are made in a 36.3″ cutout centred on the cloud (62″ for comparison stars), with pixel-to-sky
conversion from the tile's own tangent-plane projection.

**Pipeline.** Everything below is computed by the numbered scripts in `repro/` (one command, fixed random seed,
no network access). The steps that matter for the results:

- *Masks.* Point sources are found in F158 and F213 and masked with a radius that grows with brightness. A
  straight streak that crosses the filament in F158 is fitted as a straight line and masked 5 pixels to
  either side; the best line scored 12 robust scatter units above the median of the trial-line scores (slopes
  and intercepts were searched, so this is not a 12σ false-alarm significance). Its line misses by about 52
  pixels the bright star a reviewer suggested as its source, so we do not know what it is; it is masked, not
  explained.
- *Ridge.* The filament is traced row by row on the smoothed F213 image. The tracer starts in a prescribed
  window south-west of star A, follows local maxima, bridges masked rows, and stops when eight consecutive rows
  fall below the threshold. A row counts as on the ridge if its peak stands 3σ above the brighter of its two
  sides. F213 therefore supplies both the ridge selection and its measurement.
- *Boxes.* Surface brightness is measured in 0.44″ boxes every 8 rows along the trace, with the background taken
  0.77″ to the east and west. Two other background placements (1.1″ east and west; 0.77″ perpendicular to the
  ridge) are run as checks. Ten boxes fall on the trace; two lie on the straight streak and are rejected,
  leaving eight.
- *Uncertainties.* Two per-box error estimates are computed: the calibration pipeline's error, doubled to allow
  for correlated resampled pixels, and the scatter of the same box-minus-background statistic at 828 star-free
  positions in the dark cloud ("empirical"). The adopted error is the larger of the two. In every accepted box
  and filter that is the doubled pipeline error, which is 1.6 to 2.5 times the empirical scatter across
  individual boxes (1.7 to 2.4 for the band medians). The larger
  error is the cautious choice for detection significance and the lenient one for a goodness-of-fit test, so
  Section 3.4 gives the fit under both. Ratios carry bootstrap intervals over boxes.
- *Stars.* Aperture sums of radius 0.17″, 0.33″ and 0.55″ with a local sky annulus. Quoted star colours use
  0.33″. The images are not matched to a common resolution, so star colours depend on the aperture.
- *Extinction screen.* One extra extinction A(2.13 µm), with A ∝ λ^−2.1, is fitted to all accepted boxes in
  F106 to F213 at once (one brightness scale per box).
- *Fading.* Roman magnitudes of star A are compared with its VVV (VIRAC2) means, using as zero point the same
  comparison for isolated VIRAC2 stars within 2.5 mag of star A in that band, in the same Roman images (no
  neighbour within 1″; same 0.55″ aperture). J against F129, H against F158 and Ks against F213 are done
  separately. A wider, 1.65″ aperture is also measured, with a 0.55″ disc masked around the one other VIRAC2
  star inside it (star B). Roman filters are not the VVV filters and no colour transformation is applied
  beyond the alternatives reported.
- *Fading comparison (Section 3.7).* A separate catalogue-level comparison of Roman and VVV magnitudes for
  other young-star candidates and field stars, made with the scripts in `fading/`.

**Catalogues and archives.** Gaia DR3; VVV VIRAC2 astrometry and light curves (Smith et al. 2025; Minniti et al.
2010); 2MASS, GLIMPSE II, SPICY, AllWISE, MSX and the Hi-GAL clump catalogue (which also lists the MIPSGAL
24 µm flux) through IRSA; SIMBAD; the UWISH2 and MHO
catalogues and the Yusef-Zadeh et al. (2009) tables through VizieR; MAST (all missions), the ESO archive, the
ALMA archive, and the Chandra and XMM catalogues at HEASARC. All queries were run on 2026 December 9. The small
catalogue extracts the pipeline reads are cached in `data/raw/`; the manual searches are not scripted.

## 3. Results

### 3.1 Morphology, two stars, and length

![Six calibrated Roman filters](../repro/out/figures/fig1_six_filters.png)

**Figure 2.** The same 36″ field in the six calibrated filters, north up and east left. A = SPICY 62599, the
catalogued candidate nearest the traced filament. B = the star with the fan nebula.

Two point sources 1.49″ apart lie east and north-east of the northern end of the traced feature.

| | Star A | Star B |
| --- | --- | --- |
| Position (J2000, degrees) | 266.50697, −28.59833 | 266.50726, −28.59801 |
| Identification | SPICY 62599; 0.29″ from the SPICY catalogue position; VIRAC2 13497304013962 | a different VIRAC2 source (13497304005907) |
| VVV mean Ks (mag) | 13.45 | 16.40 |
| Role | the catalogued candidate nearest the traced filament; used in the colour comparison | apex of a fan-shaped nebula |

The traced ridge runs nearly north–south, south-west of star A, and bends (Figure 2). The adopted F213 trace
spans 4.56″, including a bridged masked section. Varying the stopping threshold from 2 to 5 gives 4.56–4.63″.
The stopping rule uses eight rows (0.44″); the physical endpoints are unknown. The nearest traced point is
1.96″ from the star, and the southern end of the trace is 5.11″ from star A in a straight line. The trace does
not point convincingly back to the star: a straight line through its northern 8, 12 or 20 rows misses star A
by 1.8 to 2.0″, nearly the whole gap, and the ridge contrast in the northernmost traced row is below zero
(−1.5σ). A curved continuation is possible, and star A is closer to the ridge than star B, but this is a
proximity argument: the images do not establish whether the filament reaches star A or is illuminated by it.
At its southern end the trace stops abruptly, in rows where the
ridge still stands about 11σ above its surroundings and where a masked field star 0.9″ to the east removes
part of the background used by the test. So 4.56″ is the traced length, not the full extent, and the narrow
range of end points does not measure where the filament ends. A second, fainter nebula with its own streak
lies to the south-west beside SPICY 62589, which is 16.8″ from star A.

### 3.2 Surface brightness

Median excess over the local background in the eight ridge boxes:

| Filter | Wavelength (µm) | Median excess (MJy/sr) | Signal-to-noise of the median | Boxes above 3σ |
| --- | --- | --- | --- | --- |
| F062 | 0.62 | −0.003 ± 0.017 | −0.2 | 0 of 8 |
| F106 | 1.06 | 0.018 ± 0.020 | 0.9 | 0 of 8 |
| F129 | 1.29 | 0.051 ± 0.021 | 2.4 | 0 of 8 |
| F158 | 1.58 | 0.215 ± 0.023 | 9.4 | 6 of 8 |
| F184 | 1.84 | 0.874 ± 0.046 | 19.1 | 8 of 8 |
| F213 | 2.13 | 1.849 ± 0.063 | 29.1 | 8 of 8 |

The filament is securely detected in F158, F184 and F213, marginal in F129 and not detected at shorter
wavelengths. These errors describe the measurement in the selected boxes; they are not survey-wide detection
significances. The audit figure `repro/out/figures/fig2_boxes_audit.png` shows every box on every filter.

### 3.3 Colours

Flux ratios between filters (filament: ratio of the median excesses over the eight boxes, with 68% bootstrap
intervals; stars: 0.33″ apertures).

| Flux ratio | Filament | Star A (SPICY 62599) | Star B |
| --- | --- | --- | --- |
| F158 / F129 | 4.25 (2.52 to 6.12; poorly constrained) | 2.83 | 3.40 |
| F184 / F158 | 4.06 (3.46 to 4.73) | 2.68 | 1.65 |
| F213 / F158 | 8.59 (7.04 to 10.30) | 5.54 | 2.28 |

The other two background placements give F213/F158 = 8.64 and 8.44, and the median of per-box ratios is
8.84 ± 1.1. Star A's F213/F158 depends on aperture: 5.14, 5.54 and 6.09 for 0.17″, 0.33″ and 0.55″. This is
expected without matching the images to a common resolution: the point-spread function is wider at longer
wavelengths, so a small fixed aperture keeps a smaller share of the star's light there and makes the star look
bluer than it is. The filament is redder than star A by a factor of 1.4 to 1.7 in F213/F158, depending on the
aperture, and much redder than star B.

![F213/F158 ratio map](../repro/out/figures/fig3_ratio_map.png)

**Figure 3.** F213 image, F213/F158 ratio map, and the F213 residual after subtracting star A's ratio times
F158. The ratio map is blanked with a display mask based on three times the control-box scatter; pixel colours
are illustrative. Pixel axes; x increases to the east.

### 3.4 Extinction-screen test

If the filament is star A's light seen through extra dust, one extinction value should reproduce all its
colours. The joint fit gives A(2.13 µm) = 0.62 ± 0.07 mag (68% interval 0.55 to 0.69). Over three background
placements and three star apertures the value ranges from 0.48 to 0.68 mag; most of that range comes from the
aperture used for the star (0.68, 0.62 and 0.53 mag for 0.17″, 0.33″ and 0.55″). Fitting F213/F158 alone gives
0.54 mag.

How well the screen fits depends on which per-box errors are used (Section 2):

| Per-box errors | A(2.13 µm) (mag) | χ² for 31 degrees of freedom | Residuals by filter (σ) |
| --- | --- | --- | --- |
| Adopted (doubled pipeline error) | 0.62 ± 0.07 | 33.4 for 31 (p = 0.35) | F106 +1.0, F129 +0.6, F158 −0.7, F184 +2.7, F213 −1.2 |
| Empirical (scatter at star-free positions) | 0.64 mag (0.57 to 0.71) | 156.5 for 31 (p below 10⁻¹⁷) | F106 +2.3, F129 +1.4, F158 −1.7, F184 +5.3, F213 −3.1 |

With the adopted errors the fit is acceptable. With the empirical errors, which are about half as large, it
is not: over the nine combinations of background placement and star aperture χ² runs from 101 to 190 for 31
degrees of freedom. Two things suggest the adopted errors are too large for this purpose: they exceed the
measured star-free scatter in every box, and the short-visit and deeper coadds of Section 3.5 agree better than
those errors predict (χ² per box of 0.64 and 0.20, though common sky structure partly cancels between repeat
visits). The empirical scatter may in turn be somewhat too small on
the ridge itself, where the surface is brighter than at the comparatively dark, clear control positions. The
formal fit also ignores covariance: adjacent boxes sample one structure, the same star colour enters every
box, and the bands have different point-spread functions and observing dates; its interval is widened by the
fitted χ² per degree of freedom. In summary: **a reddened copy of star A's aperture fluxes approximately
follows the colours. Its nominal goodness of fit is acceptable with the doubled pipeline errors and poor with
the blank-region scatter. F184 shows the largest coherent positive residual. These fits do not identify the
emission mechanism.** A spatially blocked or injection-based test on PSF-matched data would address the main
uncertainty.

The misfit has several possible causes that these data cannot separate: star colours measured in unmatched
apertures (above), colour changes along the filament, grain scattering that is not grey, an extinction law
other than λ^−2.1, or line emission in F184 (attributing the F184 residual to a particular line needs a spectrum
or a bandpass-integrated line model).

The same fit against star B needs 1.74 mag. With the adopted errors it gives χ² = 36.2 for 31 (p = 0.24) and
leaves F129 off by 2.7σ; with the empirical errors χ² = 176.3 for 31 and F129 is off by 6.5σ. Star B is
disfavoured as the light source, mainly by F129, but under neither error model does χ² alone separate the two
stars cleanly.

A reddened copy of star A's light thus describes the broadband colours to first order. This does not show
that the light is scattered: scattering by small grains would make the light bluer than the star, so the
reading needs the extra extinction to outweigh that, and a line contribution inside F184 and F213 could hide
in the same numbers.

### 3.5 Repeat visits

The archive holds separate 60 s visit coadds (Level 3 products, one visit in each band) in F184 and F213 that
start 105 s and 102 s before the deeper stacks. The tile's detector lists differ in part (WFI10 and WFI11 for
the visits; WFI11, WFI12, WFI14 and WFI15 for the stacks, so WFI11 is common to both); those lists are for the
whole tile and do not establish which detector supplied the pixels at this position. In the same eight boxes:

| Filter | 60 s visit (MJy/sr) | Deep stack (MJy/sr) | Ratio |
| --- | --- | --- | --- |
| F213 | 2.086 ± 0.094 | 1.849 ± 0.063 | 1.13 ± 0.06 |
| F184 | 0.835 ± 0.068 | 0.874 ± 0.046 | 0.96 ± 0.09 |

Box by box the two agree within their adopted errors (χ² per box 0.64 and 0.20 for F213 and F184; values this
far below 1 are a sign that those errors are generous, see Section 3.4). The F213 medians differ by about 2σ.
The ridge recurs in F184 and F213 short-visit and deeper coadds, and in F158 several days later (F184 on
October 7, F213 on October 8, F158 on October 12). Individual calibrated exposures, detector coordinates and
data-quality flags have yet to be checked. A defect confined to one exposure is therefore very unlikely, but a
repeatable point-spread-function or illumination feature, an optical ghost or persistence is not tested: the
short and deep visits are minutes apart and their detector lists share WFI11.

![60 s visits against deep stacks](../repro/out/figures/fig5_visits.png)

**Figure 4.** The 60 s visits and the deep stacks in F184 and F213, with the per-box comparison.

### 3.6 Fading of star A

We compare Roman with the VIRAC2 band means. For star A, the cached Ks and H observations span 2010–2018 and J
spans 2010–2019. Star A in 2026 October, relative to those means (positive = fainter now):

| Bands compared | 0.55″ aperture (mag) | 1.65″ aperture, star B masked (mag) | 1.65″ aperture including star B (mag; earlier value, comparison only) | Comparison stars | 0.55″ value with brightness trend / colour term (mag) |
| --- | --- | --- | --- | --- | --- |
| F213 against Ks | 1.57 ± 0.11 | 1.27 | 1.10 | 106 | 1.45 / 1.63 |
| F158 against H | 2.45 ± 0.15 | 2.11 | 1.74 | 57 | 2.30 / 2.51 |
| F129 against J | 3.13 ± 0.41 | 2.76 | 2.45 | 16 | 2.65 / 2.91 |

The uncertainties combine the star-to-star scatter of the comparison stars (0.11, 0.15 and 0.39 mag) with the
zero-point error and star A's own photometric error; the scatter dominates, and the same uncertainty applies
to the wide-aperture columns. They exclude systematic uncertainty from blending, aperture choice and
cross-band calibration.

*Apertures.* VVV's seeing-limited measurement may have included nebulosity that the 0.55″ Roman aperture
leaves out, so a wider Roman aperture is also given. Star B lies 1.49″ from star A, inside a 1.65″ aperture.
VIRAC2 lists it as a separate source, which does not prove that star A's VVV magnitude was free of blending.
An earlier version of this note summed the 1.65″ aperture without masking star B (fourth column, kept
for comparison). Masking B (a 0.55″ disc, 7% of the aperture area, not refilled) reduces the measured
wide-aperture net flux by 14%, 29% and 24% at F213, F158 and F129; these figures also include local background
and aperture effects. The two image apertures give K-equivalent offsets of 1.27 and 1.57 mag. These illustrate
sensitivity to aperture and blending: 1.3 to 1.6 mag is the image-aperture range, not a pair of bounds on the
true stellar fade, and the wide aperture still uses the small-aperture field zero point. A separate reduction
of the same Roman and VVV observations gives 1.69 mag (Section 3.7).

*Checks.* Star A's single VVV Ks measurements ranged from 13.05 to 13.85 over eight years, so the Roman value
is outside anything VVV recorded. No pixel within 0.55″ of star A is non-finite in any filter. At 2.1 µm star B
agrees with VVV to −0.02 ± 0.11 mag, and at 1.6 µm to −0.08 ± 0.15 mag. At 1.3 µm star B is +1.09 ± 0.41 mag
off; its VVV J magnitude, 19.1, rests on two epochs near the survey limit, so this does not test the J
comparison either way.

*Weaknesses.* The Roman-minus-VVV offset of the comparison stars is not constant. At F213 against Ks it trends
with brightness (−0.078 ± 0.011 mag per mag; brighter stars sit higher, which may be the onset of saturation
or blending), and at F129 against J it depends strongly on colour (−0.55 ± 0.04 mag per mag of H − Ks). The
last column shows what allowing for either does; the J value moves by up to 0.5 mag. Star A's VVV means rest on
315 Ks epochs in the VIRAC2 source table (the light-curve file used in Section 4.4 has 321 points) but only
26 in H and 43 in J. The fading grows toward the blue, which is the direction added dust
on the line of sight would give, but less steeply than the λ^−2.1 law used in Section 3.4: the H and J fadings
are 1.6 and 2.0 times the Ks fading, where that law gives 1.7 and 3.1 (arithmetic, for VVV-like wavelengths of
1.65, 1.25 and 2.15 µm; Roman's nominal wavelengths give 1.9 and 2.9). An intrinsic change is not
excluded. All of this rests on one Roman epoch and on comparing different filter systems.

![Roman minus VVV offsets](../repro/out/figures/fig7_fading.png)

**Figure 5.** Roman (2026 October) minus archival VVV mean magnitudes for isolated comparison stars, band by band, with star A
marked for the 0.55″ aperture, the 1.65″ aperture with star B masked, and the earlier unmasked 1.65″ sum.

### 3.7 Is a fade this large unusual among similar candidates?

This subsection uses a separate, catalogue-level measurement (`fading/`; run once, not part of
`repro/run_all.py`).

**Method.** For 87 Roman sky cells (the cell of SPICY 62599, 60 others chosen one at a time to add the most
further SPICY sources, and 26 from earlier work) the Roman pipeline's own source catalogues in F213 (all 87
cells) and F158 (82 of them) were matched within 0.3″ to
VIRAC2 stars with VVV mean Ks below 16.5. The Roman 0.4″ aperture fluxes were put on the VVV scale with field
stars (a zero point per sky cell, a trend with magnitude, and a linear H − Ks colour term). For every star,
ΔKs is the Roman F213 magnitude on that scale minus the 2010 to 2018 VVV mean Ks; positive means fainter in
2026 October. A "clean" sample keeps stars with no Roman flags, not flagged as extended, without a
significant neighbour within 1″, away from catalogue edges, and with at least 20 VVV epochs. We drew up to 20
comparison stars per candidate from the same cell within 0.25 mag of its VVV Ks. Fractions describe the
selected catalogue matches. Incompleteness and crowding can bias them, and the Wilson intervals omit
selection, repeated controls and cell-to-cell variation. Statistics use VVV Ks 11.5 to 16.

**Checks.** For clean field stars with Ks 13 to 15 the robust scatter of ΔKs is 0.077 mag (102,874 stars). By
this route SPICY 62599 has ΔKs = +1.69, ΔH = +2.65 and ΔJ = +3.06 (J from 540 comparison stars with 0.31 mag
scatter; +2.47 if a trend with J magnitude is fitted), against 1.57, 2.45 and 3.13 from the images in
Section 3.6. The two routes are separate reductions of the same Roman and VVV observations, with different
apertures and calibration stars; their default estimates differ by 0.08 to 0.19 mag, and the J trend moves the
catalogue J value by 0.6 mag, more than that difference.

**Result.** Fractions of the clean sample that are fainter in Roman than their VVV mean, with 95% (Wilson)
intervals:

| Group | Stars or draws | Fainter by more than 1.0 mag | Fainter by more than 1.5 mag |
| --- | --- | --- | --- |
| SPICY Class I, SPICY 62599 left out | 63 | 2 = 3.2% (0.9 to 10.9%) | 1 = 1.6% (0.3 to 8.5%) |
| Matched control draws for the Class I stars | 1,280 | 1 = 0.08% (0.01 to 0.44%) | 0 = 0% (0 to 0.30%) |
| All SPICY classes, SPICY 62599 left out | 1,121 | 17 = 1.5% (0.9 to 2.4%) | 7 = 0.6% (0.3 to 1.3%) |
| Matched control draws for all SPICY stars | 22,405 | 35 = 0.16% (0.11 to 0.22%) | 9 = 0.04% (0.02 to 0.08%) |

The control rows count matched control draws, not distinct stars: a field star can be drawn again for another
candidate, the draws for SPICY 62599 itself are included, and seven candidates of all classes had fewer than
20 available. At the target's own catalogue-route change of 1.69 mag the counts are 1 of 63 other Class I
candidates, 0 of 1,280 Class I control draws, and 8 of 22,405 all-class control draws.

One of the 63 other clean Class I stars fades at least as much as SPICY 62599 (SPICY 65651, +1.96 mag), which
places SPICY 62599 at the 98th percentile of that sample. Its Roman-equivalent Ks of 15.14 is 1.29 mag fainter
than the faintest of its 315 VVV epochs; only one of the other 1,121 clean SPICY stars lies further beyond its
own faintest VVV epoch. Most other large faders already had large amplitudes in VVV; SPICY 62599 did not
(standard deviation 0.17 mag).

**Caveats.** The Class I sample is 64 stars, so "3.2%" is two stars. A star with no Roman catalogue source
within 0.3″ is not counted (18% of SPICY stars with coverage, 30 of them Class I). A missing object can be a
fader, a non-fader or a bad match, so the observed fraction is not a lower bound on how common such fades are.
The "not extended" cut was
chosen after looking at field stars, where it removes an artefact tail of false faders; it also removes 25 of
89 otherwise clean Class I stars, and without any quality cut the Class I fraction is 8 of 112 (7.1%) against
2.8% for matched control draws. (That 112 is the 113 matched Class I stars of the statistics less SPICY 62599.
The footprint bookkeeping in `results.json` counts 112 Class I and 1,775 stars of all classes where the
statistics and the exported table have 113 and 1,776, because one matched Class I star, SPICY 63118, lies just
outside the listed sky-cell outlines.) The controls match sky cell and VVV Ks, not colour, nebulosity or
variability. The 87 sky cells are about 4% of the roughly 2,250 in the survey and were chosen
for SPICY density. One Roman epoch is compared with an eight-year mean, in filters that are not the same. The
comparison says how common such a fade is among catalogue Class I candidates; it does not say whether
SPICY 62599 is young or evolved.

The fifteen largest faders and brighteners are listed in `fading/out/top15_faders_clean.csv` and
`top15_brighteners_clean.csv`. They are unvetted leads from single catalogue measurements, not findings.

![Roman minus VVV for SPICY classes and field stars](../fading/out/fading_comparison.png)

**Figure 6.** Left: distribution of ΔKs for clean SPICY stars by class and for matched control draws. Right:
fraction of stars whose |ΔKs| exceeds a given value; this is the absolute change, so brightening counts too,
whereas the fractions quoted in the text count only fading. The Class I curve includes SPICY 62599, and the
control curve is a separate draw from the one in the table. The vertical line marks SPICY 62599 (catalogue
route); the dotted line, in the left panel only, is the image value of Section 3.6.

## 4. The star in the literature and archives

### 4.1 Identifications

Star A is 2MASS J17460168−2835539 = SSTGC 584613 = SSTGLMC G000.3350+00.0996 = SPICY 62599 = UGPS
J174601.67−283553.8. The second nebula's source is SPICY 62589. The cached SPICY query has five candidate young
stellar objects within 45″. The cloud is catalogued as a dust clump: BGPS G000.338+00.097 (1.1 mm; Rosolowsky
et al. 2010), AGAL G000.336+00.101 (870 µm; Contreras et al. 2013) and HIGALBM0.3354+0.0990 (Elia et al. 2021).
It is also the dark nebula Dobashi 0020 (Dobashi 2011).

### 4.2 Published studies and catalogue searches

These are manual searches (Section 7).

- SIMBAD links 14 papers to the nine objects within 45″; thirteen are survey catalogues. The one targeted study
  is An et al. (2011), who took Spitzer IRS spectra of 107 colour-selected candidates to find massive young
  stellar objects in the Central Molecular Zone. SSTGC 584613 is in their sample table with young-stellar-object
  status "no". Their test was designed for massive objects at the Galactic centre, and they report that most
  rejected sources are evolved giants.
- Kuhn et al. (2021) classify the source from Spitzer colours as Class I, with spectral index +2.18. SPICY 62589
  is also Class I (index +0.59).
- No SIMBAD entry within 108″ is typed as a Herbig-Haro object, outflow or reflection nebula.
- Yusef-Zadeh et al. (2009): nearest entry in any table is 4.3′ away.
- UWISH2, the survey of extended 2.12 µm molecular-hydrogen emission (Froebrich et al. 2015), covers the
  position in tile H2_lm2_15_16, observed 2013 August 27. Its catalogue has 69 features within 3°, 32 of them
  classified as jets, the nearest 7.3′ away. Nothing is catalogued at the position.
- The MHO catalogue of molecular-hydrogen flows (Davis et al. 2010; 984 objects in the 2010 VizieR edition) has
  no entry within 8.9°. Later additions were not checked.

### 4.3 Spectral energy distribution

The table combines near-infrared stellar photometry with longer-wavelength measurements of the surrounding
region (values recomputed by `repro/06b_archive.py` from the cached rows). The Hi-GAL centroid lies about 3″
from A. The WISE row carries contamination and extension flags. The cold-component temperature, mass and
luminosity characterize the clump.

| Wavelength (µm) | Survey | Flux density |
| --- | --- | --- |
| 1.25 | VVV (VIRAC2 mean) | 0.36 mJy |
| 2.15 | VVV (VIRAC2 mean) | 2.8 mJy |
| 3.6 | GLIMPSE II | 6.1 mJy |
| 4.5 | GLIMPSE II | 14.8 mJy |
| 5.8 | GLIMPSE II | 13.4 mJy |
| 12 | AllWISE | 0.16 Jy |
| 21 | MSX | 2.7 Jy |
| 22 | AllWISE | 2.2 Jy |
| 24 | MIPSGAL (via the Hi-GAL clump table) | 3.0 Jy |
| 70 | Hi-GAL | 16 Jy |
| 160 | Hi-GAL | 89 Jy |
| 250 | Hi-GAL | 89 Jy |

Flux density rises about 2,600-fold from 3.6 to 70 µm. The Hi-GAL clump table gives a dust temperature of 17.6 K
and a bolometric temperature of 37 K. The WISE, MSX and MIPS beams and the IRS slit can already mix star A,
star B and nebulosity, and the far-infrared beams include the other candidates, so the rise is that of the
assembled sightline and the far-infrared values describe the clump, not star A alone. Surveys: Churchwell et al. (2009), Gutermuth & Heyer
(2015; the 24 µm value is the one listed in the Hi-GAL clump table), Wright et al. (2010), Egan et al. (2003),
Skrutskie et al. (2006), Elia et al. (2021). The 22 µm flux uses the WISE zero point of Jarrett et al. (2011).

The public Spitzer IRS spectrum (CASSIS, Lebouteiller et al. 2011; AOR 23974400) was inspected as an archive
plot only: a continuum rising
from near zero at 8 µm to about 3 Jy at 25 µm and 5 Jy at 35 µm. A cold envelope gives that shape, but evolved
stars with detached shells can also rise through 35 µm, so the spectrum does not settle the star's nature.

### 4.4 Variability before 2026

The VIRAC2 light curve has 321 Ks measurements on 94 nights over 8.05 years. Its 5th to 95th percentile range,
13.17 to 13.75 mag, is wider than that of 98% of the 41 VIRAC2 stars within 30″ and ±1 mag of its brightness.
The same percentile width for SPICY 62589 is 0.81 mag.

The nightly periodogram has peaks at 202 and 449 days (Lomb-Scargle powers 0.55 and 0.48), consistent with
annual aliases; their baseline resolution scales are about 14 and 68 days. The maximum power was exceeded in
0/2,000 nightly permutations and 377/2,000 season resamplings. No period is established. In more detail:

- *Alias.* The two peaks are one-year aliases of each other (beat period 367 days; the sampling window peaks at
  365 days). Sinusoids at the two periods fit almost equally well (rms 0.114 and 0.122 mag). The data do not say
  which, if either, is real.
- *Resolution, not error.* The 14- and 68-day scales are the frequency resolution set by the eight-year
  baseline (period squared over time span), not fitted period uncertainties.
- *Null models.* Zero exceedances in 2,000 nightly permutations give a one-sided 95% upper bound of 0.15% under
  that white-noise null. The season test maps each season's ordered magnitudes onto another season's sampling;
  it is one surrogate for correlated variability, and 19% of its trials reach the observed power. A peak this
  high is unremarkable if the star simply varies slowly and irregularly.
- *What is established* is that the star varied by about 0.6 mag (5th to 95th percentile width; the full
  sampled range is 0.81 mag) over 2010 to 2018.

If it were a Mira variable with a 200-day period (absolute K magnitude near −7; cf. Whitelock et al. 2008), its
H − Ks of 1.36 would put it at about 60 kpc, far beyond the usual Galactic-disc or bulge distance for this
sightline under those Mira assumptions (an intrinsic H − Ks of 0.20 and
A ∝ λ^−2.1, which give an extinction of 1.56 mag at Ks). An ordinary pulsating giant is therefore
unlikely; a dust-enshrouded evolved star near the Galactic centre is not excluded by this argument.

![VVV light curve and periodograms](../repro/out/figures/fig4_variability.png)

**Figure 7.** VVV Ks light curve of star A, periodograms of all points and of nightly medians, and the
spectral window.

### 4.5 Distance, and why it is fragile

**Gaia star counts.** The cloud's silhouette is mapped from the Roman F158 image in 2.75″ cells; the connected
dark region containing the nebula covers 1.08 arcmin². Gaia DR3 has 3 sources on it (2.8 per arcmin²) against
20.95 per arcmin² off the cloud in the same tile, a deficit of 87%. All three pass the quality cut used here
(parallax error below 0.35 mas, RUWE below 1.4); their inverse parallaxes are 0.72, 1.38 and 1.97 kpc. Two
stars have parallax signal-to-noise ratios of 6.1 and 8.3 (1.39 ± 0.23 mas and 0.72 ± 0.09 mas);
the third has 2.4 (0.51 ± 0.22 mas, a 1σ range from 1.4 to 3.4 kpc). If the cloud hid no stars,
9.1 stars passing the cut would be expected on the silhouette (Poisson probability of 3 or fewer: 1.9%).
Under an opaque-screen, locally uniform star-count model the count-matching distance is 1.36 kpc. The
1.00–2.12 kpc interval propagates counting uncertainty only. We use 1.5 kpc illustratively.

This is fragile, for reasons that go beyond the small number of stars:

- It rests on three stars, one of which has no useful parallax.
- It assumes an opaque screen and a representative off-cloud population. Gaia completeness, foreground
  extinction and smooth gradients can change the counts.
- Stars projected nearby do not date the filament or establish that star A belongs to the clump.
- The quality cut is on the parallax error, not on its significance: 64 of the 157 off-cloud reference stars
  have parallax below three times its error, and two have negative parallaxes. Repeating the count with only
  stars whose parallax is at least three times its error leaves 2 stars on the cloud against 5.4 expected
  (Poisson probability 9%), and a count-matching distance of 1.2 kpc (0.9 to 2.0).
- Distances are plain inverse parallaxes.
- The silhouette runs into the western edge of the tile, so its true extent is not known, and the three stars
  appear to lie near its boundary (Figure 8).
- A star at 1.97 kpc on the adopted silhouette is awkward for a cloud at 1.4 kpc, unless that star's parallax
  is simply too uncertain to place it or the silhouette is leaky.
- An earlier draft offered a silhouette built from cell means as an alternative that put no Gaia stars on the
  cloud. That variant is biased, because a star brightens the mean of its own cell and so removes itself from
  the darkest cells. It is not an independent check.

The estimate suggests that the cloud is in the foreground of the Galactic centre, and little more.

![Cloud silhouette and Gaia sources](../repro/out/figures/fig6_gaia_silhouette.png)

**Figure 8.** F158 median in 2.75″ cells, the adopted silhouette, and Gaia DR3 sources. East is to the right in
this figure; the silhouette meets the western (left) edge of the tile.

**Other indicators.** VIRAC2 lists parallaxes of 3.6 ± 1.4 mas for star A and 5.4 ± 2.5 mas for SPICY 62589,
which would mean a few hundred parsecs and conflict with the Gaia star at 1.38 kpc on the cloud; ground-based
parallaxes of very red sources in nebulosity are prone to bias and we do not use them. Hi-GAL lists a gas
velocity of +4.8 km/s and a kinematic distance of 10.1 kpc, but kinematic distances are degenerate toward
l = 0°. Gaia DR3 has no source within 3″ of star A (not scripted).

**Scale.** We use 1.5 kpc (about 4,900 light-years) illustratively, as a round value inside the 1.00–2.12 kpc
interval; it is not a second estimate.
Then 1″ is 1,500 au and the traced filament is about 6,800 au long (arithmetic).
The Hi-GAL clump scales to about 216 solar luminosities and 61 solar masses at that distance. These are the
whole clump's values; the gas clump mass is not an estimate of the stellar mass.

### 4.6 Other archives

Manual queries (Section 7). No Hubble observation covers the position. For JWST program 10678 (The JWST/NIRCam
Legacy Survey of the Galactic Center, Cycle 5, PI R. Schödel; see also Schödel et al. 2026), six NIRCam observations in F212N and F480M with footprints containing the
position are listed as planned in the author's 9 December 2026 archive query; the pointing and status have not
been verified further.
The ESO archive holds 803 VVV and VVVX images (2010 to 2019) and no adaptive-optics imaging or spectroscopy. The
ALMA ACES survey (2021.1.00172.L) covers the position at 3 mm. No X-ray source lies within 10″ in the Chandra
Source Catalog (Evans et al. 2024) or 15″ in the 4XMM catalogue (Webb et al. 2020; the release searched was not
recorded).

## 5. Discussion

### 5.1 Three readings

The percentages below are the author's subjective estimates. They are not measurements and no calculation
produces them. They were first set after the three referee passes described in Section 5.4 (about 65%, 20% and 15%), and were
revised once, to the values below, after the stricter fit test of Section 3.4 showed that a single extinction screen does not fit
within the noise and that F184 is brighter than the screen predicts. This is the one place
where they are defined; the README, the one-page summary and the infographic repeat the numbers.

Assuming the feature is real and belongs to A, the author assigns about 55% to a young star with
continuum-dominated emission, 30% to a young star with shock-line-dominated emission, and 15% to an evolved
star. These are personal judgments.

The three readings are meant to exclude one another and sum to 100%:

1. the star is young and the filament's light is mainly scattered starlight (about 55%);
2. the star is young and line emission from shocked gas (a jet) supplies much or most of the filament's light,
   alone or mixed with scattered light (about 30%);
3. the star is evolved, not young, whatever the filament's light is (about 15%).

Because they sum to 100%, they are conditional on the feature being real and associated with star A, which the
images do not establish (Section 3.1). No number is given for an instrumental artefact, or for the unassociated
alternatives: a bright edge of structured background emission, a variation in dust column, or an unrelated
dust filament seen near the star by chance. The boundary between "mainly scattered" (reading 1) and "much"
line emission (reading 2) is not defined more sharply than these words.

**1. Young star, scattered starlight (about 55%).** Star A's light scattered off a dusty structure, seen
through about 0.6 mag more extinction at 2.13 µm than the star itself. The infographic splits this into two
parts, also by judgment: the wall of a cavity carved by an outflow from the star (about 40%), and a dust lane
not shaped by an outflow that happens to be lit by the star (about 15%). For: one screen reproduces the trend
of the colours in five filters (Section 3.4); nothing in the broadband data requires lines; a continuum
feature would be invisible to a narrow-band-minus-continuum survey such as UWISH2. Against: the screen does
not fit within the noise under the stricter error model, with F184 2.7σ to 5.3σ above it; scattering alone
would make the light bluer, so the reading depends on the extra extinction; the trace does not point
convincingly back to the star (Section 3.1).

**2. Young star, shocked molecular-hydrogen jet, alone or mixed with scattered light (about 30%).** In embedded young stars the main near-infrared coolant of jets
is shocked molecular hydrogen, with the 2.12 µm 1–0 S(1) line the standard tracer (Caratti o Garatti et al.
2006; Davis et al. 2010). The H₂ 1–0 S(1) line falls in F213. Other lines could contribute to several filters;
attributing the F184 residual to H₂ requires a spectrum or a bandpass-integrated line model. Molecular-hydrogen
emission and a jet are also separate inferences: fluorescent gas or shocked cavity gas emits the same lines.
Curved and S-shaped jets are common (Frank et al. 2014), and
variable driving sources are common: one fifth of jet sources in Cygnus-X vary by more than 0.5 mag at K (Makin
& Froebrich 2018), and long-period variable young stars are an established class (Contreras Peña et al. 2017;
Lee et al. 2020). The F184 excess over the screen fit is in the direction lines would give, though it has other
possible causes (Section 3.4). Against: a reddened copy of the star's light already accounts for most of the
colour, and UWISH2 catalogued nothing (below).

**3. The star is evolved, not young (about 15%).** A dusty evolved star (OH/IR or post-AGB) can also fade, vary on
hundred-day timescales, and carry a scattered-light or outflow nebula. For: An et al. (2011) did not classify it
as a young stellar object; the variability resembles that of evolved stars. Against: the Class I colours (Kuhn
et al. 2021), its projected position about 3″ from the centroid of a cold clump with four other catalogue
candidates within 45″ (projected proximity, not shown membership), and
the Mira distance argument (Section 4.4). In this case the filament could be scattered light or an outflow from
the evolved star; the 15% covers both.

### 5.2 The UWISH2 argument

UWISH2 imaged the position in 2013 and its catalogue has nothing there. Its 5σ surface-brightness limit is
4.1 × 10⁻¹⁹ W m⁻² arcsec⁻² (Froebrich et al. 2015). An order-of-magnitude estimate made during the referee
reviews, with these assumptions, was that if a 3 MJy/sr F213 excess were molecular-hydrogen lines, with 35 to
55% of it in the S(1) line and a 0.3″-wide filament blurred to 0.8″ seeing, the peak would be about 4.9 to 7.7
times that limit. Scaled to the pipeline's median excess of 1.85 MJy/sr (1.85/3 times 4.9 to 7.7) that is
roughly 3 to 5 times the limit (arithmetic; it assumes all of the 2026 F213 excess is line emission before
assigning the S(1) share). Neither figure is a measured local limit. The catalogue absence weakly disfavors a
persistent, predominantly H₂ feature of the assumed width and line spectrum. We have not measured a 2013 upper
limit at this position. Scattered continuum would not have been catalogued.

The argument has limits. Only the catalogue was checked, not the UWISH2 image. The line fraction and filament
width are assumed, and a small line fraction, extinction, or the catalogue's area requirements would change the
result. Crowded Galactic-centre fields leave strong subtraction residuals. And star A has changed
brightness since 2013, so the filament may have too.

### 5.3 What the fading adds

The fading of star A is the most secure new measurement here and does not depend on what the filament is. Two
reductions of the same Roman and VVV observations give it (image apertures in Section 3.6, pipeline catalogues
in Section 3.7), and it exceeds anything in the star's eight-year VVV record.

The comparison in Section 3.7 puts it in context. Among 63 other well-measured candidates of the same class,
two were more than one magnitude fainter than their earlier average. One was at least as faint relative to its
average as SPICY 62599 was in the catalogue comparison. Among 1,280 field-star comparisons matched to this
class, one exceeded one magnitude (0.08%) and none matched the target's 1.69-magnitude change. Across controls
matched to all candidate classes, 35 of 22,405 comparisons (0.16%) exceeded one magnitude and 8 of 22,405
reached 1.69 mag. So a fade this large appears to be uncommon but not unique: 17
other SPICY stars of all classes faded by more than 1 mag. Large dimmings are known in both young and evolved
dusty stars, so the fade does not by itself say which SPICY 62599 is, and the percentages in Section 5.1 were
not changed because of it.

If the filament is scattered light from star A, its brightness may respond to changes in the star with a
light-travel delay, under the conditions set out in Section 6.2.

### 5.4 Correction history

The first draft of this note (2026 December 9) was titled as a candidate protostellar jet. It argued that the
filament was far redder than "the star at its base" and that extinction could not produce that colour
difference, so line emission was needed. Three AI referee passes on that draft and its files (OpenAI GPT-6.2
Astra and GPT-6.1 Terra through Codex; Google Gemini 4 Neon) found the error: the comparison star was star B,
the fan-nebula star 1.5″ away, and the published coordinates were the fan's. Star A is the nearby SPICY
candidate used in the revised colour comparison. The revised comparison reproduced the broad colour trend, so
the original argument for line emission no longer held. The jet conclusion was withdrawn and the author's jet
estimate fell from about 60% to about 20%. The stricter error model subsequently showed a significant misfit,
and the author revised the conditional weights from 65/20/15 to 55/30/15 (Section 5.1).

A scripted pipeline written afterwards replaced the hand-placed boxes of both the first draft and the first
correction (one box sat on a point source; some backgrounds fell on the straight streak). It changed several
numbers again: the length from "about 10″" (visual) and "at least 6″" to 4.56″ traced; the filament F213/F158
from 10.6–13.2 to 8.6; the extinction screen from 1.1 to 0.62 mag; the fading at 2.1 µm from 1.3 to 1.57 mag.
The direction of every conclusion stayed the same. Part B of [`paper1_numbers.md`](../paper1_numbers.md) lists
each earlier value beside the pipeline value; the mismatches it reports are with those earlier drafts. Part A
of the same file checks the numbers in this text against the pipeline.

A fourth AI referee pass (Google Gemini, on the repository as a whole) led to further changes on 2026
December 9: the wide-aperture fading had included star B and was re-measured with star B masked (1.10 to
1.27 mag at 2.1 µm); the extinction-screen fit is now reported under both error models, and "statistically
consistent" was withdrawn; the relation of the filament to the star, the light-echo test and the Gaia distance
were stated more cautiously.

A fifth AI referee pass (through Codex, on the release candidate of the repository) led to the changes of 2026
December 10. The trace does not point convincingly back to star A, so every statement about where the
filament begins became a statement of proximity, and the title changed from "at" to "near". The
rarity comparison now states which control sample and which threshold each figure uses. The JWST test is no
longer written as a pass-or-fail rule with numerical cut-offs. The 0.44″ quoted with the traced length is the
stopping scale, not an error; the wide-aperture fading is an aperture range, not a bound; and the wording of
the periodogram, distance, spectral-energy-distribution, UWISH2 and light-echo passages was tightened. A
summary of all referee findings and the changes made is in `reviews/README.md`.

## 6. What new data would test

The present data cannot separate scattered starlight from line emission, or a young star from an evolved one.
Each test names the data, the measurement, and what each outcome would support. They are written
down before the data exist so that the result cannot steer the test.

### 6.1 JWST narrow-band imaging (program 10678)

Status: six NIRCam observations in F212N and F480M with footprints containing SPICY 62599 are listed as planned
in the author's 9 December 2026 archive query. The pointing and status have not been verified further.
`tools/check_new_data.py` repeats the archive query.

1. Register the F212N image to the Roman F213 image using field stars and measure the filament in the same
   ridge boxes.
2. Estimate the continuum under the 2.12 µm line from Roman F213 scaled by field stars, scaling on the nebula's
   neighbours and not on star A, which varies.
3. Compare the filament-to-field-star brightness ratio in F212N with the same ratio in broad F213.

**What the result would support.** A 2.12-micron excess above the filament's local continuum would support
molecular-hydrogen emission. A continuum-dominated measurement would be consistent with scattered starlight. A
nearby continuum filter observed at the same epoch, or a spectrum of the filament, would make the distinction
much clearer. Knots, outward motion or shock-sensitive line ratios would strengthen the jet interpretation.

No numerical threshold is adopted, for four reasons. F212N transmits continuum as well as the line, so a
continuum-like ratio cannot identify where the continuum comes from. A line excess can also come from
fluorescent molecular hydrogen or shocked cavity gas. Webb and Roman would observe at different epochs: field
stars can calibrate an instrumental offset but cannot remove a real change of the nebula between them. And
F480M is far from 2.12 µm as a continuum reference for so red an object. JWST's resolution could also show
whether the feature breaks into knots or stays a smooth sheet, and whether it reaches star A.

### 6.2 Later Roman epochs

Repeat Roman imaging of this region is expected from its bulge and Galactic-plane surveys.

- **Light echo.** Star A was 1.3 to 1.6 mag fainter at 2.1 µm (the image-aperture range) in 2026 October than
  its 2010 to 2018 VVV mean; when between 2018 and 2026 it faded is not known. At 1.5 kpc the traced filament
  spans about 40 light-days along its path, and its southern end is 44 light-days from star A in a straight
  line (arithmetic; all in projection). For dust near the star's plane of the sky, the projected separations
  suggest delays of weeks. The three-dimensional geometry and illumination history are unknown, so a steady
  filament at one later epoch would be inconclusive. (For a projected star–dust separation R and a displacement
  z toward us, the delay relative to the direct light is (√(R² + z²) − z)/c, which can be much shorter or much
  longer than R/c.) If the 2026 dimming was caused by dust crossing only our line of sight, as the colour of
  the fading hints, the filament need not have dimmed at all. Measure the filament-to-field-star ratio at each
  epoch.
- **Proper motion.** Gas moving at 100 km/s across the line of sight shifts 14 mas per year at 1.5 kpc, about a
  quarter of a stacked pixel. Two epochs three or more years apart could test for motion; that sensitivity has
  not been demonstrated. A static wall does not move; a light echo can appear to move faster than any gas.
- **The star.** Continued fading, recovery, or a repeat on a 200- or 450-day timescale would constrain the
  cause, though a repeated cycle alone does not distinguish obscuration from pulsation.

### 6.3 Data that already exist

- **UWISH2 image (2013).** Inspect the continuum-subtracted 2.12 µm image at the registered position and set an
  upper limit by injecting a blurred copy of the Roman filament.
- **VVV images (2010 to 2019).** Stack the Ks frames and look for the filament; its brightness when the star was
  brighter is a second light-echo test.
- **ALMA ACES (3 mm).** Look for SiO or other outflow tracers along the filament, and for the clump's velocity.
- **Spitzer IRS spectrum (2008).** Measure silicate depth, ice bands and any emission lines to separate a young
  star from an evolved one.

### 6.4 What each reading would need

A protostellar jet in the strict sense needs line emission in F212N concentrated in knots, or measured outward
motion. An outflow cavity needs continuum in F212N plus a molecular outflow in ALMA data along the same axis. If
these tests are inconclusive, the filament's origin remains open.

## 7. Limitations

- Broadband photometry cannot separate line emission from continuum. We have no spatially resolved spectrum or
  velocity measurement of the filament.
- The filament is not traced to star A, and the association is by proximity only: the nearest traced point is
  1.96″ from the star and a straight line through the northern trace rows misses it by about 1.8 to 2.0″. The
  trace ends abruptly at the south beside a masked field star, so its length is a
  traced length only. The northernmost box lies where the ridge contrast is weakest, and one box has a
  background on one side only.
- Images were not PSF-matched between filters. Star colours depend on aperture (Section 3.3); a fixed small
  aperture probably makes the star look too blue and the fitted extinction too large.
- The single extinction screen fits only under the adopted, generous box errors; under the measured star-free
  scatter it does not (Section 3.4). Which error model is right is not settled here.
- Single (Level 2) exposures and their data-quality flags were not checked for ghosts or persistence. The
  60 s visits and the deep stacks share detector WFI11. The straight streak crossing the field is unexplained.
- The fading compares Roman filters with VVV filters at one Roman epoch. The comparison-star offsets trend
  with brightness at Ks and with colour at J, VVV has few J and H epochs, and the wavelength dependence of the
  fading is shallower than the extinction law used elsewhere in this note (Section 3.6).
- The fading comparison of Section 3.7 rests on 64 clean Class I stars in 87 of about 2,250 sky cells, omits
  sources missing from the Roman catalogue, uses one quality cut chosen after looking at field stars, and was
  run once outside the one-command pipeline; two of its input tables are not in the repository
  (`fading/README.md`).
- The calibration pipeline is an early release. Field stars give a Roman/VVV flux ratio of 0.89 ± 0.10 at
  F213/Ks, so the absolute scale is checked only to that level.
- The distance rests on three Gaia stars, one of them with a 2.4σ parallax, a quality cut that admits
  low-significance parallaxes, inverse-parallax distances, and a silhouette clipped by the tile edge
  (Section 4.5).
- Not reproducible by code, because they rest on reading or manual queries: the SIMBAD counts, An et al.'s
  table entry, the IRS spectrum description, the UWISH2, MHO and Yusef-Zadeh search results, the archive
  coverage statements in Section 4.6, the 30,951-product and 10-square-degree figures, the "no Gaia source
  within 3″" statement, the 2,250 sky-cell count, and the probabilities in Section 5.1.
- The UWISH2 images were not examined, only the catalogue. The MHO catalogue was checked in its 2010 edition
  only. The literature search used SIMBAD links, VizieR tables and web searches, not a full-text search.
- No human specialist has reviewed this note.

## 8. Acknowledgments and data credits

This work is based on observations made with the NASA Nancy Grace Roman Space Telescope (program 1054),
obtained from the Mikulski Archive for Space Telescopes (MAST) at the Space Telescope Science Institute. VVV
and VVVX VIRAC2 data: based on data obtained from the ESO Science Archive Facility (doi:10.18727/archive/68).
Gaia DR3 data (credit: ESA, Gaia DPAC) came from the ESA Gaia archive. Infrared catalogues (2MASS, GLIMPSE II,
AllWISE, MSX, the Hi-GAL clump catalogue, SPICY) came from the NASA/IPAC Infrared Science Archive; the MIPSGAL
24 µm flux was taken from the Hi-GAL clump table. This work used SIMBAD and VizieR (CDS, Strasbourg), through
which the UWISH2, MHO and Yusef-Zadeh et al. (2009) tables were read, the Chandra Source Catalog and the 4XMM
catalogue through HEASARC, and one archive plot from the CASSIS atlas of Spitzer IRS spectra. The ALMA Science
Archive was searched for coverage only; no ALMA or X-ray data were analysed. The recorded acknowledgements,
citations and outstanding checks, with reuse terms and software versions, are in [`CREDITS.md`](../CREDITS.md).
Preserve the provider credits and applicable notices when distributing this note, the data or figures. None of
the organisations named has reviewed or endorses this work.

## 9. Use of AI

The author is not an astronomer. The search, the analysis, the code and the drafting were done by an AI
assistant (Claude, Anthropic) under the author's direction. Independent review of earlier drafts was done by
other AI models (OpenAI GPT-6.2 Astra and GPT-6.1 Terra through Codex; Google Gemini 4 Neon), and two further AI
reviews of the whole repository (Google Gemini; then a pass through Codex) preceded this version; their findings and the changes made in
response are summarised in `reviews/README.md`. No human specialist has checked the work. The author is
responsible for the content.

## References

Journal, volume and page were checked against Crossref on 2026 December 9 for all entries except those marked †,
which Crossref did not match or which were not looked up, and which are given from standard usage. Entries marked ‡ were opened as arXiv
pages during the literature review ([`literature_review.md`](literature_review.md)); journal details were not
all confirmed.

- An, D., et al. 2011, ApJ, 736, 133, [doi:10.1088/0004-637X/736/2/133](https://doi.org/10.1088/0004-637X/736/2/133)
- Caratti o Garatti, A., et al. 2006, A&A, [arXiv:astro-ph/0512098](https://arxiv.org/abs/astro-ph/0512098) ‡
- Churchwell, E., et al. 2009, PASP, 121, 213, [doi:10.1086/597811](https://doi.org/10.1086/597811) (GLIMPSE)
- Contreras, Y., et al. 2013, A&A, 549, A45, [doi:10.1051/0004-6361/201220155](https://doi.org/10.1051/0004-6361/201220155) (ATLASGAL)
- Contreras Peña, C., et al. 2017, MNRAS, [arXiv:1602.06267](https://arxiv.org/abs/1602.06267) ‡
- Davis, C. J., et al. 2010, A&A, 511, A24, [arXiv:0910.5274](https://arxiv.org/abs/0910.5274) ‡ (MHO catalogue)
- Dobashi, K. 2011, PASJ, 63, S1, [doi:10.1093/pasj/63.sp1.S1](https://doi.org/10.1093/pasj/63.sp1.S1)
- Egan, M. P., et al. 2003, MSX6C Point Source Catalog, AFRL-VS-TR-2003-1589 †
- Elia, D., et al. 2021, MNRAS, 504, 2742, [doi:10.1093/mnras/stab1038](https://doi.org/10.1093/mnras/stab1038) (Hi-GAL 360° clump catalogue)
- Evans, I. N., et al. 2024, ApJS, 274, 22, [doi:10.3847/1538-4365/ad6319](https://doi.org/10.3847/1538-4365/ad6319) (Chandra Source Catalog)
- Frank, A., et al. 2014, Protostars and Planets VI, [arXiv:1402.3553](https://arxiv.org/abs/1402.3553) ‡
- Froebrich, D., et al. 2015, MNRAS, 454, 2586, [doi:10.1093/mnras/stv1729](https://doi.org/10.1093/mnras/stv1729) (UWISH2)
- Gaia Collaboration, Prusti, T., et al. 2016, A&A, 595, A1, [doi:10.1051/0004-6361/201629272](https://doi.org/10.1051/0004-6361/201629272) (Gaia mission)
- Gaia Collaboration, Vallenari, A., et al. 2023, A&A, 674, A1, [doi:10.1051/0004-6361/202243940](https://doi.org/10.1051/0004-6361/202243940) (Gaia DR3)
- Gutermuth, R. A., & Heyer, M. 2015, AJ, 149, 64, [doi:10.1088/0004-6256/149/2/64](https://doi.org/10.1088/0004-6256/149/2/64) (MIPSGAL)
- Jarrett, T. H., et al. 2011, ApJ, 735, 112 † (WISE zero points)
- Kuhn, M. A., et al. 2021, ApJS, 254, 33, [doi:10.3847/1538-4365/abe465](https://doi.org/10.3847/1538-4365/abe465) (SPICY)
- Lebouteiller, V., et al. 2011, ApJS, 196, 8, [doi:10.1088/0067-0049/196/1/8](https://doi.org/10.1088/0067-0049/196/1/8) (CASSIS)
- Lee, Y.-H., et al. 2020, [arXiv:2009.05268](https://arxiv.org/abs/2009.05268) ‡
- Makin, S. V., & Froebrich, D. 2018, ApJS, [arXiv:1708.00394](https://arxiv.org/abs/1708.00394) ‡
- Minniti, D., et al. 2010, New Astronomy, 15, 433, [doi:10.1016/j.newast.2009.12.002](https://doi.org/10.1016/j.newast.2009.12.002) (VVV)
- Rosolowsky, E., et al. 2010, ApJS, 188, 123, [doi:10.1088/0067-0049/188/1/123](https://doi.org/10.1088/0067-0049/188/1/123) (Bolocam survey)
- Schödel, R., et al. 2026, [arXiv:2611.24110](https://arxiv.org/abs/2611.24110) (white paper proposing multi-epoch NIRCam and MIRI imaging of the Galactic Center; program 10678 itself is described in its STScI public file, <https://www.stsci.edu/jwst/phase2-public/10678.pdf>)
- Skrutskie, M. F., et al. 2006, AJ, 131, 1163, [doi:10.1086/498708](https://doi.org/10.1086/498708) (2MASS)
- Smith, L. C., et al. 2025, MNRAS, 536, 3707, [doi:10.1093/mnras/stae2797](https://doi.org/10.1093/mnras/stae2797) (VIRAC2)
- Webb, N. A., et al. 2020, A&A, 641, A136, [doi:10.1051/0004-6361/201937353](https://doi.org/10.1051/0004-6361/201937353) (4XMM)
- Whitelock, P. A., Feast, M. W., & van Leeuwen, F. 2008, MNRAS, 386, 313, [doi:10.1111/j.1365-2966.2008.13032.x](https://doi.org/10.1111/j.1365-2966.2008.13032.x)
- Wright, E. L., et al. 2010, AJ, 140, 1868, [doi:10.1088/0004-6256/140/6/1868](https://doi.org/10.1088/0004-6256/140/6/1868) (WISE)
- Yusef-Zadeh, F., et al. 2009, ApJ, 702, 178, [doi:10.1088/0004-637X/702/1/178](https://doi.org/10.1088/0004-637X/702/1/178)
