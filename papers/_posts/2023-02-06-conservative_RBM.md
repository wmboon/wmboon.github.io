---
title: Reduced Basis Methods with local mass conservation
full_title: "A reduced basis method for Darcy flow systems that ensures local mass conservation by using exact discrete complexes"
header: 
  teaser: /assets/images/midirom_papers/case3_sol.png
  overlay_image: /assets/images/midirom_papers/case3_sol.png
excerpt: "We propose a reduced basis method for Darcy flow that conserves mass locally, by writing the flux as a locally conservative particular solution plus the curl of a potential field."
authors: W.M. Boon, A. Fumagalli
journal: Journal of Scientific Computing 94(3), 64
tags: 
  - MiDiROM
  - mixed-dimensional
  - differential complexes
doi: 10.1007/s10915-023-02119-3
open_access: true
---

{% include paper-links.html %}

The difference between two locally conservative flux fields is solenoidal and therefore given by the curl of a potential field. We use this to propose a three-step solution procedure:
  1. Given $f$, use a locally conservative scheme such as the TPFA finite volume method to find a $q_f$ that solves the mass balance equation: $\nabla \cdot q_f = f$.
  2. Solve for the potential $r$ by solving a curl-curl problem.
  3. Set $q = q_f + \nabla \times r$ and post-process the pressure $p$.

{% include figure image_path="/assets/images/midirom_papers/RBM.png" caption="Three test cases solved using the reduced basis method. In each case, mass is conserved locally up to machine precision." %}

**Contributions**
- The second step can be approximated using a Reduced Basis Method.
- The solution is locally conservative regardless of the accuracy of the reduced basis method. This can be shown as follows:
$$\nabla \cdot q = \nabla \cdot q_f + \nabla \cdot (\nabla \times r) = \nabla \cdot q_f = f.$$
- The original saddle point problem is reduced to three smaller, symmetric positive definite systems.
- The procedure is valid for mixed-dimensional fracture flow by using the mixed-dimensional curl operator.

**Related:**
- [Conservative neural network solvers for Darcy flow](/papers/ConservativeML/): the same splitting, with a neural network instead of a reduced basis method for the homogeneous part.
- [Mixed-dimensional exterior calculus](/papers/MDexteriorcalculus/): mixed-dimensional differential operators, including the curl.
