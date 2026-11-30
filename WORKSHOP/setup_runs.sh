#!/bin/bash
# Makes the folder where HeFESTo calculations are run, with one folder per
# calculation, each holding an input file named control, and the plotting script:
#
#   RUNS/hefesto_plotting.py
#   RUNS/dmm/T1600/control   depleted mantle, the benchmark (BENCHMARK/control)
#   RUNS/dmm/T1650/control   depleted mantle, 1650 K
#   RUNS/bas/T1650/control   basalt, 1650 K
#   RUNS/htz/T1650/control   harzburgite, 1650 K
#
# Usage:  bash ~/HeFESTo/WORKSHOP/setup_runs.sh            makes ~/HeFESTo/RUNS
#         bash ~/HeFESTo/WORKSHOP/setup_runs.sh <folder>   makes <folder> instead
#
# Files already there are never overwritten, so it is safe to run again.
# Line 13 of each control file (the parameter folder) still has to be set.

here="$(cd "$(dirname "$0")" && pwd)"
runs="${1:-$HOME/HeFESTo/RUNS}"

put() {   # put <source> <destination>: copy unless the destination exists
    if [ -e "$2" ]; then echo "  kept     $2"; else cp "$1" "$2" && echo "  made     $2"; fi
}

mkdir -p "$runs/dmm/T1600" "$runs/dmm/T1650" "$runs/bas/T1650" "$runs/htz/T1650" || exit 1
put "$here/../BENCHMARK/control"    "$runs/dmm/T1600/control"
put "$here/hart04_ferric_dmm.txt"   "$runs/dmm/T1650/control"
put "$here/hart04_ferric_bas.txt"   "$runs/bas/T1650/control"
put "$here/hart04_ferric_htz.txt"   "$runs/htz/T1650/control"
put "$here/hefesto_plotting.py"     "$runs/hefesto_plotting.py"
