# Installing HeFESTo on a Mac

CLB – October 1, 2026

These steps are for Macs with an Apple chip (M1 or later): Apple menu › About This Mac shows Chip: Apple M.... For an Intel Mac, see the end of this page. Open Terminal (press Cmd+Space, type Terminal, press Enter). Type or paste each grey box exactly as shown, pressing Enter after each line. Nothing needs to be downloaded in a web browser: the commands put every file where HeFESTo expects it.


## Part 1. Install the tools

1. Install Apple's command-line tools, the part of Xcode that compiling needs; the full Xcode app is not required. A window opens; click Install. If Terminal says they are already installed, go on to step 2.

```
xcode-select --install
```

2. Install Homebrew. Enter your Mac password when asked; nothing appears on screen while you type it.

```
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

When it ends with "Next steps", copy the commands listed there into Terminal and press Enter. Then close Terminal and open it again.

3. Install the Fortran compiler and NLopt. The linear-algebra libraries are already part of macOS.

```
brew install gcc nlopt
```


## Part 2. Install HeFESTo

4. Download HeFESTo. One command puts everything you need into a folder named `HeFESTo` in your home folder: the code (`SRC`), the parameter sets (`PAR`), the benchmark (`BENCHMARK`), the workshop input files (`WORKSHOP`), the plotting script (`PLOTTING`) and the tool for bulk compositions (`BULK`).

```
cd ~
git clone https://github.com/stixrude/HeFESToRepository.git HeFESTo
```

5. Compile.

```
cd ~/HeFESTo/SRC
make
```

Thousands of warnings scroll past; ignore them.

6. Make the folder where calculations are run.

```
bash ~/HeFESTo/WORKSHOP/setup_runs.sh
sed -i.bak "13s|.*|$HOME/HeFESTo/PAR/inv010123|" ~/HeFESTo/RUNS/*/T*/control
```

The first line makes a folder called `RUNS` inside `HeFESTo`. It holds one folder for each calculation, named for its composition and temperature (`dmm/T1600` is depleted mantle at 1600 K), with an input file called `control` in each. The `sed` line writes the location of the parameter files into every input file.

7. Run the test calculation.

```
cd ~/HeFESTo/RUNS/dmm/T1600
~/HeFESTo/SRC/main > screen.txt
tail -n 3 fort.56
```

The last word on each of the three lines printed should be `pv`, `ppv`, `ppv`. If so, HeFESTo is installed; Notes.md in the WORKSHOP folder of the code, and HeFESTo Exercises in the workshop folder, explain what to do next. To open this folder in Finder, type `open .` in Terminal.


## Intel Macs

Homebrew stopped installing on Intel Macs in September 2026. Instead, run Ubuntu inside the Mac with Multipass (needs macOS 14 or later and an administrator account):

Download and install Multipass from canonical.com/multipass/install. Then, in Terminal, create and enter an Ubuntu machine:

```
multipass launch --name hefesto
multipass shell hefesto
```

The line now starts with `ubuntu@hefesto:~$`. Follow steps 4 to 8 of Install-Windows.md. To leave Ubuntu, type `exit`; to return later, type `multipass shell hefesto`.


## If something goes wrong

- `Insufficient permissions to install Homebrew` or `Homebrew cannot be installed because...`: your account is not an administrator, or the university blocks Homebrew. Common on university-managed Macs; ask IT.

- `Homebrew on macOS is only supported on Apple Silicon processors!`: this is an Intel Mac. See Intel Macs above.

- `command not found: brew` or `gfortran: No such file or directory`: Terminal cannot find Homebrew. Type the line below, then close Terminal, open it again, and continue.

```
echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
```

- `library 'nlopt' not found`: step 3 did not finish. Run it again.

- `library 'System' not found` or `xcrun: error`: Apple's command-line tools are missing or out of date. Repeat step 1, then step 5.

- Other errors in step 5, often mentioning `conda` or `/usr/local`: an active conda environment, or an old gfortran from hpc.sourceforge.net, is being used in place of Homebrew's. Type the lines below (`command not found: conda` is fine). The second line should print `/opt/homebrew/bin/gfortran`; if it does not, ask for help.

```
conda deactivate
which gfortran
cd ~/HeFESTo/SRC
make clean
make
```

- `Fortran runtime error: End of file`: the `sed` line of step 6 was not typed, or the `HeFESTo` folder was moved deeper into other folders (HeFESTo cannot read long folder paths, so keep it in your home folder as step 4 does). Repeat step 6, then step 7.

- `No such file or directory` for `setup_runs.sh`: your copy of the code is older than the workshop files. Type the lines below, then repeat step 6.

```
cd ~/HeFESTo
git pull
cd SRC
make
```

- `no matches found` or `permission denied` after a line with quote marks: the quotes were turned into curly ones, usually by email. Copy the line from this document instead.
