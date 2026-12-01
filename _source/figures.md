---
title: "Figures"
description: "The same figures for every parameter set, and the scripts that make them"
---

The same figures for every parameter set, on the same axes, so that what changed between
two sets is seen at once. Any run of your own can be plotted on the same axes with the script below.

<Frame caption="Phase proportions against depth at 1650 K for basalt, depleted MORB mantle and harzburgite, with V_S.">
  <img src="/images/diagnostics/phases-1650.png" alt="Phase proportions at 1650 K" />
</Frame>

<Frame caption="Mechanical mixture (top) and equilibrium assemblage (bottom) at 1650 K and f = 0.1804, with V_S. Same bulk composition, different mixing assumption.">
  <img src="/images/diagnostics/mm-vs-ea.png" alt="Mechanical mixture versus equilibrium assemblage at 1650 K" />
</Frame>

<Frame caption="V_P, V_S and density against depth at 1650 K for the three compositions and the mechanical mixture.">
  <img src="/images/diagnostics/properties-1650.png" alt="Velocities and density at 1650 K" />
</Frame>

Every step in a velocity or density profile is a transformation in the phase proportions at
the same depth; read the two together.

<Frame caption="Temperature derivatives at 1650 K for depleted MORB mantle and the mechanical mixture: −∂lnV_S/∂T, total and isomorphic; ξ = ∂lnρ/∂lnV_S.">
  <img src="/images/diagnostics/derivatives.png" alt="Temperature derivatives at 1650 K" />
</Frame>

The isomorphic part is the response of a fixed assemblage, which is what a seismic wave
sees; the total adds the metamorphic part, the response of the assemblage itself.

## How they are made

The mechanical mixture is formed as in Xu et al. (2008, *EPSL*): phase proportions and
density mixed linearly in the basalt fraction, bulk and shear moduli by Voigt-Reuss-Hill.
`hefesto_plotting.py`, distributed with the code in `PLOTTING/`, draws the phase proportions
and the physical properties of a single run; see [Run](/run). The temperature derivatives
are made with the wrappers released with the tables.
