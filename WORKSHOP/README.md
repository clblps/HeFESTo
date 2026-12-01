# HeFESTo workshop files

Code and parameter sets: https://github.com/stixrude/HeFESToRepository (the code is in `SRC/`, the parameter sets in `PAR/`)

Install HeFESTo first, with the guides in `INSTALL/`. Then, in this folder, in the order you will need them:

1. Notes.md. The structure of the control file (the input) and of the main output files. Read this before changing a calculation.
2. Control files. Ready-made input for depleted mantle (hart04_ferric_dmm.txt), basalt (hart04_ferric_bas.txt) and harzburgite (hart04_ferric_htz.txt). setup_runs.sh copies them, with the benchmark input from BENCHMARK/, into a runs folder with one folder per calculation.
3. hefesto_plotting.py and Plotting.md. How to plot phase proportions and physical properties, and to set up new calculations.

To make the input for a composition of your own from weight percent oxides, see `BULK/`.
