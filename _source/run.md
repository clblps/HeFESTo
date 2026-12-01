---
title: "Run"
description: "Setting up and running a calculation, the control file and the output files"
---

HeFESTo reads one file, `control`, from the folder it is started from, and writes its
output there as `fort.*` files, overwriting those of the previous run. One folder per
calculation.

The executable `main` stays in `HeFESTo/SRC`; it is not copied. Each calculation has its own
folder holding a file named `control`, and HeFESTo is started there by typing
`~/HeFESTo/SRC/main`. The setup below makes these folders and puts a `control` file in
each.

## Set up the runs folder

```bash
bash ~/HeFESTo/CONTROLS/setup_runs.sh
sed -i.bak "13s|.*|$HOME/HeFESTo/PAR/inv010123|" ~/HeFESTo/RUNS/*/T*/control
```

The first line makes a folder called `RUNS` inside `HeFESTo`, from the ready-made input
files in `HeFESTo/CONTROLS`. It holds one folder for each calculation, named for its composition and temperature
(`dmm/T1600` is depleted mantle at 1600 K), with an input file called `control` in each.
The `sed` line writes the location of the parameter files into every input file.

Line 13 of `control` (in general line 4 + c + 1, with c the number of components on
line 2) gives the parameter folder as a full path, such as `/Users/<username>/HeFESTo/PAR/inv010123` or
`/home/<username>/HeFESTo/PAR/inv010123`. HeFESTo does not expand `~` or `$HOME`, and it adds `/PHASE/`
and a file name to the path inside an 80-character field, so keep the path short. A
path that is too long ends in `Fortran runtime error: End of file`.

To put the runs elsewhere, give the folder to the script
(`bash …/setup_runs.sh ~/Research/hefesto_runs`) and to the `sed` line. If the parameters
live elsewhere, put their path in the `sed` line. The script never overwrites a file, so it
is safe to run again.

### Where things are

Your home folder is `/Users/<username>` on a Mac, `/home/<username>` on Linux and WSL, and
`/home/ubuntu` under Multipass; `~` and `$HOME` stand for it, and `whoami` prints
`<username>`. Under WSL, `<username>` is the name you chose when Ubuntu first started, not
your Windows name; `explorer.exe .` opens the current folder in Windows, and the Windows
`C:` drive is `/mnt/c`. Keep HeFESTo work in the Ubuntu home folder rather than under
`/mnt/c`, which is slow and makes paths long.

## Run the test calculation

```bash
cd ~/HeFESTo/RUNS/dmm/T1600
~/HeFESTo/SRC/main > screen.txt
tail -n 3 fort.56
```

The last word on each of the three lines printed should be `pv`, `ppv`, `ppv`. This is the
benchmark in `BENCHMARK/`: depleted MORB mantle at the entropy of a 1600 K adiabat, 0 to
140 GPa in 10 GPa steps. Your `fort.56` should match `BENCHMARK/fort.56` in the phases and
to better than one part in 10⁵ in density, velocities and temperature. `screen.txt` keeps
what HeFESTo prints; `fort.56` holds the physical properties and `fort.66` the phase
proportions. To see the files, type `open .` on a Mac or `explorer.exe .` under Windows.
[Plotting](/plotting) draws the result.

<AccordionGroup>
  <Accordion title="Fortran runtime error: End of file">
    The `sed` line above was not typed, or the `HeFESTo` folder was moved deeper into
    other folders. HeFESTo cannot read long folder paths, so keep `HeFESTo` in your home
    folder. Repeat the `sed` line, then run again.
  </Accordion>
  <Accordion title="main: No such file or directory">
    HeFESTo was not compiled. Repeat the Compile step of [Install](/install); its last line
    should not contain `Error`.
  </Accordion>
  <Accordion title="No such file or directory for setup_runs.sh">
    Your copy of the code is older than the workshop files. Type the lines below, then
    set up the runs folder again.

    ```bash
    cd ~/HeFESTo
    git pull
    cd SRC
    make
    ```
  </Accordion>
  <Accordion title="Note: The following floating-point exceptions are signalling">
    This is not an error. The compiler prints the note when HeFESTo stops; the test
    calculation prints it too and gives the correct result.
  </Accordion>
  <Accordion title="An error after a line with quote marks">
    The quotes were turned into curly ones, usually by email. Copy the line from this page
    instead.
  </Accordion>
</AccordionGroup>

## A new calculation

```bash
cd ~/HeFESTo/RUNS/dmm/T1650
~/HeFESTo/SRC/main > screen.txt
```

Line 1 of `control` sets the conditions: `0,140,1400,1650,0,0,0,…` is 0 to 140 GPa in 1400
intervals at 1650 K. Lines 4 to 11 hold the composition. Input files for depleted MORB
mantle (`dmm`), basalt (`bas`) and harzburgite (`htz`) are set up for you; for another
composition see [Bulk composition](/compositions).

For a new calculation, copy a folder under a new name and edit its `control`:
`cp -r dmm/T1650 dmm/T1800`, then change 1650 on line 1. To edit, type `nano control`:
the file shows in the window; Ctrl+O and Enter save it, Ctrl+X closes it. The copy keeps the correct
line 13. Record, with every result, the parameter set and the code version that
`git -C ~/HeFESTo log -1 --format=%h` prints.

## The control file

The file is read by line number. There are no keywords and no comments.

| Line | Contents |
| --- | --- |
| 1 | `P1, P2, nP, T1, T2, nT, iensem, superad, tfreeze`: first and last pressure (GPa), number of pressure intervals, first and last temperature (K), number of temperature intervals, the ensemble flag, a superadiabatic offset (K), a freezing temperature. The distributed files carry eleven numbers; the last two are not read. `0,140,1400,1650,0,0,0,0,0,0,0` is 0 to 140 GPa in 1400 intervals at 1650 K. |
| 2 | The number of components, `c`. |
| 3 | Not read, but it must be there. |
| 4 to 4+c−1 | One component per line: chemical symbol, first amount, last amount, number of intervals. Amounts are absolute molar amounts on a single-cation basis. With more than one valence state of iron, amounts are per atom and oxygen is a component. |
| 4+c | Level of theory: `1,1,1,1` for the current parameter sets, `1,1,1,2` for `inv251010` and earlier. |
| 4+c+1 | The full path of the parameter folder, at most 80 characters, no `~` or `$HOME`. |
| 4+c+2 | The number of end-member species. |
| rest | For each phase: the word `phase` and its name, `1` or `0` for whether it is in the initial guess, then its species, one per line. Names are those of the parameter files. |

The ensemble flag: `0` is pressure and temperature; `-1` reads a temperature profile from a
file `ad.in` (columns pressure, unused, temperature); `-2` is pressure and entropy, with
`T1` and `T2` in J g⁻¹ K⁻¹ and `superad` an initial guess of the temperature at `P1`;
`-3` Hugoniot; `-4` volume and temperature; `-5` volume and entropy; `-6` freezes the
assemblage computed at `P1`, `T1`. The last five are unpublished capabilities.

The level of theory on line 4+c is four numbers, `ityp, ivtyp, ittyp, iltyp`, normally
changed only for testing:

| Flag | Choices |
| --- | --- |
| `ityp` | Volume dependence of the vibrational density of states: `1` full theory, quadratic in θ; `2` full theory, linear in θ; `3` constant *q* |
| `ivtyp` | Volume dependence of the shear modulus: `1` full expansion; `2` truncated expansion |
| `ittyp` | Temperature dependence of the shear modulus: `1` full theory; `2` η proportional to *V*; `3` η constant; `4` η proportional to *Gq* |
| `iltyp` | Landau theory: `1` the new form, after Stixrude and Lithgow-Bertelloni (2011); `2` as in Stixrude and Lithgow-Bertelloni (2011) |

The names of phases and species in the control file must match the names of the parameter
files, and some are older than the names used in Stixrude and Lithgow-Bertelloni (2024):

| In the control file | In the 2024 paper |
| --- | --- |
| `c2c` | hpcpx |
| `mgc2` | hpcen |
| `fec2` | hpcfs |
| `pv` | bg (bridgmanite) |
| `mgpv`, `fepv`, `alpv`, `hlpv`, `fapv`, `crpv` | the same with `bg` in place of `pv` |
| `mw` | fp (ferropericlase) |
| `il` | ak (akimotoite) |
| `mgil` | mgak |
| `feil` | feak |

The phases flagged `1` must together span the bulk composition; every other phase is free
to appear.
Change values, not line counts: a line added or removed above the phase list shifts
everything below it.

The depleted MORB mantle file distributed with the code (Workman and Hart, 2005, *EPSL*),
with ferric iron treated explicitly, 0 to 140 GPa in 0.1 GPa steps at 1650 K:

```text control (dmm, ferric)
0,140,1400,1650,0,0,0,0,0,0,0
8,2,4,2
oxides
Si           3.79222     3.79222    0
Mg           4.88475     4.88475    0
Fe           0.57874     0.57874    0
Ca           0.28734     0.28734    0
Al           0.39685     0.39685    0
Na           0.02197     0.02197    0
Cr           0.03813     0.03813    0
 O          14.00450    14.00450    0
1,1,1,1
PAR/inv010123
73
phase plg
0
an
ab
phase sp
1
sp
hc
smag
picr
phase opx
0
en
fs
mgts
odi
phase c2c
0
mgc2
fec2
phase cpx
1
di
he
cen
cats
jd
acm
phase wo
1
wo
phase pwo
1
pwo
phase gt
0
py
al
gr
mgmj
namj
andr
knor
phase cpv
0
capv
phase ol
1
fo
fa
phase wa
0
mgwa
fewa
phase ri
0
mgri
feri
phase il
0
mgil
feil
co
hem
esk
phase pv
0
mgpv
fepv
alpv
hepv
hlpv
fapv
crpv
phase ppv
0
mppv
fppv
appv
hppv
cppv
phase cf
0
mgcf
fecf
nacf
hmag
crcf
phase nal
0
mnal
fnal
nnal
phase mw
0
pe
wu
wuls
anao
mag
phase qtz
0
qtz
phase coes
0
coes
phase st
0
st
phase apbo
0
apbo
phase ky
0
ky
phase neph
0
neph
phase fea
0
fea
phase feg
0
feg
phase fee
0
fee
```

## Output

`fort.56` holds the physical properties: two header lines (the parameter set and the date,
then the column names), and one row per point.

| Column | Quantity | Units |
| --- | --- | --- |
| 1 | Pressure | GPa |
| 2 | Depth, from pressure through PREM | km |
| 3 | Temperature | K |
| 4 | Density | g cm⁻³ |
| 5, 6, 7 | Bulk sound velocity, *V*<sub>S</sub>, *V*<sub>P</sub> | km s⁻¹ |
| 8, 9 | *V*<sub>S</sub>, *V*<sub>P</sub> corrected for attenuation | km s⁻¹ |
| 10 | Enthalpy | kJ g⁻¹ |
| 11 | Entropy | J g⁻¹ K⁻¹ |
| 12 | Thermal expansivity | 10⁻⁵ K⁻¹ |
| 13 | Isobaric heat capacity | J g⁻¹ K⁻¹ |
| 14 | Isothermal bulk modulus | GPa |
| 15, 16 | *Q*<sub>S</sub>, *Q*<sub>P</sub> | |
| 17 | Density of the assemblage quenched to the reference state | g cm⁻³ |
| 18 | Most abundant phase | |

`fort.66` holds the amounts of the phases and `fort.99` the amounts of the species, one row
per point. Read `fort.66` first: every step in a property profile is a change there at the
same depth.

Thermal expansivity, heat capacity and the bulk modulus include the metamorphic
contribution of the changing assemblage (Stixrude and Lithgow-Bertelloni, 2022, *GJI*); the
velocities do not, because a seismic wave is too fast for the assemblage to follow. The
attenuation correction uses a radial *Q* model, QR19 (Romanowicz, 1995, *JGR*) above 648 km
and PREM below, with the temperature dependence of Stixrude and Lithgow-Bertelloni (2007,
*EPSL*). Two features of the corrected velocities come from that model and not from the
thermodynamics: a step at 648 km and a low-*Q* layer between 81.5 and 100 km. The
uncorrected columns are smooth through both.
