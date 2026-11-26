---
title: Modeling thermal-induced effects using coupled geomechanics-fluid flow simulators
# header: 
#   teaser: /assets/images/*.png
#   overlay_image: /assets/images/*.png
excerpt: Modeling thermal-induced effects using coupled geomechanics-fluid flow simulators
authors: S. Tveit, W.M. Boon, H.M. Nilsen, and T.H. Sandve
journal: ECMOR 2026, European Association of Geoscientists & Engineers
tags: 
    - TPSA
    - Biot
---

[Published version](https://doi.org/10.3997/2214-4609.202637080){: .btn .btn--info}
<!-- [ArXiv (open access)](https://arxiv.org/abs/2409.13273){: .btn .btn--success} -->

We compare the TPSA finite volume method to the virtual element method, in the context of thermal fluid flow on corner-point grids. In applications such as cold CO2 injection or thermal effects in petroleum reservoirs, thermal fluid flow can induce significant stress and displacement effects, which require a coupled fluid and geomechanics simulator on complex reservoir grids.

**Contributions**
- Two discretizations of the coupled poroelasticity equations:
  * The virtual element method (VEM), which handles general grids directly, including corner-point grids with pinch-outs and faults.
  * The two-point stress approximation (TPSA) finite volume method, which uses a minimal stencil and places degrees of freedom at the cell centers, so the coupling to finite volume reservoir simulators follows naturally.
- Both geomechanics solvers are coupled to the open-source reservoir simulator OPM Flow, giving a uniform framework for reservoir simulation with and without mechanical effects.
- Numerical experiments on injection scenarios with high temperature gradients, where thermal-induced geomechanical effects are predominant.

**Related:**
- [Coupling OPM Flow with TPSA](/papers/TPSA_OPM/): couples TPSA to OPM Flow for Biot poroelasticity on corner-point grids.
