# Not added to the table

Checked again on main at 052f2d5; it did not pass. Delete this file to try again.

## Covering array submission check: `vandergalien-family-r5-g1b`

**Result: FAIL.** 12 of 21 claims passed; nothing is applied to the table until every claim passes.

Checked 2026-12-06 with `ca_verify` (ca_verify 052f2d5 2026-12-06 github-actions), 2 threads, budget 15.0 min per array, full check when its predicted time is at most 40 percent of that, otherwise a screen of 20 windows x 30 columns. Total time 114.3 min.

| # | file | t | v | k | N | result | status | vs table | previous best | time |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CA_24128_3_53_20.txt | 3 | 20 | 53 | 24128 | PASS | verified | exceeds_table | 24138 | 10.0 min |
| 2 | CA_29442_3_37_24.txt | 3 | 24 | 37 | 29442 | PASS | verified | exceeds_table | 29883 | 10.0 min |
| 3 | CA_22808_3_30_22.txt | 3 | 22 | 30 | 22808 | PASS | verified | exceeds_table | 23136 | 10.0 min |
| 4 | CA_28357_4_14_12.txt | 4 | 12 | 14 | 28357 | PASS | verified | exceeds_table | 28423 | 10.0 min |
| 5 | CA_15581_3_25_23.txt | 3 | 23 | 25 | 15581 | PASS | verified | exceeds_table | 15584 | 10.0 min |
| 6 | CA_19536_3_28_23.txt | 3 | 23 | 28 | 19536 | PASS | verified | exceeds_table | 19549 | 10.0 min |
| 7 | CA_12156_3_24_22.txt | 3 | 22 | 24 | 12156 | PASS | verified | exceeds_table | 12165 | 10.0 min |
| 8 | CA_12150_3_19_22.txt | 3 | 22 | 19 | 12150 | PASS | verified | exceeds_table | 12151 | 10.0 min |
| 9 | CA_15562_3_12_24.txt | 3 | 24 | 12 | 15562 | PASS | verified | exceeds_table | 15584 | 10.0 min |
| 10 | CA_12128_3_14_22.txt | 3 | 22 | 14 | 12128 | PASS | verified | exceeds_table | 12132 | 10.0 min |
| 11 | CA_12073_3_10_22.txt | 3 | 22 | 10 | 12073 | PASS | verified | exceeds_table | 12076 | 10.0 min |
| 12 | CA_12006_3_8_22.txt | 3 | 22 | 8 | 12006 | PASS | verified | exceeds_table | 12020 | 3.9 min |
| 13 | CA_24178_3_52_22.txt | 3 | 22 | 52 | 24178 | FAIL | failed | exceeds_table | 24222 | 0.7 s |
| 14 | CA_390552_4_22_24.txt | 4 | 24 | 22 | 390552 | FAIL | failed | exceeds_table | 390622 | 5.0 s |
| 15 | CA_390504_4_20_24.txt | 4 | 24 | 20 | 390504 | FAIL | failed | exceeds_table | 390528 | 4.5 s |
| 16 | CA_390432_4_18_24.txt | 4 | 24 | 18 | 390432 | FAIL | failed | exceeds_table | 390480 | 4.2 s |
| 17 | CA_279708_4_19_22.txt | 4 | 22 | 19 | 279708 | FAIL | failed | exceeds_table | 279774 | 3.2 s |
| 18 | CA_130695_4_26_15.txt | 4 | 15 | 26 | 130695 | FAIL | failed | exceeds_table | 130760 | 1.9 s |
| 19 | CA_27558_4_9_12.txt | 4 | 12 | 9 | 27558 | FAIL | failed | exceeds_table | 27769 | 0.2 s |
| 20 | CA_7170_4_50_6.txt | 4 | 6 | 50 | 7170 | FAIL | failed | exceeds_table | 8826 | 0.2 s |
| 21 | CA_4356_3_54_12.txt | 3 | 12 | 54 | 4356 | FAIL | failed | exceeds_table | 4362 | 0.1 s |

### Credit check

Flags for the maintainer's review of credit. They do not affect the result above; the maintainer reads the credit of every submission before merging.

No flags.

### Details

**1. CA_24128_3_53_20.txt** (PASS)

- sha256 (canonical form): `ff745364da303010f1d52b0339978870f4f8f61297a277a6b2095fe553ca858f`
- construction: rank-partitioned CPHF with punctured orbit completion
- builds on: lfsr-rms2014;fuse-ckrs2010;postop-nck2013;cphf-smc2006
- verified exhaustively at strength 3 in 0.4 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 24138 (row k=54, VERIFIED S7 pr-186: S. Raaphorst, L. Moura and B. Stevens (GF(23) reciprocal planes). Parent: Reciprocal projective planes over GF(23). S. Raaphorst, L. Moura and B. Stevens. Reciprocal projective planes over GF(23). Each column subset is assigned to a full-rank block before symbol erasure and repair. Cyclic group order 2, finite field order 23.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (S. Raaphorst, L. Moura and B. Stevens (GF(23) reciprocal planes). Parent: Reciprocal projective planes over GF(23). S. Raaphorst, L. Moura and B. Stevens. Reciprocal projective planes over GF(23). Each column subset is assigned to a full-rank block before symbol erasure and repair. Cyclic group order 2, finite field order 23., entered 2026-12-06); S. Raaphorst, L. Moura and B. Stevens, A construction for strength-3 covering arrays from linear feedback shift register sequences, Des. Codes Cryptogr. 73 (2014) 949-968, doi:10.1007/s10623-013-9835-2; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**2. CA_29442_3_37_24.txt** (PASS)

- sha256 (canonical form): `b16cf6d57f3956fd9208bbdc8992865b84607c66020701b04ec1cac5b6530e92`
- construction: projective column extension and residual completion of heterogeneous field blocks
- builds on: cphf-smc2006;oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 29883 (row k=40, CITED S1 colbourn-2024-11-ug: Chateauneuf-Kreher doubling)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "Chateauneuf-Kreher doubling"; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. Chateauneuf and D. L. Kreher, On the state of strength-three covering arrays, J. Combin. Des. 10 (2002) 217-238, doi:10.1002/jcd.10002; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**3. CA_22808_3_30_22.txt** (PASS)

- sha256 (canonical form): `e26480578ace067c1933ff85da7d339e951d260b23b1f06a6eb6d126e86185b0`
- construction: projective column extension and residual completion of heterogeneous field blocks
- builds on: cphf-smc2006;oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.1 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 23136 (row k=32, CITED S1 colbourn-2024-11-ug: Chateauneuf-Kreher doubling)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "Chateauneuf-Kreher doubling"; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. Chateauneuf and D. L. Kreher, On the state of strength-three covering arrays, J. Combin. Des. 10 (2002) 217-238, doi:10.1002/jcd.10002; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**4. CA_28357_4_14_12.txt** (PASS)

- sha256 (canonical form): `96a21349000a35a0cf38a4e121a1b3062efeb84601126f3d2469ab2a21e9dbe6`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 4 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 28423 (row k=14, VERIFIED S7 pr-124: Standalone Python 3 reconstruction recipe and packed completion certificate in HOW.md)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (Standalone Python 3 reconstruction recipe and packed completion certificate in HOW.md, entered 2026-11-30); R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; B. Hnich, S. D. Prestwich, E. Selensky and B. M. Smith, Constraint models for the covering test problem, Constraints 11 (2006) 199-219, doi:10.1007/s10601-006-7094-9; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**5. CA_15581_3_25_23.txt** (PASS)

- sha256 (canonical form): `05a65e01b6f7d7ff1c2a9f05134c779cd5c9e67f2f17a04dc39f6e3e58c68091`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 15584 (row k=26, VERIFIED S7 pr-186: K. A. Bush (1952) and R. C. Bose (1938), orthogonal array construction. CA_15625_3_26_25.txt.gz. Ingredient SHA-256 c8b9c07aa822dd40d39ead67492473f27d268d5a1c29afdd2e0893abf348f287. The uniform column map retained 15625 essential rows. The repaired array has 13476 rows absent from that image.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush (1952) and R. C. Bose (1938), orthogonal array construction. CA_15625_3_26_25.txt.gz. Ingredient SHA-256 c8b9c07aa822dd40d39ead67492473f27d268d5a1c29afdd2e0893abf348f287. The uniform column map retained 15625 essential rows. The repaired array has 13476 rows absent from that image., entered 2026-12-06); R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**6. CA_19536_3_28_23.txt** (PASS)

- sha256 (canonical form): `97ef417b42258b08ab2a612079ec15d35a68cf8425bcea30193ab42cca4a7581`
- construction: targeted completion of punctured finite-field orbits
- builds on: oa-bush1952;oa-bose1938;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 19549 (row k=28, CITED S1 colbourn-2024-11-ug: orthogonal array fuse fuse fuse fuse postop NCK)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "orthogonal array fuse fuse fuse fuse postop NCK"; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**7. CA_12156_3_24_22.txt** (PASS)

- sha256 (canonical form): `17bf6be9a2ac2cd5931b4c9dd58b68ba796a594efbf7a621dda9a983a3debcfe`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 12165 (row k=24, CITED S1 colbourn-2024-11-ug: orthogonal array fuse)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "orthogonal array fuse"; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**8. CA_12150_3_19_22.txt** (PASS)

- sha256 (canonical form): `8468a584893c70bcd820cd7691b8efdd1c1ec62f7621f3a375d3f8941c43c9f3`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 12151 (row k=20, VERIFIED S7 pr-186: K. A. Bush (1952) and R. C. Bose (1938), orthogonal array construction. CA_12167_3_24_23.txt. Ingredient SHA-256 f704b3788d64c43bd61b1e2751afba41d478c0914c519abf4e049c6b5f66b65f. The uniform column map retained 12167 essential rows. The repaired array has 6885 rows absent from that image.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush (1952) and R. C. Bose (1938), orthogonal array construction. CA_12167_3_24_23.txt. Ingredient SHA-256 f704b3788d64c43bd61b1e2751afba41d478c0914c519abf4e049c6b5f66b65f. The uniform column map retained 12167 essential rows. The repaired array has 6885 rows absent from that image., entered 2026-12-06); R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**9. CA_15562_3_12_24.txt** (PASS)

- sha256 (canonical form): `f50ab207e0445ea8913cff6a24df6b0ce9a01d7da915be49c569d8bbbc7f2dc5`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 15584 (row k=14, VERIFIED S7 pr-186: K. A. Bush (1952) and R. C. Bose (1938), orthogonal array construction. CA_15625_3_26_25.txt.gz. Ingredient SHA-256 c8b9c07aa822dd40d39ead67492473f27d268d5a1c29afdd2e0893abf348f287. The uniform column map retained 15625 essential rows. The repaired array has 6478 rows absent from that image.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush (1952) and R. C. Bose (1938), orthogonal array construction. CA_15625_3_26_25.txt.gz. Ingredient SHA-256 c8b9c07aa822dd40d39ead67492473f27d268d5a1c29afdd2e0893abf348f287. The uniform column map retained 15625 essential rows. The repaired array has 6478 rows absent from that image., entered 2026-12-06); R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**10. CA_12128_3_14_22.txt** (PASS)

- sha256 (canonical form): `869c0a37c072c09229ca7770335a74c8b1f9e0bcd634b035ad1fb34df706f4ff`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 12132 (row k=16, CITED S1 colbourn-2024-11-ug: orthogonal array fuse postop NCK)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "orthogonal array fuse postop NCK"; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**11. CA_12073_3_10_22.txt** (PASS)

- sha256 (canonical form): `9313f9c422755c499c6ec5124c3d7db19fa14bcfc1b76200bb957edeae209a19`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 12076 (row k=10, CITED S1 colbourn-2024-11-ug: orthogonal array fuse postop NCK)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "orthogonal array fuse postop NCK"; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**12. CA_12006_3_8_22.txt** (PASS)

- sha256 (canonical form): `01da3c0afaabd2a9adcc1f0faed75ed26be4064d7a02678e4033ec418a5d0347`
- construction: nonuniform symbol erasure and tuple reassignment on an ingredient
- builds on: oa-bose1938;oa-bush1952;fuse-ckrs2010;postop-nck2013
- verified exhaustively at strength 3 in 0.0 s
- constant rows: not computed (over the time or memory budget)
- table: exceeds_table; previous best 12020 (row k=8, CITED S1 colbourn-2024-11-ug: orthogonal array fuse postop NCK)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "orthogonal array fuse postop NCK"; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**13. CA_24178_3_52_22.txt** (FAIL)

- sha256 (canonical form): `0604c981eb55ad1400ee070cad732827a4bab2b62531f1af110cd62a1b71d60d`
- construction: targeted completion of punctured finite-field orbits
- builds on: lfsr-rms2014;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 24222 (row k=59, VERIFIED S7 pr-186: S. Raaphorst, L. Moura and B. Stevens. Parent: RMS_inv_GF(23) (t=3). S. Raaphorst, L. Moura and B. Stevens. inverse field generators over GF(23). Cyclic group order 22, finite field order 23.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (S. Raaphorst, L. Moura and B. Stevens. Parent: RMS_inv_GF(23) (t=3). S. Raaphorst, L. Moura and B. Stevens. inverse field generators over GF(23). Cyclic group order 22, finite field order 23., entered 2026-12-06); S. Raaphorst, L. Moura and B. Stevens, A construction for strength-3 covering arrays from linear feedback shift register sequences, Des. Codes Cryptogr. 73 (2014) 949-968, doi:10.1007/s10623-013-9835-2; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**14. CA_390552_4_22_24.txt** (FAIL)

- sha256 (canonical form): `d03f85b9f19ec4ea9b9104da6153b2032121adaa84878c9fac4a3499b5e7aa79`
- construction: targeted completion of punctured finite-field orbits
- builds on: oa-bush1952;oa-bose1938;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 390622 (row k=24, VERIFIED S7 pr-184: K. A. Bush; R. C. Bose (field orthogonal array). Root: Bush_25_4.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush; R. C. Bose (field orthogonal array). Root: Bush_25_4., entered 2026-12-06); K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**15. CA_390504_4_20_24.txt** (FAIL)

- sha256 (canonical form): `d28e5e67631e13a83f285bb9d984be4686b91a46b1ecb1c8b9d6d8f4a05ed0c4`
- construction: targeted completion of punctured finite-field orbits
- builds on: oa-bush1952;oa-bose1938;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 390528 (row k=21, VERIFIED S7 pr-186: K. A. Bush and R. C. Bose. Parent: Bush_25_4 (GF(25) poly). K. A. Bush and R. C. Bose. poly field generators over GF(25). Cyclic group order 24, finite field order 25.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush and R. C. Bose. Parent: Bush_25_4 (GF(25) poly). K. A. Bush and R. C. Bose. poly field generators over GF(25). Cyclic group order 24, finite field order 25., entered 2026-12-06); K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**16. CA_390432_4_18_24.txt** (FAIL)

- sha256 (canonical form): `728f209e4de1d2c9340d84ae0dfefb6d8f9c88c9a6b7628a23a291eaefde6e90`
- construction: targeted completion of punctured finite-field orbits
- builds on: oa-bush1952;oa-bose1938;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 390480 (row k=19, VERIFIED S7 pr-186: K. A. Bush and R. C. Bose. Parent: Bush_25_4 (GF(25) poly). K. A. Bush and R. C. Bose. poly field generators over GF(25). Cyclic group order 24, finite field order 25.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush and R. C. Bose. Parent: Bush_25_4 (GF(25) poly). K. A. Bush and R. C. Bose. poly field generators over GF(25). Cyclic group order 24, finite field order 25., entered 2026-12-06); K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**17. CA_279708_4_19_22.txt** (FAIL)

- sha256 (canonical form): `f012aa6fc54c1ff7b75557080dc07b00a3e8b3d74e3c07a81891997f4954cf3f`
- construction: targeted completion of punctured finite-field orbits
- builds on: oa-bush1952;oa-bose1938;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 279774 (row k=22, VERIFIED S7 pr-186: K. A. Bush and R. C. Bose. Parent: Bush_23_4 (GF(23) poly). K. A. Bush and R. C. Bose. poly field generators over GF(23). Cyclic group order 22, finite field order 23.)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (K. A. Bush and R. C. Bose. Parent: Bush_23_4 (GF(23) poly). K. A. Bush and R. C. Bose. poly field generators over GF(23). Cyclic group order 22, finite field order 23., entered 2026-12-06); K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**18. CA_130695_4_26_15.txt** (FAIL)

- sha256 (canonical form): `e105102e99674478a0b6751169dbbed704eb928ca949c42fe48313232e7ff782`
- construction: rank-partitioned CPHF with punctured orbit completion
- builds on: singer-cphf-bai2026;cphf-smc2006;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 130760 (row k=33, VERIFIED S7 pr-10: doi:10.5281/zenodo.23787055 (Bai XunDi 2026, covering arrays data and code), file arrays/CA_130760_4_33_15.txt inside arrays_t4.zip; exhaustive checker code/cacheck.py in code.zip)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (doi:10.5281/zenodo.23787055 (Bai XunDi 2026, covering arrays data and code), file arrays/CA_130760_4_33_15.txt inside arrays_t4.zip; exhaustive checker code/cacheck.py in code.zip, entered 2026-11-01); X. Bai, Two-row covering perfect hash families from Singer cycles, and upper bounds for their length, Zenodo (2026), version 2, doi:10.5281/zenodo.24054350; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**19. CA_27558_4_9_12.txt** (FAIL)

- sha256 (canonical form): `5b21dbc1ec760b0b4a3bef3c2fea251bbf1a4f867451475bbc5b1aaa24763262`
- construction: targeted completion of punctured finite-field orbits
- builds on: oa-bush1952;oa-bose1938;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 27769 (row k=9, CITED S1 colbourn-2024-11-ug: orthogonal array fuse postop NCK)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "orthogonal array fuse postop NCK"; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; R. C. Bose, On the application of the properties of Galois fields to the problem of construction of hyper-Graeco-Latin squares, Sankhya 3 (1938) 323-338; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**20. CA_7170_4_50_6.txt** (FAIL)

- sha256 (canonical form): `b905dc26ad8e9b2d39ce489effbddfaf704811864582947cb04727bbd872c1d0`
- construction: rank-partitioned CPHF with punctured orbit completion
- builds on: cphf-smc2006;mobius-sms2025;singer-cphf-bai2026;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 8826 (row k=50, CITED S1 colbourn-2024-11-ug: Density Cyclic (Colbourn))
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "Density Cyclic (Colbourn)"; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; K. Shokri, L. Moura and B. Stevens, Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays, arXiv:2510.13122 (2025; v3, 16 Oct 2026); X. Bai, Two-row covering perfect hash families from Singer cycles, and upper bounds for their length, Zenodo (2026), version 2, doi:10.5281/zenodo.24054350; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**21. CA_4356_3_54_12.txt** (FAIL)

- sha256 (canonical form): `eed015f2df47a2afaa9211ba1050ec88fc2227e8640b2ac331fc2e7b12908d8b`
- construction: targeted completion of punctured finite-field orbits
- builds on: lfsr-rms2014;fuse-ckrs2010;postop-nck2013
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 4362 (row k=59, CITED S1 colbourn-2024-11-ug: SCPHF (Sherwood-Martirosyan-Colbourn) fuse postop NCK)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "SCPHF (Sherwood-Martirosyan-Colbourn) fuse postop NCK"; S. Raaphorst, L. Moura and B. Stevens, A construction for strength-3 covering arrays from linear feedback shift register sequences, Des. Codes Cryptogr. 73 (2014) 949-968, doi:10.1007/s10623-013-9835-2; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used


Not applied: the submission did not pass.
