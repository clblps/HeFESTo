#!/usr/bin/env python3
"""
hefesto_plotting.py: plot HeFESTo runs.

  python3 hefesto_plotting.py dmm/T1600              the run in the folder dmm/T1600
  python3 hefesto_plotting.py dmm/T1600 bas/T1650    several runs, and a comparison

Each folder must hold the HeFESTo output files fort.56 (physical properties) and fort.66
(phase proportions). Two figures per run open in windows and are also saved in the folder
you are in:

  <name>_phase_stack.png   phase proportions against depth, with the S-wave velocity
  <name>_rho_Vs_Vp.png     P-wave velocity, S-wave velocity and density against depth

<name> is made of the last two folder names of the run: dmm_T1600 for dmm/T1600. With
more than one run, a third figure draws them together, one colour per run:

  <name>_vs_<name>_rho_Vs_Vp.png

Close the windows to finish. Where no window can be opened (Ubuntu under Multipass, a remote
computer), the figures are saved all the same. Needs numpy and matplotlib.
"""
import os
import sys
import numpy as np
import matplotlib
import matplotlib.pyplot as plt

# Stacking order from the bottom of the figure, and one colour per mineral family.
ORDER = ["qtz", "coes", "st", "apbo", "ol", "wa", "ri", "mw", "pv", "ppv", "il", "gt", "cf",
         "cpv", "opx", "c2c", "cpx", "plg", "sp", "ky", "neph", "nal", "fea", "feg", "fee",
         "wo", "pwo"]
COLOR = {"qtz": "dimgray", "coes": "dimgray", "st": "dimgray", "apbo": "dimgray",
         "plg": "silver", "wo": "silver", "pwo": "silver", "neph": "silver",
         "ky": "mediumpurple", "nal": "mediumpurple",
         "opx": "steelblue", "c2c": "steelblue", "cpx": "steelblue",
         "ol": "forestgreen", "wa": "forestgreen", "ri": "forestgreen", "il": "darkgreen",
         "sp": "saddlebrown", "gt": "firebrick", "mw": "magenta",
         "pv": "khaki", "ppv": "goldenrod", "cf": "wheat", "cpv": "tan",
         "fea": "sienna", "feg": "sienna", "fee": "sienna"}
DARK = {"dimgray", "mediumpurple", "steelblue", "forestgreen", "darkgreen", "saddlebrown",
        "firebrick", "sienna"}

plt.rcParams.update({"font.size": 13, "axes.labelsize": 14, "axes.linewidth": 1.2,
                     "lines.linewidth": 2.5, "xtick.direction": "in", "ytick.direction": "in",
                     "xtick.top": True, "ytick.right": True, "xtick.major.size": 6,
                     "ytick.major.size": 6, "savefig.dpi": 300})


def is_number(text):
    try:
        float(text)
        return True
    except ValueError:
        return False


def read_fort56(path):
    """Depth (km), density (g/cm^3), VS and VP (km/s): columns 2, 4, 6 and 7."""
    rows = [line.split() for line in open(path)]
    rows = [r for r in rows if len(r) >= 7 and all(is_number(x) for x in r[:7])]
    data = np.array([[float(x) for x in r[:7]] for r in rows])
    return {"depth": data[:, 1], "rho": data[:, 3], "VS": data[:, 5], "VP": data[:, 6]}


def read_fort66(path):
    """Depth (km) and the proportion of each phase; the first line names the columns."""
    lines = [line.split() for line in open(path) if line.strip()]
    names = lines[0]
    data = np.array([[float(x) for x in r[:len(names)]] for r in lines[1:]])
    depth = data[:, 1]
    phases = {n: data[:, i] for i, n in enumerate(names) if i > 2}
    return depth, phases


def plot_phases(depth, phases, prop, title, out):
    fig, ax = plt.subplots(figsize=(11, 5.5))
    order = [p for p in ORDER if p in phases] + [p for p in phases if p not in ORDER]
    bottom = np.zeros_like(depth)
    for p in order:
        x = phases[p]
        top = bottom + x
        colour = COLOR.get(p, "lightgray")
        ax.fill_between(depth, bottom, top, color=colour, ec="black", lw=0.5)
        if x.max() > 0.04:                 # name the phase where its band is thick
            centre = np.clip(np.sum(x**2 * depth) / np.sum(x**2),
                             0.04 * depth.max(), 0.96 * depth.max())
            if np.interp(centre, depth, x) > 0.04:      # only if the name fits in the band
                ax.text(centre, np.interp(centre, depth, 0.5 * (bottom + top)), p,
                        ha="center", va="center", fontsize=11, fontweight="bold",
                        color="white" if colour in DARK else "black")
        bottom = top
    ax.set_xlim(depth.min(), depth.max())
    ax.set_ylim(0, 1)
    ax.set_xlabel("Depth (km)")
    ax.set_ylabel("Phase proportion (atomic)")
    ax.set_title(title, loc="left", fontsize=14)
    ax.tick_params(right=False)
    ax2 = ax.twinx()                       # S-wave velocity on the right-hand axis
    ax2.plot(prop["depth"], prop["VS"], color="black")
    ax2.set_ylabel("$V_S$ (km/s)")
    fig.tight_layout()
    fig.savefig(out)
    print("saved", out)


def plot_properties(prop, title, out):
    fig, axes = plt.subplots(3, 1, figsize=(11, 10), sharex=True)
    for ax, key, label, colour in zip(axes, ("VP", "VS", "rho"),
                                      ("$V_P$ (km/s)", "$V_S$ (km/s)", "Density (g/cm$^3$)"),
                                      ("royalblue", "firebrick", "black")):
        ax.plot(prop["depth"], prop[key], color=colour)
        ax.set_ylabel(label)
    axes[0].set_title(title, loc="left", fontsize=14)
    axes[-1].set_xlabel("Depth (km)")
    axes[-1].set_xlim(prop["depth"].min(), prop["depth"].max())
    fig.tight_layout()
    fig.savefig(out)
    print("saved", out)


def plot_comparison(runs, out):
    """The runs drawn together, one colour per run. runs is a list of (title, prop)."""
    colours = ["black", "firebrick", "royalblue", "forestgreen", "darkorange", "mediumpurple"]
    fig, axes = plt.subplots(3, 1, figsize=(11, 10), sharex=True)
    for ax, key, label in zip(axes, ("VP", "VS", "rho"),
                              ("$V_P$ (km/s)", "$V_S$ (km/s)", "Density (g/cm$^3$)")):
        for i, (title, prop) in enumerate(runs):
            ax.plot(prop["depth"], prop[key], color=colours[i % len(colours)], label=title)
        ax.set_ylabel(label)
    axes[0].legend(frameon=False)
    axes[-1].set_xlabel("Depth (km)")
    axes[-1].set_xlim(min(p["depth"].min() for _, p in runs),
                      max(p["depth"].max() for _, p in runs))
    fig.tight_layout()
    fig.savefig(out)
    print("saved", out)


if __name__ == "__main__":
    folders = sys.argv[1:]
    if not folders:
        print(__doc__)
        sys.exit(1)
    runs = []
    for folder in folders:
        for f in ("fort.56", "fort.66"):
            if not os.path.exists(os.path.join(folder, f)):
                sys.exit(f"{os.path.join(folder, f)} not found: run HeFESTo in that folder first")
        parts = os.path.abspath(folder).split(os.sep)[-2:]
        name, title = "_".join(parts), "/".join(parts)
        prop = read_fort56(os.path.join(folder, "fort.56"))
        depth, phases = read_fort66(os.path.join(folder, "fort.66"))
        plot_phases(depth, phases, prop, title, name + "_phase_stack.png")
        plot_properties(prop, title, name + "_rho_Vs_Vp.png")
        runs.append((title, prop))
    if len(runs) > 1:
        plot_comparison(runs, "_vs_".join(t.replace("/", "_") for t, _ in runs) + "_rho_Vs_Vp.png")
    no_window = getattr(matplotlib.rcsetup, "non_interactive_bk",
                        ["agg", "cairo", "pdf", "pgf", "ps", "svg", "template"])
    if plt.get_backend().lower() in [b.lower() for b in no_window]:
        print("No window can be opened here; the figures are in the files listed above.")
    else:
        print("The figures are also in the files listed above. Close the windows to finish.")
        plt.show()
