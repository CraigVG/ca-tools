# How this array was built

Construction: uneven partial field replication over GF(4), an extension of Colbourn, Martirosyan, Tran Van Trung
and Walker (2006), Theorem 3.4. Exact, with no search.

Let q be a prime power, A a strength-3 array with m columns over GF(q), and give original column i h_i copies
(1 <= h_i <= q, some h_i >= 3). Let I be the replicated columns (h_i >= 2), d = |I|, and B a strength-2 array with
d columns. Copies of column i get distinct labels u in GF(q). Rows:

| rows | copy u of a replicated column i | a single (unreplicated) column |
|---|---|---|
| each row r of A | A_ri | A_ri |
| each row r of B and s in GF(q)* | B_ri + s u | 0 |
| each a, b in GF(q), c in GF(q)* | a + b u + c u^2 | c |

This is a CA(N_A + (q-1) N_B + q^2 (q-1); 3, sum h_i, q). Three different originals: A. Two copies u, w of one
original with targets x != y and a third column: with s = (y-x)/(w-u), the B block covers it when the third column
is a copy of another replicated original (strength 2 of B) or a single column with target 0; for a single column
with target z != 0, take c = z and solve a + b u = x - z u^2, a + b w = y - z w^2. Three copies of one original:
interpolate a quadratic; c != 0 is in the third block, c = 0, b != 0 in the B block, b = c = 0 in A. With all
h_i = q this is the CMTW Theorem 3.4 rows; writing the leading coefficient on the single columns lets B have d
columns instead of d + 1.

Here q = 4, A = CA_152_3_38_4.txt, 24 columns with four copies (labels 0, 1, x, x+1) and 14 single columns,
B = CA_28_2_24_4.txt: N = 152 + 3*28 + 16*3 = 284, k = 24*4 + 14 = 110. GF(4) addition is XOR on 0..3.
Deleting columns gives 284 rows at k = 107, 108, 109 as well.

Built from: CA_152_3_38_4.txt and CA_28_2_24_4.txt in table/arrays (their makers and methods are on their table
rows). No withdrawn array is used.

Program: programs/rebuild.py with programs/construct.py and programs/layers.py in this folder. Deterministic; it
reproduced the submitted file byte for byte from table/arrays at commit 35de174ce89b4c3ab5991b08f1dea1a899a9fa0d:

    python3 submissions/kimdohyeon-t3-v4-k110-2026-12/programs/rebuild.py table/arrays OUT

The array was checked exactly with ca_verify and, separately, with an independently written C verifier on all
215,820 column triples.

AI tools used: yes
