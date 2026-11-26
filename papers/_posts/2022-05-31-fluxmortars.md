---
title: The flux-mortar mixed finite element method
full_title: "Flux-mortar mixed finite element methods on non-matching grids"
excerpt: "We investigate a domain decomposition technique for mixed finite element methods on non-matching grids, in which the flux is chosen as the mortar variable."
authors: W.M. Boon, D. Gläser, R. Helmig, I. Yotov
journal: SIAM Journal on Numerical Analysis 60(3), 1193-1225
tags: 
    - mortar methods
doi: 10.1137/20M1361407
arxiv: 2008.09372
open_access: false
---

{% include paper-links.html %}

We investigate a domain decomposition technique for mixed finite element methods on non-matching grids, in which the flux is chosen as the mortar variable.

**Contributions**
- Well-posedness and error analysis in an abstract setting, with the flux-mortar incorporated through a discrete extension operator.
- A non-overlapping domain decomposition algorithm that reduces the problem to a positive definite interface problem.
- Applications to Darcy flow, with the normal flux as mortar variable, and to Stokes flow, with the velocity as mortar variable.

**Related:**
- [Flux-mortars with MPFA](/papers/mortar_MPFA/): extends the method to multipoint flux approximations.
- [A mass conservative iterative solver for Stokes-Darcy](/papers/conservative_Stokes_Darcy/): an iterative Stokes-Darcy solver with the normal flux as interface variable.
- [A finite element method for flow in fractured porous media](/papers/robust-discretization/): a flux-mortar method for flow in fractured porous media.
