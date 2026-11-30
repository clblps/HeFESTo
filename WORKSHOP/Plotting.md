# Plotting HeFESTo results

CLB – October 1, 2026

The script `hefesto_plotting.py` draws two figures from a HeFESTo run, both against depth: phase proportions with Vs, and density with Vs and Vp, saved as PNG files. The installation put it in your `runs` folder, next to the folders of the calculations; it finds a calculation by the name of its folder. Type the commands below in the Ubuntu window (Windows, Linux) or in Terminal (Mac).

1. Install the Python libraries the script needs. You only do this once.

Windows and Linux:

```
sudo apt install -y python3-numpy python3-pandas python3-matplotlib
```

Mac:

```
python3 -m venv ~/plotenv
~/plotenv/bin/pip install numpy pandas matplotlib
```

2. Plot the test calculation (depleted mantle, 1600 K), giving the composition and the temperature.

```
cd ~/HeFESTo/RUNS
```

Windows and Linux:

```
python3 hefesto_plotting.py dmm 1600
```

Mac:

```
~/plotenv/bin/python hefesto_plotting.py dmm 1600
```

The figures are saved in the runs folder as `dmm_1600_phase_stack.png` and `dmm_1600_rho_Vs_Vp.png`. Close the plot windows to finish; if no windows appear, the files are still saved. To see them, type `explorer.exe .` (Windows) or `open .` (Mac).

3. For a new calculation, copy a folder under a new name and change its input file, `control`, as Notes.md describes. For 1800 K:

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
python3 hefesto_plotting.py dmm 1800
```

Mac:

```
~/plotenv/bin/python hefesto_plotting.py dmm 1800
```

Intel Macs (Ubuntu under Multipass). Follow the Windows and Linux lines inside Ubuntu. To copy a figure to the Mac's Desktop, type this in Terminal, not in Ubuntu:

```
multipass transfer hefesto:/home/ubuntu/HeFESTo/RUNS/dmm_1600_phase_stack.png ~/Desktop
```
