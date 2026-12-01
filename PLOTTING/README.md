# PLOTTING

`hefesto_plotting.py` draws two figures of a HeFESTo run against depth: the phase proportions with Vs, and Vp, Vs and density. Given several runs, it also draws them together in a third figure. The figures open in windows and are also saved as PNG files in the folder you are in. It needs numpy and matplotlib.

```
cd ~/HeFESTo/RUNS
python3 ~/HeFESTo/PLOTTING/hefesto_plotting.py dmm/T1600
```

How to install the two libraries, what the figures look like, and what to do where no window can open: https://clblps.github.io/HeFESTo/plotting.html
