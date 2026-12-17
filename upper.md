# A universal finite upper bound

For a fixed three-site primitive spectrum, all competitors have the [same translation lattice up to isometry](reciprocal.md). Rotate, reflect and rescale the **direct** lattice using a shortest vector and a reduced companion, so it has basis
$$
 (1,0),\quad (t,h),\qquad 0\le t\le1/2,\qquad h\ge\sqrt{3}/2 .
$$
The rescaling depends only on this lattice. For any offset $v$ write $\nu_v=\sum_{\ell\in\Lambda}\delta_{|\ell+v|^2}$. Subtract $\nu_0$ from the measured data and multiply by $3/2$. What remains is the sum of the three edge measures $\nu_v$ (one per unordered edge since $\nu_{-v}=\nu_v$).

## A finite list for some edge

Suppose a remaining sum consists of $k$ edges. Its first squared distance $D$ is at most $(1+h^2)/4$: move any offset vertically into $[-h/2,h/2]$ by shifts of the second basis vector, then horizontally into $[-1/2,1/2]$. Choose an edge realizing $D$ and a shortest representative $(x,y)$ of it. Necessarily $|x|\le1/2$ by horizontal minimality. Another translate in this row gives a second entry, possibly equal in value, at
$$
 D+\delta,\qquad \delta=1-2|x|\in[0,1].
$$
Knowing that entry fixes $|x|$ and $|y|=\sqrt{D-x^2}$, hence gives at most two offsets up to overall inversion. We need not assume that the second entry is the very next peak, nor which row supplies the minimum.

The band $[D,D+1]$ meets at most three rows of each offset, since $2\sqrt{D+1}\le\sqrt{h^2+5}<3h$. Within each row the distinct squared horizontal coordinates of a shifted integer line are
$$
 s^2,\quad (1-s)^2,\quad(1+s)^2,\quad(2-s)^2,\ldots
$$
after sorting and removing repetitions, where $0\le s\le1/2$. Even allowing three entries, there are at most two **distinct** squared values in a unit-width interval. For $0<s<1/2$ any three consecutive entries span at least $1+2s>1$ (the alternating subsequence from $1-s$ spans at least $3-2s$). The cases $s=0,1/2$ follow immediately after merging repeats. This leaves at most $6k$ possible values of $\delta$, including zero, and at most $12k$ choices for this edge up to inversion.


Choose this first edge ($k=3$), subtract its full translated measure, and repeat with the remaining two edges. Two distinct edges in a three-vertex motif share a vertex. Place that vertex at zero and orient the first edge by overall inversion; either relative sign of the second is allowed. Thus the number of classes is bounded by
$$
 (12\cdot3)(12\cdot2)\cdot2=1728.
$$
Overcounting, ignoring consistency with the third edge and discarding infeasible choices are harmless. This bound is uniform even for arbitrarily long thin cells.

## When individual reciprocal directions are resolved

If the reciprocal lattice has no equal-length vectors except opposite pairs, any three-site motif is determined. The data then give every $W(x)$ separately. These are the Fourier coefficients of the finite torus measure on the nine ordered differences, so the difference multiset is fixed by Fourier uniqueness (trigonometric polynomials are uniformly dense). Remove the three zero terms. Each of the three unordered edges gives one opposite pair, with a double entry if the offset has order two on the torus.

Indeed a directed cycle of edges $u,v,w$ sums to zero in the torus. Two choices of signs on the same three opposite pairs preserving this condition agree up to inversion: after an overall sign, they differ on at most one edge, which must then have order two. Arbitrary permutations of a zero-sum triple give congruent motifs, since cyclic permutations change the starting vertex and reversal combined with negation reverses the traversal. This proves uniqueness for such lattices regardless of accidental motif symmetries. Multiple reciprocal directions of equal length matter even if each separate site list is retained, as the [example](example.md) shows.

