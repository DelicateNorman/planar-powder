# Recovering the periods: the first visible radius

We prove the fixed-$p$ lattice statement in [the claims](results.md) for $p=2,3$. The mass of $\mu_C$ through squared radius $T$ divided by $\pi T$ tends to $p/\operatorname{area}(\Lambda)$, by counting translated cells meeting the boundary. Hence the scale is known; rescale to area one. Put
$$
 L=\Lambda^*=\{x:\langle x,\Lambda\rangle\subset\mathbb Z\},
 \qquad W(x)=\left|\sum_j e^{2\pi i\langle x,u_j\rangle}\right|^2.
$$
We know the reciprocal squared radii and their total weights, in the following convention: at every positive squared length sum $W(x)$ over **one representative per opposite pair**. Indeed Poisson summation gives
$$
 \int e^{-\pi t r}\,d\mu_C(r)
 =\frac{1}{pt}\sum_{x\in L} W(x)e^{-\pi |x|^2/t}.
$$
This follows by expanding the periodic Gaussian sum in a Fourier series, using the transform of a Gaussian. The nonzero coefficients grouped by length are unique: if two expansions differ, isolate the first difference as $t\downarrow0$ using absolute convergence. Only positive total weights give visible radii. The lattice $L$ has area one.

## Extinction rules

Call $x$ dark if $W(x)=0$. For two sites this means the two phases are opposite; for three they are the three cube roots of unity since they have unit modulus, include 1 and sum to zero. The weights at $kx$ are then zero unless $p$ divides $k$, in which case they are $p^2$.

If $x$ is dark, then for **every** $y$ completing it to a lattice basis,
$$
 0<W(y)<p^2,\qquad \sum_{i=0}^{p-1} W(y+i x)=p^2 .
$$

In fact a second dark direction in this basis would give the same ordering of roots as at $x$ up to raising to a fixed power, since $p=2$ or $3$ and the first phase is 1. This also happens for the zeroth power if the second direction has weight $p^2$. In either case the offsets in the dual coordinates $(x\cdot u,y\cdot u)$ form a subgroup of order $p$ modulo integers. This would enlarge the translation lattice, contrary to primitivity. The sum formula follows by finite character orthogonality.

## Reduced coordinates and alternatives

Choose a shortest vector $x$, complete it to a basis $x,y$, and reduce the horizontal part of $y$ modulo $x$, changing signs and orthogonal coordinates as needed. A shortest vector is primitive, so this completion exists. Write
$$
 x=(\sqrt r,0),\qquad y=(\tau\sqrt r,1/\sqrt r),
 \qquad 0\le\tau\le\tfrac12,\qquad s=|y|^2=1/r+\tau^2 r.
$$
Here $r\le s$ implies $r\le g:=2/\sqrt3$. Vectors in rows $\pm k$ (absolute coefficient $k$ on $y$) have squared norm at least $k^2/r$. Row 1 up to sign consists of $y+jx$, of squared length $1/r+(\tau+j)^2r$. In particular the second independent minimum is $s$, since $s<4/r$. The next two candidate values there are
$$
 c=s+(1-2\tau)r,\qquad d=s+(1+2\tau)r
$$
for $y-x$ and $y+x$. Ties are counted, including $y-2x$ at $d$ if $\tau=1/2$.


Let $M$ be the first positive **visible squared length**. If $M=r$, choose a visible shortest vector as $x$. Otherwise the shortest pair is unique, $x$ is dark and $M=\min(s,p^2r)$. We consider separately [small $M$](short.md) and [large $M$](long.md).

We will repeatedly use one fact: the two squared lengths $M,Q$ of any basis determine a unit-area lattice up to isometry. Its Gram off-diagonal has absolute value $\sqrt{M Q-1}$, with either sign equivalent by a basis sign change. This works even if the terms giving those lengths have not been individually resolved in the data.

