# First visible squared length at most $2/\sqrt3$

Use the [notation and extinction rules](reciprocal.md), and denote the first weight by $w$. The exceptional possibility here is a dark shortest $x$ with $M=p^2r$. In this case
$$
 s\ge p^2/M\ge3M,
$$
so the first peak comes only from $p x$, $w=p^2$, and we can subtract weight $p^2$ at each $k^2 M$, $k\ge1$. The first remaining squared length is $s$ since $y$ is visible. This determines the lattice from $r=M/p^2$ and $s$. We must distinguish this case from all others.

## $M<1$

The only alternative is a unique shortest pair with $r=M$ and $W(x)>0$. Indeed if $M=s$ then $M^2\ge rs\ge1$. In the alternative there is at least one visible row-1 length in
$$
 I=[1/M,1/M+M]
$$
since $y,y-x$ form a basis and cannot both be dark. No higher row meets this interval. If $w=p^2$, the line through $x$ contributes exactly $p^2$ at each $k^2 M$. Subtract this line: in the alternative we have a residual peak in $I$ but in the exceptional case none, since $p^2/M>1/M+M$.

Now assuming the alternative, any observed length in $I$ not of the form $k^2 M$ supplies the second member of a basis together with $x$. If none exists, $I$ contains at most one such line value since its width is $M$, and the guaranteed row-1 peak must have that value. This again determines the lattice, without having to infer unmeasured harmonics from $W(x)$.

## $1\le M\le g$

Write $Q$ for the next distinct visible squared length. If $Q<3M$, then $M,Q$ occur on some basis. Here is the verification, which also locates the possibilities for $Q\ge3M$.

* If $M=r<s$, one of $y,y-x$ is visible so $Q\le1/M+M\le2M$. There is no higher row before $4/M\ge3M$, nor a nontrivial multiple of $x$ before $4M$.
* If $M=s>r$ and $x$ is dark with $M<p^2r$, all row-1 terms are visible. The line's first visible multiple has squared length $p^2r\ge4/M\ge3M$. For $\tau<1/2$ we have $Q=c<2M$; use $y,y-x$. At $\tau=1/2$, $Q=d=M+2r<3M$; use $y,y+x$. Again no higher row intervenes.
* For $M=r=s$, the shape is fixed by $M$ and unit area. If $Q<3M$, neither a multiple nor a higher row can intervene. For $\tau<1/2$, the only possibilities are $c,d$ (the remaining row-1 lengths are at least $s+(4-4\tau)r\ge3M$), each giving a basis with $x$. At $\tau=1/2$ there is no length strictly between $M$ and $3M$.
* The exceptional case at the start of this proof has $Q\ge3M$.

It remains to rule out an exceptional lattice and an equal-minima lattice sharing the spectrum when $Q\ge3M$.


### Equal minima but not triangular

Here $\tau<1/2$. Both $c,d$ are strictly between $M$ and $3M$, so $y-x$ and $y+x$ would both be dark. For $p=2$ this makes both original phase coordinates signs, contrary to primitivity of the two-site cell.

For $p=3$ the diagonal phase triples are the same or conjugate in the given site ordering. By multiplication or division, one of $x,y$ has all phases signs. If these signs are all positive, the other triple is an ordering of the cube roots, and primitivity fails. Otherwise the sign triple has weight 1. The other triple is a permutation of the cube roots multiplied componentwise by the nonconstant signs, hence has weight 4 (flip one sign, up to global sign). The first weight is 5, different from the exceptional value 9.


### Triangular lattice

Now $M=g$ and every squared length is an integer multiple of $M$. For the $p=3$ exceptional candidate, $r=M/9$, so its visible $s$ satisfies
$$
 27/4\le s/M\le27/4+1/36.
$$
There is no integer there. This argument does not assume that the triangular second shell is visible.

For $p=2$ we need consider only a triangular first weight of 4. If the two phase angles on the basis are $\alpha,\beta$, this requires
$$
 1+\cos\alpha+\cos\beta+\cos(\beta-\alpha)=0.
$$
The left side factors as $4\cos(\alpha/2)\cos(\beta/2)\cos((\beta-\alpha)/2)$, so one shortest pair is dark. By symmetry take this to be $x$. At $3M$, the two pairs represented by $y+x,y-2x$ give combined weight 4, and $2y-x$ adds positive weight since $\beta$ is not a multiple of $\pi$. In contrast the exceptional lattice has $s\ge3M$ with equality only at $\tau=0$. It contributes nothing or a single visible independent pair of weight less than 4 there. This finishes the small-first-radius cases.

