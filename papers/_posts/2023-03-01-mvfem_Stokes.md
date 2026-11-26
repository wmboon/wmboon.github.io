---
title: Multipoint MFEM for Stokes flow
full_title: "A multipoint vorticity mixed finite element method for incompressible Stokes flow"
header: 
  teaser: /assets/images/midirom_papers/Picture2.png
  overlay_image: /assets/images/midirom_papers/Picture2.png
excerpt: "We rewrite the Stokes equations as a vector Laplacian and reformulate the equations in terms of vorticity, velocity, and pressure."
authors: W.M. Boon, A. Fumagalli
journal: Applied Mathematics Letters 137, 108498
tags: 
  - MiDiROM
  - differential complexes
  - multipoint MFEM
doi: 10.1016/j.aml.2022.108498
open_access: true
---

{% include paper-links.html %}

We rewrite the Stokes equations as a vector Laplacian and reformulate the equations in terms of vorticity, velocity, and pressure. The equations are discretized using low-order finite element spaces that conform to the de Rham complex, and a low-order quadrature rule eliminates the vorticity, leaving the Raviart-Thomas finite element pair of lowest order.

{% include figure image_path="/assets/images/midirom_papers/deRham_Stokes.png" caption="The three finite elements used for the vorticity, velocity, and pressure in 3D. The vorticity space (yellow) is eliminated through a structure-preserving quadrature rule." %}

**Contributions**
- First order (optimal) convergence is shown in $H(curl) \times H(div) \times L^2$.
- The pressure is invariant to the use of the quadrature rule.
- In 2D, the vorticity variable is invariant and converges quadratically.
- The flow field is pointwise solenoidal and the method is pressure robust.

{% include figure image_path="/assets/images/midirom_papers/Picture3.png" caption="Stokes flow calculated using the multipoint vorticity method with a rotational forcing term. The velocity is superimposed on the vorticity on the left and the right shows the pressure." %}

**Related:**
- [Multipoint MFEM for Biot poroelasticity](/papers/mfem_Biot/): the same structure-preserving quadrature technique, applied to Biot poroelasticity.
