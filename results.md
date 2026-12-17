# Radial ambiguity of planar crystals

Take a planar set of identical sites
$$
 C=\bigcup_{j=0}^{p-1}(u_j+\Lambda)
$$
with a full-rank translation lattice $\Lambda$, $u_0=0$, offsets distinct modulo $\Lambda$. Unless stated otherwise use the *full* translation lattice, so $p$ counts sites per primitive cell. Identify sets up to Euclidean isometry, including reflection. Use the radial neighbor measure in squared distance, including one self term:
$$
 \mu_C=\frac1p\sum_{i,j=0}^{p-1}\sum_{\ell\in\Lambda}
              \delta_{|\ell+u_j-u_i|^2}.
$$
Equality means equality of all multiplicities after the indicated per-site average. Removing the common self term or using distances instead of their squares makes no difference. This is the averaged interpretation of the crystal question of [Wang–Torquato, Section II, (5)–(7), note 30](https://arxiv.org/pdf/2502.02819v1). No common lattice is imposed when comparing structures.

## Claims for review

1. For each fixed $p=2,3$, the full radial data determine the translation lattice up to orthogonal motion. This includes arbitrary real cell parameters and offsets.
2. For $p=2$ they also determine the entire crystal up to isometry. Even allowing a nonprimitive cell of size two cannot create ambiguity.
3. For $p=3$ the map is not injective. In fact a single spectrum occurs for at least three inequivalent primitive structures, even with the same separate site lists after relabeling. The number of isometry classes per spectrum is uniformly bounded.

The [reciprocal argument](reciprocal.md) splits into [short](short.md) and [long](long.md) cases. See [two-site reconstruction](two.md) and the [triangular example](example.md). Together with the elementary Bravais case these would establish $n_{\min}(2)=3$ in the equal-cell-count question of Wang and Torquato. We do not assume that an infinite claim follows from a fit on a finite interval.

## The open part we propose

For **exactly three sites per primitive cell**, what is the largest number of pairwise noncongruent planar crystals with the same $\mu_C$? We obtain a [uniform upper bound of 1728](upper.md) and the lower bound three. For spectra produced on the denominator-nine triangular grid the largest possible number is exactly three. The unrestricted maximum is not determined by that calculation.

