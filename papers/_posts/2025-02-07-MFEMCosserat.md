---
title: Mixed finite element methods for linear Cosserat equations
full_title: "Mixed finite element methods for linear Cosserat equations"
header: 
  teaser: /assets/images/papers/superconvergence_k1_example_1.png
  overlay_image: /assets/images/papers/superconvergence_k1_example_1.png
excerpt: "We propose two families of mixed finite element discretizations for the linear Cosserat equations."
authors: W.M. Boon, O. Durán, J.M. Nordbotten
journal: SIAM Journal on Numerical Analysis 63(1), 306-333
tags: 
    - Cosserat
    - differential complexes
doi: 10.1137/24M1648387
arxiv: 2403.15136
open_access: true
---

{% include paper-links.html %}

Cosserat materials form an extension of linearized elasticity by relaxing the symmetry condition on the stress tensor. With the additional rotation and couple stress variables, the Cosserat equations form a saddle point problem in four variables, which corresponds to a well-posed Hodge-Laplace problem on the Cosserat complex.

**Contributions**
- Two families of mixed finite element discretizations are proposed:
  * The *strongly coupled* spaces form a subcomplex of the Cosserat complex.
  * The *weakly coupled* spaces can be used if the equations degenerate to linearized elasticity. They utilize tuples of $\mathbb{RT}_0$ for the stress tensors.
- Optimal convergence is shown theoretically and numerically for both families.

**Related:**
- [Multipoint stress MFEM for Cosserat](/papers/multipoint_Cosserat/): multipoint stress variants of these methods.
- [MFEM and TPSA Finite Volume Methods for Linearized Elasticity and Cosserat Materials](/proceedings/TPSA_Cosserat/): compares mixed finite elements and TPSA for Cosserat materials.
