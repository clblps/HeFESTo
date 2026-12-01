---
title: "HeFESTo"
description: "Helmholtz Free Energy Self-consistent Thermodynamics"
---

<div style="display:flex;flex-wrap:wrap;gap:24px;justify-content:center;align-items:flex-end">
<Frame caption="Credit: Anna Matilde Lithgow-Bertelloni">
  <img src="/logo/hefestologo.png" alt="Hephaestus forging the mantle, the original drawing" width="330" />
</Frame>
<Frame>
  <img src="/logo/hefestologo-digital.png" alt="Hephaestus forging the mantle, the digital version" width="330" />
</Frame>
</div>

**He**lmholtz **F**ree **E**nergy **S**elf-consistent **T**hermodynamics.

**Purpose.** Compute self-consistently the phase equilibria and equilibrium physical
properties of sub-solidus mantle assemblages.

## Motivation

This code grew out of an interest in the development of mineralogical Earth models and the
exploration of the consequences and predictions of such models for other branches of
geophysics. We felt that the large and rapidly growing base of knowledge on the nature of
mantle phases and assemblages at high pressure had reached a state that construction of
mineralogical Earth models seemed justified. Motivating questions include basic hypothesis
tests: Are seismological observations of the mantle consistent with e.g. a lherzolitic
composition? How do phase transformations and chemical heterogeneity interact in a
convecting system? These have been central questions in the geophysics community for some
time, and we felt that a general, flexible, self-consistent thermodynamics code would make a
significant contribution towards answering them.

## Theory and capability

We have developed a thermodynamic formulation of mantle assemblages based on the concepts
of fundamental thermodynamic relations and Legendre transforms and generalized to
conditions of anisotropic stress and strain. For a given pressure, temperature, and bulk
composition, the code computes the equilibrium phase assemblage (amounts and compositions
of coexisting phases) and the equilibrium physical properties of each phase and the
assemblage, including but not limited to the density, heat capacity, enthalpy, thermal
expansivity, bulk and shear moduli, and P- and S-wave velocities. The Voigt and Reuss
bounds, and the Hill average of the moduli and velocities of the assemblage are computed.
The theory upon which the code is based is described in four papers: Stixrude and
Lithgow-Bertelloni (2005, 2011, 2022, 2024); see [Citation](/citation). It has been
illustrated with applications in further papers by us and our co-authors, listed under
[Applications](/citation#applications).

### The free energy

For each end-member the Helmholtz free energy is the sum of a cold part, which is
elasticity, and a thermal part, which is the vibration of the atoms about their sites, with
additional terms where a phase needs them: electronic, Landau, order-disorder and spin
contributions.

$$
F(V,T) = F_{\text{cold}}(V) + F_{\text{th}}(V,T) - F_{\text{th}}(V,T_0) + F_{\text{extra}}(V,T)
$$

The cold part is an expansion in Eulerian finite strain to third order, the Birch-Murnaghan
form; the thermal part is Debye, with the Debye temperature depending on volume through the
Grüneisen parameter and its own volume dependence *q*. The shear modulus is expanded in the
same strain to the same order. Every property is a derivative of *F*: pressure, bulk
modulus, thermal expansivity, heat capacity and the velocities come out of one function and
cannot contradict one another.

Solutions carry the configurational entropy of mixing over crystallographic sites and an
asymmetric excess energy with one size parameter per end-member. The compositions of the
solutions are unknowns: HeFESTo finds, at each pressure and temperature, which phases are
present, how much of each, and the composition of each, by minimizing the Gibbs free energy
under mass balance. Phase boundaries in a multicomponent system are therefore loops of
finite width, and partition coefficients are results, not inputs.

Iron is treated with its two valence states as distinct components and with the high-spin
to low-spin crossover of Fe²⁺ and Fe³⁺ as a contribution to the free energy whose
populations are solved for.

The complete formalism, and the data the parameters are fitted to, are in the four papers:
Stixrude and Lithgow-Bertelloni (2005, *GJI*) for the physical properties, (2011, *GJI*)
for the phase equilibria, (2022, *GJI*) for thermal expansivity, heat capacity and bulk
modulus including the metamorphic contributions, and (2024, *GJI*) for iron. The
parameters live in the [parameter files](/parameter-sets), not in the code. Full
references are on the [citation page](/citation).

## Significance for the geosciences community

Two primary uses of this code would be: 1) As a component of a fully compressible
convection code. The code can compute on an arbitrary pressure-temperature-composition
grid, all thermodynamic quantities relevant to a convection calculation, including the
density and enthalpy, including fully the influence of phase transformations. A lookup
table based on the thermodynamics code would be a natural starting point for exploring the
dynamics of realistic mantle mineralogical models. 2) Tests of hypothetical models of
mantle composition against seismological observations. The crucial feature of our code
that will permit central questions to be addressed more convincingly is the
self-consistent treatment of phase equilibria and physical properties. To our knowledge,
our code is the only one that accomplishes this along with the appropriate anisotropic
generalization that is critical for comparison with seismology.

## Benchmarks

The code has been tested against a code widely used in shallow mantle and crustal
applications: PERPLE_X by Connolly et al. (ETH) (Connolly, 2005, *EPSL*). In particular,
Connolly independently reproduced our published phase diagram of a lherzolitic composition
(Stixrude and Lithgow-Bertelloni, 2005a, 2011).

## Get it

<CardGroup cols={2}>
  <Card title="Code and parameter sets" icon="github" href="https://github.com/stixrude/HeFESToRepository">
    One repository, `stixrude/HeFESToRepository`: the code, the parameter sets, the
    benchmark, ready-made input files, the plotting script and the bulk-composition tool.
    [Install](/install) and [Run](/run).
  </Card>
  <Card title="Parameter sets" icon="database" href="/parameter-sets">
    Five calibrations, in `PAR/`. The current one is `inv010123`.
  </Card>
  <Card title="Lookup tables" icon="table" href="/tables">
    Basalt, depleted mantle, harzburgite and their mixtures on a fine grid.
  </Card>
  <Card title="Citation and license" icon="scale-balanced" href="/citation">
    Cite the four formalism papers and the parameter set used.
  </Card>
</CardGroup>

## Authors

Lars Stixrude and Carolina Lithgow-Bertelloni, Department of Earth, Planetary and Space
Sciences, UCLA, 2005–. The code is under active development; carbon- and hydrogen-bearing
phases, potassium and titanium, and melting are being added.

- [lstixrude@epss.ucla.edu](mailto:lstixrude@epss.ucla.edu), [Stixrude Group](https://sites.epss.ucla.edu/stixrude/)
- [clb@epss.ucla.edu](mailto:clb@epss.ucla.edu), [Lithgow-Bertelloni Group](https://sites.epss.ucla.edu/lithgow-bertelloni/)
