# One page: a curved streak of light near a fading star

**Candidate only. Not peer reviewed. Found and analysed by a non-astronomer working with an AI assistant.**

## What was found

NASA's new Roman Space Telescope released its first image of the centre of the Milky Way on 7 Dec 2026. In a dark
dust cloud in that image there is a thin, curved, red streak of light near a star called SPICY 62599
(RA 266.50697°, Dec −28.59833°). The streak can be traced for 4.56 arcseconds. Its nearest traced point is
1.96 arcseconds from the star, so the images do not show whether the streak reaches the star or is lit by it.

- **Length:** 4.56 arcseconds as traced on the image; where the streak really ends is not known. An arcsecond
  is 1/3600 of a degree; the full Moon is about 1,800 arcseconds across. At the illustrative distance of 4,900
  light-years (1.5 kiloparsecs), the traced length is about 6,800 Earth–Sun distances.
- **Colour:** the streak is 8.6 times brighter at 2.13 microns than at 1.58 microns. The star is 5.5 times
  brighter. So the streak is about one and a half times redder than the star.
- **The star dimmed:** in Oct 2026 it was fainter at 2.1 microns than its 2010–2018 average from a
  ground-based survey (VVV): by 1.57 magnitudes counting only the star's core, and 1.27 counting light within
  1.65 arcseconds of the star with a neighbouring star left out. That is 3 to 4 times fainter. The two figures
  show how much the answer depends on the measuring circle; they are not limits on the true change. A separate
  reduction of the same observations gives 1.69 magnitudes.
- **How unusual the dimming is:** uncommon, not unique. Among 63 other well-measured candidates of the same
  class, two were more than one magnitude fainter than their earlier average. One was at least as faint
  relative to its average as SPICY 62599 was in the catalogue comparison. Among 1,280 field-star comparisons
  matched to this class, one exceeded one magnitude and none matched the target's 1.69-magnitude change.
  Across controls matched to all candidate classes, 8 of 22,405 comparisons reached 1.69 mag. This does not
  tell us whether the star is young or old.

## Why it might matter

Its infrared colours resemble those of a young star surrounded by dust. An older dusty star could look
similar. Young stars carve cavities in their clouds and some drive jets. If the streak belongs to the star,
which the images do not show, a star that is changing brightness may give a way to watch light, or gas, travel
outward from it. We found no entry identifying this streak as a nebula or outflow in the catalogues searched.

## What it could be

Assuming the feature is real and belongs to A (the star SPICY 62599), the author assigns about 55% to a young
star with continuum-dominated emission, 30% to a young star with shock-line-dominated emission, and 15% to an
evolved star. These are personal judgments. Section 5.1 of the full note says how the three cases are defined.

| Explanation | Odds |
| --- | --- |
| The star is young, and the streak is starlight bouncing off dust (the wall of a cavity the star carved, or a lit dust lane) | about 55% |
| The star is young, and glowing hydrogen gas shot out by the star (a jet) supplies much or most of the streak's light | about 30% |
| The star is an old, dying star and not a young one (whatever the streak is) | about 15% |

"Continuum-dominated" means ordinary starlight bouncing off dust; "shock-line-dominated" means light given
off by the gas itself. The main reason for favouring reflected starlight: pass the star's own light through one
more layer of dust
(0.62 magnitudes at 2.13 microns, more at shorter wavelengths) and you get roughly the streak's colours in the
five filters fitted. The match is rough, not exact: one filter, at 1.84 microns, comes out brighter than
predicted, and the fit passes or fails a standard statistical test depending on how the measurement errors are
estimated. The fit does not show how the light is produced. Glowing gas is not required by these data, and not
ruled out.

## How it was checked

- **Very likely real, not a glitch:** the ridge recurs in F184 and F213 short-visit and deeper coadds, and in
  F158 several days later. Individual calibrated exposures, detector coordinates and data-quality flags have
  yet to be checked.
- **Catalogue search:** we found no entry identifying this streak as a nebula or outflow in the catalogues
  searched: SIMBAD (the standard object database), the UWISH2 survey catalogue of glowing hydrogen, the MHO jet
  catalogue (2010 edition), and Yusef-Zadeh et al. (2009). The star and the dust clump are catalogued.
- **Reviewed by other AI models:** the first write-up called it a jet. Three independent AI referee passes
  (two GPT models, one Gemini) found it had compared the streak with the wrong star, 1.5 arcseconds away. Redone
  against SPICY 62599, the nearer star, the jet case weakened. Later AI reviews found that one
  measurement of the dimming had included the neighbouring star, that the colour fit had been described
  too favourably, and that the write-up said the streak began at the star when the images show only that it
  is near; all are corrected here.
- **Reproducible:** one command recomputes the image measurements from public data (see the README). The
  comparison with other stars needs large downloads and was run once.

## What would help most

An observation with the James Webb Space Telescope through a narrow filter at 2.12 microns (program 10678,
filter F212N) is listed as planned in the author's 9 December 2026 archive query.

- A 2.12-micron excess above the filament's local continuum would support molecular-hydrogen emission.
- A continuum-dominated measurement would be consistent with scattered starlight.
- A nearby continuum filter observed at the same epoch, or a spectrum of the filament, would make the
  distinction much clearer.
- Knots, outward motion or shock-sensitive line ratios would strengthen the jet interpretation.

Later Roman images can also look for a light echo. For dust near the star's plane of the sky, the projected
separations suggest delays of weeks. The three-dimensional geometry and illumination history are unknown, so a
steady filament at one later epoch would be inconclusive.

Full note: [`paper/paper.md`](paper/paper.md).
