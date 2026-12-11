# roman-spicy-62599

Roman images show a curved infrared streak near a star that was about three to four times fainter than in
earlier observations. The images leave a gap between the star and the streak. Dust reflecting starlight is one
plausible explanation. **Candidate only. Not peer reviewed.**

![One-image summary](figures/infographic.png)

## In plain words

- **What.** A curved red ridge is traced for 4.56″ near SPICY 62599. Its nearest traced point is 1.96″ from the
  star. The images do not establish whether the ridge reaches the star or is illuminated by it. (4.56
  arcseconds is about 1/400 of the full Moon's width.) The star is a young-star candidate projected on the dust
  clump BGPS G000.338+00.097. A second star lies farther from the streak than SPICY 62599 does.
- **Where.** RA 266.50697°, Dec −28.59833° (J2000), in NASA's public Roman image released 7 Dec 2026
  (program 1054).
- **What it might be.** One plausible explanation is starlight scattered off dust, for example the wall of a
  cavity carved by the star. It is *not* established as a jet. Dimming the star's own light with one extra
  layer of dust roughly follows the streak's colours, though not every filter within the noise. Assuming the
  feature is real and belongs to A (the star SPICY 62599), the author assigns about 55% to a young star with
  continuum-dominated emission (scattered starlight), 30% to a young star with shock-line-dominated emission
  (glowing gas, a jet), and 15% to an evolved star. These are personal judgments (Section 5.1 of the note).
- **The star dimmed.** In Oct 2026 it was fainter at 2.1 microns than its 2010–2018 average in the
  ground-based VVV survey: by 1.57 magnitudes measured on the star's core and 1.27 in a wider circle with a
  neighbouring star masked out (roughly 3 to 4 times fainter). That is the range between two ways of measuring
  the images, not a pair of limits. A separate reduction of the same observations gives 1.69 magnitudes.
- **How unusual is that?** Uncommon, not unique. Among 63 other well-measured candidates of the same class,
  two were more than one magnitude fainter than their earlier average. One was at least as faint relative to
  its average as SPICY 62599 was in the catalogue comparison. Among 1,280 field-star comparisons matched to
  this class, one exceeded one magnitude and none matched the target's 1.69-magnitude change. Across controls
  matched to all candidate classes, 8 of 22,405 comparisons reached 1.69 mag. Details and caveats:
  [`fading/`](fading/README.md).
- **Is it new?** We found no entry identifying this streak as a nebula or outflow in the catalogues searched:
  SIMBAD, the UWISH2 hydrogen-emission catalogue, the MHO jet catalogue (2010 edition) and Yusef-Zadeh et al.
  (2009). That is a catalogue search, not proof of novelty. The star and the dust clump are catalogued.
- **How sure.** The streak is very likely real: the ridge recurs in F184 and F213 short-visit and deeper
  coadds, and in F158 several days later. Individual calibrated exposures, detector coordinates and
  data-quality flags have yet to be checked. What it is, is open. The first draft called it a jet after
  comparing it with the wrong star; AI referee passes caught that and later errors (see `reviews/README.md`).
- **What would help most.** A Webb (JWST) observation through a narrow filter at 2.12 microns (program 10678,
  F212N) is listed as planned in the author's 9 December 2026 archive query. A 2.12-micron excess above the
  filament's local continuum would support molecular-hydrogen emission. A continuum-dominated measurement
  would be consistent with scattered starlight. A nearby continuum filter observed at the same epoch, or a
  spectrum of the filament, would make the distinction much clearer. Knots, outward motion or shock-sensitive
  line ratios would strengthen the jet interpretation.

Start with [`ONE_PAGER.md`](ONE_PAGER.md); the full note is [`paper/paper.md`](paper/paper.md).

## Reproduce it

Needs Python 3.12 and the packages in `requirements.txt`. The run itself uses no network access.

```
git clone https://github.com/rccorley/roman-spicy-62599.git roman-spicy-62599 && cd roman-spicy-62599
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python -I repro/run_all.py           # about 2.5 minutes
.venv/bin/python -I tools/make_infographic.py  # rebuilds figures/infographic.png
```

(With `uv`: `uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python -r requirements.txt`.)

The run rewrites `paper1_numbers.json`, `paper1_numbers.md` and `repro/out/`. Part A of `paper1_numbers.md`
searches the note for a set of selected formatted pipeline results (the count is printed there). Part B
compares against historical drafts. Archive statements and the separate fading comparison have different
provenance. The manifest (`repro/expected_inputs.json`) hashes the original inputs listed in it. The run is
deterministic (fixed seed):
the JSON and Markdown outputs should come out unchanged apart from `repro/out/01_fetch.json`, which records
what is on your disk. The PNG figures can differ in their bytes on another system (fonts, library versions)
while showing the same thing. The catalogue comparison in `fading/` is separate: it needs about 1.4 GB of
downloads, was run once, and is not part of this command.

The repository carries the small cutouts (62 MB) that steps 3–8 need, so the 3.8 GB of raw Roman images are
optional. To rebuild the cutouts from the raw images as well, fetch them from MAST first (eight files, one
request each): `.venv/bin/python -I repro/01_fetch.py --download`. Details: [`REPRODUCE.md`](REPRODUCE.md).

## What is here

| Path | What |
| --- | --- |
| `ONE_PAGER.md` | one-screen summary for non-astronomers |
| `paper/paper.md` | the research note |
| `paper/literature_review.md` | background reading on protostellar jets, written for the first draft |
| `paper1_numbers.md`, `.json` | two audits: Part A, a search of the current note for selected formatted pipeline results; Part B, the pipeline beside the *earlier drafts* |
| `fading/` | catalogue comparison of the star's fading with other candidates and field stars (run once; not part of `run_all.py`) |
| `repro/` | the pipeline (`run_all.py`, steps `01`–`08`, shared settings in `p1.py`) |
| `repro/out/` | pipeline outputs: cutouts, JSON results, `figures/fig1`–`fig7` |
| `data/raw/` | small cached catalogue extracts the pipeline reads (Gaia, VVV VIRAC2, IRSA, SPICY); third-party data under their providers' terms, not this repository's licences |
| `data/derived/` | the first draft's ten hand-placed points, kept so its tables can be recomputed |
| `src/mast_get.py` | cached downloader for the raw Roman images (used only with `--download`) |
| `figures/` | infographic, the locator image and its source crops |
| `tools/make_infographic.py`, `tools/make_locator.py` | build the infographic and the locator image |
| `tools/check_new_data.py` | asks MAST whether JWST or Roman has taken new data at this position (needs network; run at most once a day) |
| `reviews/` | summary of the AI referee reviews, and what changed in response |
| `REPRODUCE.md` | pipeline steps, choices, inputs, and what code cannot reproduce |
| `CREDITS.md` | data, software and AI-tool credits |

## Status and caveats

- A candidate. No human specialist has reviewed it.
- Broadband images cannot tell scattered light from line emission. We have no spatially resolved spectrum or
  velocity measurement of the filament.
- The link between the streak and the star is by proximity only: the nearest traced point is 1.96″ from the
  star, and the images do not establish whether the ridge reaches the star or is illuminated by it.
- The traced length (4.56″) is where the tracing rule stopped, not the full extent; the physical endpoints are
  unknown.
- The one-dust-layer fit passes with the generous error bars first adopted and fails with the smaller scatter
  measured on empty sky (χ² of 33.4 or 156.5 for 31 degrees of freedom). It describes the colours roughly, not
  exactly, and does not identify how the light is produced.
- The star's fading compares two different telescopes and filter sets at a single Roman epoch.
- The fading comparison rests on 64 stars of the same class, counts only stars the Roman catalogue detected,
  uses matched control draws that are not all distinct stars, and was run once outside the one-command
  pipeline.
- The distance is fragile: three Gaia stars, one with a poorly measured parallax, give a count-matching
  distance of 1.36 kpc, and 1.5 kpc is used illustratively.
- The odds are the author's personal judgment, not a measurement, and assume the feature is real and belongs
  to the star.
- Part B of `paper1_numbers.md` reports 39 mismatches. Those are between the pipeline and the *earlier
  drafts*. Part A searches the current note for selected pipeline values.

## Credits and licence

Data: NASA Roman Space Telescope (from MAST at STScI), ESO VVV/VIRAC2, ESA Gaia, NASA/IPAC IRSA, CDS and
others; the recorded acknowledgements, citations and outstanding checks, with reuse terms, are in
[`CREDITS.md`](CREDITS.md). Preserve the provider credits and applicable notices when distributing this note,
the data or figures. Analysis and
drafting were done with an AI assistant (Claude, by Anthropic) directed by the author, who is not an astronomer;
earlier drafts were reviewed with OpenAI GPT models (via Codex) and Google Gemini. None of the organisations
named has reviewed or endorses this work.

MIT ([`LICENSE`](LICENSE)) covers the author's code, including `fading/`. CC BY 4.0
([`LICENSE-CC-BY-4.0.md`](LICENSE-CC-BY-4.0.md)) covers the author's text, annotations, layout and original
plot design to the extent the author holds rights. Underlying imagery and catalogue material retain the terms
of their specific providers. See CREDITS.md for product-specific provenance.

- The Galactic-centre image in `figures/where_in_image.jpg`, in the three `figures/locator_src/` JPEGs and at
  the top of `figures/infographic.png` is NASA's released image. Credit: Image: NASA, STScI, Caltech/IPAC;
  Image Processing: Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), Dario Fadda
  (STScI), Maxime Rizzo (NASA-GSFC).
- The provider statements recorded in `CREDITS.md`: MAST says that most data it hosts are in the public domain
  (CC0); ESO distributes its archive data (VVV/VIRAC2) under CC BY 4.0 with credit to ESO; ESA distributes Gaia
  data under CC BY-NC 3.0 IGO (non-commercial), credit ESA, Gaia DPAC. A figure or table extracted from this
  repository needs the credits of the data it shows.

To cite this repository, see [`CITATION.cff`](CITATION.cff).
