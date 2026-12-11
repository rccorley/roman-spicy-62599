# AI referee reviews of earlier drafts: summary

Earlier drafts of the note in `paper/paper.md` were reviewed on 2026 December 9 by three AI models acting as
independent referees, each given the draft, its data files and its scripts (and, for the third, the images):

| Reviewer | What it reviewed |
| --- | --- |
| OpenAI GPT-6.2 Astra (through the Codex CLI, read-only) | the first draft ("A Candidate Protostellar Jet…"), its data files and scripts |
| Google Gemini 4 Neon (read-only) | the same material |
| OpenAI GPT-6.1 Terra (through the Codex CLI, read-only) | the calibrated images and the first corrected measurement |

The reviewers had no web access and could not check the literature or archives themselves. No human specialist
has reviewed the work. The full reports are not included here; they quote draft text and section numbers that
no longer exist. This page records what they found and what was changed.

## What changed in response

1. **Wrong comparison star.** The first draft compared the filament with star B (the fan-nebula star) and gave
   the fan's coordinates. Star A is the nearby SPICY candidate used in the revised colour comparison
   (SPICY 62599, 1.5″ from star B). All colours were re-measured against star A.
2. **Jet conclusion withdrawn.** The revised comparison reproduced the broad colour trend. The stricter error
   model subsequently showed a significant misfit, and the author revised the conditional weights from
   65/20/15 to 55/30/15. The title changed from "candidate protostellar jet" to "curved red filament",
   and the author's jet estimate went from about 60% to about 20% and then to about 30%.
3. **UWISH2.** The catalogue absence is now read as weakly disfavouring a persistent, predominantly
   molecular-hydrogen feature, with its limits stated. The numerical estimate and its assumptions are in
   Section 5.2 of the note, not on this page.
4. **Fading found.** The re-measurement of star A that followed the reviews showed it is much fainter in Roman
   than in VVV. This became a main result.
5. **Periodicity downgraded.** The two periodogram peaks are one-year aliases of each other, and the peak is
   unremarkable if whole observing seasons are shuffled.
6. **Distance downgraded.** The Gaia star-count distance is reported as fragile.
7. **Hand-placed boxes replaced.** The visual review pointed to boxes sitting on a point source and on a
   straight streak, and to comparison stars not tested for isolation. A scripted pipeline (`repro/`) now traces
   the ridge, masks stars and the streak, uses isolated comparison stars and reports uncertainties.
8. **Other corrections.** Filament length (10″ visual → 4.56″ traced); the 220 solar-luminosity figure is the
   clump's, not the star's; the Spitzer spectrum does not exclude an evolved star.

## A fourth review, of the repository as a whole

On 2026 December 9 a further AI review (Google Gemini, read-only, no web access) read the whole repository,
including the figures, before it was made public. It listed five blockers, eleven should-fix items and four
smaller ones. All were checked against the files; what was changed:

1. **Decision rule on the infographic.** It said scattered light would look dark in the narrow filter. It
   would not; the test is relative brightness against stars in the narrow and the broad filter. Corrected.
2. **Wide-aperture fading contained star B.** The 1.65″ "all light" aperture around star A enclosed star B.
   It is now measured with star B masked: 1.27, 2.11 and 2.76 mag at 2.1, 1.6 and 1.3 µm in place of 1.10,
   1.74 and 2.45. The earlier values are kept as a labelled comparison.
3. **Extinction-screen fit described too favourably.** The adopted per-box errors are about twice the scatter
   measured at star-free positions. The fit is now reported under both: χ² = 33.4 and 156.5 for 31 degrees of
   freedom. "Statistically consistent" was withdrawn.
4. **`paper1_numbers.md`** was relabelled so that its mismatches are clearly with earlier drafts, and a check
   of the current note against the pipeline was added (Part A).
5. **Smaller corrections.** Right ascension and offset rounding; the order of the two visit timings; comparison
   star counts per band (106, 57, 16); star B's agreement with VVV stated per band; hedged wording about
   the relation of the filament to the star; a more careful light-echo test; the weaknesses of the
   Gaia distance; four figure defects; setup instructions that work without `uv`; fonts.

Not changed in that round: journal details of four references marked as unconfirmed (no web access when the
fixes were made). The author's percentages are a judgment; they were revised once, from 65/20/15 to 55/30/15,
after the stricter fit test (item 3 above).

## A fifth review, of the release candidate

On 2026 December 10 a further AI referee pass (through the Codex CLI, read-only, no web access) read the
release candidate, recomputed the main numbers from the committed files and listed three blockers. What was
changed:

1. **Proximity, not connection.** The measured trace does not point convincingly back to star A: a straight
   line through its northern rows misses the star by about 1.8 to 2.0″, and the nearest traced point is 1.96″
   away. The note, README, one-page summary, infographic, figure labels and code comments now say that the
   ridge is traced for 4.56″ near the star and that the images do not establish whether it reaches the star or
   is illuminated by it. The title changed from "at" to "near".
2. **Rarity comparison.** The public summaries had paired the Class I candidates with a control sample matched
   to all classes, and mixed two thresholds. They now give, for the catalogue comparison: 2 of 63 other Class I
   candidates more than 1 mag fainter and 1 of 63 at least as much fainter as the target (1.69 mag); 1 of 1,280
   and 0 of 1,280 control draws matched to Class I; 8 of 22,405 control draws matched to all classes at
   1.69 mag. Control figures are counts of draws, not of distinct stars.
3. **JWST test.** The pass-or-fail rule with numerical cut-offs was replaced by a statement of what an excess
   or a continuum-dominated measurement would support, and the observation is described as listed as planned
   in the author's 9 December 2026 archive query.
4. **Smaller corrections.** The 0.44″ quoted with the traced length is the tracer's stopping scale, not an
   error; the 1.3 to 1.6 mag fading is an image-aperture range, not a pair of bounds; masking star B changes
   the wide-aperture flux by 14%, 29% and 24%; the J baseline extends to 2019; periodogram, Gaia-distance,
   spectral-energy-distribution, UWISH2 and light-echo wording; the infographic's distance scale; credit and
   licence wording; the description of what `paper1_numbers.md` checks.

Not done, though recommended by the reviewers: inspecting the UWISH2 pixels, PSF-matched photometry,
single-exposure (Level 2) checks, the ALMA ACES cubes, a quantitative reading of the Spitzer spectrum, a
spatially blocked or injection-based test of the colour fit, re-rendering the fading-comparison figure with
clearer labels (its inputs are not in the repository), verification of the product-specific reuse terms
marked `[not verified]` in `CREDITS.md`, and review by a human specialist.
