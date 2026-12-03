"""Free full-length tau (hTau441) shown as a surface, coloured by predicted
disorder (IUPred2A): light to dark purple for low to high disorder.
The proline-rich and C-terminal regions are shown in grey.

How it works: the per-residue disorder values are written into the B-factor
column of the alpha-carbon atoms, the alpha carbons are coloured by these
values, and a ramp with the colour -1 ("use the atom colour") transfers the
alpha-carbon colours onto the surface.

How to run, from inside PyMOL:
    File > Run Script...  and choose this file
    or type:  run scripts/Figure02c_bfactors_show_surface.py

Input:  data/hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb
        data/disorder_bfactors.txt (one value per residue, residues 1-441 in order)
Output: figures/Figure_02c.png (ray-traced, transparent background)
        or figures/Figure_02c_publication_view.png if USE_PUBLICATION_VIEW is True
"""
import os
from pymol import cmd

# === Options ===
# False: alternative view (default), the same as in Figure02a
# True:  view used for the published figure (Translational Psychiatry 2026, Fig. 3B)
USE_PUBLICATION_VIEW = False

# === Paths and files ===
# Repository folder = parent of the 'scripts' folder
# (PyMOL's 'run' stores the script path in __script__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(globals().get("__script__") or __file__))
REPO = os.path.dirname(SCRIPT_DIR)
MODEL = os.path.join(REPO, "data", "hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb")
DISORDER = os.path.join(REPO, "data", "disorder_bfactors.txt")
OUT_DIR = os.path.join(REPO, "figures")
OUT_PNG = os.path.join(OUT_DIR, "Figure_02c_publication_view.png" if USE_PUBLICATION_VIEW else "Figure_02c.png")

# === Start from an empty session and define custom colours ===
cmd.reinitialize()
cmd.set_color("custom_middle", [150 / 255.0, 122 / 255.0, 184 / 255.0])
cmd.set_color("custom_dark", [89 / 255.0, 64 / 255.0, 119 / 255.0])

# === Load the structure ===
cmd.load(MODEL, "tau")

# === Write the disorder values into the B-factor column ===
with open(DISORDER) as f:
    disorder = [float(line) for line in f if line.strip()]
cmd.alter("tau", "b=0.0")
cmd.alter("tau and name CA", "b=values.pop(0)", space={"values": disorder})

# Colour the alpha carbons by disorder: light grey (low) to dark purple (high)
cmd.spectrum("b", "grey90 custom_middle custom_dark", "tau and name CA")

# === Transfer the alpha-carbon colours onto the surface ===
cmd.create("ca_obj", "tau and name CA")
cmd.ramp_new("ramp_obj", "ca_obj", [0, 10], "[-1, -1, 0]")
cmd.set("surface_color", "ramp_obj", "tau")

# === Define tau domains (residue numbers of hTau441) ===
cmd.select("nterm", "tau and resi 1-171")    # N-terminal region
cmd.select("PRR", "tau and resi 172-243")    # proline-rich region
cmd.select("MBR", "tau and resi 244-368")    # microtubule-binding region
cmd.select("cterm", "tau and resi 369-442")  # C-terminal region

# Proline-rich and C-terminal regions in grey
cmd.set("surface_color", "grey70", "PRR")
cmd.set("surface_color", "grey70", "cterm")
cmd.deselect()

# === Representation ===
cmd.hide("everything")
cmd.show("surface", "tau")
cmd.disable("ca_obj")    # helper object, not shown
cmd.disable("ramp_obj")  # hide the colour-scale bar

# === Set view ===
# Publication view: the camera used for Fig. 3B in Bakota et al. (2026),
# Translational Psychiatry, https://doi.org/10.1038/s41398-026-03947-1
PUBLICATION_VIEW = (
     0.123416334,    0.978607059,    0.164581403,
    -0.105858341,    0.177883059,   -0.978338480,
    -0.986683965,    0.103321500,    0.125550479,
    -0.002059542,    0.000939846, -780.456359863,
   -23.169580460,   23.090576172, -164.663131714,
   292.151916504, 1268.747802734,  -20.000000000)

# Alternative view (default), the same as in Figure02a
ALTERNATIVE_VIEW = (
    -0.113730699,    0.607890785,    0.785822630,
    -0.009250235,    0.790269911,   -0.612677574,
    -0.993455231,   -0.076949559,   -0.084254086,
    -0.004365712,    0.000008106, -712.599182129,
   -13.375249863,   -8.359282494, -163.349060059,
   572.981140137,  852.302062988,  -20.000000000)

cmd.set_view(PUBLICATION_VIEW if USE_PUBLICATION_VIEW else ALTERNATIVE_VIEW)

# === Render and save ===
cmd.bg_color("white")
cmd.set("ray_opaque_background", 0)  # transparent background in the PNG
cmd.set("ray_trace_fog", 1)
cmd.set("ambient", 0.3)
cmd.set("spec_count", 3)
os.makedirs(OUT_DIR, exist_ok=True)
cmd.ray(1400, 870)
cmd.png(OUT_PNG, dpi=300)
print("Saved image to", OUT_PNG)
