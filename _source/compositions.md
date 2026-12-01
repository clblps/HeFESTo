---
title: "Bulk composition"
description: "Converting a composition in weight percent oxides into HeFESTo input with bulk.py"
---

Input files for depleted MORB mantle (`dmm`), basalt (`bas`) and harzburgite (`htz`) come
with the code in `CONTROLS/`. For any other composition, `bulk.py`, in the `BULK` folder, reads
a file of oxides in weight percent and prints the component block that `control` expects;
minor oxides HeFESTo does not carry are added to the major components. It needs only
Python:

```bash
python3 ~/HeFESTo/BULK/bulk.py ~/HeFESTo/BULK/hart04dmm_oxides.txt
```

## The composition file

A free-text title line, then one line per element with its weight percent as the oxide:

```text hart04dmm_oxides.txt
Workman and Hart (2005), Table 3 Column: "Bulk DMM"
Si      44.71
Mg      38.73
Fe      8.18
Ca      3.17
Al      3.98
Na      0.13
Cr      0.57
Ti      0.13
K       0.006
P       0.019
Mn      0.13
Ni      0.24
```

Note that this list is longer than the component set HeFESTo uses. Ti, K, P, Mn, and Ni
have no counterpart among the mantle phases in the parameter set; `bulk.py` adds them to the
major components in a chemically sensible way rather than discarding them. You can list as
many oxides as your source composition provides.

The molar amounts are printed formatted as the component block of `control`
(the leading space before `O` is deliberate; the columns are read positionally):

```text
Si           3.78251     3.78251    0
Mg           4.87225     4.87225    0
Fe           0.60285     0.60285    0
Ca           0.28661     0.28661    0
Al           0.39583     0.39583    0
Na           0.02192     0.02192    0
Cr           0.03803     0.03803    0
 O          13.98849    13.98849    0
```

These numbers differ in the third decimal from the `dmm` control file in `CONTROLS/`; both derive
from Workman and Hart (2005). The control file is the ferric version for the current
parameter set, where iron is multi-valent and the oxygen amount carries the
disproportionation. Match the composition to the parameter set.

Copy the block over lines 4 to 11 of the `control` file of a run; [Run](/run) describes the
rest of that file.
