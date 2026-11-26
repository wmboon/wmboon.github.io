---
title: A mass conservative iterative solver for Stokes-Darcy
# header: 
#   teaser: /assets/images/*.png
#   overlay_image: /assets/images/*.png
excerpt: A Parameter-Robust Iterative Method for Coupled Stokes-Darcy Models Retaining Local Mass Conservation
authors: W.M. Boon
journal: "ESAIM: Mathematical Modelling and Numerical Analysis 54(6), 2045-2067"
tags: 
    - mortar methods
    - Stokes-Darcy
---

[Published version](https://doi.org/10.1051/m2an/2020035){: .btn .btn--info}
[ArXiv (open access)](https://arxiv.org/abs/2209.13421){: .btn .btn--success}

We consider coupled Stokes-Darcy flow in which the coupling is enforced by introducing a single interface variable representing the normal flux. The problem is reduced to an interface problem in terms of this flux, which we solve iteratively such that mass is conserved at each iteration.

**Contributions**
- Well-posedness of the reduced interface problem in appropriately weighted norms.
- A preconditioner based on these weighted norms, making the iterative scheme robust with respect to material and discretization parameters.
- Applicable to a wide range of locally conservative discretizations, illustrated with mixed finite element methods.

**Related:**
- [The flux-mortar mixed finite element method](/papers/fluxmortars/): the normal flux as mortar variable in a general domain decomposition setting.
- [A mortar method for Stokes-Darcy problems](/papers/mortar_Stokes_Darcy/): a Stokes-Darcy coupling through an interface flux variable, using MAC and Raviart-Thomas.
