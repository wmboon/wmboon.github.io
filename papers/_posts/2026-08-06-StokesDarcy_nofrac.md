---
title: Preconditioning Stokes-Darcy without fractional operators
full_title: "Parameter-robust preconditioners for the Stokes–Darcy coupled problem without fractional operators"
header: 
  teaser: /assets/images/papers/RT0-CR0.png
  overlay_image: /assets/images/papers/RT0-CR0.png
excerpt: "We consider a mixed formulation for the coupled Stokes-Darcy problem, without introducing an interface variable."
authors: W.M. Boon, X. Hu, X. Wang
journal: SIAM Journal on Scientific Computing, 48(4), A2206-A2232
tags: 
    - Stokes-Darcy
    - preconditioners
doi: 10.1137/25M1724821
arxiv: 2501.06369
open_access: false
---

{% include paper-links.html %}

We consider a mixed formulation for the coupled Stokes-Darcy problem, without introducing an interface variable. Using weighted norms, we analyze the problem and pay special attention to the cases in which one of the subproblems has solely essential (no-flux) boundary conditions.

**Contributions**
- Two finite element discretizations are considered, one based on Raviart-Thomas ($\mathbb{RT}_0$) and one based on Crouzeix-Raviart ($\mathbb{CR}_0$).
- In case of essential boundary conditions in one of the subdomains, the inf-sup constant becomes parameter-dependent. However, this is due to only one parameter-dependent eigenvalue in the system.
- A norm-equivalent preconditioner is proposed and we show that the effective condition number of the preconditioned system is independent of material and discretization parameters.

**Related:**
- [Norm-equivalent preconditioners for Stokes-Darcy](/papers/preconditioning-SD/): parameter-robust Stokes-Darcy preconditioners using fractional operators on the interface.
