---
title: Momentum preserving neural network solvers for elasticity
full_title: "Neural network solvers for parametrized elasticity problems that conserve linear and angular momentum"
header: 
  teaser: /assets/images/papers/quiver2j0_splitted_3.png
  overlay_image: /assets/images/papers/quiver2j0_splitted_3.png
excerpt: "We propose neural network solvers for elasticity that conserve linear and angular momentum, using a spanning tree to construct a particular solution."
authors: W.M. Boon, N.R. Franco, A. Fumagalli
journal: Computer Methods in Applied Mechanics and Engineering, 437, 117759
tags: 
    - neural networks
    - spanning trees
    - weak symmetry
doi: 10.1016/j.cma.2025.117759
arxiv: 2410.06975
open_access: true
---

{% include paper-links.html %}

We consider the Arnold-Falk-Winther finite element triplet to discretize the stress, displacement, and rotation variables. Using a spanning tree, a *particular* solution $\sigma_f = Sf$ is rapidly constructed that balances body and boundary forces and is weakly symmetric. Since $S$ is a right-inverse of $B$, the operator $(I - SB)$ is a projection onto the kernel of $B$.

**Contributions**
- Two strategies are proposed to update the particular solution with a *homogeneous* solution:
    - A *Split* approach in which a neural network is trained to update the particular solution with $\tilde{\sigma}$, which is then projected onto the kernel of $B$:
    $$ \sigma = \sigma_f + (I - SB) \tilde{\sigma}$$
    - A *Corrected* strategy that trains a neural network to compute the stress directly as $\hat{\sigma}$ and we apply a correction:
    $$ \sigma = \sigma_f + (I - SB) (\hat{\sigma} - \sigma_f)$$
  In both cases, we have $B\sigma = B\sigma_f$ and thus it conserves linear and angular momentum.
- The Corrected approach is found to be more reliable overall.

**Related:**
- [Conservative neural network solvers for Darcy flow](/papers/ConservativeML/): applies the same particular/homogeneous splitting to mass conservation in Darcy flow.
- [Poincaré operators based on spanning trees](/preprints/Poincare/): generalizes the spanning tree construction to Hilbert complexes.
