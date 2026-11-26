---
title: Flux-mortars with MPFA
full_title: "Flux-mortar mixed finite element methods with multipoint flux approximation"
excerpt: "We develop the flux-mortar mixed finite element method for Darcy flow, using the multipoint flux approximation (MPFA) on each subdomain."
authors: W.M. Boon, D. Gläser, R. Helmig, I. Yotov
journal: Computer Methods in Applied Mechanics and Engineering 405, 115870
tags: 
    - mortar methods
    - MiDiROM
doi: 10.1016/j.cma.2022.115870
arxiv: 2211.16897
open_access: false
---

{% include paper-links.html %}

We develop the flux-mortar mixed finite element method for Darcy flow, using the multipoint flux approximation (MPFA) on each subdomain. The normal flux on the subdomain interfaces is the mortar variable, which weakly imposes continuity of pressure.

**Contributions**
- Subdomain problems that are positive definite, cell-centered pressure systems.
- Well-posedness and error analysis, by rewriting the method as a mixed finite element method with a quadrature rule.
- A non-overlapping domain decomposition algorithm that reduces the system to an interface problem for the flux-mortar, with an efficient interface preconditioner.
- Numerical experiments on general grids, including flow in complex porous media.

**Related:**
- [The flux-mortar mixed finite element method](/papers/fluxmortars/): the general method that this work builds on.
