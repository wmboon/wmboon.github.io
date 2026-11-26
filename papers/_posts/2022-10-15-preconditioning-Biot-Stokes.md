---
title: Norm-equivalent preconditioners for Biot-Stokes
full_title: "Parameter-robust methods for the Biot–Stokes interfacial coupling without Lagrange multipliers"
excerpt: "We consider the monolithic coupling between the free flow of a viscous fluid and a deformable porous medium, separated by an interface."
authors: W.M. Boon, M. Hornkjøl, M. Kuchta, K.-A. Mardal, R. Ruiz-Baier
journal: Journal of Computational Physics 67, 111464
tags: 
    - preconditioners
    - Biot
doi: 10.1016/j.jcp.2022.111464
arxiv: 2111.05653
open_access: false
---

{% include paper-links.html %}

We consider the monolithic coupling between the free flow of a viscous fluid and a deformable porous medium, separated by an interface. We propose a finite element scheme for the five-field formulation of the coupled Stokes-Biot problem. The coupling is done without Lagrange multipliers.

**Contributions**
- Inf-sup conditions and stability that are robust in all material parameters.
- Robust preconditioners using weighted operators in fractional Sobolev spaces at the interface.
- Test cases including interfacial flow in the brain.

**Related:**
- [Preconditioners for perturbed saddle-point problems](/papers/perturbedsaddlepoints/): robust preconditioners for the total pressure formulation of Biot's equations.
- [Norm-equivalent preconditioners for Stokes-Darcy](/papers/preconditioning-SD/): robust preconditioners with fractional interface operators for Stokes-Darcy.
