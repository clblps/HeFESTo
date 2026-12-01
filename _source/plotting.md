---
title: "Plotting"
description: "Plotting the phase proportions and the physical properties of a run"
---

`hefesto_plotting.py`, in the `PLOTTING` folder of the code, draws two figures of a run against depth: the
phase proportions with *V*<sub>S</sub>, and *V*<sub>P</sub>, *V*<sub>S</sub> and density. It needs
numpy and matplotlib: `sudo apt install -y python3-numpy
python3-matplotlib` on Ubuntu and WSL; on a Mac `python3 -m venv ~/plotenv` then
`~/plotenv/bin/pip install numpy matplotlib`, and run the script with
`~/plotenv/bin/python`.

```bash
cd ~/HeFESTo/RUNS
python3 ~/HeFESTo/PLOTTING/hefesto_plotting.py dmm/T1600
```

reads `fort.56` and `fort.66` in the folder `dmm/T1600` and writes
`dmm_T1600_phase_stack.png` and `dmm_T1600_rho_Vs_Vp.png` into `~/HeFESTo/RUNS`. Any folder
that holds a run can be given, and several at once. With more than one run the script draws
a third figure with the runs on the same axes, one colour per run, named for the runs it
compares, as in `dmm_T1650_vs_bas_T1650_rho_Vs_Vp.png`. The figures open in windows; close
them to finish. They are saved as well: to see the files, type `open .` on a Mac or
`explorer.exe .` under Windows. Where no window can be opened, as in Ubuntu under
Multipass, the figures are saved all the same.

This is what the two figures look like, for the run `dmm/T1650` (depleted MORB mantle,
1650 K) of the [Run](/run) page:

<Frame caption="dmm_T1650_phase_stack.png: phase proportions against depth, with V_S (black line, right-hand axis).">
  <img src="/images/diagnostics/plot-phase-stack.png" alt="Phase proportions and S-wave velocity against depth for dmm/T1650" />
</Frame>

<Frame caption="dmm_T1650_rho_Vs_Vp.png: V_P, V_S and density against depth.">
  <img src="/images/diagnostics/plot-rho-Vs-Vp.png" alt="P-wave velocity, S-wave velocity and density against depth for dmm/T1650" />
</Frame>

On an Intel Mac running Ubuntu under Multipass, copy a figure to the Mac's Desktop by typing
this in Terminal, not in Ubuntu:

```bash
multipass transfer hefesto:/home/ubuntu/HeFESTo/RUNS/dmm_T1600_phase_stack.png ~/Desktop
```
