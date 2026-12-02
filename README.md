# PyMOL Tau Visualisation

PyMOL scripts that produce publication-quality, ray-traced 3D figures of the protein tau (bound to microtubules, free, aggregated, and as paired helical filaments from Alzheimer's disease) and of amyloid-beta.

## What this shows

Tau is a neuronal protein that binds to microtubules, components of the cytoskeleton that support axonal transport. In Alzheimer's disease, tau and amyloid-beta aggregate into insoluble fibrils. These scripts render 3D models of these proteins, with the functional regions of tau shown in different colours, so that their structure and organisation can be understood at a glance.

## Features

- 3D rendering of tau in different states (microtubule-bound, free, aggregated, paired helical filaments) and of amyloid-beta fibrils
- Consistent colouring of tau domains across all figures
- Mapping of per-residue data (electrostatic potential, disorder values) onto the protein surface
- Fixed camera views and rendering settings, so that figures can be reproduced exactly

## Scripts

Tau domains are coloured in the same way throughout: N-terminal region (residues 1–171) in green, proline-rich region (172–243) in grey, microtubule-binding region (244–368) in blue and C-terminal region (369–442) in grey.

| Script | What it shows | Structure source |
| --- | --- | --- |
| `Figure01a_tau_boundMT_domain_colors.py` | Full-length tau bound to a microtubule; surface representation, tau coloured by domain, alpha-tubulin in orange and beta-tubulin in light orange | Model `hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb` and tubulin objects including `6cvn_0003` (PDB 6CVN); the structures must already be loaded in the PyMOL session |
| `Figure01b_tau_aggregates.py` | Aggregated tau; cartoon with semi-transparent surface, coloured by domain | PDB 7NRQ (local file `7nrq.cif`) |
| `Figure02a_tau_free_domain_colors.py` | Free (unbound) full-length tau; surface representation, coloured by domain | Model `hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb` |
| `Figure02b_free_tau_electrostat_potential.py` | Free tau; surface coloured by electrostatic potential calculated with the APBS Electrostatics plugin, with the proline-rich and C-terminal regions in grey | Model `hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb` |
| `Figure02c_bfactors_show_surface.py` | Free tau; surface coloured by per-residue disorder values written into the B-factor column (grey to purple scale), with the proline-rich and C-terminal regions in grey | Model `hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb` and input file `disorder_bfactors.txt` |
| `Figure_tau_PHF_AD.py` | Tau paired helical filament from Alzheimer's disease; cartoon with semi-transparent surface, in blue | PDB 5O3L (fetched from the PDB) |
| `Figure_abeta.py` | Amyloid-beta fibril; cartoon with semi-transparent surface, in burgundy | PDB 2MXU (fetched from the PDB) |

## How to run

**Requirements:** PyMOL (open-source or licensed). `Figure02b_free_tau_electrostat_potential.py` also requires the APBS Electrostatics plugin; the comments in the script describe how to configure APBS for open-source PyMOL.

The scripts are written as PyMOL command scripts (the same syntax as `.pml` files), although they carry a `.py` extension. Run them with the `@` command from inside PyMOL:

```
@Figure02a_tau_free_domain_colors.py
```

or from the command line without the graphical interface:

```
pymol -cq -d "@Figure02a_tau_free_domain_colors.py"
```

Before running a script, please note the following:

- Input and output paths are hard-coded absolute Windows paths. Edit the `load` and `png` lines (and, in `Figure02c`, the path to `disorder_bfactors.txt`) to match your own system.
- The tau model, `7nrq.cif` and `disorder_bfactors.txt` are not included in this repository.
- `Figure_tau_PHF_AD.py` and `Figure_abeta.py` download their structures from the Protein Data Bank with `fetch`, so they need an internet connection.
- `Figure01a` expects the tau and tubulin objects to be loaded in the session already. `Figure02b` expects the APBS plugin to have been run first, so that the `prepared01` and `apbs_ramp01` objects exist.

Each script sets a fixed camera view, ray-traces the scene with a transparent background and saves a PNG image at 300 dpi.

## Used in publications

- Brandt R, Trushina NI, Bakota L (2020). Much More Than a Cytoskeletal Protein: Physiological and Pathological Functions of the Non-microtubule Binding Region of Tau. *Frontiers in Neurology* 11. https://doi.org/10.3389/fneur.2020.590059 (open access, CC BY).
- Conze C, Trushina NI, Brandt R (2023). Live Cell Imaging zeigt, wie Tau den axonalen Transport ausbremst. *BIOspektrum* 29(4):365–368. https://doi.org/10.1007/s12268-023-1958-z (open access, CC BY 4.0).
- Bakota L, Tulva K, Trushina NI, Brandt R (2026). Beyond microtubule regulation: the multifaceted roles of tau in neuronal function and dysfunction. *Translational Psychiatry* 16:223. https://doi.org/10.1038/s41398-026-03947-1 (open access, CC BY-NC-ND 4.0).

If you use these scripts or figures, please cite the relevant article.

## Licence

The code is released under the MIT licence (see [LICENSE](LICENSE)).
