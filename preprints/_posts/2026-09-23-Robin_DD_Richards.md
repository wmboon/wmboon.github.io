---
title: Domain Decomposition for Richards' flow in mixed form
full_title: "Linear Robin-type domain decomposition scheme for mixed formulation of Richards' equation"
header: 
  teaser: /assets/images/papers/watertable_T_0.22.png
  overlay_image: /assets/images/papers/watertable_T_0.22.png
excerpt: "We introduce the mLRDD-scheme, a new domain decomposition scheme for Richards' equation in heterogeneous media."
authors: Å.v.B. Synnevåg, W.M. Boon, F.A. Radu, S.E. Gasda
journal: 
tags: 
    - domain decomposition
    - water table
arxiv: 2609.26478
---

{% include paper-links.html %}

We introduce the mLRDD-scheme, a new domain decomposition scheme for Richards' equation in heterogeneous media. It combines non-overlapping domain decomposition, L-scheme linearization, and mixed finite elements to solve Richards' equation across domains with sharply contrasting materials, splitting the problem along material interfaces via a Robin-type coupling condition.

**Contributions**
- Under mild conditions on the timestep, stabilization parameter, and Robin parameter, we show convergence of flux, saturation, and pressure, with continuity of flux and pressure recovered across interfaces in the limit.
- 2D and 3D tests (including a realistic multi-material benchmark) confirm first-order convergence and show the mLRDD-scheme is more robust than monolithic Newton/Picard methods, with parallelization giving substantial runtime savings on larger, more heterogeneous problems.

**Related:**
- [Modeling water table evolution](/papers/efficientwatertable/): water table evolution modeling.
