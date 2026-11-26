---
title: A unified approach to discretizing flow in fractured porous media
# header: 
#   teaser: /assets/images/*.png
#   overlay_image: /assets/images/*.png
excerpt: Unified Approach to Discretization of Flow in Fractured Porous Media
authors: J.M. Nordbotten, W.M. Boon, A. Fumagalli, E. Keilegavlen
journal: Computational Geosciences 23(1), 225-237
tags: 
    - mixed-dimensional
---

[Published version (open access)](https://doi.org/10.1007/s10596-018-9778-9){: .btn .btn--success}
[ArXiv (open access)](https://arxiv.org/abs/1802.05961){: .btn .btn--success}

We introduce a mortar-based approach to discretizing flow in fractured porous media, the *mixed-dimensional flux coupling scheme*. The formulation does not depend on the discretizations used in the porous medium and in the fractures, so fractured geometries can be integrated into any existing discretization framework.

**Contributions**
- Several existing discretization approaches for fractured porous media are special cases of this scheme.
- An abstract stability theory that gives explicit guidance on the grids used for the fractures and the porous medium, depending on the chosen discretization methods.
- Numerical examples in 2D and 3D with two-point and multipoint flux finite volumes, Lagrangian, mixed, and virtual elements, all giving stable and convergent schemes.

**Related:**
- [A finite element method for flow in fractured porous media](/papers/robust-discretization/): the mortar method, using mixed finite elements, that this work generalizes.
