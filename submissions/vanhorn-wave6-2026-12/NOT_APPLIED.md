# Not added to the table

Checked again on main at 052f2d5; it did not pass. Delete this file to try again.

## Covering array submission check: `vanhorn-wave6-2026-12`

**Result: FAIL.** 0 of 7 claims passed; nothing is applied to the table until every claim passes.

Checked 2026-12-06 with `ca_verify` (ca_verify 052f2d5 2026-12-06 github-actions), 2 threads, budget 15.0 min per array, full check when its predicted time is at most 40 percent of that, otherwise a screen of 20 windows x 30 columns. Total time 0.2 s.

| # | file | t | v | k | N | result | status | vs table | previous best | time |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | CA_1655_3_13_10.txt | 3 | 10 | 13 | 1655 | FAIL | failed | exceeds_table | 1727 | 0.0 s |
| 2 | CA_1365_3_74_8.txt | 3 | 8 | 74 | 1365 | FAIL | failed | exceeds_table | 1406 | 0.1 s |
| 3 | CA_845_3_58_7.txt | 3 | 7 | 58 | 845 | FAIL | failed | exceeds_table | 884 | 0.0 s |
| 4 | CA_559_3_11_7.txt | 3 | 7 | 11 | 559 | FAIL | failed | exceeds_table | 594 | 0.0 s |
| 5 | CA_1859_3_13_11.txt | 3 | 11 | 13 | 1859 | FAIL | failed | exceeds_table | 1870 | 0.0 s |
| 6 | CA_810_3_11_8.txt | 3 | 8 | 11 | 810 | FAIL | failed | exceeds_table | 812 | 0.0 s |
| 7 | CA_686_5_13_3.txt | 5 | 3 | 13 | 686 | FAIL | failed | exceeds_table | 687 | 0.0 s |

### Credit check

Flags for the maintainer's review of credit. They do not affect the result above; the maintainer reads the credit of every submission before merging.

No flags.

### Details

**1. CA_1655_3_13_10.txt** (FAIL)

- sha256 (canonical form): `933c13634a849db599bcc47726cc7d534c3fa981e7e980d1c051b4a63f5598ce`
- construction: GPU full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Justus Jeserigk's CA(1727; 3, 13, 10) (CA_1727_3_13_10.txt)
- builds on: postop-nck2013;sa-cgmc2003;tabu-n2004;oa-bush1952;fuse-ckrs2010;polychrome-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 1727 (row k=13, VERIFIED S7 pr-91: https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_reps_vq.py ; https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_lift.py ; needs in the same directory: https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/gen_general_tqv.py ; cmd: python3 phase7_reps_vq.py 11 10 R_q11_v10.txt && python3 phase7_lift.py --q 11 --v 10 --reps R_q11_v10.txt --check-m --t 3 --out CA_1727_3_13_10.txt)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_reps_vq.py ; https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/phase7_lift.py ; needs in the same directory: https://github.com/Justus42/Math_Gemini_Antigravity/blob/da59460e9b5c1d1ac235a5f484454352bca77cbe/scripts/gen_general_tqv.py ; cmd: python3 phase7_reps_vq.py 11 10 R_q11_v10.txt && python3 phase7_lift.py --q 11 --v 10 --reps R_q11_v10.txt --check-m --t 3 --out CA_1727_3_13_10.txt, entered 2026-11-27); P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays from line-polychromatic colourings of affine planes, preprint, Zenodo (2026), doi:10.5281/zenodo.23787051; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**2. CA_1365_3_74_8.txt** (FAIL)

- sha256 (canonical form): `13616516b2fdfcdcc1132611a56d3fe1dd2e131406783941458b27cfd48f4702`
- construction: GPU frozen-core column extension followed by full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Christopher Smolen's CA(1023; 3, 73, 8) (CA_1023_3_73_8.txt)
- builds on: caex-tjaa2021;postop-nck2013;sa-cgmc2003;tabu-n2004;lfsr-rms2014
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 1406 (row k=74, VERIFIED S7 pr-20: https://github.com/tns-research/covering-array-records release v1.5 (doi:10.5281/zenodo.23864483), arrays/CA_1406_3_74_8.txt; search program generators/postop.c)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (https://github.com/tns-research/covering-array-records release v1.5 (doi:10.5281/zenodo.23864483), arrays/CA_1406_3_74_8.txt; search program generators/postop.c, entered 2026-11-01); J. Torres-Jimenez, B. Acevedo-Juarez and H. Avila-George, Covering array EXtender, Appl. Math. Comput. 402 (2021) 126122, doi:10.1016/j.amc.2021.126122; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; S. Raaphorst, L. Moura and B. Stevens, A construction for strength-3 covering arrays from linear feedback shift register sequences, Des. Codes Cryptogr. 73 (2014) 949-968, doi:10.1007/s10623-013-9835-2; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**3. CA_845_3_58_7.txt** (FAIL)

- sha256 (canonical form): `a52b1304a04c8fb7d80362b4a235518fe01118c31b03d55f68b61ac6f9d9e779`
- construction: GPU frozen-core column extension followed by full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Christopher Smolen's CA(685; 3, 57, 7) (CA_685_3_57_7.txt)
- builds on: caex-tjaa2021;postop-nck2013;sa-cgmc2003;tabu-n2004;lfsr-rms2014
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 884 (row k=58, VERIFIED S7 pr-76: https://github.com/tns-research/covering-array-records release v1.10 (doi:10.5281/zenodo.24205260), arrays/CA_884_3_58_7.txt; search program generators/v1.10/CA_884_3_58_7.c)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (https://github.com/tns-research/covering-array-records release v1.10 (doi:10.5281/zenodo.24205260), arrays/CA_884_3_58_7.txt; search program generators/v1.10/CA_884_3_58_7.c, entered 2026-11-14); J. Torres-Jimenez, B. Acevedo-Juarez and H. Avila-George, Covering array EXtender, Appl. Math. Comput. 402 (2021) 126122, doi:10.1016/j.amc.2021.126122; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; S. Raaphorst, L. Moura and B. Stevens, A construction for strength-3 covering arrays from linear feedback shift register sequences, Des. Codes Cryptogr. 73 (2014) 949-968, doi:10.1007/s10623-013-9835-2; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**4. CA_559_3_11_7.txt** (FAIL)

- sha256 (canonical form): `386681897c61e77a5118edc687639f53b8998bbee694f30c24930684524f3da5`
- construction: GPU frozen-core column extension followed by full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Oleksii Kukuiev's CA(477; 3, 10, 7) (CA_477_3_10_7.txt)
- builds on: caex-tjaa2021;postop-nck2013;sa-cgmc2003;tabu-n2004;fuse-ckrs2010
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 594 (row k=11, VERIFIED S7 pr-169: Starting array table/arrays/CA_612_3_11_7.txt by Matt Van Horn at ca-tools d89d7bcc46729e1b04be2a377ab5494c38dca798; reduction command and settings in HOW.md)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (Starting array table/arrays/CA_612_3_11_7.txt by Matt Van Horn at ca-tools d89d7bcc46729e1b04be2a377ab5494c38dca798; reduction command and settings in HOW.md, entered 2026-12-05); J. Torres-Jimenez, B. Acevedo-Juarez and H. Avila-George, Covering array EXtender, Appl. Math. Comput. 402 (2021) 126122, doi:10.1016/j.amc.2021.126122; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**5. CA_1859_3_13_11.txt** (FAIL)

- sha256 (canonical form): `379fad2a8063e7f0d86c5b37aeecb29dfc2da9884a8ab961ba0aba4d8d3d52c7`
- construction: GPU full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Justus Jeserigk's CA(1870; 3, 13, 11) (CA_1870_3_13_11.txt)
- builds on: postop-nck2013;sa-cgmc2003;tabu-n2004;oa-bush1952;fuse-ckrs2010;polychrome-bai2026;pgl-s2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 1870 (row k=13, VERIFIED S7 pr-113: https://github.com/Justus42/covering-arrays-theory/blob/4e11c365fc1175bac1eb59bedbcb6dd953d4640b/scripts/phase7_lift.py ; list: https://github.com/Justus42/covering-arrays-theory/blob/4e11c365fc1175bac1eb59bedbcb6dd953d4640b/data/phase8/R_q11_m170.txt ; needs in the same directory: https://github.com/Justus42/covering-arrays-theory/blob/4e11c365fc1175bac1eb59bedbcb6dd953d4640b/scripts/gen_general_tqv.py ; cmd: python3 phase7_lift.py --q 11 --reps R_q11_m170.txt --check-m --t 3 --out CA_1870_3_13_11.txt)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (https://github.com/Justus42/covering-arrays-theory/blob/4e11c365fc1175bac1eb59bedbcb6dd953d4640b/scripts/phase7_lift.py ; list: https://github.com/Justus42/covering-arrays-theory/blob/4e11c365fc1175bac1eb59bedbcb6dd953d4640b/data/phase8/R_q11_m170.txt ; needs in the same directory: https://github.com/Justus42/covering-arrays-theory/blob/4e11c365fc1175bac1eb59bedbcb6dd953d4640b/scripts/gen_general_tqv.py ; cmd: python3 phase7_lift.py --q 11 --reps R_q11_m170.txt --check-m --t 3 --out CA_1870_3_13_11.txt, entered 2026-11-30); P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; C. J. Colbourn, G. Keri, P. P. Rivas Soriano and J.-C. Schlage-Puchta, Covering and radius-covering arrays: constructions and classification, Discrete Appl. Math. 158 (2010) 1158-1180, doi:10.1016/j.dam.2010.03.008; X. Bai, Covering arrays from line-polychromatic colourings of affine planes, preprint, Zenodo (2026), doi:10.5281/zenodo.23787051; T. N. Sitjar, New upper bounds for covering arrays of strengths 3 to 6, preprint, Zenodo (2026), doi:10.5281/zenodo.23842218; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**6. CA_810_3_11_8.txt** (FAIL)

- sha256 (canonical form): `cf8de6a7a8114ea5bf5a92f74ba61b3c45d9a80140a077d4fefd52444a1594d7`
- construction: GPU full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Bai XunDi's CA(812; 3, 11, 8) (CA_812_3_11_8.txt)
- builds on: postop-nck2013;sa-cgmc2003;tabu-n2004;deposit-bai2026;oa-bush1952;polychrome-bai2026
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 812 (row k=11, VERIFIED S7 pr-8: doi:10.5281/zenodo.23787055 (Bai XunDi 2026, covering arrays data and code), file arrays/CA_812_3_11_8.txt inside arrays_t3.zip; exhaustive checker code/cacheck.py in code.zip)
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is a VERIFIED row of this table (doi:10.5281/zenodo.23787055 (Bai XunDi 2026, covering arrays data and code), file arrays/CA_812_3_11_8.txt inside arrays_t3.zip; exhaustive checker code/cacheck.py in code.zip, entered 2026-11-01); P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; X. Bai, Covering arrays: verified improvements to the ca-tools table (data, certificates, verification code, Lean sources), Zenodo, version 1.0 (2026), doi:10.5281/zenodo.23787055; K. A. Bush, Orthogonal arrays of index unity, Ann. Math. Statist. 23 (1952) 426-434, doi:10.1214/aoms/1177729387; X. Bai, Covering arrays from line-polychromatic colourings of affine planes, preprint, Zenodo (2026), doi:10.5281/zenodo.23787051; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used

**7. CA_686_5_13_3.txt** (FAIL)

- sha256 (canonical form): `6774574568f5be5a7b395252464a7152d3f8f543f1c6d7d610d5f240d725c7ec`
- construction: GPU frozen-core column extension followed by full-unfreeze iterative row-deletion and missing-tuple guided tabu/SA polish warm-started from Scott Swingle's CA(483; 5, 12, 3) (CA_483_5_12_3.txt)
- builds on: caex-tjaa2021;postop-nck2013;sa-cgmc2003;tabu-n2004;cphf-smc2006;epv-ti2018
- **not checked: total time budget exhausted**
- table: exceeds_table; previous best 687 (row k=13, CITED S1 colbourn-2024-11-ug: CPHF 3-stage (TJ-IM))
- similarity: no match (no known array with the same N, k and v)
- prior work to cite: the previous best is an entry of the Colbourn tables (November 2024 status, preserved in the CAs package as colbournBigFrame), labelled "CPHF 3-stage (TJ-IM)"; J. Torres-Jimenez, B. Acevedo-Juarez and H. Avila-George, Covering array EXtender, Appl. Math. Comput. 402 (2021) 126122, doi:10.1016/j.amc.2021.126122; P. Nayeri, C. J. Colbourn and G. Konjevod, Randomized post-optimization of covering arrays, European J. Combin. 34 (2013) 91-103, doi:10.1016/j.ejc.2012.07.017; M. B. Cohen, P. B. Gibbons, W. B. Mugridge and C. J. Colbourn, Constructing test suites for interaction testing, Proc. 25th Int. Conf. Software Engineering (ICSE 2003) 38-48, doi:10.1109/ICSE.2003.1201186; K. J. Nurmela, Upper bounds for covering arrays by tabu search, Discrete Appl. Math. 138 (2004) 143-152, doi:10.1016/S0166-218X(03)00291-9; G. B. Sherwood, S. S. Martirosyan and C. J. Colbourn, Covering arrays of higher strength from permutation vectors, J. Combin. Des. 14 (2006) 202-213, doi:10.1002/jcd.20067; J. Torres-Jimenez and I. Izquierdo-Marquez, Covering arrays of strength three from extended permutation vectors, Des. Codes Cryptogr. 86 (2018) 2629-2643, doi:10.1007/s10623-018-0465-6; J. Torres-Jimenez and I. Izquierdo-Marquez, A simulated annealing algorithm to construct covering perfect hash families, Math. Probl. Eng. 2018 (2018) 1860673, doi:10.1155/2018/1860673; this table: C. Smolen, ca-tools, https://github.com/chrispbsmolen/ca-tools, with the commit used


Not applied: the submission did not pass.
