# How many planar crystals can share one powder pattern?

This is the three-site, two-dimensional case of the maximum multiplicity question of [Wang and Torquato, Section VI, pp. 12–13](https://arxiv.org/pdf/2502.02819v1) with the cell required to be primitive. We use the averaged radial measure of identical scatterers, with **all** distances and multiplicities. We have partial results for independent review, not the sharp maximum.

**Proposed bounds: 3 to 1728.** We give three mutually incongruent structures with equal complete data, and a uniform finite upper bound even when the translation lattice is not supplied. In proving this, we obtain period recovery for two and three sites and full reconstruction for two sites. The latter would resolve the earlier minimum-size conjecture in the plane. The three examples agree even as separate site lists up to relabeling.

[Proof PDF](proof.pdf) · [Statements](results.md) · [Period reconstruction](reciprocal.md) · [Two sites](two.md) · [Uniform upper bound](upper.md) · [Example and restricted maximum](example.md)

### Exact checks

Run with Python 3.12.3 and assertions enabled. Only the standard library is needed for the mathematical checks.

```
python3 -B certificate.py witness.json
python3 -B independent.py
python3 -B stress.py
python3 -B controls.py
```

* [certificate.py](certificate.py) checks a [specific lower witness](witness.json) in the triangular denominator-nine family. Input is a list of three motifs; each lists three distinct pairs of integers from 0 to 8, including the origin. It checks primitive periods, inequivalence and matching edge orbits at all three sites. Equality of those orbits implies equality at every distance. It also checks that no additional competitor can fit the example on that grid and that all prefix groups have size at most three. Failure does not rule out a different proof or examples outside this format.
* [independent.py](independent.py) compares the entire classification with the cycle method in [screen.py](screen.py). It constructs point-group maps from unit vectors and counts every primitive unordered triple on the grid, even without fixing an origin. The symmetry and divisibility arguments reducing arbitrary competitors of this example to the grid require the written proof.
* [stress.py](stress.py) checks the first eight visible peaks on a finite test family of reciprocal forms and phase samples modulo six, including coincidences and extinctions. It stores squared lengths squared again for exact area normalization. [controls.py](controls.py) tests false inputs and cases missed by naive reconstruction. These are diagnostics, not a proof that eight peaks always suffice.
* [extra.py](extra.py) optionally runs a wider search using [prefix.py](prefix.py) on 20 forms and 16 denominators. It screens only finite radial prefixes and reports records in the scan. Matching prefixes alone never certify exact equality. No search over a bounded list proves the unrestricted upper bound.


[Recorded output](check_output.txt) · [Research notes](log.md) · [Selected redacted events, with reconstructed action labels](trace/actions.jsonl) · [Selected timestamped tool input excerpts matching the public files](trace/drafts.jsonl). These are excerpts, not a full session export. To rebuild the PDF, run [render.py](render.py) with Pandoc and LaTeX including newtx, sourcesanspro, fancyhdr and titlesec.

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal contributions (50% each). OpenAI Codex (gpt-6.3-astra xhigh) assisted with literature research, mathematical analysis, coding, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.

