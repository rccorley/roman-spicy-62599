# Credits

This work uses only public data. This file holds the recorded acknowledgements, citations and outstanding
checks. The acknowledgement texts, citations and reuse terms below were read on each provider's own page on
2026-12-09; the page is linked beside each entry, but the pages themselves are not stored here, and the scope
of each provider's terms (for example, whether they cover every table and derived plot) was not verified.
Preserve the provider credits and applicable notices when distributing this note, the data or figures. Paper citations (authors, year,
journal, volume, page) were checked against Crossref on the same day. Text in quotation marks is the provider's
wording, copied verbatim. Entries that could not be confirmed from an official page are kept and marked
**[not verified: reason]**.

Naming a provider or tool here records where material came from. It does not mean that NASA, STScI, ESO, ESA,
IPAC, CDS or any other organisation named has reviewed or endorses this work.

## Reuse terms in brief

| Material | Terms | Source |
| --- | --- | --- |
| Roman data from MAST (and the cutouts in `repro/out/*.npz` and image panels made from them; Roman catalogue values in `fading/out/`) | MAST's statement says "Most data", not all: "Most data hosted at MAST are in the public domain. Per NASA policy, they are licensed under CC0 and therefore do not have restrictions on use." Acknowledgement of the mission and STScI is expected in publications. The page does not name Roman; among its exceptions it says that data from facility commissioning "may also be embargoed for a period of time", and it gives no separate statement for commissioning or first-light products (checked 2026-12-10). | <https://archive.stsci.edu/publishing/data-use> |
| NASA/STScI released image of the Galactic centre (the three crops `figures/locator_src/full.jpg`, `mid.jpg` and `close.jpg`; `figures/where_in_image.jpg` made from them; and, through it, `figures/infographic.png`). The image has its own credit line, which names Caltech/IPAC and the image processors (below). | Not copyrighted: "no claim to copyright is being asserted by STScI and material on this site may be freely used as in the public domain in accordance with NASA's contract. However, it is requested that in any subsequent use of this work, NASA and STScI be given appropriate acknowledgement." NASA: content "generally are not subject to copyright in the United States"; "NASA should be acknowledged as the source of the material"; use must not imply endorsement; the NASA insignia and logotype are not covered. | <https://www.stsci.edu/copyright>, <https://www.nasa.gov/nasa-brand-center/images-and-media/> |
| ESO archive data, including the VVV/VVVX VIRAC2 catalogue rows in `data/raw/lit/virac2_darkcloud_*.csv`, and the VVV values carried into `repro/out/*.json`, `repro/out/05_periodograms.npz`, the variability and fading figures and `fading/out/` | "All data in the ESO archive retain ESO's copyright, and are distributed according to the terms of the Creative Commons Attribution 4.0 International license (CC BY 4.0)." Third parties may redistribute; "Credit to the ESO provenance of the data must be acknowledged, and the file headers preserved." | <https://archive.eso.org/cms/eso-data-access-policy.html> |
| ESA Gaia data (`data/raw/archive/gaia_6arcmin.csv`, `repro/out/06_gaia_on_cloud_rows.csv`, the Gaia rows in `repro/out/06_gaia.json`, the Gaia coordinates in `repro/out/06_silhouette.npz`, and the Gaia plot `repro/out/figures/fig6_gaia_silhouette.png`) | "Gaia data are distributed under the CC BY-NC 3.0 IGO license." Non-commercial use only; commercial use needs prior authorisation from ESA (data.licences@esa.int). Required credit line: "Credit: ESA, Gaia DPAC". The data must not be used to imply endorsement by ESA. | <https://www.cosmos.esa.int/web/gaia-users/license>, <https://www.cosmos.esa.int/web/esdc/terms-and-conditions> |
| IRSA catalogue rows (`data/raw/archive/irsa_*.csv`, `data/raw/lit/spicy_darkcloud.csv`; SPICY rows in `fading/out/`) | IRSA's data-use terms say public data "fall under a CC0 license" with no usage restrictions, as per NASA policy, and that the licence goes with the data when shared with a third party. Exceptions named: proprietary data, Euclid (CC BY-NC 3.0 IGO), Digital Sky Survey data, and "a few" other copyrighted data sets that the page does not list; none of the catalogues used here is named as an exception. IRSA asks for its acknowledgement, the dataset DOI and the dataset's paper (below). | <https://irsa.ipac.caltech.edu/data_use_terms.html> (checked 2026-12-10), <https://irsa.ipac.caltech.edu/ack.html> |

These third-party terms are not changed by this repository's own licences; see `LICENSE-CC-BY-4.0.md`. The
files in `fading/out/` (`spicy_deltas.csv`, the top-15 lists, `results.json` and `fading_comparison.png`) mix
Roman, VVV and SPICY values and need all three credits. Anyone extracting a single figure or table needs the
credits of the data it shows. Where a provider's terms for a specific product could not be established, the
reconstructed retrieval queries recorded by `repro/01_fetch.py` are the safer thing to redistribute.

### Credit lines for the two images that contain NASA imagery

NASA's page for the released image gives this credit
(<https://science.nasa.gov/asset/roman/galactic-center/>, release date 7 December 2026):

> Image: NASA, STScI, Caltech/IPAC; Image Processing: Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert Hurt (Caltech/IPAC), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC)

- `figures/where_in_image.jpg` (three zoom steps into that image, per the note's Figure 1 caption). The caption
  should read:
  "Image: NASA, STScI, Caltech/IPAC; Image Processing: Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert
  Hurt (Caltech/IPAC), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC). Crops, boxes and labels added by the
  author." The caption strip written by `tools/make_locator.py` carries this text.
- `figures/infographic.png`. The top strip is the same NASA image (its caption line is cropped off); the
  close-up is drawn from the public Roman F213 data from MAST; the light curve plots ESO VVV (VIRAC2) data. The
  footer should read: "Top image: NASA, STScI, Caltech/IPAC; Image Processing: A. Pagan, J. DePasquale,
  D. Fadda (STScI), R. Hurt (Caltech/IPAC), M. Rizzo (NASA-GSFC). Close-up: Roman WFI data (program 1054) from
  MAST at STScI. Light curve: based on data obtained from the ESO Science Archive Facility
  (doi:10.18727/archive/68)." The footer written by `tools/make_infographic.py` uses this wording.
  Shortening the processors' names to initials is this file's suggestion, not NASA's wording.

## Data and services

### Nancy Grace Roman Space Telescope, WFI program 1054, via MAST (STScI)

Used for: all image measurements; the close-up in the infographic.

Acknowledgement (<https://archive.stsci.edu/publishing/mission-acknowledgements>, section "Roman"; optional text
in brackets is the page's own):

> "This work is based [in part] on observations made with the NASA Nancy Grace Roman Space Telescope. The data were obtained from the Mikulski Archive for Space Telescopes at the Space Telescope Science Institute, which is operated by the Association of Universities for Research in Astronomy, Inc., under NASA contract NAS5-26555 for Roman. These observations are associated with the [insert survey name], [PID #]."

For this work the last sentence would read "These observations are associated with program 1054."
**[not verified: the page lists survey names only for the core surveys and the General Astrophysics Survey; it
gives no wording for a commissioning program]**

- Dataset DOI: none recorded, and none was created for the eight files used. MAST's DOI page says users can
  generate a custom DOI for a selection of MAST datasets and asks authors to "cite your MAST DOI in your
  manuscript"; its examples (JWST, Hubble, Kepler, GALEX, IUE, "etc.") do not name Roman
  (<https://archive.stsci.edu/publishing/doi>, checked 2026-12-10).
- Mission or instrument paper to cite: **[not verified: no citation is requested on the MAST page, and none was
  looked up]**

### VVV / VVVX survey and the VIRAC2 catalogue, via the ESO Science Archive

Used for: star A's 2010–2018 brightness, its light curve, comparison stars.

Acknowledgement, as printed on ESO's VIRAC2 catalogue page (<https://www.eso.org/qi/catalog/show/427>; the form
is the one required for processed data by <https://archive.eso.org/cms/eso-data-access-policy.html>):

> "Based on data obtained from the ESO Science Archive Facility with DOI: https://doi.org/10.18727/archive/68"

The DOI resolves to "The VVV eXtended ESO Public Survey" (Minniti & Lucas 2019, ESO). ESO's general statement
for publications (<https://www.eso.org/sci/observing/policies/publications.html>) also allows naming the
programmes: "Based on observations collected at the European Southern Observatory under ESO programme(s) ...";
the programme IDs are 179.B-2002 (VVV) and 198.B-2004 (VVVX). ESO's VIRAC2 release description gives both IDs
and asks articles using the release to cite Smith et al. (2025) and to add: "based on data products from VVV
Survey (programme ID 179.B-2002) and VVVX Survey (programme ID 198.B-2004) observations made with the VISTA
telescope at the ESO Paranal Observatory" (<https://www.eso.org/rm/api/v1/public/releaseDescriptions/227>,
checked 2026-12-10).

Cite:
- Minniti, D., et al. 2010, New Astronomy, 15, 433, doi:10.1016/j.newast.2009.12.002 (VVV)
- Smith, L. C., et al. 2025, MNRAS, 536, 3707, doi:10.1093/mnras/stae2797 (VIRAC2)

### Gaia DR3, ESA Gaia archive

Used for: star counts and parallaxes for the distance estimate.

Acknowledgement
(<https://gea.esac.esa.int/archive/documentation/GDR3/Miscellaneous/sec_credit_and_citation_instructions/>):

> "This work has made use of data from the European Space Agency (ESA) mission Gaia (https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC, https://www.cosmos.esa.int/web/gaia/dpac/consortium). Funding for the DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement."

Credit line for the data: "Credit: ESA, Gaia DPAC" (<https://www.cosmos.esa.int/web/esdc/terms-and-conditions>).

Cite (the page asks for both):
- Gaia Collaboration, Prusti, T., et al. 2016, A&A, 595, A1, doi:10.1051/0004-6361/201629272 (the Gaia mission)
- Gaia Collaboration, Vallenari, A., et al. 2023, A&A, 674, A1, doi:10.1051/0004-6361/202243940 (Gaia DR3)

### NASA/IPAC Infrared Science Archive (IRSA) and the catalogues obtained from it

Used for: identifications, spectral energy distribution, young-star classification, clump properties.

IRSA acknowledgement (<https://irsa.ipac.caltech.edu/ack.html>):

> "This research has made use of the NASA/IPAC Infrared Science Archive, which is funded by the National Aeronautics and Space Administration and operated by the California Institute of Technology."

IRSA also asks for each dataset's DOI and its paper. DOIs are from <https://www.ipac.caltech.edu/dois>.

| Dataset (cached file) | Dataset DOI | Paper(s) to cite | Mission acknowledgement |
| --- | --- | --- | --- |
| **2MASS** All-Sky Point Source Catalog (`irsa_fp_psc.csv`) | 10.26131/IRSA2 | Skrutskie, M. F., et al. 2006, AJ, 131, 1163, doi:10.1086/498708 | "This publication makes use of data products from the Two Micron All Sky Survey, which is a joint project of the University of Massachusetts and the Infrared Processing and Analysis Center/California Institute of Technology, funded by the National Aeronautics and Space Administration and the National Science Foundation." (<https://irsa.ipac.caltech.edu/data/2MASS/docs/releases/allsky/faq.html>) |
| **AllWISE** Source Catalog (`irsa_allwise_p3as_psd.csv`) | 10.26131/IRSA1 | Wright, E. L., et al. 2010, AJ, 140, 1868, doi:10.1088/0004-6256/140/6/1868; Mainzer, A., et al. 2011, ApJ, 731, 53, doi:10.1088/0004-637X/731/1/53 | "This publication makes use of data products from the Wide-field Infrared Survey Explorer, which is a joint project of the University of California, Los Angeles, and the Jet Propulsion Laboratory/California Institute of Technology, and NEOWISE, which is a project of the Jet Propulsion Laboratory/California Institute of Technology. WISE and NEOWISE are funded by the National Aeronautics and Space Administration." (<https://wise2.ipac.caltech.edu/docs/release/allwise/expsup/sec1_6b.html>) |
| **Spitzer GLIMPSE II** Archive (`irsa_glimpse2_v2arc.csv`) | 10.26131/IRSA405 (GLIMPSE; the page asks for this one), 10.26131/IRSA219 (GLIMPSE II Archive) | Benjamin, R. A., et al. 2003, PASP, 115, 953, doi:10.1086/376696; Churchwell, E., et al. 2009, PASP, 121, 213, doi:10.1086/597811. The GLIMPSE page asks for "other appropriate references listed in the documentation"; the GLIMPSE II v2.0 data release document (version 2.1, 2009) points to these two papers for the description of the project and makes no separate citation request (<https://irsa.ipac.caltech.edu/data/SPITZER/GLIMPSE/overview.html>; <https://irsa.ipac.caltech.edu/data/SPITZER/GLIMPSE/doc/glimpse2_dataprod_v2.1.pdf>, checked 2026-12-10) | Spitzer: "This work is based [in part] on observations made with the Spitzer Space Telescope, which was operated by the Jet Propulsion Laboratory, California Institute of Technology under a contract with NASA." (<https://irsa.ipac.caltech.edu/data/SPITZER/docs/spitzermission/publications/ackn/>) |
| **SPICY** catalogue (`spicy_darkcloud.csv`) | 10.26131/IRSA556 | Kuhn, M. A., et al. 2021, ApJS, 254, 33, doi:10.3847/1538-4365/abe465 | Spitzer, as above |
| **MIPSGAL** 24 µm (no file: the 24 µm flux was read from the Hi-GAL clump table) | 10.26131/IRSA435 | Carey, S. J., et al. 2009, PASP, 121, 76, doi:10.1086/596581 (survey); Gutermuth, R. A., & Heyer, M. 2015, AJ, 149, 64, doi:10.1088/0004-6256/149/2/64 (catalogue) (<https://irsa.ipac.caltech.edu/data/SPITZER/MIPSGAL/overview.html>) | Spitzer, as above |
| **MSX6C** Point Source Catalog (`irsa_msxc6.csv`) | 10.26131/IRSA9 (catalogue); the MSX page asks for 10.26131/IRSA8 (<https://irsa.ipac.caltech.edu/data/MSX/overview.html>) | Price, S. D., et al. 2001, AJ, 121, 2819, doi:10.1086/320404 (survey paper, by standard usage); Egan, M. P., et al. 2003, MSX6C Point Source Catalog, AFRL-VS-TR-2003-1589 **[not verified: technical report, not in Crossref]** | none found |
| **Herschel Hi-GAL** 360° clump catalogue (`irsa_higal360clump.csv`) | 10.26131/IRSA571 | The DOI page says "If you use this catalog, please cite Elia et al. (2021)": Elia, D., et al. 2021, MNRAS, 504, 2742, doi:10.1093/mnras/stab1038. The note uses the 2021 360° catalogue. Also Elia, D., et al. 2017, MNRAS, 471, 100, doi:10.1093/mnras/stx1357 (the earlier inner-Galaxy catalogue) and Molinari, S., et al. 2010, PASP, 122, 314, doi:10.1086/651314 (survey) | "Herschel is an ESA space observatory with science instruments provided by European-led Principal Investigator consortia and with important participation from NASA." (<https://www.cosmos.esa.int/web/herschel/publishing-rules-guidelines>) |

### Clump identifications (names and positions only; no data files)

- **Bolocam Galactic Plane Survey (BGPS)**, clump BGPS G000.338+00.097. The IRSA page asks to cite, for v1 data,
  Rosolowsky, E., et al. 2010, ApJS, 188, 123, doi:10.1088/0067-0049/188/1/123 and Aguirre, J. E., et al. 2011,
  ApJS, 192, 4, doi:10.1088/0067-0049/192/1/4 (<https://irsa.ipac.caltech.edu/data/BOLOCAM_GPS/>). Dataset DOI
  10.26131/IRSA482.
- **ATLASGAL**, clump AGAL G000.336+00.101. Cite Contreras, Y., et al. 2013, A&A, 549, A45,
  doi:10.1051/0004-6361/201220155 (catalogue) and Schuller, F., et al. 2009, A&A, 504, 415,
  doi:10.1051/0004-6361/200811568 (survey). The project describes itself as "a collaboration between the Max
  Planck Gesellschaft (MPG: Max Planck Institute für Radioastronomie, MPIfR Bonn, and Max Planck Institute für
  Astronomie, MPIA Heidelberg), the European Southern Observatory (ESO) and the Universidad de Chile"
  (<https://www3.mpifr-bonn.mpg.de/div/atlasgal/>). **[not verified: the formal acknowledgement text, with APEX
  project IDs, is on the ATLASGAL database server, which is password protected]**

### SIMBAD and VizieR (CDS, Strasbourg)

Used for: object and literature search; the UWISH2, MHO and Yusef-Zadeh et al. (2009) tables.

- SIMBAD: "This research has made use of the SIMBAD database, operated at CDS, Strasbourg, France"; reference
  Wenger, M., et al. 2000, A&AS, 143, 9, doi:10.1051/aas:2000332.
- VizieR: "This research has made use of the VizieR catalogue access tool, CDS, Strasbourg, France (DOI:
  10.26093/cds/vizier). The original description of the VizieR service was published in A&AS 143, 23"; that is
  Ochsenbein, F., et al. 2000, A&AS, 143, 23, doi:10.1051/aas:2000169.

Both wordings were read on the CDS mirror at the Harvard-Smithsonian Center for Astrophysics
(<https://simbad.cfa.harvard.edu/simbad/>, <https://vizier.cfa.harvard.edu/viz-bin/VizieR>). CDS's own legal page
says datasets "must be cited in any work or product that uses them", naming the service that supplied them (for
example "CDS/SIMBAD", "CDS/VizieR"), and that reuse must follow the licence attached to each dataset
(<https://cds.unistra.fr/legals/>, checked 2026-12-10). **[not verified: the CDS site in Strasbourg was offline
on 2026-12-09 (it reported a security incident) and its acknowledgement page and VizieR usage-rules page returned
"not found" on 2026-12-10, so the two wordings could not be compared with CDS's own acknowledgement page]**

### UWISH2 and the MHO catalogue (tables read through VizieR)

Used for: the check for known molecular-hydrogen features.

- Froebrich, D., et al. 2011, MNRAS, 413, 480, doi:10.1111/j.1365-2966.2010.18149.x (UWISH2 survey)
- Froebrich, D., et al. 2015, MNRAS, 454, 2586, doi:10.1093/mnras/stv1729 (UWISH2 extended-source catalogue)
- Davis, C. J., et al. 2010, A&A, 511, A24, doi:10.1051/0004-6361/200913561 (MHO catalogue)

**[not verified: no official UWISH2 or MHO acknowledgement page could be opened (the UWISH2 project page returned
"not found"); citing the papers is the standard practice]**

### X-ray catalogues (HEASARC)

Used for: the check that no X-ray source lies at the position. No X-ray data were analysed.

- HEASARC (<https://heasarc.gsfc.nasa.gov/docs/heasarc/acknow.html>; requested when the service "made a
  significant contribution"): "This research has made use of data and/or software provided by the High Energy
  Astrophysics Science Archive Research Center (HEASARC), which is a service of the Astrophysics Science
  Division at NASA/GSFC."
- Chandra Source Catalog (<https://cxc.cfa.harvard.edu/csc/cite.html>): "This research has made use of data
  obtained from the Chandra Source Catalog, provided by the Chandra X-ray Center (CXC)."
  DOI 10.25574/csc2; cite Evans, I. N., et al. 2024, ApJS, 274, 22, doi:10.3847/1538-4365/ad6319.
- 4XMM: cite Webb, N. A., et al. 2020, A&A, 641, A136, doi:10.1051/0004-6361/201937353. **[not verified: which
  4XMM release was searched was not recorded, and the only official statement found is for the stacked
  catalogue 4XMM-DR14s: "This research has made use of data obtained from the 4XMM XMM-Newton serendipitous
  stacked source catalogue 4XMM-DR14s compiled by the institutes of the XMM-Newton Survey Science Centre
  selected by ESA." (<https://xmmssc.aip.de/cms/credits/>); replace the release name with the one used]**

### Spitzer IRS spectrum (CASSIS)

Used for: one archive plot (AOR 23974400), inspected by eye; no spectrum data were analysed or stored.

- Cite Lebouteiller, V., et al. 2011, ApJS, 196, 8, doi:10.1088/0067-0049/196/1/8.
- **[not verified: the CASSIS site turned away automated requests, so its acknowledgement text was not read]**

### Consulted, no data used

| Service | What was looked at | Credit |
| --- | --- | --- |
| **ALMA Science Archive** | coverage only (ACES, project 2021.1.00172.L) | none needed; if ALMA data are used later, the ALMA acknowledgement with the project code is required (<https://almascience.eso.org/alma-data/publication-acknowledgement>, the address given by ESO's policy page; the page itself was not opened) |
| **ESO archive image listing** | count of VVV/VVVX images | covered by the ESO entry above |
| **JWST** program 10678 ("The JWST/NIRCam Legacy Survey of the Galactic Center", Cycle 5 GO, PI R. Schödel; <https://www.stsci.edu/jwst/phase2-public/10678.pdf>, checked 2026-12-10) planning information, via MAST | narrow-band imaging listed as planned in the author's 9 December 2026 archive query | none needed; no JWST data used |
| **Crossref** | reference checks | none required |

### Differences between the note and this file

- The note (`paper/paper.md`) now cites Elia et al. (2021) for the Hi-GAL clump, the Chandra Source Catalog
  (Evans et al. 2024), 4XMM (Webb et al. 2020) and CASSIS (Lebouteiller et al. 2011), says that the MIPSGAL
  24 µm value came through the Hi-GAL clump table, and carries NASA's credit line under Figure 1. It cites
  Gutermuth & Heyer (2015) for MIPSGAL and Churchwell et al. (2009) for GLIMPSE, and not the other survey
  papers listed above (Carey et al. 2009, Benjamin et al. 2003, Mainzer et al. 2011, Price et al. 2001,
  Molinari et al. 2010, Aguirre et al. 2011, Schuller et al. 2009, Froebrich et al. 2011).
- The note mentions the ALMA archive and HEASARC although no ALMA or X-ray data were analysed; it says so.
- BGPS and ATLASGAL are cited in the note for clump names only; no data from either survey are in the repository.
- The note's acknowledgements give short forms of the statements above (Roman, ESO, Gaia, IRSA, CDS) and point
  here for the verbatim texts. Preserve the provider credits and applicable notices when distributing this
  note, the data or figures.
- Dobashi (2011) for the dark-cloud identification: the atlas site makes no acknowledgement request; it says
  "Please see" Dobashi, K. 2011, PASJ, 63, S1 (pp. S1-S362) for the 2MASS maps, and that the data can be used
  for astronomical research and education (<https://darkclouds.u-gakugei.ac.jp/>, checked 2026-12-10; the
  citation matches Crossref, doi:10.1093/pasj/63.sp1.S1). The note cites that paper.
- Outstanding checks before the note is exported on its own: the appropriate UKIDSS Galactic Plane Survey
  credit for the UGPS identification, and the survey-specific credits still marked above. **[not verified: the
  UKIDSS and WFCAM Science Archive pages would not load on 2026-12-10; the other marked credits were not
  settled]**

## Software

Versions are those of the environment that produced `paper1_numbers.json` on 2026-12-09 (Python 3.12.14).
Licence names are the ones each package declares on PyPI for that version.

| Package | Version | Used for | Licence | Requested citation (source) |
| --- | --- | --- | --- | --- |
| numpy | 2.5.5 | everything | BSD-3-Clause (bundled parts: 0BSD, MIT, Zlib, CC0-1.0) | Harris, C. R., et al. 2020, Nature, 585, 357, doi:10.1038/s41586-020-2649-2 (<https://numpy.org/citing-numpy/>) |
| scipy | 1.18.1 | filtering, statistics | BSD (PyPI classifier "BSD License") | Virtanen, P., et al. 2020, Nature Methods, 17, 261, doi:10.1038/s41592-019-0686-2 (<https://scipy.org/citing-scipy/>) |
| pandas | 2.3.3 | catalogue tables | BSD-3-Clause | The pandas development team, pandas, Zenodo, doi:10.5281/zenodo.3509134 (use the record for the version); McKinney, W. 2010, Proceedings of the 9th Python in Science Conference, 56, doi:10.25080/Majora-92bf1922-00a (<https://pandas.pydata.org/about/citing.html>) |
| astropy | 8.0.3 | coordinates, projections, periodograms, time | BSD-3-Clause | "This work made use of Astropy: a community-developed core Python package and an ecosystem of tools and resources for astronomy" with all three papers: Astropy Collaboration 2013, A&A, 558, A33, doi:10.1051/0004-6361/201322068; 2018, AJ, 156, 123, doi:10.3847/1538-3881/aabc4f; 2022, ApJ, 935, 167, doi:10.3847/1538-4357/ac7c74 (<https://www.astropy.org/acknowledging.html>) |
| asdf | 6.0.0 | reading Roman coadds | BSD-3-Clause | the Zenodo DOI of the asdf version **[not verified: the version DOI for 6.0.0 was not looked up]**; Greenfield, P., Droettboom, M., & Bray, E. 2015, Astronomy and Computing, 12, 240, doi:10.1016/j.ascom.2015.06.004; Greenfield, P., et al. 2022, Proceedings of the 21st Python in Science Conference, 1, doi:10.25080/majora-212e5952-000 (<https://www.asdf-format.org/projects/asdf/en/latest/asdf/citation.html>) |
| lz4 | 4.4.5 | asdf block compression of the Roman coadds | BSD-3-Clause (PyPI classifier "BSD License"; the PyPI project description says the project's code "is covered by the BSD 3-Clause License"; <https://pypi.org/pypi/lz4/4.4.5/json>, checked 2026-12-10) | none requested |
| matplotlib | 3.11.2 | figures | Matplotlib licence (PyPI classifier: Python Software Foundation License) | Hunter, J. D. 2007, Computing in Science & Engineering, 9(3), 90, doi:10.1109/MCSE.2007.55 (<https://matplotlib.org/stable/project/citing.html>) |
| Pillow | 13.0.0 | image handling in the infographic | MIT-CMU | none requested **[not verified: no citation page was looked for]** |
| pyerfa | 2.0.1.5 | astropy dependency (time and astrometry routines) | BSD-3-Clause | The package README asks users to cite it by its Zenodo DOI, doi:10.5281/zenodo.3940699 (<https://github.com/liberfa/pyerfa/blob/main/README.rst>, checked 2026-12-10) |
| astroquery | 0.4.12 | archive queries (`tools/check_new_data.py`; the original catalogue downloads) | BSD-3-Clause | Ginsburg, A., et al. 2019, AJ, 157, 98, doi:10.3847/1538-3881/aafc33 (the package's `CITATION` file, <https://github.com/astropy/astroquery/blob/main/astroquery/CITATION>) |
| pyarrow | 26.0.1 | reading Roman source catalogues during the search that found the object and in `fading/` (not needed by `repro/run_all.py`, not in `requirements.txt`) | Apache-2.0 | none requested **[not verified: no citation page was looked for]** |

## AI tools

- **Claude (Anthropic)**: used for the search, analysis, code and drafting, under the author's direction.
- **OpenAI GPT models (GPT-6.2 Astra and GPT-6.1 Terra, run through Codex)** and **Google Gemini (Gemini 4
  Neon)**: used for independent review of earlier drafts. A summary of those reviews and of what changed in
  response is in `reviews/README.md`; the full reports are not in the repository.
  **[not verified: the model names are as shown by the tools when they were run; they were not checked against
  the vendors' documentation]**

These names record which tools were used. Anthropic, OpenAI and Google did not take part in, review or endorse
this work, and the tools' outputs are not statements by those companies.

No human specialist has reviewed the work. The author, who is not an astronomer, is responsible for it.
