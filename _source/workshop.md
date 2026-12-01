---
title: "Workshop"
description: "The order of the pages for a HeFESTo workshop, and a practical"
---

For a workshop, follow these pages in order. Everything is typed in a terminal; nothing is
downloaded in a web browser.

1. [Install](/install). One command downloads everything into a folder named `HeFESTo` in
   your home folder: the code, the parameter sets, the benchmark, ready-made input files,
   the plotting script and the tool for bulk compositions. Follow the page for your
   computer from its first step: the compiler has to be installed before the code can be
   built.
2. [Run](/run). Set up the folder of runs, run the test calculation, then a calculation of
   your own. The page also says what every line of the input file `control` means and what
   the output files contain.
3. [Plotting](/plotting). Draw the phase proportions and the physical properties of a run.
4. [Bulk composition](/compositions). Make the input for a composition of your own from
   weight percent oxides.
5. The practical below.

## Practical: mineralogical Earth models with HeFESTo

We will use the principles of thermodynamics combined with semi-empirical thermodynamic
models of mantle phases, as embodied in HeFESTo, to explore mineralogical models of Earth's
mantle. The purpose is to introduce thermodynamic concepts and to explore the relationship
between the properties of minerals, mineral assemblages (rocks), and Earth. We focus on the
upper 800 km because this region is where our knowledge is most secure.

For a given pressure, temperature and bulk composition, the code computes (i) the stable
phase assemblage, including the abundances and compositions of the phases coexisting in
equilibrium, (ii) the physical properties of those phases, (iii) the physical properties of
the multi-phase assemblage and (iv) the scaling of physical properties to seismological
time scales. The foundation is given in the papers listed under [Citation](/citation).

You will change one input file, `control`, and look at two output files: `fort.56`, the
physical properties of the assemblage, and `fort.66`, the relative amounts of the phases.
The script of the [Plotting](/plotting) page draws both.

### Baseline case

Compute the phase equilibria and physical properties of depleted MORB mantle along the
1650 K isotherm, from 0 to 30 GPa (809 km depth). Start from the input file that is
already set up for this composition and temperature:

```bash
cd ~/HeFESTo/RUNS
mkdir practical
cp -r dmm/T1650 practical/baseline
cd practical/baseline
nano control
```

On line 1, change `0,140,1400` to `0,30,300`: 0 to 30 GPa in 300 intervals, still at
1650 K. Save with Ctrl+O and Enter, close with Ctrl+X, then run and plot:

```bash
~/HeFESTo/SRC/main > screen.txt
cd ~/HeFESTo/RUNS
python3 ~/HeFESTo/PLOTTING/hefesto_plotting.py practical/baseline
```

On a Mac, type `~/plotenv/bin/python` in place of `python3`, as on the Plotting page.

The two figures should look like this:

<Frame caption="practical_baseline_phase_stack.png: phase proportions against depth for the baseline case, with V_S (black line, right-hand axis).">
  <img src="/images/workshop/practical_baseline_phase_stack.png" alt="Phase proportions and S-wave velocity against depth for the baseline case" />
</Frame>

<Frame caption="practical_baseline_rho_Vs_Vp.png: V_P, V_S and density against depth for the baseline case.">
  <img src="/images/workshop/practical_baseline_rho_Vs_Vp.png" alt="P-wave velocity, S-wave velocity and density against depth for the baseline case" />
</Frame>

- Examine the profiles of the physical properties. Identify the depths at which they
  change rapidly (discontinuities). See if you can guess what causes some of these before
  going on.
- Examine the phase equilibria. Identify each density anomaly with a change in the phase
  assemblage.
- Which of the density anomalies that you identified can be associated with seismic
  discontinuities or other anomalies that have been found in the mantle? Which
  seismologically identified mantle discontinuities do not show up in your calculation?

### Thermally perturbed case

Change the temperature. You might try 1850 K. Call this the hot case.

```bash
cd ~/HeFESTo/RUNS
cp -r practical/baseline practical/hot
cd practical/hot
nano control
```

On line 1, change 1650 to the new temperature. Run as before, then plot the two cases
together:

```bash
~/HeFESTo/SRC/main > screen.txt
cd ~/HeFESTo/RUNS
python3 ~/HeFESTo/PLOTTING/hefesto_plotting.py practical/baseline practical/hot
```

With two runs the script draws a third figure,
`practical_baseline_vs_practical_hot_rho_Vs_Vp.png`, with both cases on the same axes.
For a hot case at 1850 K it should look like this, followed by the phase proportions of
the hot case:

<Frame caption="practical_baseline_vs_practical_hot_rho_Vs_Vp.png: V_P, V_S and density of the baseline case (1650 K, black) and the hot case (1850 K, red).">
  <img src="/images/workshop/practical_baseline_vs_practical_hot_rho_Vs_Vp.png" alt="P-wave velocity, S-wave velocity and density against depth for the baseline and hot cases" />
</Frame>

<Frame caption="practical_hot_phase_stack.png: phase proportions against depth for the hot case, 1850 K.">
  <img src="/images/workshop/practical_hot_phase_stack.png" alt="Phase proportions and S-wave velocity against depth for the hot case" />
</Frame>

- Compare the density profiles of the hot and baseline cases. Does the density change with
  temperature by approximately the same amount at all depths? Rationalize the results by
  examining the phase equilibria.
- What might be the dynamical significance of large variations in the effect of
  temperature on density, that is, of the thermal expansivity?
- How has the discontinuity structure changed?

### Compositionally perturbed case

Go back to 1650 K by starting again from the baseline:

```bash
cd ~/HeFESTo/RUNS
cp -r practical/baseline practical/composition
cd practical/composition
nano control
```

Lines 4 to 11 specify the bulk composition, in atoms: the second and third numbers on each
line are the amount, and they are kept equal. For the baseline case these are set to the
depleted MORB mantle of Workman and Hart (2005, *EPSL*). Explore the influence of
compositional perturbations by changing these entries. You could for example increase the
amount of Ca.

Oxygen is the last of these lines, and it has to follow the cations. For each Ca, Mg or Fe
added, add 1 to O; for each Si, 2; for each Al or Cr, 1.5; for each Na, 0.5. To raise Ca
from 0.28734 to 0.38734, raise O from 14.00450 to 14.10450. The amount of ferric iron then
stays as it was. For a composition given in weight percent oxides, use
[Bulk composition](/compositions) instead.

Run as before, and plot `practical/baseline practical/composition`.
With Ca raised to 0.38734 and O to 14.10450, as in the example above, the figures should
look like this:

<Frame caption="practical_baseline_vs_practical_composition_rho_Vs_Vp.png: V_P, V_S and density of the baseline case (black) and the case with more calcium (red).">
  <img src="/images/workshop/practical_baseline_vs_practical_composition_rho_Vs_Vp.png" alt="P-wave velocity, S-wave velocity and density against depth for the baseline and compositionally perturbed cases" />
</Frame>

<Frame caption="practical_composition_phase_stack.png: phase proportions against depth for the case with more calcium.">
  <img src="/images/workshop/practical_composition_phase_stack.png" alt="Phase proportions and S-wave velocity against depth for the compositionally perturbed case" />
</Frame>

- Compare the velocity profiles of the compositionally perturbed and baseline cases. Does
  the velocity change in the same direction at all depths? Rationalize the results by
  examining the phase equilibria.
- How does the magnitude of the changes caused by thermal and compositional perturbations
  compare with the magnitude of lateral heterogeneity seen in seismic tomography?
- How has the discontinuity structure changed?

The practical was written by Lars Stixrude (UCLA, March 2024). The commands, the file
names and the temperatures have been brought up to date with the present files.
