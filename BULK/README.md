# BULK

`bulk.py` converts a bulk composition given in weight percent oxides into the molar amounts
that the HeFESTo input file `control` takes. It needs only Python.

```
cd ~/HeFESTo/BULK
python3 bulk.py hart04dmm_oxides.txt
```

The composition file has a title line, then one line per oxide: a label and the weight
percent. `hart04dmm_oxides.txt` is the depleted mantle of Workman and Hart (2005). A
composition may list more oxides than HeFESTo uses; Ti, K, P, Mn and Ni are added to the
main components. The top of `bulk.py` lists the labels and says how to give ferric iron.

The script prints four blocks: the molar amounts with iron as total Fe, in the form of the
component block of `control` (copy these lines over lines 4 to 11 of `control`); the same
with Fe2+ and Fe3+ on separate lines; the number of cations per 12 oxygens (give another
number after the file name to change it); and the weight percent of the oxides after the
minor ones are added to the major ones.

The same, with the example worked through: https://clblps.github.io/HeFESTo/compositions.html
