# Three structures with one exact powder pattern

In the **direct** lattice take unit generators $e_1,e_2$ at $60^\circ$. In their coordinates the squared length is $N(j,k)=j^2+jk+k^2$. Include all translates by $\mathbb Z^2$ of each motif below, with coordinates divided by 9:
$$
 \begin{array}{c|ccc}
 A&(0,0)&(1,2)&(3,5)\\
 B&(0,0)&(1,2)&(4,3)\\
 C&(0,0)&(1,2)&(4,6).
 \end{array}
$$
The full translation group in each case is the displayed lattice. Indeed any nontrivial translation of a three-element set on the torus acts freely and transitively, forcing the motif containing zero to be a subgroup of order three. The point $(1,2)/9$ has order nine.

## Full equality and inequivalence

For the triangular lattice the integer maps
$$
 (j,k)\mapsto(-k,j+k),\qquad (j,k)\mapsto(k,j)
$$
generate its entire point group. They give the twelve symmetries of the regular hexagon of shortest vectors; any lattice isometry fixing zero must permute that hexagon. The edges $01,12,20$ in $A,C$ and $01,20,12$ in $B$ have the same respective point-group orbits modulo 9, represented lexicographically by
$$
 (1,2),\qquad(2,3),\qquad(1,3).
$$
Each orbit match gives an isometry between entire lattice translates of displacement vectors. Thus every distance with multiplicity agrees to infinite range. In fact the lists of distances seen from the three sites agree after relabeling. This is stronger than equality of the per-site average. The two incident edges and the untranslated lattice give the list at each vertex.

Yet every congruence between two crystals would preserve the full period lattice by conjugating translations. It would have to take the unique edge of orbit $(1,2)$ to itself on the torus. Write $p=(1,2)$ in residue coordinates. Its twelve images are distinct, so the only possibilities on the motif after matching this edge are identity and $z\mapsto p-z$. The three choices of the last vertex give three disjoint pairs
$$
 \{(3,5),(7,6)\},\quad\{(4,3),(6,8)\},\quad\{(4,6),(6,5)\}.
$$
Thus no two are congruent.


## Exhaustion without a rationality assumption on competitors

For **any** three-site primitive crystal with the same data as a motif on this grid, the [lattice result](reciprocal.md) first identifies the translation lattice up to isometry. Restore the common scale. Every edge offset $v=(a,b)$ now has $81N(v+z)\in\mathbb Z$ for all $z\in\mathbb Z^2$, since each distance contributes positively. Subtracting at shifts $(1,0),(0,1)$ and $(0,0)$ gives $81(2a+b),81(a+2b)\in\mathbb Z$, so $243v$ is integral. Moreover $N(243v)$ is divisible by $3^6$.

For integers $j,k$, divisibility of $N(j,k)$ by 3 implies $j=k\bmod3$ by reduction to $(j-k)^2$. Substituting $j=k+3l$ shows divisibility by 9 forces both coordinates divisible by 3. Three iterations show that $243v$ is divisible by 27. Thus **every** competitor has $9v$ integral.

[certificate.py](certificate.py) enumerates the $\binom{80}{2}$ motifs containing zero, excluding extra translations, and takes the least image after choosing any site as origin and any of the twelve orthogonal lattice actions. This gives 117 classes. For each it sums the three edge counts for $N\le81$ on the numerator grid. The range is exhaustive by $N(j,k)\ge3\max(j^2,k^2)/4$. These finite counts give 96 singleton groups, nine pairs and one triple. A full-spectrum fiber cannot be larger than a prefix group. Since the triple above agrees exactly, the maximum in this restricted family is **three**, even against arbitrary planar three-site primitive competitors. The enumeration alone makes no claim about other denominators.

