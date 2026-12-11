# Licence for text and original figures

MIT covers the author's code, including `fading/` (`repro/`, `fading/`, `src/`, `tools/`); see `LICENSE`. CC BY
4.0 covers the author's text, annotations, layout and original plot design to the extent the author holds
rights. Underlying imagery and catalogue material retain the terms of their specific providers. See CREDITS.md
for product-specific provenance.

The author's own **text** is `README.md`, `ONE_PAGER.md`, `REPRODUCE.md`, `CREDITS.md`, `paper/`,
`reviews/README.md` and `fading/README.md`. The author's **annotations, layout and plot design** are those of
the plots in `repro/out/figures/` and `fading/out/`, and the layout, charts and wording of
`figures/infographic.png` and `figures/where_in_image.jpg`. These are © 2026 Ryan Corley and licensed under the
Creative Commons Attribution 4.0 International licence (CC BY 4.0). The data plotted in them are not the
author's and are listed below.

Full licence text: https://creativecommons.org/licenses/by/4.0/legalcode
Summary: https://creativecommons.org/licenses/by/4.0/

You may share and adapt that material for any purpose, provided you give appropriate credit, link to the
licence, and indicate if changes were made.

The text was drafted with AI tools under the author's direction (see `CREDITS.md`). The licence is offered to
the extent the author holds rights in it. Statements quoted from data providers in `CREDITS.md` remain theirs.

## What this licence does not cover

The author does not own the material below and does not license it. It stays under its provider's terms. The
sources of each statement are linked in `CREDITS.md`.

- **NASA / STScI released image.** The three crops in `figures/locator_src/` (`full.jpg`, `mid.jpg`,
  `close.jpg`) are parts of NASA's released Roman image of the Galactic centre (7 December 2026);
  `figures/where_in_image.jpg` is made from them, and the top strip of `figures/infographic.png` is a copy of
  it. STScI
  asserts no copyright and the image may be used as in the public domain; NASA and STScI ask to be
  acknowledged, and the image must not be used to suggest that NASA or STScI endorses anything. Credit line:
  "Image: NASA, STScI, Caltech/IPAC; Image Processing: Alyssa Pagan (STScI), Joseph DePasquale (STScI), Robert
  Hurt (Caltech/IPAC), Dario Fadda (STScI), Maxime Rizzo (NASA-GSFC)". Only the crops, boxes, labels and layout
  added by the author are under CC BY 4.0.
- **Roman data.** The close-up panel of `figures/infographic.png`, the image panels of the pipeline figures and
  the cutouts in `repro/out/*.npz` are made from Roman WFI data (program 1054) obtained from MAST at STScI.
  MAST states that most data it hosts are in the public domain under CC0, with no restrictions on use;
  acknowledgement of the mission and STScI is expected. The author claims no rights in the underlying pixel
  data.
- **ESO data.** `data/raw/lit/virac2_darkcloud_sources.csv` and `virac2_darkcloud_lc.csv` are rows of the
  VVV/VVVX VIRAC2 catalogue from the ESO Science Archive. ESO retains copyright and distributes its archive
  data under CC BY 4.0; redistribution must credit ESO: "Based on data obtained from the ESO Science Archive
  Facility with DOI: https://doi.org/10.18727/archive/68". The light-curve panel of `figures/infographic.png`
  and the pipeline's variability and fading figures plot these data, and VVV values are carried in
  `repro/out/*.json` and `repro/out/05_periodograms.npz`; all need the same credit wherever they are reused.
- **ESA Gaia data.** `data/raw/archive/gaia_6arcmin.csv` and `repro/out/06_gaia_on_cloud_rows.csv` are rows of
  Gaia DR3. ESA distributes Gaia data under CC BY-NC 3.0 IGO: non-commercial use only unless ESA authorises
  otherwise, with the credit "Credit: ESA, Gaia DPAC". Gaia rows are also in `repro/out/06_gaia.json`, Gaia
  coordinates in `repro/out/06_silhouette.npz`, and Gaia positions are plotted in
  `repro/out/figures/fig6_gaia_silhouette.png`. Neither the MIT licence nor CC BY 4.0 applies to the Gaia data
  in any of these files.
- **Mixed catalogue outputs.** The files in `fading/out/` (`spicy_deltas.csv`, the top-15 lists, `results.json`,
  `fading_comparison.png`) combine Roman catalogue values from MAST, VVV/VIRAC2 values from ESO and SPICY rows
  from IRSA. Each part stays under its provider's terms and needs its provider's credit.
- **Other catalogue extracts.** `data/raw/archive/irsa_*.csv` and `data/raw/lit/spicy_darkcloud.csv` are rows
  of public catalogues served by the NASA/IPAC Infrared Science Archive (2MASS, AllWISE, Spitzer GLIMPSE II,
  SPICY, MSX, Herschel Hi-GAL). They remain under their providers' terms and are included with the
  acknowledgements those providers request. No explicit licence statement for them was found; this file does
  not grant one.
- **Names and marks.** The names and logos of NASA, STScI, ESO, ESA and the other organisations and products
  mentioned are theirs. Nothing here implies that any of them reviewed or endorses this work.
