---
title: A finite element method for flow in fractured porous media
full_title: "Robust discretization of flow in fractured porous media"
excerpt: "We propose a discretization of flow in fractured porous media based on the mixed finite element method and mortar methods, in which the normal fluxes are the mortar variable."
authors: W.M. Boon, J.M. Nordbotten, I. Yotov
journal: SIAM Journal on Numerical Analysis 56(4), 2203-2233
tags: 
    - mortar methods
    - mixed-dimensional
doi: 10.1137/17M1139102
arxiv: 1601.06977
open_access: false
---

{% include paper-links.html %}

Flow in fractured porous media is challenging to discretize because of the disparate scales and complex geometry. We propose a discretization based on the mixed finite element method and mortar methods, in which the normal fluxes are the mortar variable.

**Contributions**
- A mixed finite element formulation that couples the flow in the fractures with the surrounding domain with a strong notion of mass conservation.
- Handles complex, non-matching grids, fracture intersections and terminations, and spatially varying apertures, in both 2D and 3D.
- A priori analysis showing optimal convergence with respect to the chosen mixed finite element spaces, confirmed by numerical examples.

**Related:**
- [A unified approach to discretizing flow in fractured porous media](/papers/unified-approach/): generalizes this method to arbitrary discretization methods.
- [The flux-mortar mixed finite element method](/papers/fluxmortars/): the normal flux as mortar variable in a general domain decomposition setting.
