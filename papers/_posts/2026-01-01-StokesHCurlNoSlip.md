---
title: No-slip boundary conditions for H(curl)-based Stokes
full_title: "H(curl)-based approximation of the Stokes problem with weakly enforced no-slip boundary conditions"
header: 
  teaser: /assets/images/papers/nitscheFlowAroundCylinder1.png
  overlay_image: /assets/images/papers/nitscheFlowAroundCylinder1.png
excerpt: "We impose no-slip boundary conditions weakly, using Nitsche's method, for a formulation of the Stokes problem with the velocity in H(curl)."
authors: W.M. Boon, W. Tonnon, E. Zampa
journal: Computer Methods in Applied Mechanics and Engineering 448, 118484
tags: 
    - Stokes
doi: 10.1016/j.cma.2025.118484
arxiv: 2508.02861
open_access: true
---

{% include paper-links.html %}

We consider a formulation for the Stokes problem in which the velocity is sought in H(curl).
The tangential trace is well-defined in this space, but if we impose zero tangential velocity as an essential boundary condition, then the system is not guaranteed to be well-posed. 

Instead, we propose to impose the no-slip condition weakly using Nitsche's method.

**Contributions**
- Using mesh-dependent norms, we show stability of the resulting discrete system and derive a priori error estimates. These estimates are improved in $L^2$ using duality techniques.
- The optimal convergence of the velocity is shown both theoretically and numerically.
- The pressure, on the other hand, exhibits a half order convergence loss, in agreement with the theoretical estimates.

**Related:**
- [Slip boundary conditions for H(curl)-based Stokes](/StokesHcurlSlip): the companion study on Navier-slip conditions.
