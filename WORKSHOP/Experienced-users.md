# HeFESTo for experienced users

CLB – October 1, 2026

For workshop participants who are at home in a terminal: the installation in brief, and what HeFESTo needs to find where, so that you can organize your files as you like. Install-Mac.md, Install-Windows.md and Install-Linux.md cover the same ground in more detail, including setting up Windows and what to do when something goes wrong.


## Install

HeFESTo needs gfortran, make, git, NLopt, and LAPACK and BLAS. On a Mac, Apple's Accelerate framework supplies LAPACK and BLAS.

Mac with an Apple chip, after installing Homebrew from brew.sh:

```
xcode-select --install
brew install gcc nlopt
```

Ubuntu, Debian, or Ubuntu under Windows (WSL, Part 1 of Install-Windows.md):

```
sudo apt install -y build-essential gfortran git libnlopt-dev liblapack-dev libblas-dev
```

Homebrew no longer installs on Intel Macs; run Ubuntu under Multipass, as in Install-Mac.md, and use the Ubuntu line.

Then, on any system:

```
cd ~
git clone https://github.com/stixrude/HeFESToRepository.git HeFESTo
cd HeFESTo/SRC
make
```

The makefile recognizes macOS or Linux by itself. To update later, type `git pull` in `HeFESTo` and `make` in `HeFESTo/SRC`; type `make clean` first if you have changed compiler.

On a cluster without administrator rights, load gfortran and cmake modules and, if NLopt is not installed, build it in your home folder:

```
git clone https://github.com/stevengj/nlopt.git
cd nlopt; mkdir build; cd build
cmake .. -DCMAKE_INSTALL_PREFIX=$HOME/local -DCMAKE_INSTALL_LIBDIR=lib -DNLOPT_PYTHON=OFF -DNLOPT_SWIG=OFF -DNLOPT_OCTAVE=OFF -DNLOPT_MATLAB=OFF -DNLOPT_GUILE=OFF
make install
```

Then compile HeFESTo with the library location on the `make` line. If `-llapack -lblas` are not found, use your cluster's library instead, for example `-lopenblas`.

```
make LIBS="-L$HOME/local/lib -Wl,-rpath,$HOME/local/lib -lnlopt -llapack -lblas -lm"
```


## What HeFESTo needs to find where

Only three things are fixed. Everything else can go wherever suits you.

- HeFESTo reads its input from a file called `control` in the folder it is started from, and writes its output there: about fifteen `fort.*` files that overwrite those of the previous run. Every calculation therefore needs its own folder, and none should run inside `HeFESTo`.

- Line 13 of `control` (in general line 4+c+1, with c the number of components on line 2) gives the parameter folder as a full path, such as `/Users/<username>/HeFESTo/PAR/inv010123` or `/home/<username>/HeFESTo/PAR/inv010123`. HeFESTo does not expand `~` or `$HOME`, and it adds `/PHASE/` and a file name to the path inside an 80-character field, so keep the path short. A path that is too long ends in `Fortran runtime error: End of file`.

- `hefesto_plotting.py` is run from the folder that holds `<composition>/T<temperature>`. Given `dmm 1650`, it reads `dmm/T1650/fort.66` and `fort.56` below the current folder, and writes its two PNG files into the current folder.

Your home folder is `/Users/<username>` on a Mac, `/home/<username>` on Linux and WSL, and `/home/ubuntu` under Multipass; `~` and `$HOME` stand for it, and `whoami` prints `<username>`. Under WSL, `<username>` is the name you chose when Ubuntu first started, not your Windows name; `explorer.exe .` opens the current folder in Windows, and the Windows C: drive is `/mnt/c`. Keep HeFESTo work in the Ubuntu home folder rather than under `/mnt/c`, which is slow and makes paths long.


## Set up the runs folder

The code carries the workshop control files and the plotting script in its `WORKSHOP` folder. One command lays them out, and the `sed` line writes your parameter folder into every control file:

```
bash ~/HeFESTo/WORKSHOP/setup_runs.sh
sed -i.bak "13s|.*|$HOME/HeFESTo/PAR/inv010123|" ~/HeFESTo/RUNS/*/T*/control
```

To put the runs elsewhere, give the folder to the script (`bash .../setup_runs.sh ~/Research/hefesto_runs`) and to the `sed` line. If the parameters live elsewhere, put their path in the `sed` line. The script never overwrites a file, so it is safe to run again. It makes:

```
~/HeFESTo/RUNS
├── hefesto_plotting.py
├── dmm/
│   ├── T1600/control     the benchmark; the test calculation of the guides
│   └── T1650/control
├── bas/
│   └── T1650/control
└── htz/
    └── T1650/control
```


## Run a calculation

```
cd ~/HeFESTo/RUNS/dmm/T1650
~/HeFESTo/SRC/main > screen.txt
```

`screen.txt` keeps what HeFESTo prints; `fort.56` holds the physical properties and `fort.66` the phase proportions. Line 1 of `control` sets the conditions: `0,140,1400,1650,0,0,0,...` is 0 to 140 GPa in 1400 intervals at 1650 K. Lines 4 to 11 hold the composition. Notes.md gives every field.

For a new calculation, copy a folder under a new name and edit its `control`: `cp -r dmm/T1650 dmm/T1800`, then change 1650 on line 1. The copy keeps the correct line 13. Record, with every result, the parameter set and the code version that `git -C ~/HeFESTo log -1 --format=%h` prints.


## Plot

```
cd ~/HeFESTo/RUNS
python3 hefesto_plotting.py dmm 1650
```

This writes `dmm_1650_phase_stack.png` and `dmm_1650_rho_Vs_Vp.png` in `~/HeFESTo/RUNS`. Folder names must match what you type, capitals included: Linux treats `dmm` and `DMM` as different folders. The composition also sets the stacking order of the phases: `bas` gives the basalt order, anything else the pyrolite order.

The script needs numpy, pandas and matplotlib.

Ubuntu and WSL:

```
sudo apt install -y python3-numpy python3-pandas python3-matplotlib
```

Mac (then run the script with `~/plotenv/bin/python` in place of `python3`):

```
python3 -m venv ~/plotenv
~/plotenv/bin/pip install numpy pandas matplotlib
```

A conda environment with the three packages works as well.


## If something goes wrong

- `Fortran runtime error: End of file`: line 13 of `control` is wrong or too long.

- `cannot find -lnlopt` (Linux) or `library 'nlopt' not found` (Mac): NLopt is missing, or is not in `/opt/homebrew/lib` (Mac) or the system library path (Linux). Install it, or give its location with `make LIBS=...` as for a cluster above.

- `ld: library 'System' not found`: Apple's command-line tools are missing or out of date; type `xcode-select --install`.

- Mac compile errors mentioning `conda` or `/usr/local/bin/gfortran`: another compiler is in the way. Type `conda deactivate`, check that `which gfortran` prints `/opt/homebrew/bin/gfortran`, then `make clean` and `make`.

- `main: No such file or directory`: HeFESTo was not compiled. Type `make` in `~/HeFESTo/SRC` and read the first error.

- `setup_runs.sh: No such file or directory`: your copy of the code predates the workshop files; `git pull` in `HeFESTo`.

- `No such file or directory: 'dmm/T1650/fort.66'` from the plotting script: run it from the folder that holds `dmm`, and check the folder names and their capitals.
