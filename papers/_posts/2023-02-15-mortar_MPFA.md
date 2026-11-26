---
title: Flux-mortars with MPFA
# header: 
#   teaser: /assets/images/midirom_papers/pressure.png
#   overlay_image: /assets/images/midirom_papers/pressure.png
excerpt: Flux-mortar mixed finite element methods with multipoint flux approximation
authors: W.M. Boon, D. Gläser, R. Helmig, I. Yotov
journal: Computer Methods in Applied Mechanics and Engineering 405, 115870
tags: 
    - mortar methods
    - MiDiROM
---

[Published version](https://doi.org/10.1016/j.cma.2022.115870){: .btn .btn--info}
[ArXiv (open access)](https://doi.org/10.48550/arXiv.2211.16897){: .btn .btn--success}

We develop the flux-mortar mixed finite element method for Darcy flow, using the multipoint flux approximation (MPFA) on each subdomain. The normal flux on the subdomain interfaces is the mortar variable, which weakly imposes continuity of pressure.

**Contributions**
- Subdomain problems that are positive definite, cell-centered pressure systems.
- Well-posedness and error analysis, by rewriting the method as a mixed finite element method with a quadrature rule.
- A non-overlapping domain decomposition algorithm that reduces the system to an interface problem for the flux-mortar, with an efficient interface preconditioner.
- Numerical experiments on general grids, including flow in complex porous media.

**Related:**
- [The flux-mortar mixed finite element method](/papers/fluxmortars/): the general method that this work builds on.
