---
title: A mortar method for Stokes-Darcy problems
full_title: "A mortar method for the coupled Stokes-Darcy problem using the MAC scheme for Stokes and mixed finite elements for Darcy"
header: 
  teaser: /assets/images/papers/heterogeneous.png
  overlay_image: /assets/images/papers/heterogeneous.png
excerpt: "We discretize the Stokes equations with the Marker-and-Cell (MAC) method and Darcy flow using the Raviart-Thomas pair, and couple the two schemes through a Lagrange multiplier on the Stokes-Darcy interface that enforces flux continuity."
authors: W.M. Boon, D. Gläser, R. Helmig, K. Weishaupt, I. Yotov
journal: Computational Geosciences 28, 413–430
tags: 
    - Stokes-Darcy
    - MiDiROM
    - mortar methods
doi: 10.1007/s10596-023-10267-6
arxiv: 2402.10615
open_access: false
---

{% include paper-links.html %}

We discretize the Stokes equations with the Marker-and-Cell (MAC) method and Darcy flow using the Raviart-Thomas pair, and couple the two schemes through a Lagrange multiplier on the Stokes-Darcy interface that enforces flux continuity.

**Contributions**
- We analyze the MAC scheme by interpreting it as a conforming mixed finite element method on a staggered grid.
- We show that the discrete system is well-posed and provide a priori error estimates.
- The analytical results are validated by three numerical test cases.

**Related:**
- [A mass conservative iterative solver for Stokes-Darcy](/papers/conservative_Stokes_Darcy/): an iterative Stokes-Darcy solver with the normal flux as interface variable.
- [Coupling staggered-grid and MPFA for Stokes-Darcy problems](/papers/staggered_Stokes_Darcy/): couples a staggered-grid scheme for Stokes with an MPFA finite volume method for Darcy.
