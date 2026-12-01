# Installing HeFESTo on Windows

CLB – October 1, 2026

HeFESTo runs inside the Windows Subsystem for Linux (WSL), a Linux system built into Windows. Commands go in two kinds of window: PowerShell (lines start with `PS C:\...>`) and Ubuntu (lines start with `yourname@...:~$`). Type or paste each grey box exactly as shown, pressing Enter after each line.


## Part 1. Install the Linux subsystem

You need Windows 11, or Windows 10 version 2004 or later.

1. Right-click the Start button and choose Terminal (Admin). On Windows 10 this is called Windows PowerShell (Admin). Type:

```
wsl --install
```

2. When it finishes, restart the computer.

3. Open Ubuntu from the Start menu and choose a username and password. Nothing appears while you type the password; this is normal. You will need it in step 4.


## Part 2. Install HeFESTo

Everything from here on is typed in the Ubuntu window. To paste, right-click in the window. If Windows warns that you are pasting several lines, choose Paste anyway. Nothing needs to be downloaded in a web browser: the commands put every file where HeFESTo expects it.

4. Install the compiler and libraries. Enter your Ubuntu password when asked.

```
sudo sed -i 's|http://|https://|g' /etc/apt/sources.list.d/ubuntu.sources
sudo apt update
sudo apt install -y build-essential gfortran git
sudo apt install -y libnlopt-dev liblapack-dev libblas-dev
```

The first line switches downloads to https, which university networks are more likely to allow.

5. Download HeFESTo. One command puts everything you need into a folder named `HeFESTo` in your home folder: the code (`SRC`), the parameter sets (`PAR`), the benchmark (`BENCHMARK`), the workshop input files (`WORKSHOP`), the plotting script (`PLOTTING`) and the tool for bulk compositions (`BULK`).

```
cd ~
git clone https://github.com/stixrude/HeFESToRepository.git HeFESTo
```

6. Compile.

```
cd ~/HeFESTo/SRC
make
```

Thousands of warnings scroll past; ignore them.

7. Make the folder where calculations are run.

```
bash ~/HeFESTo/WORKSHOP/setup_runs.sh
sed -i "13s|.*|$HOME/HeFESTo/PAR/inv010123|" ~/HeFESTo/RUNS/*/T*/control
```

The first line makes a folder called `RUNS` inside `HeFESTo`. It holds one folder for each calculation, named for its composition and temperature (`dmm/T1600` is depleted mantle at 1600 K), with an input file called `control` in each. The `sed` line writes the location of the parameter files into every input file.

8. Run the test calculation.

```
cd ~/HeFESTo/RUNS/dmm/T1600
~/HeFESTo/SRC/main > screen.txt
tail -n 3 fort.56
```

The last word on each of the three lines printed should be `pv`, `ppv`, `ppv`. If so, HeFESTo is installed; Notes.md in the WORKSHOP folder of the code, and HeFESTo Exercises in the workshop folder, explain what to do next. Type `explorer.exe .` to see your files in Windows.


## On a university-managed laptop

Managed laptops often block Ubuntu's internet access, so step 4 or 5 stops with `connection timed out` or `Unable to fetch`. The fix is to let Ubuntu share the Windows connection. Type the following in PowerShell, not in Ubuntu.

First, update WSL, then check its version. The last line should print `WSL version: 2.` followed by more numbers.

```
wsl --update
wsl --version
```

If `--update` is refused, install Windows Subsystem for Linux from the Microsoft Store instead.

Then write the setting and restart WSL:

```
$lines = "[wsl2]","networkingMode=mirrored","dnsTunneling=true","autoProxy=true"
Set-Content -Path "$env:USERPROFILE\.wslconfig" -Value $lines -Encoding ascii
wsl --shutdown
```

Open Ubuntu from the Start menu and repeat step 4.

If it still fails, try the laptop on a phone hotspot. If that fails too, the laptop itself blocks WSL: ask IT to "allow network access for WSL (Windows Subsystem for Linux)", or install on a personal computer.


## If something goes wrong

- Step 1 fails: virtualization is switched off in the computer's BIOS settings (listed as Intel VT-x or AMD-V). Switch it on and repeat step 1, or on a managed laptop ask IT.

- `command not found` after a `wsl`, `$lines` or `Set-Content` line: it was typed in Ubuntu. These lines belong in PowerShell; open it from the Start menu.

- `Unknown key` when Ubuntu opens: WSL is too old for the setting. Update it as described above.

- `Unable to locate package` or `cannot find -lnlopt`: step 4 did not finish. Run it again.

- `Fortran runtime error: End of file`: the `sed` line of step 7 was not typed (repeat step 7, then step 8), or the `HeFESTo` folder was moved deeper into other folders. HeFESTo cannot read long folder paths, so keep it in your home folder as step 5 does.

- `main: No such file or directory`: HeFESTo was not compiled. Repeat step 6; its last line should not contain `Error`.

- `No such file or directory` for `setup_runs.sh`: your copy of the code is older than the workshop files. Type the lines below, then repeat step 7.

```
cd ~/HeFESTo
git pull
cd SRC
make
```

- `No such file or directory` or `Is a directory` after a line with quote marks: the quotes were turned into curly ones, usually by email. Copy the line from this document instead.
