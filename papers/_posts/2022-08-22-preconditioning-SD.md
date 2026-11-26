---
title: Norm-equivalent preconditioners for Stokes-Darcy
# header: 
#   teaser: /assets/images/*.png
#   overlay_image: /assets/images/*.png
excerpt: Robust monolithic solvers for the Stokes-Darcy problem with the Darcy equation in primal form
authors: W.M. Boon, T. Koch, M. Kuchta, K.-A. Mardal
journal: SIAM Journal on Scientific Computing 44(4), B1148-B1174
tags: 
    - Stokes-Darcy
    - preconditioners
---

[Published version](https://doi.org/10.1137/21M1452974){: .btn .btn--info}
[ArXiv (open access)](https://arxiv.org/abs/2110.07486){: .btn .btn--success}

We construct mesh-independent and parameter-robust monolithic solvers for the coupled Stokes-Darcy problem with the Darcy equation in primal form.

**Contributions**
- Three formulations, discretized with conforming and non-conforming finite element methods and finite volume methods.
- Robust preconditioners for each case, derived in a unified theoretical framework and using operators in fractional Sobolev spaces.
- Numerical experiments confirming parameter-robustness.

**Related:**
- [Preconditioning Stokes-Darcy without fractional operators](/papers/StokesDarcy_nofrac/): parameter-robust Stokes-Darcy preconditioners without fractional operators.
- [Norm-equivalent preconditioners for Biot-Stokes](/papers/preconditioning-Biot-Stokes/): robust preconditioners with fractional interface operators for the Biot-Stokes coupling.
