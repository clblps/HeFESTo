#!/usr/bin/env python3
"""
bulk.py: convert a bulk composition in weight percent oxides to the molar amounts that
the HeFESTo control file takes.

  python3 bulk.py hart04dmm_oxides.txt        (cations counted per 12 oxygens)
  python3 bulk.py hart04dmm_oxides.txt 24     (cations counted per 24 oxygens)

The composition file has a title line, then one line per oxide: a label and the weight
percent of the oxide. The labels and the oxides they stand for are

  Si SiO2    Mg MgO     Fe FeO     Ca CaO     Al Al2O3   Na Na2O   F3 Fe2O3
  Cr Cr2O3   K  K2O     P  P2O5    Mn MnO     Ni NiO     Ti TiO2

HeFESTo carries Si, Mg, Fe, Ca, Al, Na and Cr. The others are added to them:
TiO2 and P2O5 to SiO2, MnO and NiO to FeO, K2O to Na2O.

Ferric iron must be given as weight percent Fe2O3 (label F3). If your source gives
total iron as FeO* and y = Fe3+/(total Fe), then FeO = (1 - y) FeO* and
Fe2O3 = 1.111335 y FeO*.

Molar amounts are per cation (AlO1.5, not Al2O3). Needs nothing beyond Python itself.
"""
import sys

LABEL  = ["Si", "Mg", "Fe", "Ca", "Al", "Na", "F3", "Cr", "K", "P", "Mn", "Ni", "Ti"]
# molar mass of the oxide, cations in the oxide, atoms in the oxide
MASS   = [60.084, 40.304, 71.846, 56.079, 101.961, 61.979, 159.690, 151.990,
          94.196, 141.945, 70.937, 74.709, 79.899]
NCAT   = [1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 1, 1, 1]
NATOM  = [3, 2, 2, 2, 5, 3, 5, 5, 3, 7, 2, 2, 3]
KEPT   = 8                                              # Si Mg Fe Ca Al Na F3 Cr
ADD_TO = {"Ti": "Si", "P": "Si", "Mn": "Fe", "Ni": "Fe", "K": "Na"}

def read_composition(path):
    wt = dict.fromkeys(LABEL, 0.0)
    with open(path) as f:
        title = f.readline().strip()
        for line in f:
            part = line.split()
            if len(part) < 2:
                continue
            if part[0] not in wt:
                print(f"Component {part[0]} is unknown and is left out", file=sys.stderr)
                continue
            wt[part[0]] = float(part[1])
    return title, wt

def convert(wt, oxygens=12.0):
    # moles of each oxide per cation
    mol = {l: n * wt[l] / m for l, m, n in zip(LABEL, MASS, NCAT)}
    for minor, major in ADD_TO.items():
        mol[major] += mol[minor]
        mol[minor] = 0.0
    kept = LABEL[:KEPT]
    total = sum(mol.values())
    oxy_per_cation = {l: (a - n) / n for l, n, a in zip(LABEL, NCAT, NATOM)}
    total_oxygen = sum(oxy_per_cation[l] * mol[l] for l in LABEL)
    x = {l: 10.0 * mol[l] / total for l in kept}        # molar amounts, sum of cations = 10
    oxygen = sum(x[l] * oxy_per_cation[l] for l in kept)
    cations = {l: oxygens * mol[l] / total_oxygen for l in kept}
    conventional = {l: mol[l] / n for l, n in zip(LABEL, NCAT)}
    mass = {l: m * conventional[l] for l, m in zip(LABEL, MASS) if l in kept}
    weight = {l: 100.0 * mass[l] / sum(mass.values()) for l in kept}
    return x, oxygen, cations, weight

def line(label, value, twice=True):
    return f"{label:>2}      {value:12.5f}" + (f"{value:12.5f}{0:5d}" if twice else "")

if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        print(__doc__); sys.exit(1)
    oxygens = float(sys.argv[2]) if len(sys.argv) == 3 else 12.0
    title, wt = read_composition(sys.argv[1])
    x, oxygen, cations, weight = convert(wt, oxygens)
    print(title)
    print("\nFor the HeFESTo control file (iron as total Fe):")
    for l in x:
        if l == "F3":
            continue
        print(line(l, x[l] + x["F3"] if l == "Fe" else x[l]))
    print(line("O", oxygen))
    print("\nThe same with Fe2+ (Fe) and Fe3+ (F3) separate:")
    for l in x:
        print(line(l, x[l]))
    print(line("O", oxygen))
    print(f"\nCations per {oxygens:g} oxygens:")
    for l in x:
        print(line(l, cations[l], twice=False))
    print("\nWeight percent of the oxides after the minor ones are added to the major ones:")
    for l in x:
        print(line(l, weight[l], twice=False))
