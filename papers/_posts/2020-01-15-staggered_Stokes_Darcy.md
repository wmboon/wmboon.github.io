---
title: Coupling staggered-grid and MPFA for Stokes-Darcy problems
# header: 
#   teaser: /assets/images/*.png
#   overlay_image: /assets/images/*.png
excerpt: Coupling staggered-grid and MPFA finite volume methods for free flow/porous-medium flow problems
authors: M. Schneider, K. Weishaupt, D. Gläser, W.M. Boon, and R. Helmig
journal: Journal of Computational Physics 401, 109012
tags: 
    - Stokes-Darcy
---

[Published version](https://doi.org/10.1016/j.jcp.2019.109012){: .btn .btn--info}
[ArXiv (open access)](https://arxiv.org/abs/1902.02568){: .btn .btn--success}

We propose a discretization for models that couple free flow with porous medium flow. A staggered-grid finite volume method is used for the Stokes equations in the free-flow domain and an MPFA finite volume method for Darcy flow in the porous medium.

**Contributions**
- After a single refinement in the free-flow domain, the degrees of freedom are located such that the two schemes couple naturally.
- Numerical experiments showing stability in the presence of anisotropy and good agreement with existing methods.

**Related:**
- [A mortar method for Stokes-Darcy problems](/papers/mortar_Stokes_Darcy/): couples the MAC (staggered-grid) scheme for Stokes with mixed finite elements for Darcy.
