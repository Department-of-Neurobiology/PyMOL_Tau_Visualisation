"""Tau paired helical filament (PHF) from Alzheimer's disease brain (PDB 5O3L),
shown as cartoon with a semi-transparent surface, in blue.

Additional figure: not used in the publications listed in the README
(PDB 7NRQ was used instead, see Figure01b).

How to run, from inside PyMOL:
    File > Run Script...  and choose this file
    or type:  run scripts/additional/Figure_tau_PHF_AD.py

Input:  PDB 5O3L, downloaded from the Protein Data Bank into data/ on the first
        run (internet connection needed once); later runs use the local copy.
Output: figures/additional/Figure_tau_PHF_AD.png (ray-traced, transparent background)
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
OUT_PNG = os.path.join(OUT_DIR, "Figure_tau_PHF_AD.png")

# === Start from an empty session and define custom colours ===
cmd.reinitialize()
cmd.set_color("good_blue", [35 / 255.0, 78 / 255.0, 135 / 255.0])

# === Load the structure (uses data/5o3l.pdb if it is already there) ===
cmd.fetch("5o3l", "phf", type="pdb", path=DATA_DIR)

# === Representation and colour ===
cmd.hide("everything")
cmd.show("cartoon", "phf")
cmd.show("surface", "phf")
cmd.set("transparency", 0.5, "phf")
cmd.color("good_blue", "phf")

# === Set view ===
VIEW = (
     0.809309363,   -0.563116074,    0.167086944,
     0.558985054,    0.825742662,    0.075392872,
    -0.180425793,    0.032382999,    0.983055294,
    -0.000121266,   -0.000020414, -260.000000000,
   183.050262451,  142.413452148,  145.318634033,
   200.000000000,  320.000000000,  -20.000000000)
cmd.set_view(VIEW)

# === Render and save ===
cmd.bg_color("white")
cmd.set("ray_opaque_background", 0)  # transparent background in the PNG
cmd.set("ray_trace_fog", 1)
cmd.set("ambient", 0.3)
cmd.set("spec_count", 3)
os.makedirs(OUT_DIR, exist_ok=True)
cmd.ray(1600, 900)
cmd.png(OUT_PNG, dpi=300)
print("Saved image to", OUT_PNG)
