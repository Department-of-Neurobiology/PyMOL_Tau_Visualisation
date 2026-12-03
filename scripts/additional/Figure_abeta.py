"""Amyloid-beta fibril (PDB 2MXU), shown as cartoon with a semi-transparent
surface, in burgundy.

Additional figure: not used in the publications listed in the README.

How to run, from inside PyMOL:
    File > Run Script...  and choose this file
    or type:  run scripts/additional/Figure_abeta.py

Input:  PDB 2MXU, downloaded from the Protein Data Bank into data/ on the first
        run (internet connection needed once); later runs use the local copy.
Output: figures/additional/Figure_abeta.png (ray-traced, transparent background)
"""
import os
from pymol import cmd

# === Paths and files ===
# Repository folder = two levels above this script (scripts/additional/)
# (PyMOL's 'run' stores the script path in __script__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(globals().get("__script__") or __file__))
REPO = os.path.dirname(os.path.dirname(SCRIPT_DIR))
DATA_DIR = os.path.join(REPO, "data")
OUT_DIR = os.path.join(REPO, "figures", "additional")
OUT_PNG = os.path.join(OUT_DIR, "Figure_abeta.png")

# === Start from an empty session and define custom colours ===
cmd.reinitialize()
cmd.set_color("burgundy_red", [128 / 255.0, 0 / 255.0, 32 / 255.0])

# === Load the structure (uses data/2mxu.pdb if it is already there) ===
cmd.fetch("2mxu", "abeta", type="pdb", path=DATA_DIR)

# === Representation and colour ===
cmd.hide("everything")
cmd.show("cartoon", "abeta")
cmd.show("surface", "abeta")
cmd.set("transparency", 0.5, "abeta")
cmd.color("burgundy_red", "abeta")

# === Set view ===
VIEW = (
    -0.397292703,   -0.778250456,    0.486290157,
    -0.209239453,   -0.439124048,   -0.873717546,
     0.893517494,   -0.448873043,    0.011622384,
     0.000004061,    0.000029147, -174.314743042,
     2.494416714,    1.704046249,    0.750788450,
 -1914.202880859, 2262.832763672,  -20.000000000)
cmd.set_view(VIEW)

# === Render and save ===
cmd.bg_color("white")
cmd.set("ray_opaque_background", 0)  # transparent background in the PNG
cmd.set("ray_trace_fog", 1)
cmd.set("ambient", 0.3)
cmd.set("spec_count", 3)
os.makedirs(OUT_DIR, exist_ok=True)
cmd.ray(1600, 1200)
cmd.png(OUT_PNG, dpi=300)
print("Saved image to", OUT_PNG)
