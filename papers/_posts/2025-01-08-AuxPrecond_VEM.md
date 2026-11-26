---
title: Auxiliary space preconditioners for Virtual Elements
full_title: "Nodal auxiliary space preconditioners for mixed virtual element methods"
header: 
  teaser: /assets/images/papers/DeRhamDodecaFinal.png
  overlay_image: /assets/images/papers/DeRhamDodecaFinal.png
excerpt: "We generalize the Hiptmair-Xu auxiliary space preconditioner to the Virtual Element Method on polyhedral grids."
authors: W.M. Boon, E. Nilsson
journal: "ESAIM: Mathematical Modelling and Numerical Analysis, 59(1), 363-387"
tags: 
    - auxiliary space
    - differential complexes
    - preconditioners
doi: 10.1051/m2an/2024081
open_access: true
---

{% include paper-links.html %}

In short, we generalize the Hiptmair-Xu auxiliary space preconditioner to the Virtual Element Method on polyhedral grids.

**Contributions**
- The Virtual Element spaces form a discrete differential complex.
- We derive a regular decomposition of the edge and face Virtual Element spaces in terms of the nodal space and high-frequency terms, from which we construct an auxiliary space preconditioner.
- We show theoretically and numerically that the preconditioner is robust with respect to the mesh size $h$.
- Numerical experiments show that the preconditioner is robust with respect to large aspect ratios. It therefore shows potential for problems in which the mesh is naively adapted to conform to interfaces or inclusions.

**Related:**
- [Mixed-dimensional auxiliary space preconditioners](/papers/MD_aux_precond/): Hiptmair-Xu auxiliary space preconditioners for mixed-dimensional problems.
- [Poincaré operators based on spanning trees](/preprints/Poincare/): auxiliary space preconditioners based on spanning tree decompositions.
