# Plotting HeFESTo results

CLB – October 1, 2026

The script `hefesto_plotting.py` draws two figures from a HeFESTo run, both against depth: phase proportions with Vs, and Vp, Vs and density. The figures open in windows and are also saved as PNG files. It is in the `PLOTTING` folder of the code, and you give it the folder of a calculation. Type the commands below in the Ubuntu window (Windows, Linux) or in Terminal (Mac).

1. Install the Python libraries the script needs. You only do this once.

Windows and Linux:

```
sudo apt install -y python3-numpy python3-matplotlib
```

Mac:

```
python3 -m venv ~/plotenv
~/plotenv/bin/pip install numpy matplotlib
```

2. Plot the test calculation (depleted mantle, 1600 K), giving the folder of the run.

```
cd ~/HeFESTo/RUNS
```

Windows and Linux:

```
python3 ~/HeFESTo/PLOTTING/hefesto_plotting.py dmm/T1600
```

Mac:

```
~/plotenv/bin/python ~/HeFESTo/PLOTTING/hefesto_plotting.py dmm/T1600
```

Two windows open with the figures; close them to finish. The figures are also saved in the runs folder as `dmm_T1600_phase_stack.png` and `dmm_T1600_rho_Vs_Vp.png`; to see the files, type `explorer.exe .` (Windows) or `open .` (Mac). If no window opens, the files are saved all the same.

3. For a new calculation, copy a folder under a new name and change its input file, `control`, as Notes.md, in the `WORKSHOP` folder, describes. For 1800 K:

```
cd ~/HeFESTo/RUNS
cp -r dmm/T1600 dmm/T1800
cd dmm/T1800
nano control
```

`nano` shows the file in the window. Make your changes, press Ctrl+O and Enter to save, then Ctrl+X to close.

4. Run HeFESTo in the new folder, then plot it.

```
~/HeFESTo/SRC/main > screen.txt
cd ~/HeFESTo/RUNS
```

Windows and Linux:

```
python3 ~/HeFESTo/PLOTTING/hefesto_plotting.py dmm/T1800
```

Mac:

```
~/plotenv/bin/python ~/HeFESTo/PLOTTING/hefesto_plotting.py dmm/T1800
```

Intel Macs (Ubuntu under Multipass). Follow the Windows and Linux lines inside Ubuntu. To copy a figure to the Mac's Desktop, type this in Terminal, not in Ubuntu:

```
multipass transfer hefesto:/home/ubuntu/HeFESTo/RUNS/dmm_T1600_phase_stack.png ~/Desktop
```
