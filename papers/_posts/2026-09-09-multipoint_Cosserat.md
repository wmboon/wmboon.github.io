---
title: Multipoint stress MFEM for Cosserat
full_title: "Multipoint stress mixed finite element methods for the linear Cosserat equations"
header: 
  teaser: /assets/images/papers/cosserat_sigma.jpeg
  overlay_image: /assets/images/papers/cosserat_sigma.jpeg
excerpt: "We propose four multipoint stress mixed finite element methods for the linear Cosserat equations that are stable in the limit of linear elasticity."
authors: W.M. Boon, A. Fumagalli, J.M. Nordbotten, I. Yotov
journal: Computers & Mathematics with Applications, 222, 69-88
tags: 
    - multipoint MFEM
    - Cosserat
doi: 10.1016/j.camwa.2026.08.017
arxiv: 2511.06861
open_access: true
---

{% include paper-links.html %}

We propose four multipoint stress mixed finite element methods for the linear Cosserat equations that are stable in the limit of linear elasticity.

**Contributions**
- The first two methods employ $BDM_1$ elements for the stress variables, and we propose two higher-order methods using $RT_1$ elements.
- Linear convergence is proven for all methods using a priori error estimates.
- For the methods based on $RT_1$ elements, we show quadratic convergence in some of the variables.
- Numerical experiments in 2D and 3D confirm the theoretical findings and we even observe higher orders of convergence than expected.

**Related:**
- [Mixed finite element methods for linear Cosserat equations](/papers/MFEMCosserat/): the mixed finite element methods that this work builds on.
