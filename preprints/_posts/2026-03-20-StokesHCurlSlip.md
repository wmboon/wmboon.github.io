---
title: Slip boundary conditions for H(curl)-based Stokes
full_title: "H(curl)-based approximation of the Stokes problem with slip boundary conditions"
permalink: /StokesHcurlSlip
header: 
  teaser: /assets/images/papers/LidDrivenCavity2D.png
  overlay_image: /assets/images/papers/LidDrivenCavity2D.png
excerpt: "We enforce Navier-slip boundary conditions for a formulation of the Stokes problem with the velocity in H(curl), by treating them as a Robin boundary condition."
authors: W.M. Boon, R. Hiptmair, W. Tonnon, E. Zampa
journal: 
tags: 
    - Stokes
arxiv: 2407.13353
---

{% include paper-links.html %}

We consider a formulation for the Stokes problem in which the velocity is sought in H(curl). Enforcing Navier-slip boundary conditions in the H(curl)-based setting is non-trivial, but it can be done by considering it as a Robin boundary condition.

**Contributions**
- We prove well-posedness of the continuous problem using compact perturbation theory.
- The discrete problem is analyzed using a curl-preserving lifting operator and we derive a priori error estimates for the discrete solution.
- Numerical results validate the predicted convergence rates.

**Related:**
- [No-slip boundary conditions for H(curl)-based Stokes](/papers/StokesHCurlNoSlip/): the companion study on no-slip conditions.
