# PyMOL Tau Visualisation

![PyMOL 3.1.0](https://img.shields.io/badge/PyMOL-3.1.0%20open--source-2E7D9A)
![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Licence: MIT](https://img.shields.io/badge/licence-MIT-green)

Python scripts for PyMOL that produce publication-quality, ray-traced 3D figures of the protein tau (bound to microtubules, free, and aggregated into filaments), together with surface maps of its electrostatic potential and predicted disorder. Figures made with these scripts have been published in four articles.

<p align="center">
  <img src="figures/Figure_01a.png" alt="Full-length tau bound to a microtubule protofilament, coloured by domain" width="560">
  <br>
  <em>Full-length tau (441 amino acids) bound to a microtubule protofilament. The microtubule-binding region (blue) attaches to the protofilament, while the N-terminal projection domain (green) extends away from the microtubule surface.</em>
</p>

## What this shows

Tau is a neuronal protein that binds to microtubules, the filaments of the cytoskeleton that support axonal transport. Tau has no fixed 3D shape: it is an intrinsically disordered protein. In Alzheimer's disease and related tauopathies, tau aggregates into insoluble filaments. These scripts render 3D models of tau in these different states, with its functional regions shown in consistent colours, so that its structure and organisation can be understood at a glance.

## Features

- 3D rendering of tau in different states: bound to a microtubule, free, and aggregated into filaments
- Consistent colouring of tau domains across all figures
- Mapping of per-residue data (electrostatic potential, predicted disorder) onto the protein surface
- Automated electrostatics pipeline (pdb2pqr and APBS) inside the figure script
- Fixed camera views and rendering settings, with a switch to reproduce each published figure exactly

## Tau domains

All figures use the same colour code for the four regions of the longest human tau isoform in the central nervous system (hTau441):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="figures/tau_domain_map_dark.svg">
  <img src="figures/tau_domain_map_light.svg" alt="Tau domain map: N-terminal region 1-171 (green), proline-rich region 172-243 (grey), microtubule-binding region 244-368 (blue), C-terminal region 369-441 (grey)" width="100%">
</picture>

## Gallery

<table>
  <tr>
    <td align="center" width="50%"><img src="figures/Figure_02a.png" alt="Free tau coloured by domain"><br><b>Free tau, coloured by domain</b><br><sub><code>Figure02a</code></sub></td>
    <td align="center" width="50%"><img src="figures/Figure_01b.png" alt="Tau filament from PDB 7NRQ"><br><b>Tau filament (PDB 7NRQ)</b><br><sub><code>Figure01b</code></sub></td>
  </tr>
  <tr>
    <td align="center"><img src="figures/Figure_02b.png" alt="Electrostatic potential of free tau"><br><b>Electrostatic potential</b><br><sub>red: negative, blue: positive · <code>Figure02b</code></sub></td>
    <td align="center"><img src="figures/Figure_02c.png" alt="Predicted disorder of free tau"><br><b>Predicted disorder</b><br><sub>light to dark purple: low to high disorder · <code>Figure02c</code></sub></td>
  </tr>
</table>

The images above use alternative camera views. Each script can also reproduce the view of its published figure (see [Options](#options)).

## Used in publications

**Bakota L, Tulva K, Trushina NI, Brandt R (2026).** Beyond microtubule regulation: the multifaceted roles of tau in neuronal function and dysfunction. *Translational Psychiatry* 16:223.
[![DOI](https://img.shields.io/badge/DOI-10.1038%2Fs41398--026--03947--1-blue)](https://doi.org/10.1038/s41398-026-03947-1) Open access, CC BY-NC-ND 4.0.
- Fig. 2 (microtubule binding and self-assembly of tau): `Figure01a`, `Figure01b`, `Figure02a`
- Fig. 3B (bipartite structure of tau): `Figure02b`, `Figure02c`

**Conze C, Trushina NI, Brandt R (2023).** Live Cell Imaging zeigt, wie Tau den axonalen Transport ausbremst. *BIOspektrum* 29(4):365–368.
[![DOI](https://img.shields.io/badge/DOI-10.1007%2Fs12268--023--1958--z-blue)](https://doi.org/10.1007/s12268-023-1958-z) Open access, CC BY 4.0.
- Abb. 1A (schematic of the tau–microtubule interaction)

**Brandt R, Trushina NI, Bakota L (2020).** Much More Than a Cytoskeletal Protein: Physiological and Pathological Functions of the Non-microtubule Binding Region of Tau. *Frontiers in Neurology* 11:590059.
[![DOI](https://img.shields.io/badge/DOI-10.3389%2Ffneur.2020.590059-blue)](https://doi.org/10.3389/fneur.2020.590059) Open access, CC BY.
- Fig. 1 (schematic of the tau–microtubule interaction, based on PDB 6CVJ and 6CVN)
- Fig. 3C (electrostatic potential of tau) and Fig. 3D (intrinsic disorder of tau)

**Trushina NI, Bakota L, Mulkidjanian AY, Brandt R (2019).** The Evolution of Tau Phosphorylation and Interactions. *Frontiers in Aging Neuroscience* 11:256.
[![DOI](https://img.shields.io/badge/DOI-10.3389%2Ffnagi.2019.00256-blue)](https://doi.org/10.3389/fnagi.2019.00256) Open access, CC BY.
- Fig. 1A (3D model of free tau, coloured by region) and Fig. 4C (phosphorylation sites mapped onto the tau model)

The 2019 and 2020 articles used an earlier colour scheme, with the proline-rich region in light blue and the C-terminal region in dark blue.

If you use these scripts or figures, please cite the relevant article.

## Scripts

| Script | What it shows | Input |
| --- | --- | --- |
| [`Figure01a_tau_boundMT_domain_colors.py`](scripts/Figure01a_tau_boundMT_domain_colors.py) | Full-length tau bound to a microtubule protofilament; surfaces, tau coloured by domain | Tau–microtubule model (not public, see below) |
| [`Figure01b_tau_aggregates.py`](scripts/Figure01b_tau_aggregates.py) | Paired helical filament of tau from primary age-related tauopathy brain; cartoon with semi-transparent surface | PDB 7NRQ (`data/7nrq.cif`) |
| [`Figure02a_tau_free_domain_colors.py`](scripts/Figure02a_tau_free_domain_colors.py) | Free full-length tau; surface coloured by domain | Tau model (`data/`) |
| [`Figure02b_free_tau_electrostat_potential.py`](scripts/Figure02b_free_tau_electrostat_potential.py) | Free tau; surface coloured by electrostatic potential (APBS) | Tau model; calculated with pdb2pqr and APBS |
| [`Figure02c_bfactors_show_surface.py`](scripts/Figure02c_bfactors_show_surface.py) | Free tau; surface coloured by predicted disorder (IUPred2A) | Tau model and `data/disorder_bfactors.txt` |
| [`make_tau_domain_map.py`](scripts/make_tau_domain_map.py) | The domain colour key shown above (SVG) | – |

**Additional scripts** (not used in the publications above) are in [`scripts/additional/`](scripts/additional/): the tau paired helical filament from Alzheimer's disease brain (PDB 5O3L) and an amyloid-beta fibril (PDB 2MXU). Their structures are downloaded from the Protein Data Bank on the first run.

## Installation

The scripts need open-source PyMOL; `Figure02b` also needs pdb2pqr and APBS. All three are installed with the conda environment file:

```
conda env create -f environment.yml
conda activate pymol-tau
```

## How to run

Activate the environment, go to the repository folder and open a script with PyMOL:

```
conda activate pymol-tau
cd path/to/PyMOL_Tau_Visualisation
pymol scripts/Figure02a_tau_free_domain_colors.py
```

or, inside PyMOL, use **File > Run Script…** and choose a script. Each script loads its input from `data/`, sets the camera view, ray-traces the scene with a transparent background and saves a 300 dpi PNG image to `figures/`.

Use `pymol -cq <script>` instead to render without opening the PyMOL window. For large models such as `Figure01a`, which can take several minutes, the run time can be measured as well:

```
# Windows (PowerShell)
Measure-Command { pymol -cq scripts/Figure01a_tau_boundMT_domain_colors.py }

# Linux and macOS
time pymol -cq scripts/Figure01a_tau_boundMT_domain_colors.py
```

PyMOL also reports the ray-tracing time on its own (`Ray: render time: …`). In `Figure01a`, set `RENDER = True` first; otherwise nothing is rendered.

If open-source PyMOL, pdb2pqr and APBS are already installed in another conda environment, activate that one instead.

### Options

Each figure script has switches at the top:

- `USE_PUBLICATION_VIEW`: `False` (default) uses an alternative camera view; `True` reproduces the view of the published figure and saves the image as `..._publication_view.png`. In `Figure01a`, it also restores the original tubulin colours.
- `RENDER` (`Figure01a` only): `False` builds the scene without ray tracing, which is useful for exploring this large model.
- `APBS_EXE` (`Figure02b` only): the path to APBS, if it is not found automatically.

### Notes

- **Figure01a** needs the tau–microtubule model as the PyMOL session `private/fll_with_moved_free.pse`. This model is not publicly available, so the session is not part of the repository; the rendered figure is included.
- **Figure02b** runs pdb2pqr (AMBER force field, protonation states for pH 7.4 from PROPKA) and APBS (0.15 M monovalent salt) on the first run, which takes about 15 seconds. The results are kept in `data/apbs/` and reused.

## Methods

- **Tau model:** a potential 3D structure of hTau441, generated with the Random Coil Generator (Jha et al., 2005), with side-chain conformations predicted by Scwrl4 (Krivov et al., 2009); described in Trushina et al. (2019).
- **Disorder:** predicted with IUPred2A (long disorder) and written into the B-factor column of the alpha-carbon atoms.
- **Electrostatic potential:** calculated with APBS and coloured from red (−5 kT/e) to blue (+5 kT/e).
- **Rendering:** open-source PyMOL 3.1.0, ray tracing with fog, ambient light 0.3 and transparent background.

## Licence

The code is released under the MIT licence (see [LICENSE](LICENSE)). The published articles are subject to their own licences, as listed above.
