# How these arrays were built

Construction: partial field replication over GF(q), an extension of Colbourn, Martirosyan, Tran Van Trung and
Walker (2006), Theorem 3.4, in which the quadratic (conic) evaluation is replaced by evaluation of affine
functions at chosen points of the affine plane AG(2, q); then, for 15 symbols, one fused symbol. Exact, with no
search.

Let A be a strength-3 array with m columns over GF(q) and B a strength-2 array with d columns. Each replicated
original i gets a helper column lambda_i of B and a set P_i of points (u, w) in GF(q)^2 with distinct first
coordinates u, one output column per point. Condition: for every three output columns with the same lambda of
which at least two come from one original, their points are not collinear. Unreplicated originals stay single.

| rows | output column of original i at point (u, w) | single column |
|---|---|---|
| each row of A | A_i | A_i |
| each row of B and s in GF(q)* | B_{lambda_i} + s u | 0 |
| each a, b in GF(q), c in GF(q)* | a + b u + c w | c |

So CAN(3, K, q) <= N_A + (q - 1) N_B + q^2 (q - 1), K the number of output columns.

Proof sketch. Three different originals: A. Two columns of one original with equal targets: A. Two columns of
one original with targets x != y at first coordinates u != u': s = (y - x)/(u' - u). If the third column has a
different lambda, the B block covers it (strength 2 of B). If the third is single with target 0, the B block;
with target z != 0, take c = z and solve the two linear equations for a, b. If all three share lambda (at least
two from one original), the points are not collinear, so a + b u + c w = target has a unique solution (a, b, c):
c != 0 is in the last block, c = 0 and b != 0 in the B block with s = b, b = c = 0 means equal targets (A).

Triangles (q even, q >= 4, r not in {0, 1}): for z in GF(q)*, T_z = {(0, r z), (1, (1 + r) z), (r, r(1 + r) z)}.
A line through two points of T_z meets the third first coordinate at second coordinate 0, and all points have
nonzero second coordinate with z -> w injective for each first coordinate, so the condition holds for q - 1
triangles on one helper column: q - 1 originals, each with three copies, share one column of B.

Here q = 16 (GF(16) with modulus x^4 + x + 1 on 0..15, as in programs/construct.py), r = 2,
A = CA_8176_3_258_16.txt (m = 258), B = CA_256_2_17_16.txt (d = 17). The 17 helper columns carry 15 triangles
each: 255 originals with three copies, 3 originals single, k = 255 * 3 + 3 = 768,
N = 8176 + 15 * 256 + 256 * 15 = 15856. Fusing one symbol (Colbourn, Keri, Rivas Soriano and Schlage-Puchta
2010, Lemma 3.1) gives CA(15854; 3, 768, 15).

Built from: CA_8176_3_258_16.txt.gz and CA_256_2_17_16.txt in table/arrays (their makers and methods are on their
table rows). No withdrawn array is used.

Program: programs/rebuild.py with programs/construct.py and programs/algebra.py in this folder. Deterministic;
it reproduced both files byte for byte from table/arrays at commit 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d in
about 15 seconds:

    python3 submissions/kimdohyeon-t3-v15-v16-k768-2026-12/programs/rebuild.py table/arrays OUT

Both arrays were checked with an independently written C verifier on all 75,202,816 column triples.

AI tools used: yes
