---
title: An Adaptive Penalty Method for Inequality Constrained Minimization Problems
full_title: "An adaptive penalty method for inequality constrained minimization problems"
excerpt: "We propose an adaptive penalty method that gradually becomes the primal-dual active set method as the residual of the iterate decreases."
authors: W.M. Boon, J.M. Nordbotten
journal: Numerical Mathematics and Advanced Applications ENUMATH 2019 Springer, Cham, 155-164
doi: 10.1007/978-3-030-55874-1_14
arxiv: 2201.02425
open_access: false
---

{% include paper-links.html %}

The primal-dual active set method can be seen as the limit of a sequence of penalty formulations. Using this perspective, we propose an adaptive penalty method (APM) that gradually becomes the active set method as the residual of the iterate decreases.

**Contributions**
- The APM combines the ease of implementation of penalty methods with the exact imposition of inequality constraints of the active set method.
- The scheme can be considered a quasi-Newton method in which the Jacobian is approximated using a penalty parameter.
- This spatially varying parameter is chosen at each iteration by solving an auxiliary problem.
