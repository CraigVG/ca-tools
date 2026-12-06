# Not added to the table

Checked again on main at 052f2d5; it did not pass. Delete this file to try again.

## Covering array submission check: `vandergalien-tabu-07-08`

**Result: FAIL.** 0 of 6 claims passed; nothing is applied to the table until every claim passes.

Checked 2026-12-06 with `ca_verify` (ca_verify 052f2d5 2026-12-06 github-actions), 2 threads, budget 15.0 min per array, full check when its predicted time is at most 40 percent of that, otherwise a screen of 20 windows x 30 columns. Total time 5.3 s.

| # | file | t | v | k | N | result | status | vs table | previous best | time |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CA_2897_3_15_12.txt | 3 | 12 | 15 | 2897 | FAIL | failed | exceeds_table | 2912 | 0.0 s |
| 2 | CA_43770_4_44_10.txt | 4 | 10 | 44 | 43770 | FAIL | failed | exceeds_table | 43789 | 1.0 s |
| 3 | CA_43776_4_45_10.txt | 4 | 10 | 45 | 43776 | FAIL | failed | exceeds_table | 43789 | 1.0 s |
| 4 | CA_43786_4_46_10.txt | 4 | 10 | 46 | 43786 | FAIL | failed | exceeds_table | 43789 | 1.0 s |
| 5 | CA_43859_4_50_10.txt | 4 | 10 | 50 | 43859 | FAIL | failed | exceeds_table | 43919 | 1.1 s |
| 6 | CA_43881_4_52_10.txt | 4 | 10 | 52 | 43881 | FAIL | failed | exceeds_table | 43919 | 1.1 s |

### Credit check

Flags for the maintainer's review of credit. They do not affect the result above; the maintainer reads the credit of every submission before merging.

No flags.

### Details

**1. CA_2897_3_15_12.txt** (FAIL)

- sha256 (canonical form): `22ed881c77c3270a41ecdecb3bdb2cac87ce46f699b386d2add8f68b773dbc6d`
- construction: Justus Jeserigk supplied table/arrays/CA_2912_3_15_12.txt. tabu repair.
- builds on: postop-nck2013;tabu-n2004;oa-bush1952;fuse-ckrs2010;polychrome-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 2912 (row k=15, VERIFIED S7 pr-91: https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_reps_vq.py ; https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_lift.py ; needs in the same directory: https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/gen_general_tqv.py ; cmd: python3 phase7_reps_vq.py 13 12 R_q13_v12.txt && python3 phase7_lift.py --q 13 --v 12 --reps R_q13_v12.txt --check-m --t 3 --out CA_2912_3_15_12.txt)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_reps_vq.py ; https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_lift.py ; needs in the same directory: https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/gen_general_tqv.py ; cmd: python3 phase7_reps_vq.py 13 12 R_q13_v12.txt && python3 phase7_lift.py --q 13 --v 12 --reps R_q13_v12.txt --check-m --t 3 --out CA_2912_3_15_12.txt, entered 2026-11-27); P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays from line-polychromatic colourings of affine planes, preprint, Zenodo (2026), doi:10.5281/zenodo.23787051; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**2. CA_43770_4_44_10.txt** (FAIL)

- sha256 (canonical form): `380feccec779bd91aaf1370df9292f57e09b9ef53b2a49c7e7e168db8755c52a`
- construction: Kianoosh Shokri, Lucia Moura and Brett Stevens (arXiv:2510.13122, Theorem 5.1) supplied the 43,921-row ingredient. Bai XunDi derived CA_43919_4_61_10.txt (doi:10.5281/zenodo.23787055). column deletion + pruning + tabu repair.
- builds on: postop-nck2013;tabu-n2004;mobius-sms2025;fuse-ckrs2010;deposit-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 43789 (row k=47, CITED S1 colbourn-2024-11-ug: 2-Restricted SCPHF RE (CL) fuse)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "2-Restricted SCPHF RE (CL) fuse"; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. Shokri, L. Moura and B. Stevens, Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays, arXiv:2510.13122 (2025; v3, 16 Oct 2026); C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; C. J. Colbourn and E. Lanus, Subspace restrictions and affine composition for covering perfect hash families, Art Discrete Appl. Math. 1 (2018) #P2.03, doi:10.26493/2590-9770.1220.3a1; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**3. CA_43776_4_45_10.txt** (FAIL)

- sha256 (canonical form): `ff0d07ed4a5dfb0b479e451df8be9c1182b164194a035bf0ec2e7d4b6736c220`
- construction: Kianoosh Shokri, Lucia Moura and Brett Stevens (arXiv:2510.13122, Theorem 5.1) supplied the 43,921-row ingredient. Bai XunDi derived CA_43919_4_61_10.txt (doi:10.5281/zenodo.23787055). column deletion + pruning + tabu repair.
- builds on: postop-nck2013;tabu-n2004;mobius-sms2025;fuse-ckrs2010;deposit-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 43789 (row k=47, CITED S1 colbourn-2024-11-ug: 2-Restricted SCPHF RE (CL) fuse)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "2-Restricted SCPHF RE (CL) fuse"; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. Shokri, L. Moura and B. Stevens, Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays, arXiv:2510.13122 (2025; v3, 16 Oct 2026); C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; C. J. Colbourn and E. Lanus, Subspace restrictions and affine composition for covering perfect hash families, Art Discrete Appl. Math. 1 (2018) #P2.03, doi:10.26493/2590-9770.1220.3a1; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**4. CA_43786_4_46_10.txt** (FAIL)

- sha256 (canonical form): `25264a35902368ef5c106db5ff0017a2f88d3bfe537b32ecd2ee69e653c05162`
- construction: Kianoosh Shokri, Lucia Moura and Brett Stevens (arXiv:2510.13122, Theorem 5.1) supplied the 43,921-row ingredient. Bai XunDi derived CA_43919_4_61_10.txt (doi:10.5281/zenodo.23787055). column deletion + pruning + tabu repair.
- builds on: postop-nck2013;tabu-n2004;mobius-sms2025;fuse-ckrs2010;deposit-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 43789 (row k=47, CITED S1 colbourn-2024-11-ug: 2-Restricted SCPHF RE (CL) fuse)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "2-Restricted SCPHF RE (CL) fuse"; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. Shokri, L. Moura and B. Stevens, Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays, arXiv:2510.13122 (2025; v3, 16 Oct 2026); C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; C. J. Colbourn and E. Lanus, Subspace restrictions and affine composition for covering perfect hash families, Art Discrete Appl. Math. 1 (2018) #P2.03, doi:10.26493/2590-9770.1220.3a1; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**5. CA_43859_4_50_10.txt** (FAIL)

- sha256 (canonical form): `e160b91cd3615ef1aeede2a78f4b6921ee06007b0a5d1c22229ef8cffc8a493f`
- construction: Kianoosh Shokri, Lucia Moura and Brett Stevens (arXiv:2510.13122, Theorem 5.1) supplied the 43,921-row ingredient. Bai XunDi derived CA_43919_4_61_10.txt (doi:10.5281/zenodo.23787055). column deletion + pruning + tabu repair.
- builds on: postop-nck2013;tabu-n2004;mobius-sms2025;fuse-ckrs2010;deposit-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 43919 (row k=51, CITED S1 colbourn-2024-11-ug: CPHF IPO 3 (WCS) fuse)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "CPHF IPO 3 (WCS) fuse"; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. Shokri, L. Moura and B. Stevens, Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays, arXiv:2510.13122 (2025; v3, 16 Oct 2026); C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; M. Wagner, C. J. Colbourn and D. E. Simos, In-parameter-order strategies for covering perfect hash families, Appl. Math. Comput. 421 (2022) 126952, doi:10.1016/j.amc.2022.126952; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**6. CA_43881_4_52_10.txt** (FAIL)

- sha256 (canonical form): `6ae299548812411244f09effff9d043269572ffa7975a8624aaef1f88e3b8683`
- construction: Kianoosh Shokri, Lucia Moura and Brett Stevens (arXiv:2510.13122, Theorem 5.1) supplied the 43,921-row ingredient. Bai XunDi derived CA_43919_4_61_10.txt (doi:10.5281/zenodo.23787055). column deletion + pruning + tabu repair.
- builds on: postop-nck2013;tabu-n2004;mobius-sms2025;fuse-ckrs2010;deposit-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 43919 (row k=61, VERIFIED S7 pr-35: doi:10.5281/zenodo.23787055 (Bai XunDi 2026, covering arrays data and code), file arrays/CA_43919_4_61_10.txt inside arrays_t4.zip; exhaustive checker code/cacheck.py in code.zip; construction: K. Shokri, L. Moura and B. Stevens, arXiv:2510.13122)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (doi:10.5281/zenodo.23787055 (Bai XunDi 2026, covering arrays data and code), file arrays/CA_43919_4_61_10.txt inside arrays_t4.zip; exhaustive checker code/cacheck.py in code.zip; construction: K. Shokri, L. Moura and B. Stevens, arXiv:2510.13122, entered 2026-11-02); P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. Shokri, L. Moura and B. Stevens, Existence of 3 anti-cocircular truncated Moebius planes and constructions of strength-4 covering arrays, arXiv:2510.13122 (2025; v3, 16 Oct 2026); C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used


Not applied: the submission did not pass.
