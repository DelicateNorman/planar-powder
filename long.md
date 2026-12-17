# First visible squared length above $2/\sqrt3$

Use the [reduced coordinates](reciprocal.md). Now $M>g$ forces $x$ dark, $r<s$. Let $w$ be the weight at $M$, $Q$ the next distinct visible squared length. There are three possible origins:

* **Line:** $M=p^2r<s$, $w=p^2$. In this case
$$
 s/M\le p^2/M^2+1/(4p^2)
$$
and the next visible line multiple is at $4M$. For $p=2$ the right side is less than 4, giving $Q=s$. For $p=3$ it can exceed 4.
* **Tie:** $M=p^2r=s$, $w>p^2$.
* **Row:** $M=s<p^2 r$. Here the weight is $W(y)$ if $\tau<1/2$, or $W(y)+W(y-x)$ if $\tau=1/2$.

In the line case for either motif size, subtract weight $p^2$ at every $k^2 M$ to read $s$. The line or tie alternatives determine the lattice immediately once identified. The row case has $w<p^2$ by the extinction rules, except that for $p=2,\tau=1/2$ the weight is exactly 4. We handle that overlap last.

## Identifying a row case from other row cases

Write $h=r/M<1$ and $u=1/M^2$. Then $u=h-\tau^2 h^2$, so $h$ increases strictly with $\tau$ when comparing feasible choices at fixed $M$. Higher rows have squared norm at least $4/r=4M(1-\tau^2h)>3M$. Every row-1 term is visible. Hence
$$
 \frac QM=
 \begin{cases}
 \min\{p^2 h,\ 1+(1-2\tau)h\}, & \tau<1/2,\\
 \min\{p^2 h,\ 1+2h\}, & \tau=1/2 .
 \end{cases}
$$
The value at $\tau=1/2$, if feasible, is strictly larger than at any feasible smaller $\tau$: both entries are larger. On $[0,1/2)$ the first entry increases and the second decreases strictly. For instance
$$
 (1-2\tau)h=h-2\sqrt{h-u}
$$
has negative derivative in $h$ for $0<h-u<1$, and continuity handles the endpoint.

If two different $\tau<1/2$ gave the same $Q$, the smaller one would have to give a line contribution there and the larger one only the next row-1 pair. The former has weight at least $p^2$. The latter has weight strictly less than $p^2$ since the larger $\tau$ is positive (so no tie of $y-x$ and $y+x$), and that vector completes $x$ to a basis. Thus the data determine $r$ and $\tau$ in the row case.


## Line versus tied row directions at two sites

Suppose $p=2$ and compare the line case to the row case with $\tau=1/2$. Both first weights are 4. The row case has weight at least 4 at $Q$: either $2x$ occurs, or the two row-1 contributions at $d$ have combined weight 4 by the opposite phases on $x$. Therefore in the line case $s=Q$ must have two row-1 representatives as well, forcing its own reduced projection parameter to be $1/2$.

Write $h$ for the **row** case ratio, so $1/4<h<1$, $1/M^2=h-h^2/4$. The line and row formulas for $Q/M$ are now
$$
 4h-h^2+1/16,\qquad \min(4h,1+2h).
$$
The first is strictly less than $4h$. Equality with $1+2h$ forces $h=3/4$ in this range. In units $M/4$ the two squared norms in integer coordinates $(j,k)$ become
$$
 j^2+jk+10k^2,\qquad 3j^2+3jk+4k^2 .
$$
The first cannot represent 13: if $|k|\ge2$ complete the square, and $k=0,\pm1$ are immediate. The second attains it at $(-1,2)$ with weight $2-2\cos(2\beta)>0$, where $\beta$ is the second-site phase angle at $y$. Here $\beta\notin\pi\mathbb Z$ by primitivity since $x$ is dark. This eliminates the last overlap.

Both the [short cases](short.md) and the long ones therefore determine $L$, hence $\Lambda$ by duality. These arguments concern the full period group for a known $p$. They do not assume the period group is supplied.

