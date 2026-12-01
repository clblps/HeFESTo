# HeFESTo workshop files

One command downloads everything for the workshop into a folder named `HeFESTo` in your home folder: the code (`SRC`), the parameter sets (`PAR`), the benchmark (`BENCHMARK`), these workshop files (`WORKSHOP`), the plotting script (`PLOTTING`) and the tool for bulk compositions (`BULK`).

```
cd ~
git clone https://github.com/clblps/HeFESTo.git HeFESTo
```

This command is step 4 of `INSTALL/Install-Mac.md` and step 5 of `INSTALL/Install-Windows.md`. Follow the guide for your computer from its first step: the compiler has to be installed before the code can be built.

Then, in this folder, in the order you will need them:

1. Notes.md. The structure of the control file (the input) and of the main output files. Read this before changing a calculation.
2. Control files. Ready-made input for depleted mantle (hart04_ferric_dmm.txt), basalt (hart04_ferric_bas.txt) and harzburgite (hart04_ferric_htz.txt). setup_runs.sh copies them, with the benchmark input from BENCHMARK/, into a runs folder with one folder per calculation.
To plot a run, see `PLOTTING/`. To make the input for a composition of your own from weight percent oxides, see `BULK/`.
