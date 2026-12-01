---
title: "Lookup tables"
description: "HeFESTo's output on a fine grid, along the basalt-harzburgite join"
---

Planetary mantles are multi-mineralic and multi-lithological. The stable assemblage at each
pressure and temperature sets the seismic signal and the dynamical state together, and it
changes as a planet cools. No scaling from velocity to density, constant or depth-dependent,
represents that, and neither do effective properties that smooth the transitions away. The
tables are HeFESTo's output on a grid fine enough to keep them.

## Download

These tables are placeholders for the tables to come.

| Composition | Parameter set | Pressure and temperature | Download |
| --- | --- | --- | --- |
| Basalt | 251010 | 0 to 140 GPa every 0.1 GPa, 300 to 4300 K every 50 K | [HeFESTo-251010-basalt.zip](downloads/HeFESTo-251010-basalt.zip) (4.5 MB) |
| Pyrolite | 251010 | 0 to 140 GPa every 0.1 GPa, 300 to 4300 K every 50 K | [HeFESTo-251010-pyrolite.zip](downloads/HeFESTo-251010-pyrolite.zip) (4.5 MB) |
| Harzburgite | 251010 | 0 to 140 GPa every 0.1 GPa, 300 to 4300 K every 50 K | [HeFESTo-251010-harzburgite.zip](downloads/HeFESTo-251010-harzburgite.zip) (4.5 MB) |

Each download holds one text file with a header line naming the columns and one row per
pressure and temperature, 113,481 rows. Parameter set 251010 is that of Stixrude and
Lithgow-Bertelloni (2011, *GJI*); see [Parameter sets](/parameter-sets).

## The tables to come

The tables in preparation cover three compositions along the basalt-harzburgite join: basalt, depleted MORB mantle, and
harzburgite; the mechanical mixture of basalt and harzburgite at basalt fraction
*f* = 0.1804, which reproduces depleted MORB mantle; and the equilibrium assemblage of the
same bulk composition. Mixtures for *f* from 0 to 1 in steps of 0.1 are the supplement.

Each composition is tabulated as a function of pressure and temperature, and of pressure
and entropy, every 0.01 GPa and 1 K over the mantle, and along adiabats from 1000 K to
2000 K in steps of 50 K. The derivatives with respect to temperature of density and of the
velocities are separated into the isomorphic part, the response of a fixed assemblage, and
the metamorphic part, the response of the assemblage itself. A seismic wave sees only the
first; a sinking slab sees both.

They use parameter set 010123 (Stixrude and Lithgow-Bertelloni, 2024, *GJI*).

## Mechanical mixture or equilibrium assemblage

Chemical diffusion in the mantle is slow, so basalt stirred into harzburgite for billions
of years keeps its own assemblage. The mechanical mixture is the right description for most
of the mantle, and it is what most geodynamic models assume. Its properties are the
Voigt-Reuss-Hill average of the two lithologies, as in Xu et al. (2008, *EPSL*). The
equilibrium assemblage is the limit of complete re-equilibration, appropriate where
temperature, fluids or melt make kinetics fast. The two differ where it matters most: free
silica and the aluminous phases of basalt survive in the mixture and are consumed in the
equilibrium assemblage, and the discontinuities of the mixture are sharper.

The two are shown side by side on the [Figures](/figures) page.

## Format of the tables to come

Plain text with a header line naming the columns, in the order of `fort.56`, with the phase
proportions in a companion file in the order of `fort.66`. Read them by column name, not by
position.

## When they will be available

The first release, with parameter set 010123, is being computed with the current code. The
tables will be deposited on Zenodo, one record and DOI per release, and linked from this page
as each is finished. The paper describing them is Lithgow-Bertelloni and Stixrude,
*Thermodynamic Lookup Tables for Planetary Studies*, *GJI*, in preparation. Until then,
write to [lstixrude@epss.ucla.edu](mailto:lstixrude@epss.ucla.edu) or
[clb@epss.ucla.edu](mailto:clb@epss.ucla.edu).

## Using them in a convection code

Interpolating density, expansivity and heat capacity on a pressure-temperature grid breaks
the relations between them across a transition. The entropy method of Dannberg et al.
(2022, *GJI*), implemented in ASPECT, uses pressure and entropy as the variables and carries
the latent heat without an explicit term; the pressure-entropy tables are made for it.
