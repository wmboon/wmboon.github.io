---
title: Preconditioners for perturbed saddle-point problems
full_title: "Robust preconditioners for perturbed saddle-point problems and conservative discretizations of Biot's equations utilizing total pressure"
excerpt: "We develop robust solvers for a class of perturbed saddle-point problems arising from a second-order elliptic equation in mixed form and from the four-field formulation of Biot's consolidation problem."
authors: W.M. Boon, M. Kuchta, K.-A. Mardal, R. Ruiz-Baier
journal: SIAM Journal on Scientific Computing 43(4), B961-B983
tags: 
    - preconditioners
    - Biot
doi: 10.1137/20M1379708
arxiv: 2011.05236
open_access: false
related:
  - slug: mfem_Biot
    note: "parameter-robust preconditioners for a multipoint discretization of Biot poroelasticity."
  - slug: FittedNormsHL
    note: "parameter-robust preconditioners for the Hodge-Laplace problem as a perturbed saddle point problem."
  - slug: preconditioning-Biot-Stokes
    note: "robust preconditioners for Biot with total pressure, coupled to Stokes flow."
---

{% include paper-links.html %}

We develop robust solvers for a class of perturbed saddle-point problems arising from a second-order elliptic equation in mixed form and from the four-field formulation of Biot's consolidation problem.

**Contributions**
- Stability of the continuous problems using adequately weighted spaces.
- Well-posedness theory based on a Brezzi-Braess inf-sup condition.
- Preconditioners that are robust with respect to the relevant material parameters, demonstrated through numerical experiments.

{% include related.html %}
