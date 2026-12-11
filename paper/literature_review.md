# Protostellar jets: background literature review (written for the first draft)

> **Read this first.** This review was compiled on 2026-12-09 for the FIRST draft, which read the filament as a jet
> candidate. That reading has since been downgraded (see `paper.md`, Section 5.4). Where the text below says "our
> jet", "10 arcsec", "0.07 pc", "220 Lsun" or a "200-day period", those are first-draft values: the traced length is
> 4.56 arcsec, the luminosity is the whole clump's, and the periodicity is not established. The survey of the
> literature itself is unchanged and is kept as background.

Compiled 2026-12-09. Every cited paper was opened (URL in the reference list). `[unverified]` marks statements not confirmed on an opened page. "Our estimate" marks arithmetic done here, not in the literature.

## Summary

Protostellar jets are fast (about 100-1000 km/s), magnetically launched, accretion-powered flows that reach parsec lengths and are traced in the near-infrared mainly by shocked H2. Our 0.07 pc filament is short, low in luminosity and morphologically ordinary: S-shaped wiggles, K-band variability above 0.5 mag in the driving source, and neighbouring flows are all common. Its implied 2.12-micron luminosity (about 1-4 x 10^-3 Lsun, our estimate) matches the median UWISH2 outflow but sits 25-60 times below the L(H2)-L(bol) relation unless extinction is high. The serious problem is UWISH2: if the K-band excess is H2 line emission at today's brightness, it lies several times above the UWISH2 limit and should have been catalogued in 2013. Either the excess is not line emission, the feature brightened, or crowding defeated the catalogue. A narrow-band or spectroscopic check decides it. [Superseded first-draft sentence removed: it speculated about the object's standing if it were a jet; the jet reading was downgraded.]

## 1. Standard picture

Jets accompany accretion at every protostellar stage and are best understood as magneto-centrifugal winds from the inner disc; they may remove the angular momentum that lets accretion continue (Ray & Ferreira 2021). Numbers from Frank et al. (2014):

- Speeds: atomic/ionised jets about 100-1000 km/s, rising with source mass; entrained molecular outflows 1-30 km/s.
- Launching: stellar winds from a few stellar radii, magnetospheric ejection near 0.05 au, disc winds from 0.1 to 3-5 au; several mechanisms likely coexist. Rotation data disfavour a pure X-wind.
- Collimation: initial opening angles of 10-30 degrees narrow to a few degrees within 50-100 au. Cavity opening angles widen with age: 20-50 degrees (Class 0), 80-120 (Class I), 100-160 (Class II).
- Mass loss is about 10% of the accretion rate.
- Lengths: parsec-scale flows are common, and 40% of Taurus outflows exceed 1 pc.
- Variability: knots form on timescales of tens, hundreds and thousands of years.

Young flows are small and molecular; older ones reach parsec scales and are traced by shocked atoms and ions (Bally 2016, abstract via search listing; only citation metadata opened). Herbig-Haro flows record the ejection, hence accretion, history (Reipurth & Bally 2001). Statistical H2 samples give dynamical ages of 4-20 kyr, far below protostellar lifetimes of a few 10^5 yr (Ioannidis & Froebrich 2012b).

## 2. Near-infrared tracers

H2 1-0 S(1) at 2.122 micron is the standard tracer of shocks in molecular gas, and MHOs must show thermal (shock) rather than fluorescent excitation (Davis et al. 2010). In HH 211 the other K-band lines relative to S(1) are 1-0 S(0) 0.25-0.31, 1-0 S(2) 0.30-0.36 and 2-1 S(1) 0.13-0.17; the whole flow emits 1.0 x 10^-15 W m^-2 in S(1) (0.009 Lsun observed; 0.23 Lsun total H2 after A_K = 1.2), with knots of 7-460 x 10^-18 W m^-2 and bow-shock speeds of 29-55 km/s (O'Connell et al. 2005).

For 23 Class 0/I flows (L(bol) 0.2-640 Lsun), H2 is the main coolant: L(H2) is about 100 times L([Fe II]), and [Fe II] 1.644 micron is seen in about three quarters of flows. Gas temperatures are 2000-4000 K and A_V 2-15 mag (Caratti o Garatti et al. 2006). Class 0 jets are molecular; by Class I the hot H2 persists while an atomic jet ([Fe II], H I) dominates the axis (Frank et al. 2014). JWST confirms this: HH 211 shows almost no atomic or ionised lines (Ray et al. 2023), whereas four protostars below 320 Lsun have [Fe II] jets inside H2-filled cavities (Federman et al. 2024).

L(H2)-L(bol): log L(H2) = 0.58 log L(bol) - 1.4, with L(2.12) about 0.1 L(H2); a minority, mostly Class I, lie ten times lower (Caratti o Garatti et al. 2006). The slope holds to 10^5 Lsun (L(H2) 0.5-45 Lsun; Caratti o Garatti et al. 2015). For L(bol) = 220 Lsun this predicts L(H2) about 0.9 Lsun and dereddened L(2.12) about 0.09 Lsun, or 0.009 Lsun for the low-efficiency group (our estimate).

## 3. Wiggling and precessing jets

S-shaped (point-symmetric) wiggles indicate precession of the jet axis, with periods of about 400-50,000 yr and angles of a few degrees, up to 45 degrees. Mirror-symmetric wiggles indicate orbital motion of the source: HH 211 (about 43 yr), HH 30 (about 114 yr), HH 111 (about 1800 yr) (Frank et al. 2014). Tidal precession of a disc in a non-coplanar binary gives periods of 400 yr (Cep E), 2300 yr (V1331 Cyg) and 9000 yr (RNO 15-FIR) for separations of 4-165 au (Terquem et al. 1999). HH 211's wiggle fits a 4.6 au, 60 M_Jup binary (Lee et al. 2010). Precession grows with luminosity: only 4 of 18 massive jets precess by less than 10 degrees, and some reach 60 degrees (Caratti o Garatti et al. 2015). Environment also bends jets: in Sgr C an outflow is reshaped by dense gas and H II region pressure (Bo et al. 2026).

## 4. Jets and variable accretion

Knot spacings give ejection intervals of about 10^3 yr in UWISH2 flows (Ioannidis & Froebrich 2012b), 20-175 yr in Orion ALMA jets, linked to disturbances at 2-25 au (Dutta et al. 2023), and under 30 yr for JWST [Fe II] knots (Federman et al. 2024). About 55% of protostars vary in six years of NEOWISE data, with FUor-like bursts recurring about every 1000 yr (Park et al. 2021). VVV found 816 variables above 1 mag in Ks, half of them YSOs, including 65 long-term periodic YSOs (P > 100 d); eruptions occur in 3-6% of Class I sources in four years (Contreras Peña et al. 2017). One fifth of UWISH2 jet sources in Cygnus-X vary by more than 0.5 mag in K (Makin & Froebrich 2018). The best analogue is EC 53, a Class I protostar (6-20 Lsun) with a 530-day cycle of about 1.5 mag in JHK, modelled as filling and draining of the inner disc; no jet knots have been tied to its cycle (Lee et al. 2020). Mid-IR variability over years is mostly stochastic (Lee et al. 2024).

## 5. Intermediate-mass protostars

Jets from intermediate-mass sources look like scaled-up low-mass jets. In Carina, 37 jets have a median transverse speed of about 75 km/s, a median dynamical age near 10^4 yr and an outflow force between the low- and high-mass values (Reiter et al. 2017). Of 50 luminous YSOs, 76% show H2 and at least half show aligned, collimated H2 features (Varricatt et al. 2010). At 4 x 10^2 to 10^5 Lsun, H2 remains the main near-IR coolant, [Fe II] appears in half of the flows, A_V averages 15 mag, T is 1500-3300 K and lengths are 0.1-7 pc (Caratti o Garatti et al. 2015).

## 6. H2 jet surveys

- UWISH2 covers 209 deg^2 of the inner plane (l = 357-65 degrees, |b| < 1.5 degrees; 286.5 deg^2 with Cygnus and Auriga) at 0.79 arcsec median seeing and 720 s per pixel. The 5-sigma limit is 4.1 x 10^-19 W m^-2 arcsec^-2. It lists 33,200 features in about 700 jet groups (about 2.4 per deg^2, our estimate). It recovers 83% of known MHOs; the missed 17% are faint and small. Crowding is worst in the inner plane, and latitude coverage near the Galactic centre is incomplete. UWISH2-E data date from December 2012 to December 2013 (Froebrich et al. 2015).
- Serpens/Aquila: 131 flows in 33 deg^2 (4 per deg^2), 94% new; lengths 4-130 arcsec; flux completeness 3 x 10^-18 W m^-2, about 10^-3 Lsun at 3 kpc (Ioannidis & Froebrich 2012a). Luminosities span 0.001-0.1 Lsun and 15-18% are parsec-scale (2012b).
- Cygnus-X: 572 flows in 42 deg^2 (14 per deg^2), 465 new; typical bipolar length 0.45 pc, knot gaps 0.025-0.1 pc, median L(2.12) = 10^-3 Lsun (Makin & Froebrich 2018).
- The MHO catalogue held almost 1000 objects at publication (Davis et al. 2010). GLIMPSE yielded more than 300 EGOs, biased to massive YSOs (Cyganowski et al. 2008); the 4.5-micron excess is largely CO (Ray et al. 2023).

## 7. JWST and the Galactic centre

Nearby: HH 211 knots move at 80-100 km/s with a mirror-symmetric wiggle (Ray et al. 2023). HH 46 IRS has an atomic jet with shocks above 80 km/s and a 110 au binary driving two flows (Nisini et al. 2024). A 0.2 Lsun protostar drives a 169 km/s [Fe II] jet with no molecular jet (Narang et al. 2024). Serpens Main has 20 flows aligned within 24 degrees (Green et al. 2024). NGC 3324 yielded 24 new H2 flows (Reiter et al. 2022).

Galactic centre: ALMA found 43 SiO outflows in CMZ clouds (Lu et al. 2021) and nine in the Brick (Walker et al. 2021). JWST found 88 H2 knot candidates in Sgr C, the first unambiguous infrared outflow detections in the CMZ, some in flows over 1 pc long (Crowe et al. 2025). In Sgr B2, JWST sees radiation escaping along outflow cavities but reports no H2 knots (Budaiev et al. 2025). ACES maps the inner 100 pc at 1.5 arcsec with SiO in the setup (Longmore et al. 2026); no ACES outflow catalogue was found.

## 8. Roman expectations

The Galactic Plane Survey will image 691 deg^2 at |b| < 2 degrees in F129, F158, F184 and F213, plus 19 deg^2 of time-domain fields (including the Nuclear Stellar Disc and CMZ) at cadences from 11 minutes to weeks (RGPS Definition Committee 2025, abstract only; the report body was too large to open, so its treatment of jets is [unverified]). Survey web pages list "YSO variability" and "star formation" as goals but do not mention jets, outflows or H2 (IPAC 2025; STScI 2025). The only explicit forecast found is the TEMPO Orion proposal: F213 "will detect protostellar outflow shocks with unprecedented sensitivity", with proper motions from archival comparison (Soares-Furtado et al. 2024). NASA's 7 December 2026 release mentions Herbig-Haro jets only for the eight-field Orion mosaic, naming HOPS 99 (NASA 2026); the Galactic centre image description (20 fields) mentions none (Planetary Society 2026).

## 9. What our object adds / where it is ordinary

Ordinary:

- Length. At 0.07 pc it is shorter than the typical 0.45 pc bipolar flow. At 100 km/s the dynamical age is about 700 yr (our estimate), so it is either young or only the inner section is visible.
- S-shape. A 700 yr crossing time falls inside the 400-50,000 yr precession range. S-symmetry points to precession, so an unseen companion at tens of au is plausible but unproven.
- Variability. A 0.6 mag Ks amplitude is seen in a fifth of jet sources, and periods above 100 days are an established YSO class.
- The neighbouring streak. Clustered flows are the norm.
- H2 over [Fe II]. The first draft reported no F158 excess. The final measurement detects it. The first draft
  read the absence as fitting L(H2) about 100 L([Fe II]) for embedded sources; that argument no longer applies.

Less plausible or unusual:

- UWISH2 non-detection. With S(1) carrying roughly 35-55% of the F213 line flux (from HH 211 ratios; bandpass edges [unverified]), the filament would give about 2-5 x 10^-17 W m^-2 for an assumed width of 0.2-0.5 arcsec. That is at least 7 times the UWISH2 completeness flux and, even smeared by 0.8 arcsec seeing, several times the surface-brightness limit (our estimate). A jet moving 14 mas/yr cannot have grown 10 arcsec since 2013. The options are a continuum origin for the K excess (reddened scattered light or hot dust), brightening shocks, or a crowding failure of the catalogue. The UWISH2 difference image should be inspected directly.
- Luminosity. The implied observed L(2.12) of about 1-4 x 10^-3 Lsun is 25-60 times below the 0.09 Lsun predicted for 220 Lsun. Matching the main relation needs A_K of about 3.5-4.5 mag; the low-efficiency Class I group needs only 1-2 mag.
- The 200-day period cannot be read in the jet. At 100 km/s it corresponds to 11 au, or 8 mas (our estimate).
- T(bol) = 37 K suggests Class 0 rather than Class I [unverified], where bright near-IR nebulae are less common.

What it could add: a time-resolved link between a quasi-periodic accretor and a resolved jet base (not achieved even for EC 53); proper motions within one to two years at 0.11 arcsec pixels; and an early demonstration that Roman broadband colours can flag H2 jets in fields where UWISH2 found about 2 per deg^2.

## References

- Bally J. 2016, ARA&A 54, 491. https://doi.org/10.1146/annurev-astro-081915-023341
- Bo S.-D. et al. 2026, arXiv:2610.36573. https://arxiv.org/abs/2610.36573
- Budaiev N. et al. 2025, arXiv:2509.11771. https://arxiv.org/abs/2509.11771
- Caratti o Garatti A. et al. 2006, A&A (in press at posting), arXiv:astro-ph/0512098. https://ar5iv.labs.arxiv.org/html/astro-ph/0512098
- Caratti o Garatti A. et al. 2015, A&A 573, A82, arXiv:1410.4041. https://arxiv.org/abs/1410.4041
- Contreras Peña C. et al. 2017, MNRAS, doi:10.1093/mnras/stw2801, arXiv:1602.06267. https://arxiv.org/abs/1602.06267
- Crowe S. et al. 2025, ApJ (journal details from search listing), arXiv:2410.09253. https://arxiv.org/abs/2410.09253
- Cyganowski C.J. et al. 2008, AJ, doi:10.1088/0004-6256/136/6/2391, arXiv:0810.0530. https://arxiv.org/abs/0810.0530
- Davis C.J. et al. 2010, A&A 511, A24 (from search listing), arXiv:0910.5274. https://ar5iv.labs.arxiv.org/html/0910.5274
- Dutta S. et al. 2023, arXiv:2306.15346. https://arxiv.org/abs/2306.15346
- Federman S. et al. 2024, ApJ 966, 41, arXiv:2310.03803. https://arxiv.org/abs/2310.03803
- Frank A. et al. 2014, Protostars and Planets VI, arXiv:1402.3553. https://ar5iv.arxiv.org/html/1402.3553
- Froebrich D. et al. 2015, MNRAS 454, 2586 (from search listing), arXiv:1507.08182. https://ar5iv.arxiv.org/html/1507.08182
- Green J.D. et al. 2024, arXiv:2406.13084. https://arxiv.org/abs/2406.13084
- Ioannidis G., Froebrich D. 2012a, MNRAS 421, 3257, arXiv:1201.3237. https://ar5iv.arxiv.org/html/1201.3237
- Ioannidis G., Froebrich D. 2012b, arXiv:1206.5095. https://ar5iv.arxiv.org/html/1206.5095
- IPAC 2025, Roman Galactic Plane Survey page. https://roman.ipac.caltech.edu/page/galactic-plane-survey
- Lee C.-F. et al. 2010, ApJ, doi:10.1088/0004-637X/713/2/731, arXiv:1003.1355. https://arxiv.org/abs/1003.1355
- Lee S. et al. 2024, ApJ (accepted), arXiv:2312.05753. https://arxiv.org/abs/2312.05753
- Lee Y.-H. et al. 2020, arXiv:2009.05268. https://ar5iv.labs.arxiv.org/html/2009.05268
- Longmore S.N. et al. 2026, MNRAS (accepted), arXiv:2602.20340. https://arxiv.org/abs/2602.20340
- Lu X. et al. 2021, ApJ, doi:10.3847/1538-4357/abde3c, arXiv:2101.07925. https://arxiv.org/abs/2101.07925
- Makin S.V., Froebrich D. 2018, ApJS, doi:10.3847/1538-4365/aa8862, arXiv:1708.00394. https://arxiv.org/abs/1708.00394
- Narang M. et al. 2024, arXiv:2310.14061. https://ar5iv.labs.arxiv.org/html/2310.14061
- NASA 2026, Roman Orion Nebula release, 7 December. https://science.nasa.gov/missions/roman-space-telescope/nasas-roman-image-of-orion-nebula-showcases-widespread-star-birth/
- Nisini B. et al. 2024, ApJ (accepted), arXiv:2404.06878. https://arxiv.org/abs/2404.06878
- O'Connell B. et al. 2005, arXiv:astro-ph/0502107. https://ar5iv.labs.arxiv.org/html/astro-ph/0502107
- Park W. et al. 2021, ApJ, doi:10.3847/1538-4357/ac1745, arXiv:2107.10751. https://arxiv.org/abs/2107.10751
- Planetary Society 2026, first Roman images, 7 December. https://planetary.org/articles/the-first-images-from-the-roman-space-telescope
- Ray T.P. et al. 2023, Nature 622, 48. https://pmc.ncbi.nlm.nih.gov/articles/10550818
- Ray T.P., Ferreira J. 2021, New Astron. Rev., doi:10.1016/j.newar.2021.101615, arXiv:2009.00547. https://arxiv.org/abs/2009.00547
- Reipurth B., Bally J. 2001, ARA&A 39, 403. https://doi.org/10.1146/annurev.astro.39.1.403
- Reiter M. et al. 2017, MNRAS, doi:10.1093/mnras/stx1489, arXiv:1706.04657. https://arxiv.org/abs/1706.04657
- Reiter M. et al. 2022, MNRAS, doi:10.1093/mnras/stac2820, arXiv:2210.01101. https://arxiv.org/abs/2210.01101
- RGPS Definition Committee 2025, arXiv:2511.07494. https://arxiv.org/abs/2511.07494
- Soares-Furtado M. et al. 2024, arXiv:2406.01492. https://ar5iv.labs.arxiv.org/html/2406.01492
- STScI 2025, Newsletter 42(2), Roman Galactic Plane Survey. https://www.stsci.edu/contents/newsletters/2025-volume-42-issue-02/expansive-views-of-the-milky-way-romans-galactic-plane-general-astrophysics-survey
- Terquem C. et al. 1999, ApJ Letters (accepted), arXiv:astro-ph/9812155. https://ar5iv.labs.arxiv.org/html/astro-ph/9812155
- Varricatt W.P. et al. 2010, MNRAS 404, 661, arXiv:1001.2708. https://arxiv.org/abs/1001.2708
- Walker D.L. et al. 2021, MNRAS, doi:10.1093/mnras/stab415, arXiv:2102.03560. https://arxiv.org/abs/2102.03560
