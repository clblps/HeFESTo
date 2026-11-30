# HeFESTo workshop files

Code and parameter sets: https://github.com/stixrude/HeFESToRepository (the code is in `SRC/`, the parameter sets in `PAR/`)

In this folder, in the order you will need them:

1. Install-Mac.md, Install-Windows.md, Install-Linux.md. Installing HeFESTo, step by step. If you are at home in a terminal, Experienced-users.md is the short version, with the folder layout that the exercises and the plotting script expect.
2. Notes.md. The structure of the control file (the input) and of the main output files. Read this before changing a calculation.
3. Control files. Ready-made input for depleted mantle (hart04_ferric_dmm.txt), basalt (hart04_ferric_bas.txt) and harzburgite (hart04_ferric_htz.txt). setup_runs.sh copies them, with the benchmark input from BENCHMARK/, into a runs folder with one folder per calculation.
4. hefesto_plotting.py and Plotting.md. How to plot phase proportions and physical properties, and to set up new calculations.
5. bulk.py and hart04dmm_oxides.txt. Converts a composition given in weight percent oxides into the molar amounts of the control file: `python3 bulk.py hart04dmm_oxides.txt`. The top of bulk.py explains the input.
