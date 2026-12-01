HeFESTo by L. Stixrude and C. Lithgow-Bertelloni, 2005-

## What is in this repository

| Folder | Contents |
| --- | --- |
| `SRC` | The Fortran source code and its makefile. Typing `make` there builds the executable `main`. |
| `PAR` | The parameter sets, one folder each: `inv010123` (Stixrude & Lithgow-Bertelloni, 2024), `inv010121` (Stixrude & Lithgow-Bertelloni, 2022), `inv310516` (Bao et al., 2022), `inv270914` (Wei et al., 2020) and `inv251010` (Stixrude & Lithgow-Bertelloni, 2011). |
| `BENCHMARK` | A short test calculation, with its input file `control` and the output it should give, for checking a new installation. |
| `INSTALL` | Step-by-step installation guides for Mac, Windows and Linux, and a short version for experienced users. |
| `WORKSHOP` | Notes on the input file and the output files (`Notes.md`); ready-made input files for depleted mantle, basalt and harzburgite; `setup_runs.sh`, which lays out a folder of runs; and `hefesto_plotting.py`, which plots the phase proportions and the physical properties of a run. Start with `WORKSHOP/README.md`. |
| `BULK` | `bulk.py`, which converts a composition in weight percent oxides into the molar amounts the input file takes. |
| `WEBSITE` | The pages of the HeFESTo website: installing and running the code, the theory, the lookup tables, example figures, the parameter sets, the history of the code, and how to cite it. |

To get the code, the parameter sets and everything else in one folder named `HeFESTo`:

```
git clone https://github.com/stixrude/HeFESToRepository.git HeFESTo
cd HeFESTo/SRC
make
```

Calculations are then run in `HeFESTo/RUNS`, which `WORKSHOP/setup_runs.sh` makes. The installation guides in `INSTALL` give every step.

## Citations

If you use HeFESTo results in a publication, please cite the following papers:

(1) Stixrude, L. and C. Lithgow-Bertelloni, Thermodynamics of mantle minerals: 1. Physical properties, Geophysical Journal International, 162, 610-632, 2005.
(2) Stixrude, L. and C. Lithgow-Bertelloni, Thermodynamics of mantle minerals II, Phase equilibria, Geophysical Journal International, 184, 1180-1213, 2011.
(3) Stixrude, L. and C. Lithgow-Bertelloni, Thermodynamics of mantle minerals III, The role of iron, Geophysical Journal International, 237, 1699-1733, 2024.
(4) The citation to the parameter file that you have chosen.

***** WARNING *****  

This version is for testing purposes only, which means we grant the right to download, compile, and run the software, but do not grant the right to redistribute modified versions of the software either in compiled or in source-code form. If you have questions about the software, suggestions for improvements, or would like to ask for additional permissions or data files, please contact the authors:

Lars Stixrude: lstixrude@epss.ucla.edu
Carolina Lithgow-Bertelloni: clb@epss.ucla.edu
