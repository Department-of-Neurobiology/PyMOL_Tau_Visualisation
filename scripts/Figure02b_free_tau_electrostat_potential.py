"""Free full-length tau (hTau441) shown as a surface, coloured by electrostatic
potential: red (negative) - white - blue (positive), from -5 to +5 kT/e.
The proline-rich and C-terminal regions are shown in grey.

How it works:
  1. pdb2pqr adds hydrogens and assigns charges and radii (AMBER force field,
     protonation states for pH 7.4 from PROPKA).
  2. APBS (Adaptive Poisson-Boltzmann Solver) calculates the electrostatic
     potential on a grid of about 1.5 A spacing, with 0.15 M monovalent salt.
  3. PyMOL colours the molecular surface by the potential, sampled just above
     the surface (as PyMOL's APBS plugin does).
Steps 1 and 2 run only once (a few seconds); the results are kept in
data/apbs/ and reused by later runs. Delete that folder to recalculate.

Requirements: pdb2pqr (conda install -c conda-forge pdb2pqr) and APBS
(conda install -c conda-forge apbs, or a download from
https://github.com/Electrostatics/apbs/releases). If APBS is not found
automatically, set APBS_EXE below.

How to run, from inside PyMOL:
    File > Run Script...  and choose this file
    or type:  run scripts/Figure02b_free_tau_electrostat_potential.py

Input:  data/hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb
Output: figures/Figure_02b.png (ray-traced, transparent background)
        or figures/Figure_02b_publication_view.png if USE_PUBLICATION_VIEW is True
"""
import glob
import os
import re
import shutil
import subprocess
import sys
from pymol import cmd

# === Options ===
# False: alternative view (default), the same as in Figure02a
# True:  view used for the published figure (Translational Psychiatry 2026, Fig. 3B)
USE_PUBLICATION_VIEW = False

# Full path to apbs(.exe), or None to search for it automatically
APBS_EXE = None

# === Paths and files ===
# Repository folder = parent of the 'scripts' folder
# (PyMOL's 'run' stores the script path in __script__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(globals().get("__script__") or __file__))
REPO = os.path.dirname(SCRIPT_DIR)
MODEL = os.path.join(REPO, "data", "hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL.pdb")
APBS_DIR = os.path.join(REPO, "data", "apbs")  # calculated files, not tracked by Git
PQR = os.path.join(APBS_DIR, "tau.pqr")
APBS_IN = os.path.join(APBS_DIR, "tau.in")
POTENTIAL_DX = os.path.join(APBS_DIR, "tau_potential.dx")
OUT_DIR = os.path.join(REPO, "figures")
OUT_PNG = os.path.join(OUT_DIR, "Figure_02b_publication_view.png" if USE_PUBLICATION_VIEW else "Figure_02b.png")


# === Helper functions for the calculation ===
def find_program(names, extra_patterns=()):
    """Return the first matching executable on the PATH, in this Python
    environment or in the extra glob patterns, or None."""
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    env_dirs = [os.path.join(sys.prefix, d) for d in ("Scripts", "bin", os.path.join("Library", "bin"))]
    for d in env_dirs:
        for name in names:
            for candidate in (os.path.join(d, name), os.path.join(d, name + ".exe")):
                if os.path.isfile(candidate):
                    return candidate
    for pattern in extra_patterns:
        matches = sorted(glob.glob(os.path.expanduser(pattern)))
        if matches:
            return matches[-1]
    return None


def calculate_potential():
    """Run pdb2pqr and APBS and write POTENTIAL_DX."""
    os.makedirs(APBS_DIR, exist_ok=True)

    pdb2pqr = find_program(["pdb2pqr30", "pdb2pqr"])
    if pdb2pqr is None:
        raise RuntimeError("pdb2pqr not found. Install it with: conda install -c conda-forge pdb2pqr")
    apbs = APBS_EXE or find_program(["apbs"], ["~/Tools/APBS-*/bin/apbs.exe", "~/Tools/APBS-*/bin/apbs"])
    if apbs is None:
        raise RuntimeError("APBS not found. Install it (conda install -c conda-forge apbs) "
                           "or set APBS_EXE at the top of this script.")

    print("Running pdb2pqr:", pdb2pqr)
    # --whitespace keeps coordinates below -100 A readable for APBS
    subprocess.run([pdb2pqr, "--ff=AMBER", "--titration-state-method=propka", "--with-ph=7.4",
                    "--whitespace", "--apbs-input=" + os.path.basename(APBS_IN),
                    MODEL, os.path.basename(PQR)],
                   cwd=APBS_DIR, check=True, capture_output=True, text=True)

    # Use a coarser grid than suggested (about 1.5 A spacing): this extended
    # protein would otherwise need a grid of tens of millions of points.
    with open(APBS_IN) as f:
        apbs_input = f.read()
    apbs_input = re.sub(r"dime\s+\d+\s+\d+\s+\d+", "dime 129 97 225", apbs_input)
    apbs_input = re.sub(r"write pot dx \S+", "write pot dx tau_potential", apbs_input)
    # Physiological salt: 0.15 M monovalent ions (as in PyMOL's APBS plugin)
    if "ion charge" not in apbs_input:
        apbs_input = apbs_input.replace(
            "    lpbe",
            "    lpbe\n"
            "    ion charge 1 conc 0.150 radius 2.0\n"
            "    ion charge -1 conc 0.150 radius 1.8")
    with open(APBS_IN, "w") as f:
        f.write(apbs_input)

    print("Running APBS:", apbs)
    result = subprocess.run([apbs, os.path.basename(APBS_IN)], cwd=APBS_DIR, capture_output=True, text=True)
    if result.returncode != 0 or not os.path.isfile(POTENTIAL_DX):
        raise RuntimeError("APBS failed:\n" + result.stdout[-2000:] + result.stderr[-2000:])


# === Calculate the electrostatic potential (only if not done before) ===
if not (os.path.isfile(PQR) and os.path.isfile(POTENTIAL_DX)):
    calculate_potential()

# === Start from an empty session and load the results ===
cmd.reinitialize()
cmd.load(PQR, "tau")                    # model with charges and radii
cmd.load(POTENTIAL_DX, "apbs_map")      # electrostatic potential grid

# === Colour the surface by potential: red (-5) - white (0) - blue (+5 kT/e) ===
cmd.ramp_new("apbs_ramp", "apbs_map", [-5, 0, 5], ["red", "white", "blue"])
cmd.set("surface_color", "apbs_ramp", "tau")
# Sample the potential just above the surface, as PyMOL's APBS plugin does
cmd.set("surface_ramp_above_mode", 1, "tau")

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
cmd.disable("apbs_map")   # the grid itself is not shown
cmd.disable("apbs_ramp")  # hide the colour-scale bar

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
