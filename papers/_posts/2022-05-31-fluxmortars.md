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
related:
  - slug: mortar_MPFA
    note: "extends the method to multipoint flux approximations."
  - slug: conservative_Stokes_Darcy
    note: "an iterative Stokes-Darcy solver with the normal flux as interface variable."
  - slug: robust-discretization
    note: "a flux-mortar method for flow in fractured porous media."
---

{% include paper-links.html %}

We investigate a domain decomposition technique for mixed finite element methods on non-matching grids, in which the flux is chosen as the mortar variable.

**Contributions**
- Well-posedness and error analysis in an abstract setting, with the flux-mortar incorporated through a discrete extension operator.
- A non-overlapping domain decomposition algorithm that reduces the problem to a positive definite interface problem.
- Applications to Darcy flow, with the normal flux as mortar variable, and to Stokes flow, with the velocity as mortar variable.

{% include related.html %}
