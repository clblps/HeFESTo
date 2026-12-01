---
title: "Parameter sets"
description: "The calibrations, and what to cite for each"
---

The code holds the formalism; the numbers live in the parameter sets, one per calibration,
named by their calibration date. All five come with the code, in `PAR/`; each also has its
own repository. A HeFESTo result is not reproducible without
the name of the set, and each set has its own citation in addition to the four formalism
papers.

| Set, with its earlier repository | Cite |
| --- | --- |
| `PAR/inv010123` ([HeFESTo_Parameters_010123](https://github.com/stixrude/HeFESTo_Parameters_010123)), current | Stixrude, L. and C. Lithgow-Bertelloni (2024), Thermodynamics of mantle minerals – III. The role of iron, *GJI*, **237**, 1699–1733, doi:[10.1093/gji/ggae126](https://doi.org/10.1093/gji/ggae126) |
| `PAR/inv010121` ([HeFESTo_parameters_010121](https://github.com/stixrude/HeFESTo_parameters_010121)) | Stixrude, L. and C. Lithgow-Bertelloni (2022), Thermal expansivity, heat capacity and bulk modulus of the mantle, *GJI*, **228**, 1119–1149, doi:[10.1093/gji/ggab394](https://doi.org/10.1093/gji/ggab394) |
| `PAR/inv310516` ([HeFESTo_Parameters_310516](https://github.com/stixrude/HeFESTo_Parameters_310516)) | Bao, X., C. Lithgow-Bertelloni, M. Jackson and B. Romanowicz (2022), On the relative temperatures of Earth's volcanic hotspots and mid-ocean ridges, *Science*, **375**, 57–61, doi:[10.1126/science.abj8944](https://doi.org/10.1126/science.abj8944) |
| `PAR/inv270914` ([HeFESTo_Parameters_270914](https://github.com/stixrude/HeFESTo_Parameters_270914)) | Wei, S. S., P. M. Shearer, C. Lithgow-Bertelloni, L. Stixrude and D. Tian (2020), Oceanic plateau of the Hawaiian mantle plume head subducted to the uppermost lower mantle, *Science*, **370**, 983–987, doi:[10.1126/science.abd0312](https://doi.org/10.1126/science.abd0312) |
| `PAR/inv251010` ([HeFESTo_Parameters_251010](https://github.com/stixrude/HeFESTo_Parameters_251010)) | Stixrude, L. and C. Lithgow-Bertelloni (2011), Thermodynamics of mantle minerals – II. Phase equilibria, *GJI*, **184**, 1180–1213, doi:[10.1111/j.1365-246X.2010.04890.x](https://doi.org/10.1111/j.1365-246X.2010.04890.x) |

To reproduce a published result, use the set that paper cites. For new work use the current
set and name it in your methods. Sets calibrated before 2024 do not contain the iron
treatment. The README in each set's folder names end-members that are still being
optimized; using one does not produce an error, it produces a plausible wrong answer. New
sets appear over time, in `PAR/` of the repository.

The parameter sets may be downloaded and used, not redistributed in modified form.
