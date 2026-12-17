# Two sites: recovering the motif

Use [the recovered reciprocal lattice](reciprocal.md) with the same basis $x,y$, and write $\alpha,\beta$ for the phase angles of the other site $v$ on that basis modulo $2\pi$. Knowing the angles determines $v$ modulo $\Lambda$. Inversion negates both angles, and lattice symmetries on the reciprocal side induce symmetries on the original lattice. For each opposite pair the weight at $jx+ky$ is
$$
 2+2\cos(j\alpha+k\beta).
$$
A missing peak has weight zero. The following reconstruction applies to the two-site primitive case.

## Unequal minima

Suppose $r<s$. The first geometric shell gives $\cos\alpha$, so we can fix $\alpha$ up to global inversion and subtract every contribution of the $x$ line. For $\tau<1/2$ the shell $s$ gives $\cos\beta$. If $\tau=0$, independent sign changes are symmetries and we are done. Otherwise $c$ gives $\cos(\beta-\alpha)$ as well. Neither shell can meet a higher row since $c\le1/r+r<4/r$. The three cosines give both angles up to global sign by the cosine subtraction identity, including when one sine vanishes.

For $\tau=1/2$ the first independent shell gives
$$
 \cos\beta+\cos(\beta-\alpha)=2\cos(\alpha/2)\cos(\beta-\alpha/2).
$$
Unless $\alpha=\pi\bmod 2\pi$, this determines $\beta$ up to $\beta\mapsto\alpha-\beta$, induced by the reflection fixing $x$ and taking $y$ to $x-y$. When $\alpha=\pi$, the whole first row is known without $\beta$: pair $j$ with $-1-j$ to obtain total weight 4 at every such pair of directions. Subtract it. At $4/r$ the sole remaining direction is $2y-x$ up to sign, giving $2-2\cos(2\beta)$. The ambiguity $\beta\mapsto\pm\beta\bmod\pi$ is accounted for by inversion and the same reflection.

## Equal minima

If $r=s$ and $\tau<1/2$, the first shell gives $\cos\alpha+\cos\beta$. The next lengths $c,d$ are below $3r$, below all higher rows and nontrivial multiples of $x$. Their combined data give
$$
 \cos(\beta-\alpha)+\cos(\beta+\alpha)=2\cos\alpha\cos\beta
$$
also when the two lengths coincide. Thus the two cosines are known as an unordered pair, and swapping the basis is a symmetry. In the square case the two signs are independent. Otherwise $c$ and $d$ are separate and give the relative sign as before.


If $\tau=1/2$ and $r=s$ the lattice is triangular. Put $a=\cos\alpha$, $b=\cos\beta$, $c_0=\cos(\beta-\alpha)$. The first shell gives $S=a+b+c_0$. The shell at $3r$ has exactly the opposite pairs for $x+y,2x-y,2y-x$, by solving $j^2+jk+k^2=3$. Their cosine sum is $2P-S$ where $P=ab+ac_0+bc_0$, by product-to-sum. The identity
$$
 a^2+b^2+c_0^2=1+2abc_0
$$
then gives the product. Thus the unordered triple is determined by a cubic, with multiplicities. Every permutation of the three shortest lines comes from a symmetry of the triangular lattice. After matching them, the cosine subtraction argument again finishes.

## A cell which is not primitive

If $2v\in\Lambda$ but $v\notin\Lambda$, the crystal is a Bravais lattice. In the normalization where the displayed two-site cell has area one, the visible reciprocal vectors are then an index-two sublattice of $L$ of area two, with weight 4 per opposite pair. Conversely this is the reciprocal description of a Bravais crystal at this density. Two Bravais crystals can be compared directly: take the shortest pair, subtract its multiples once (not the entire shell), then read the shortest remaining pair. These two lengths are achieved by a basis by the reduced-coordinate argument, including equal minima. They and the known area determine the lattice.


We show this Bravais pattern cannot equal that of a primitive two-site crystal. First suppose the primitive crystal has a dark shortest $x$, including ties. Its angle is $\pi$ and $\beta\notin\pi\mathbb Z$. If $\tau<1/2$, then at $s$ it contributes a single row-1 weight strictly between zero and 4, plus a multiple of 4 on the $x$ line. If $\tau=1/2$, at $4/r$ the $x$ line and first row only contribute multiples of 4, but $2y-x$ adds a weight strictly between zero and 4. Both contradict divisibility by 4.

Otherwise the primitive first visible squared length $M=r\le g$. For an area-two lattice such a shortest pair must be unique since $M<2$. It contributes weight 4 and there is no independent vector before $4/M\ge3M$. If $r<s$, matching weight forces $\alpha=0$, so $y$ must be visible (primitivity excludes $\beta=0,\pi$). But $M<s\le 1/M+M/4<4/M$ and $s$ could coincide with a multiple on the first line. Even then, subtracting all multiples of the shortest pair leaves a positive independent contribution below $4/M$, impossible. For $r=s$ and $\tau<1/2$ at least one diagonal is visible strictly between $M$ and $3M$, since two dark diagonals force a nonprimitive cell. Finally a triangular first weight of 4 forces a dark shortest pair by the identity in the [short-case proof](short.md). This finishes the exclusion.

