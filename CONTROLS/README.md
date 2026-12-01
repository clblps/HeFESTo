# CONTROLS

Ready-made HeFESTo input files (control files), all for 0 to 140 GPa in 0.1 GPa steps at 1650 K:

- `hart04_ferric_dmm.txt`: depleted MORB mantle
- `hart04_ferric_bas.txt`: basalt
- `hart04_ferric_htz.txt`: harzburgite

`setup_runs.sh` lays them out in a folder of runs, `~/HeFESTo/RUNS`, one folder per calculation, together with the input of the test calculation from `BENCHMARK`:

```
bash ~/HeFESTo/CONTROLS/setup_runs.sh
```

What to do next, and what every line of a control file means: https://clblps.github.io/HeFESTo/run.html
