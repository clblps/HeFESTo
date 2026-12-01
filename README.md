HeFESTo by L. Stixrude and C. Lithgow-Bertelloni, 2005-

## Documentation

The HeFESTo website holds the instructions: https://clblps.github.io/HeFESTo/

- Install, on a Mac, on Windows and on Linux: https://clblps.github.io/HeFESTo/install.html
- Run a calculation; the input file and the output files: https://clblps.github.io/HeFESTo/run.html
- Plot a run: https://clblps.github.io/HeFESTo/plotting.html
- Input for your own bulk composition: https://clblps.github.io/HeFESTo/compositions.html
- Parameter sets and what to cite for each: https://clblps.github.io/HeFESTo/parameter-sets.html
- Lookup tables: https://clblps.github.io/HeFESTo/tables.html
- For a workshop, the pages in order: https://clblps.github.io/HeFESTo/workshop.html

## What is in this repository

| Folder | Contents |
| --- | --- |
| `SRC` | The Fortran source code and its makefile. Typing `make` there builds the executable `main`. |
| `PAR` | The parameter sets, one folder each: `inv010123` (Stixrude & Lithgow-Bertelloni, 2024), `inv010121` (Stixrude & Lithgow-Bertelloni, 2022), `inv310516` (Bao et al., 2022), `inv270914` (Wei et al., 2020) and `inv251010` (Stixrude & Lithgow-Bertelloni, 2011). |
| `BENCHMARK` | A short test calculation, with its input file `control` and the output it should give, for checking a new installation. |
| `CONTROLS` | Ready-made input files for depleted MORB mantle, basalt and harzburgite, and `setup_runs.sh`, which lays out a folder of runs. |
| `PLOTTING` | `hefesto_plotting.py`, which plots the phase proportions and the physical properties of a run. |
| `BULK` | `bulk.py`, which converts a composition in weight percent oxides into the molar amounts the input file takes. |

To get everything in one folder named `HeFESTo` and build the code:

```
git clone https://github.com/clblps/HeFESTo.git HeFESTo
cd HeFESTo/SRC
make
```

The compiler and the libraries have to be installed first; the Install page gives every step. Calculations are then run in `HeFESTo/RUNS`, which `CONTROLS/setup_runs.sh` makes.

## Citations

If you use HeFESTo results in a publication, please cite the following papers:

(1) Stixrude, L. and C. Lithgow-Bertelloni, Thermodynamics of mantle minerals: 1. Physical properties, Geophysical Journal International, 162, 610-632, 2005.
(2) Stixrude, L. and C. Lithgow-Bertelloni, Thermodynamics of mantle minerals II, Phase equilibria, Geophysical Journal International, 184, 1180-1213, 2011.
(3) Stixrude, L. and C. Lithgow-Bertelloni, Thermal expansivity, heat capacity, and bulk modulus of the mantle, Geophysical Journal International, 228, 1119-1149, 2022.
(4) Stixrude, L. and C. Lithgow-Bertelloni, Thermodynamics of mantle minerals III, The role of iron, Geophysical Journal International, 237, 1699-1733, 2024.
(5) The citation to the parameter file that you have chosen.

***** WARNING *****  

This version is for testing purposes only, which means we grant the right to download, compile, and run the software, but do not grant the right to redistribute modified versions of the software either in compiled or in source-code form. If you have questions about the software, suggestions for improvements, or would like to ask for additional permissions or data files, please contact the authors:

Lars Stixrude: lstixrude@epss.ucla.edu
Carolina Lithgow-Bertelloni: clb@epss.ucla.edu
