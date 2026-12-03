"""Aggregated tau: paired helical filament of tau from primary age-related
tauopathy (PART) brain (PDB 7NRQ), shown as cartoon with a semi-transparent
surface, coloured by tau domain.

How to run, from inside PyMOL:
    File > Run Script...  and choose this file
    or type:  run scripts/Figure01b_tau_aggregates.py

Input:  data/7nrq.cif
Output: figures/Figure_01b.png (ray-traced, transparent background)
        or figures/Figure_01b_publication_view.png if USE_PUBLICATION_VIEW is True
"""
import os
from pymol import cmd

# === Options ===
# False: alternative view (default)
# True:  view used for the published figure (Translational Psychiatry 2026, Fig. 2)
USE_PUBLICATION_VIEW = False

# === Paths and files ===
# Repository folder = parent of the 'scripts' folder
# (PyMOL's 'run' stores the script path in __script__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(globals().get("__script__") or __file__))
REPO = os.path.dirname(SCRIPT_DIR)
STRUCTURE = os.path.join(REPO, "data", "7nrq.cif")
OUT_DIR = os.path.join(REPO, "figures")
OUT_PNG = os.path.join(OUT_DIR, "Figure_01b_publication_view.png" if USE_PUBLICATION_VIEW else "Figure_01b.png")

# === Start from an empty session and define custom colours ===
cmd.reinitialize()
cmd.set_color("good_green", [70 / 255.0, 124 / 255.0, 41 / 255.0])
cmd.set_color("good_blue", [35 / 255.0, 78 / 255.0, 135 / 255.0])

# === Load the structure ===
cmd.load(STRUCTURE, "fil")

# === Define tau domains (residue numbers of hTau441) ===
# The filament core of 7NRQ contains only part of tau, so not every domain is present.
cmd.select("nterm", "fil and resi 1-171")    # N-terminal region
cmd.select("PRR", "fil and resi 172-243")    # proline-rich region
cmd.select("MBR", "fil and resi 244-368")    # microtubule-binding region
cmd.select("cterm", "fil and resi 369-442")  # C-terminal region

# === Apply colours ===
cmd.color("good_green", "nterm")
cmd.color("gray80", "PRR")
cmd.color("good_blue", "MBR")
cmd.color("gray80", "cterm")
cmd.deselect()

# === Representation ===
cmd.hide("everything")
cmd.show("cartoon", "fil")
cmd.show("surface", "fil")
cmd.set("transparency", 0.5, "fil")

# === Set view ===
# Publication view: the camera used for Fig. 2 in Bakota et al. (2026),
# Translational Psychiatry, https://doi.org/10.1038/s41398-026-03947-1
PUBLICATION_VIEW = (
    -0.900494874,   -0.378042817,   -0.214923769,
    -0.318110704,    0.909630179,   -0.267174244,
     0.296503425,   -0.172219589,   -0.939376652,
     0.000000000,    0.000000000, -295.096740723,
   135.331344604,  135.444320679,  145.915649414,
   210.321807861,  379.871551514,  -20.000000000)

# Alternative view (default): publication view turned 90 degrees about x
ALTERNATIVE_VIEW = (
    -0.900494814,    0.214923784,   -0.378042817,\
    -0.318110675,    0.267174214,    0.909630179,\
     0.296503395,    0.939376652,   -0.172219545,\
    -0.000080094,    0.000601228, -324.256164551,\
   131.642333984,  133.896774292,  145.782241821,\
   239.490997314,  409.040740967,  -20.000000000)

cmd.set_view(PUBLICATION_VIEW if USE_PUBLICATION_VIEW else ALTERNATIVE_VIEW)

# === Render and save ===
cmd.bg_color("white")
cmd.set("ray_opaque_background", 0)  # transparent background in the PNG
cmd.set("ray_trace_fog", 1)
cmd.set("ambient", 0.3)
cmd.set("spec_count", 3)
os.makedirs(OUT_DIR, exist_ok=True)
cmd.ray(1200, 900)
cmd.png(OUT_PNG, dpi=300)
print("Saved image to", OUT_PNG)
