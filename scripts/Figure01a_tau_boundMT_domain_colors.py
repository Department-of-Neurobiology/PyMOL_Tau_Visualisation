"""Full-length tau (hTau441) bound to a microtubule protofilament, shown as
surfaces: tau coloured by domain, alpha-tubulin in plum and beta-tubulin
in light plum on a thistle microtubule (publication view: orange, light orange
and light yellow, as in the published figure).

Requires the PyMOL session private/fll_with_moved_free.pse, which contains the
tau-microtubule model. This model is NOT publicly available, so the session is
not part of the repository and this script only runs where it is present.

How to run, from inside PyMOL:
    File > Run Script...  and choose this file
    or type:  run scripts/Figure01a_tau_boundMT_domain_colors.py

To render without the PyMOL window and measure the run time (set RENDER = True
first), from the repository folder:
    Windows (PowerShell):  Measure-Command { pymol -cq scripts/Figure01a_tau_boundMT_domain_colors.py }
    Linux and macOS:       time pymol -cq scripts/Figure01a_tau_boundMT_domain_colors.py

Input:  private/fll_with_moved_free.pse (not in the repository)
Output: figures/Figure_01a.png (ray-traced, transparent background)
        or figures/Figure_01a_publication_view.png if USE_PUBLICATION_VIEW is True
"""
import os
from pymol import cmd

# === Options ===
# False: alternative view with plum tubulin (default)
# True:  view and original orange tubulin colours of the published figure
#        (Translational Psychiatry 2026, Fig. 2)
USE_PUBLICATION_VIEW = False

# False: only build the scene in PyMOL (fast)
# True:  also ray-trace and save the image (slow: large model, 3000 x 2610 pixels)
RENDER = False

# === Paths and files ===
# Repository folder = parent of the 'scripts' folder
# (PyMOL's 'run' stores the script path in __script__)
SCRIPT_DIR = os.path.dirname(os.path.abspath(globals().get("__script__") or __file__))
REPO = os.path.dirname(SCRIPT_DIR)
SESSION = os.path.join(REPO, "private", "fll_with_moved_free.pse")
OUT_DIR = os.path.join(REPO, "figures")
OUT_PNG = os.path.join(OUT_DIR, "Figure_01a_publication_view.png" if USE_PUBLICATION_VIEW else "Figure_01a.png")

if not os.path.isfile(SESSION):
    raise FileNotFoundError(
        "Session file not found: %s\n"
        "Figure01a needs the tau-microtubule model, which is not publicly available." % SESSION)

# Object names in the session
TAU = "hTau441wt_state_5_from_modified_pdb_version_with_sidechain_SCWRL"  # tau bound to the microtubule
TAU_FREE = TAU + "_2"                                                      # free tau
TAU_COPY = TAU + "_Copy"                                                   # copy of part of the bound tau

# === Load the session (replaces the current PyMOL session) ===
cmd.load(SESSION)

# === Define custom colours (after loading, so the session cannot override them) ===
cmd.set_color("pastel_orange", [218 / 255.0, 118 / 255.0, 53 / 255.0])
cmd.set_color("pastel_orange_light", [219 / 255.0, 153 / 255.0, 90 / 255.0])
cmd.set_color("vanilla", [240 / 255.0, 240 / 255.0, 220 / 255.0])
cmd.set_color("good_green", [70 / 255.0, 124 / 255.0, 41 / 255.0])
cmd.set_color("good_blue", [35 / 255.0, 78 / 255.0, 135 / 255.0])
cmd.set_color("thistle", [239 / 255.0, 203 / 255.0, 237 / 255.0])      # #EFCBED
cmd.set_color("plum", [214 / 255.0, 143 / 255.0, 217 / 255.0])         # #D68FD9
cmd.set_color("light_plum", [226 / 255.0, 174 / 255.0, 227 / 255.0])   # #E2AEE3

# Tubulin colours: (rest of the microtubule, alpha-tubulin, beta-tubulin)
if USE_PUBLICATION_VIEW:
    TUBULIN_COLOURS = ("vanilla", "pastel_orange", "pastel_orange_light")  # original: light yellow, orange, light orange
else:
    TUBULIN_COLOURS = ("thistle", "plum", "light_plum")
BASE_COLOUR, ALPHA_COLOUR, BETA_COLOUR = TUBULIN_COLOURS

# === Representation ===
cmd.hide("everything")
cmd.show("surface", "all")
cmd.color(BASE_COLOUR, "all")
cmd.set("transparency", 0.0)

# === Define tau domains (residue numbers of hTau441) ===
cmd.select("nterm_free", TAU_FREE + " and resi 1-171")
cmd.select("nterm", TAU + " and resi 1-171")
cmd.select("PRR_free", TAU_FREE + " and resi 172-243")
cmd.select("PRR", TAU + " and resi 172-243")
cmd.select("MBR_free", TAU_FREE + " and resi 244-368")
cmd.select("MBR_my", TAU_COPY + " and resi 244-368")
cmd.select("MBR_my_2", TAU + " and resi 244-368")
# R1-R4 (repeats) and 'missing' are selections stored in the session
cmd.select("MBR_full_my", "R1 or R2 or R3 or R4 or MBR_my or missing")
cmd.select("cterm_free", TAU_FREE + " and resi 369-442")
cmd.select("cterm", TAU_COPY + " and resi 369-442")

# === Colour tau by domain ===
# The order matters: the regions overlap slightly, so later colours win.
cmd.color("good_green", "nterm or NTR_free")    # NTR_free is stored in the session
cmd.color("grey70", "PRR or PRR_free")
cmd.color("good_blue", "MBR_free or MBR_my_2")
cmd.color("good_blue", "MBR_full_my or MBR_my")
cmd.color("grey70", "cterm or cterm_free")

# === Colour tubulin ===
# tuba*/tubb* are selections stored in the session
cmd.select("extratub", "6cvn_0003 and chain A")
cmd.color(ALPHA_COLOUR, "extratub or tuba2 or tuba5 or tuba8 or tuba10")                  # alpha-tubulin
cmd.color(BETA_COLOUR, "tubb1 or tubb3 or tubb4 or tubb6 or tubb9 or tubb11 or tubb12")     # beta-tubulin
cmd.deselect()

# === Set view ===
# Publication view: the camera used for Fig. 2 in Bakota et al. (2026),
# Translational Psychiatry, https://doi.org/10.1038/s41398-026-03947-1
PUBLICATION_VIEW = (
    -0.024420783,    0.426329374,   -0.904238939,
     0.021778747,    0.904518962,    0.425874412,
     0.999462605,   -0.009292882,   -0.031373940,
    -0.000890374,   -0.001219359, -737.600585938,
   342.489837646,  449.322814941,  244.551788330,
   199.115951538, 1275.964965820,  -49.999996185)

# Alternative view (default), different from the published figure
ALTERNATIVE_VIEW = (
     0.088001586,    0.103804752,   -0.990697801,
    -0.033312421,    0.994304478,    0.101224907,
     0.995560408,    0.024094922,    0.090957999,
    -0.000890374,   -0.001219359, -794.933776855,
   342.489837646,  449.322814941,  244.551788330,
   256.449188232, 1333.298339844,  -49.999996185)

cmd.set_view(PUBLICATION_VIEW if USE_PUBLICATION_VIEW else ALTERNATIVE_VIEW)

# === Render and save ===
cmd.bg_color("white")
cmd.set("ray_opaque_background", 0)  # transparent background in the PNG
cmd.set("ray_trace_fog", 1)
cmd.set("ambient", 0.3)
cmd.set("spec_count", 3)
if RENDER:
    os.makedirs(OUT_DIR, exist_ok=True)
    cmd.ray(3000, 2610)
    cmd.png(OUT_PNG, dpi=300)
    print("Saved image to", OUT_PNG)
else:
    print("Scene ready. Set RENDER = True to ray-trace and save the image.")
