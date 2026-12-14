---
title: "Install"
description: "Installing HeFESTo on a Mac, on Windows and on Linux"
---

HeFESTo is Fortran and is compiled on your own computer. You need `gfortran`, `make`,
`git`, NLopt, and LAPACK and BLAS; on a Mac, Apple's Accelerate framework supplies LAPACK
and BLAS. The makefile recognizes macOS or Linux by itself: nothing is edited before typing
`make`.

Every route below ends with the same layout:

```
~/HeFESTo/SRC/            the code; the executable is main
~/HeFESTo/PAR/inv010123/  the parameter set
```

[Run](/run) then sets up a folder of calculations and runs the first one.

Choose your system:

<Tabs>
<Tab title="Mac">
## Mac with an Apple chip

Apple menu, About This Mac, shows "Chip: Apple M…". For an Intel Mac see
[Intel Macs](#intel-macs). Open Terminal (Cmd+Space, type Terminal, Enter) and type or
paste each box exactly as shown, pressing Enter after each line.

<Steps>
  <Step title="Install Apple's command-line tools">
    The part of Xcode that compiling needs; the full Xcode app is not required. A window
    opens; click Install. If Terminal says they are already installed, go on.

    ```bash
    xcode-select --install
    ```
  </Step>
  <Step title="Install Homebrew">
    Enter your Mac password when asked; nothing appears on screen while you type it.

    ```bash
    /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    ```

    When it ends with "Next steps", copy the commands listed there into Terminal and press
    Enter. Then close Terminal and open it again.
  </Step>
  <Step title="Install the Fortran compiler and NLopt">
    The linear-algebra libraries are already part of macOS.

    ```bash
    brew install gcc nlopt
    ```
  </Step>
  <Step title="Download HeFESTo">
    One command puts everything you need into a folder named `HeFESTo` in your home folder:
    the code (`SRC`), the parameter sets (`PAR`), the benchmark (`BENCHMARK`), ready-made
    input files (`CONTROLS`), the plotting script (`PLOTTING`) and the tool for bulk
    compositions (`BULK`).

    ```bash
    cd ~
    git clone https://github.com/stixrude/HeFESTo.git HeFESTo
    ```
  </Step>
  <Step title="Compile">
    ```bash
    cd ~/HeFESTo/SRC
    make
    ```

    Thousands of warnings scroll past; ignore them. The last line should not contain
    `Error`. HeFESTo is then installed: go on to [Run](/run).
  </Step>
</Steps>

### Intel Macs

Homebrew stopped installing on Intel Macs in September 2026. Instead, run Ubuntu inside the
Mac with Multipass (needs macOS 14 or later and an administrator account). Download and
install Multipass from [canonical.com/multipass/install](https://canonical.com/multipass/install).
Then, in Terminal, create and enter an Ubuntu machine:

```bash
multipass launch --name hefesto
multipass shell hefesto
```

The line now starts with `ubuntu@hefesto:~$`. Follow steps 4 to 6 of the
[Windows](#windows) instructions. To leave Ubuntu, type `exit`; to return later, type
`multipass shell hefesto`.

### If something goes wrong on a Mac

<AccordionGroup>
  <Accordion title="Insufficient permissions to install Homebrew, or Homebrew cannot be installed because…">
    Your account is not an administrator, or the university blocks Homebrew. Common on
    university-managed Macs; ask IT.
  </Accordion>
  <Accordion title="Homebrew on macOS is only supported on Apple Silicon processors!">
    This is an Intel Mac. See [Intel Macs](#intel-macs).
  </Accordion>
  <Accordion title="command not found: brew, or gfortran: No such file or directory">
    Terminal cannot find Homebrew. Type the line below, then close Terminal, open it again,
    and continue.

    ```bash
    echo 'eval "$(/opt/homebrew/bin/brew shellenv)"' >> ~/.zprofile
    ```
  </Accordion>
  <Accordion title="library 'nlopt' not found">
    Step 3 did not finish. Run it again.
  </Accordion>
  <Accordion title="library 'System' not found, or xcrun: error">
    Apple's command-line tools are missing or out of date. Repeat step 1, then step 5.
  </Accordion>
  <Accordion title="Other errors in step 5, often mentioning conda or /usr/local">
    An active conda environment, or an old gfortran from hpc.sourceforge.net, is being used
    in place of Homebrew's. Type the lines below (`command not found: conda` is fine). The
    second line should print `/opt/homebrew/bin/gfortran`; if it does not, ask for help.

    ```bash
    conda deactivate
    which gfortran
    cd ~/HeFESTo/SRC
    make clean
    make
    ```
  </Accordion>
</AccordionGroup>
</Tab>
<Tab title="Windows">
## Windows

HeFESTo runs inside the Windows Subsystem for Linux (WSL), a Linux system built into
Windows. Commands go in two kinds of window: PowerShell (lines start with `PS C:\...>`)
and Ubuntu (lines start with `yourname@...:~$`). Type or paste each box exactly as shown,
pressing Enter after each line.

### Part 1. Install the Linux subsystem (steps 1 to 3)

You need Windows 11, or Windows 10 version 2004 or later.

### Part 2. Install HeFESTo (steps 4 to 6)

From step 4 on, everything is typed in the Ubuntu window. To paste, right-click in the
window. If Windows warns that you are pasting several lines, choose Paste anyway. Nothing
needs to be downloaded in a web browser: the commands put every file where HeFESTo expects
it.

<Steps>
  <Step title="Install WSL">
    Right-click the Start button and choose Terminal (Admin). On Windows 10 this is called
    Windows PowerShell (Admin). Type:

    ```powershell
    wsl --install
    ```
  </Step>
  <Step title="Restart">
    When it finishes, restart the computer.
  </Step>
  <Step title="Open Ubuntu">
    Open Ubuntu from the Start menu and choose a username and password. Nothing appears
    while you type the password; this is normal. You will need it in step 4.
  </Step>
  <Step title="Install the compiler and libraries">
    In the Ubuntu window. Enter your Ubuntu password when asked.

    ```bash
    sudo sed -i 's|http://|https://|g' /etc/apt/sources.list.d/ubuntu.sources
    sudo apt update
    sudo apt install -y build-essential gfortran git
    sudo apt install -y libnlopt-dev liblapack-dev libblas-dev
    ```

    The first line switches downloads to https, which university networks are more likely
    to allow.
  </Step>
  <Step title="Download HeFESTo">
    One command puts everything you need into a folder named `HeFESTo` in your home folder:
    the code (`SRC`), the parameter sets (`PAR`), the benchmark (`BENCHMARK`), ready-made
    input files (`CONTROLS`), the plotting script (`PLOTTING`) and the tool for bulk
    compositions (`BULK`).

    ```bash
    cd ~
    git clone https://github.com/stixrude/HeFESTo.git HeFESTo
    ```
  </Step>
  <Step title="Compile">
    ```bash
    cd ~/HeFESTo/SRC
    make
    ```

    Thousands of warnings scroll past; ignore them. The last line should not contain
    `Error`. HeFESTo is then installed: go on to [Run](/run).
  </Step>
</Steps>

### If something goes wrong on Windows

<AccordionGroup>
  <Accordion title="Step 1 fails">
    Virtualization is switched off in the computer's BIOS settings (listed as Intel VT-x or
    AMD-V). Switch it on and repeat step 1, or on a managed laptop ask IT.
  </Accordion>
  <Accordion title="Step 4 or 5 stops with connection timed out or Unable to fetch (common on a university-managed laptop)">
    Managed laptops often block Ubuntu's internet access, so step 4 or 5 stops with
    `connection timed out` or `Unable to fetch`. The fix is to let Ubuntu share the Windows
    connection. Type the following in PowerShell, not in Ubuntu.

    First, update WSL, then check its version. The last line should print `WSL version: 2.`
    followed by more numbers.

    ```powershell
    wsl --update
    wsl --version
    ```

    If `--update` is refused, install Windows Subsystem for Linux from the Microsoft Store
    instead. Then write the setting and restart WSL:

    ```powershell
    $lines = "[wsl2]","networkingMode=mirrored","dnsTunneling=true","autoProxy=true"
    Set-Content -Path "$env:USERPROFILE\.wslconfig" -Value $lines -Encoding ascii
    wsl --shutdown
    ```

    Open Ubuntu from the Start menu and repeat step 4. If it still fails, try the laptop on a
    phone hotspot. If that fails too, the laptop itself blocks WSL: ask IT to "allow network
    access for WSL (Windows Subsystem for Linux)", or install on a personal computer.
  </Accordion>
  <Accordion title="command not found after a wsl, $lines or Set-Content line">
    It was typed in Ubuntu. These lines belong in PowerShell; open it from the Start menu.
  </Accordion>
  <Accordion title="Unknown key when Ubuntu opens">
    WSL is too old for the setting. Update it as described in the entry above.
  </Accordion>
  <Accordion title="Unable to locate package, or cannot find -lnlopt">
    Step 4 did not finish. Run it again.
  </Accordion>
</AccordionGroup>
</Tab>
<Tab title="Linux">
## Linux

On Ubuntu or Debian, follow Part 2 (steps 4 to 6) of the [Windows](#windows) instructions.
You can skip the first line of step 4.

On other distributions, install `gfortran`, `make`, `git`, NLopt, LAPACK and BLAS with your
package manager, then continue from step 5. For example:

```bash
# Fedora
sudo dnf install -y gcc-gfortran make git nlopt-devel lapack-devel blas-devel

# Arch
sudo pacman -S gcc-fortran make git nlopt lapack blas
```
</Tab>
<Tab title="Experienced users">
## For experienced users

The installation in brief.

### Install

Mac with an Apple chip, after installing Homebrew from [brew.sh](https://brew.sh):

```bash
xcode-select --install
brew install gcc nlopt
```

Ubuntu, Debian, or Ubuntu under Windows (WSL, Part 1 of the Windows guide):

```bash
sudo apt install -y build-essential gfortran git libnlopt-dev liblapack-dev libblas-dev
```

Then, on any system:

```bash
cd ~
git clone https://github.com/stixrude/HeFESTo.git HeFESTo
cd HeFESTo/SRC
make
```

To update later, type `git pull` in `HeFESTo` and `make` in `HeFESTo/SRC`; type `make clean` first
if you have changed compiler.

### On a cluster without administrator rights

Load `gfortran` and `cmake` modules and, if NLopt is not installed, build it in your home
folder:

```bash
git clone https://github.com/stevengj/nlopt.git
cd nlopt; mkdir build; cd build
cmake .. -DCMAKE_INSTALL_PREFIX=$HOME/local -DCMAKE_INSTALL_LIBDIR=lib -DNLOPT_PYTHON=OFF -DNLOPT_SWIG=OFF -DNLOPT_OCTAVE=OFF -DNLOPT_MATLAB=OFF -DNLOPT_GUILE=OFF
make install
```

Then compile HeFESTo with the library location on the `make` line. If `-llapack -lblas`
are not found, use your cluster's library instead, for example `-lopenblas`.

```bash
make LIBS="-L$HOME/local/lib -Wl,-rpath,$HOME/local/lib -lnlopt -llapack -lblas -lm"
```

To make the choice permanent, edit the makefile instead: in `SRC/makefile`, replace the line
`LIBS    = -lnlopt -llapack -lblas -lm` in the Linux part with the libraries of your cluster.
Nothing else in the makefile needs to change.

**Example: Stampede3 (TACC), with Intel MKL in place of LAPACK and BLAS.** The makefile is not
changed; the libraries are given on the `make` line, in `SRC`. Set `NLOPT_DIR` to the folder
where your NLopt is installed. Thanks to Haoyuan Li ([hylli@ucdavis.edu](mailto:hylli@ucdavis.edu))
for this example.

```bash
module load gcc/16.1.0
module load mkl/26.0

export NLOPT_DIR=/path/to/your/nlopt

make LIBS="-L${NLOPT_DIR}/lib64 \
-Wl,-rpath,${NLOPT_DIR}/lib64 \
-lnlopt \
-L${TACC_MKL_LIB} \
-Wl,-rpath,${TACC_MKL_LIB} \
-Wl,--no-as-needed \
-lmkl_gf_lp64 -lmkl_sequential -lmkl_core \
-lpthread -lm -ldl"
```

The repository ships its own `nlopt.f` interface, so NLopt 2.8 and later, which no longer
install one, are fine.
</Tab>
</Tabs>
