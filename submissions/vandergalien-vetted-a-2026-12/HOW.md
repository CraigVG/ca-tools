# Covering array constructions

AI tools used: yes

Construction: The per-array entries below describe the original construction and row reductions.

Built from: The entries name each starting array and its contributors.

Program: From this submission directory, run these commands with Python 3, NumPy, and a C++ compiler. The row edit recipes replay the final changes deterministically.

```sh
set -eu
repo=$(git rev-parse --show-toplevel)
out=$(mktemp -d)
python3 replay_rows.py edits/CA_28224_4_10_12.json.gz "$repo/table/arrays/CA_28423_4_14_12.txt" "$out/CA_28224_4_10_12.txt"
curl -fsSL https://zenodo.org/records/24271941/files/arrays_t4.zip -o "$out/24271941-arrays_t4.zip"
unzip -p "$out/24271941-arrays_t4.zip" CA_130319_4_20_18.txt > "$out/CA_130319_4_20_18_b616809a11be.txt"
python3 replay_rows.py edits/CA_130078_4_10_18.json.gz "$out/CA_130319_4_20_18_b616809a11be.txt" "$out/CA_130078_4_10_18.txt"
python3 replay_rows.py edits/CA_130260_4_12_18.json.gz "$out/CA_130319_4_20_18_b616809a11be.txt" "$out/CA_130260_4_12_18.txt"
unzip -p "$out/24271941-arrays_t4.zip" CA_390623_4_26_24.txt > "$out/CA_390623_4_26_24_7f149488354f.txt"
python3 replay_rows.py edits/CA_390589_4_12_24.json.gz "$out/CA_390623_4_26_24_7f149488354f.txt" "$out/CA_390589_4_12_24.txt"
unzip -p "$out/24271941-arrays_t4.zip" CA_279839_4_24_22.txt > "$out/CA_279839_4_24_22_6b2c5c3535de.txt"
python3 replay_rows.py edits/CA_279820_4_13_22.json.gz "$out/CA_279839_4_24_22_6b2c5c3535de.txt" "$out/CA_279820_4_13_22.txt"
python3 replay_rows.py edits/CA_390610_4_13_24.json.gz "$out/CA_390623_4_26_24_7f149488354f.txt" "$out/CA_390610_4_13_24.txt"
python3 replay_rows.py edits/CA_130306_4_14_18.json.gz "$out/CA_130319_4_20_18_b616809a11be.txt" "$out/CA_130306_4_14_18.txt"
python3 replay_rows.py edits/CA_279831_4_14_22.json.gz "$out/CA_279839_4_24_22_6b2c5c3535de.txt" "$out/CA_279831_4_14_22.txt"
python3 replay_rows.py edits/CA_390617_4_14_24.json.gz "$out/CA_390623_4_26_24_7f149488354f.txt" "$out/CA_390617_4_14_24.txt"
python3 replay_rows.py edits/CA_130312_4_15_18.json.gz "$out/CA_130319_4_20_18_b616809a11be.txt" "$out/CA_130312_4_15_18.txt"
python3 replay_rows.py edits/CA_279835_4_15_22.json.gz "$out/CA_279839_4_24_22_6b2c5c3535de.txt" "$out/CA_279835_4_15_22.txt"
python3 replay_rows.py edits/CA_390621_4_15_24.json.gz "$out/CA_390623_4_26_24_7f149488354f.txt" "$out/CA_390621_4_15_24.txt"
python3 replay_rows.py edits/CA_130316_4_16_18.json.gz "$out/CA_130319_4_20_18_b616809a11be.txt" "$out/CA_130316_4_16_18.txt"
unzip -p "$out/24271941-arrays_t4.zip" CA_279837_4_24_21.txt > "$out/CA_279837_4_24_21_4b907d41770f.txt"
python3 replay_rows.py edits/CA_279739_4_16_21.json.gz "$out/CA_279837_4_24_21_4b907d41770f.txt" "$out/CA_279739_4_16_21.txt"
python3 replay_rows.py edits/CA_130318_4_17_18.json.gz "$out/CA_130319_4_20_18_b616809a11be.txt" "$out/CA_130318_4_17_18.txt"
python3 replay_rows.py edits/CA_279770_4_17_21.json.gz "$out/CA_279837_4_24_21_4b907d41770f.txt" "$out/CA_279770_4_17_21.txt"
curl -fsSL https://zenodo.org/records/24787123/files/CA_106063_4_19_15.zip -o "$out/24787123-CA_106063_4_19_15.zip"
unzip -p "$out/24787123-CA_106063_4_19_15.zip" CA_106063_4_19_15.txt > "$out/CA_106063_4_19_15_6db6dbf97f4b.txt"
python3 replay_rows.py edits/CA_105975_4_19_15.json.gz "$out/CA_106063_4_19_15_6db6dbf97f4b.txt" "$out/CA_105975_4_19_15.txt"
curl -fsSL https://zenodo.org/records/23787055/files/arrays_t4.zip -o "$out/23787055-arrays_t4.zip"
unzip -p "$out/23787055-arrays_t4.zip" arrays/CA_43919_4_61_10.txt > "$out/CA_43919_4_61_10.txt"
python3 replay_rows.py edits/CA_43897_4_54_10.json.gz "$out/CA_43919_4_61_10.txt" "$out/CA_43897_4_54_10.txt"
curl -fsSL https://zenodo.org/records/23787055/files/arrays_t6.zip -o "$out/23787055-arrays_t6.zip"
unzip -p "$out/23787055-arrays_t6.zip" arrays/CA_223223_6_14_6.txt > "$out/CA_223223_6_14_6_a3762166a641.txt"
python3 replay_rows.py edits/CA_222923_6_14_6.json.gz "$out/CA_223223_6_14_6_a3762166a641.txt" "$out/CA_222923_6_14_6.txt"
unzip -p "$out/23787055-arrays_t6.zip" arrays/CA_229013_6_15_6.txt > "$out/CA_229013_6_15_6_3de2a6ce33be.txt"
python3 replay_rows.py edits/CA_228713_6_15_6.json.gz "$out/CA_229013_6_15_6_3de2a6ce33be.txt" "$out/CA_228713_6_15_6.txt"
python3 replay_rows.py edits/CA_887_7_23_2.json.gz "$repo/table/arrays/CA_906_7_23_2.txt" "$out/CA_887_7_23_2.txt"
python3 replay_rows.py edits/CA_1260_7_30_2.json.gz "$repo/table/arrays/CA_906_7_23_2.txt" "$out/CA_1260_7_30_2.txt"
python3 replay_rows.py edits/CA_1304_7_31_2.json.gz "$repo/table/arrays/CA_906_7_23_2.txt" "$out/CA_1304_7_31_2.txt"
python3 replay_rows.py edits/CA_1337_7_32_2.json.gz "$repo/table/arrays/CA_906_7_23_2.txt" "$out/CA_1337_7_32_2.txt"
python3 replay_rows.py edits/CA_2998_8_32_2.json.gz "$repo/table/arrays/CA_2003_8_23_2.txt" "$out/CA_2998_8_32_2.txt"
python3 replay_rows.py edits/CA_3084_8_33_2.json.gz "$repo/table/arrays/CA_2003_8_23_2.txt" "$out/CA_3084_8_33_2.txt"
python3 replay_rows.py edits/CA_5885_9_29_2.json.gz "$repo/table/arrays/CA_4192_9_23_2.txt" "$out/CA_5885_9_29_2.txt"
python3 replay_rows.py edits/CA_6112_9_30_2.json.gz "$repo/table/arrays/CA_4192_9_23_2.txt" "$out/CA_6112_9_30_2.txt"
python3 replay_rows.py edits/CA_6326_9_31_2.json.gz "$repo/table/arrays/CA_4192_9_23_2.txt" "$out/CA_6326_9_31_2.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_595_3_14_7.json "$out/CA_595_3_14_7.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_297_4_27_3.json "$out/CA_297_4_27_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_11264_4_27_8.json "$out/CA_11264_4_27_8.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_18225_4_30_9.json "$out/CA_18225_4_30_9.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_336_4_38_3.json "$out/CA_336_4_38_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_390_4_44_3.json "$out/CA_390_4_44_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_441_4_49_3.json "$out/CA_441_4_49_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_444_4_50_3.json "$out/CA_444_4_50_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_90112_5_19_8.json "$out/CA_90112_5_19_8.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_978_5_25_3.json "$out/CA_978_5_25_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_1353_5_26_3.json "$out/CA_1353_5_26_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_1392_5_29_3.json "$out/CA_1392_5_29_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_1395_5_30_3.json "$out/CA_1395_5_30_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_1488_5_33_3.json "$out/CA_1488_5_33_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_1722_5_42_3.json "$out/CA_1722_5_42_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_1803_5_44_3.json "$out/CA_1803_5_44_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_4680_6_27_3.json "$out/CA_4680_6_27_3.txt"
python3 -c 'import json,sys; from orbit_replay import rebuild_from_recipe; open(sys.argv[2],"wb").write(rebuild_from_recipe(json.load(open(sys.argv[1])))[1])' CA_5076_6_28_3.json "$out/CA_5076_6_28_3.txt"
```

Parent CA_130319_4_20_18_b616809a11be.txt.gz: https://zenodo.org/records/24271941/files/arrays_t4.zip (member CA_130319_4_20_18.txt).

Parent CA_390623_4_26_24_7f149488354f.txt.gz: https://zenodo.org/records/24271941/files/arrays_t4.zip (member CA_390623_4_26_24.txt).

Parent CA_279839_4_24_22_6b2c5c3535de.txt.gz: https://zenodo.org/records/24271941/files/arrays_t4.zip (member CA_279839_4_24_22.txt).

Parent CA_279837_4_24_21_4b907d41770f.txt.gz: https://zenodo.org/records/24271941/files/arrays_t4.zip (member CA_279837_4_24_21.txt).

Parent CA_106063_4_19_15_6db6dbf97f4b.txt.gz: https://zenodo.org/records/24787123/files/CA_106063_4_19_15.zip (member CA_106063_4_19_15.txt).

Parent CA_43919_4_61_10.txt: https://zenodo.org/records/23787055/files/arrays_t4.zip (member arrays/CA_43919_4_61_10.txt).

Parent CA_223223_6_14_6_a3762166a641.txt.gz: https://zenodo.org/records/23787055/files/arrays_t6.zip (member arrays/CA_223223_6_14_6.txt).

Parent CA_229013_6_15_6_3de2a6ce33be.txt.gz: https://zenodo.org/records/23787055/files/arrays_t6.zip (member arrays/CA_229013_6_15_6.txt).

## CA_28224_4_10_12.txt

Tianqi Tang. Parent CA_28423_4_14_12.txt. Projection or column extension with local row repair. ca_verify (0.02s,8t) & indep (0.03s) PASS (28224/28224 essential, min_priv=14, 0 dups); check_submission PASS. beats live 28329 and 104-cell LOO 28313; floor=28,423 (proj); diff=-9,759/+9,560.

## CA_130078_4_10_18.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_130319_4_20_18_b616809a11be.txt.gz. Projection or column extension with local row repair. ca_verify (0.09s,8t) & indep (0.12s) PASS (130078/130078 essential, min_priv=12, 0 dups); check_submission PASS. beats live 130091 and 104-cell LOO 130091; floor=130,318 (proj); diff=-4,419/+4,178.

## CA_130260_4_12_18.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_130319_4_20_18_b616809a11be.txt.gz. Projection or column extension with local row repair. ca_verify (0.13s,8t) & indep (0.17s) PASS (130260/130260 essential, min_priv=17, 0 dups); check_submission PASS. beats live 130280 and 104-cell LOO 130280; floor=130,319 (proj); diff=-2,688/+2,629.

## CA_390589_4_12_24.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_390623_4_26_24_7f149488354f.txt.gz. Projection or column extension with local row repair. ca_verify (0.52s,8t) & indep (0.52s) PASS (390589/390589 essential, min_priv=16, 0 dups); check_submission PASS. beats live 390620 and 104-cell LOO 390610; floor=390,623 (proj); diff=-1,932/+1,898.

## CA_279820_4_13_22.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_279839_4_24_22_6b2c5c3535de.txt.gz. Projection or column extension with local row repair. ca_verify (0.38s,8t) & indep (0.46s) PASS (279820/279820 essential, min_priv=32, 0 dups); check_submission PASS. beats live 279839 and 104-cell LOO 279831; floor=279,839 (proj); diff=-1,903/+1,884.

## CA_390610_4_13_24.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_390623_4_26_24_7f149488354f.txt.gz. Projection or column extension with local row repair. ca_verify (0.59s,8t) & indep (0.60s) PASS (390610/390610 essential, min_priv=34, 0 dups); check_submission PASS. beats live 390623 and 104-cell LOO 390617; floor=390,623 (proj); diff=-1,457/+1,444.

## CA_130306_4_14_18.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_130319_4_20_18_b616809a11be.txt.gz. Projection or column extension with local row repair. ca_verify (0.15s,8t) & indep (0.23s) PASS (130306/130306 essential, min_priv=69, 0 dups); check_submission PASS. beats live 130319 and 104-cell LOO 130312; floor=130,319 (proj); diff=-1,263/+1,250.

## CA_279831_4_14_22.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_279839_4_24_22_6b2c5c3535de.txt.gz. Projection or column extension with local row repair. ca_verify (0.42s,8t) & indep (0.54s) PASS (279831/279831 essential, min_priv=69, 0 dups); check_submission PASS. beats live 279839 and 104-cell LOO 279835; floor=279,839 (proj); diff=-922/+914.

## CA_390617_4_14_24.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_390623_4_26_24_7f149488354f.txt.gz. Projection or column extension with local row repair. ca_verify (0.68s,8t) & indep (0.74s) PASS (390617/390617 essential, min_priv=70, 0 dups); check_submission PASS. beats live 390623 and 104-cell LOO 390621; floor=390,623 (proj); diff=-763/+757.

## CA_130312_4_15_18.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_130319_4_20_18_b616809a11be.txt.gz. Projection or column extension with local row repair. ca_verify (0.20s,8t) & indep (0.28s) PASS (130312/130312 essential, min_priv=71, 0 dups); check_submission PASS. beats live 130319 and 104-cell LOO 130316; floor=130,319 (proj); diff=-1,012/+1,005.

## CA_279835_4_15_22.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_279839_4_24_22_6b2c5c3535de.txt.gz. Projection or column extension with local row repair. ca_verify (0.51s,8t) & indep (0.64s) PASS (279835/279835 essential, min_priv=70, 0 dups); check_submission PASS. beats live 279839 and 104-cell LOO 279839; floor=279,839 (proj); diff=-634/+630.

## CA_390621_4_15_24.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_390623_4_26_24_7f149488354f.txt.gz. Projection or column extension with local row repair. ca_verify (0.78s,8t) & indep (0.86s) PASS (390621/390621 essential, min_priv=70, 0 dups); check_submission PASS. beats live 390623 and 104-cell LOO 390623; floor=390,623 (proj); diff=-391/+389.

## CA_130316_4_16_18.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_130319_4_20_18_b616809a11be.txt.gz. Projection or column extension with local row repair. ca_verify (0.19s,8t) & indep (0.34s) PASS (130316/130316 essential, min_priv=125, 0 dups); check_submission PASS. beats live 130319 and 104-cell LOO 130318; floor=130,319 (proj); diff=-502/+499.

## CA_279739_4_16_21.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_279837_4_24_21_4b907d41770f.txt.gz. Projection or column extension with local row repair. ca_verify (0.58s,8t) & indep (0.79s) PASS (279739/279739 essential, min_priv=69, 0 dups); check_submission PASS. beats live 279832 and 104-cell LOO 279770; floor=279,837 (proj); diff=-5,145/+5,047.

## CA_130318_4_17_18.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_130319_4_20_18_b616809a11be.txt.gz. Projection or column extension with local row repair. ca_verify (0.25s,8t) & indep (0.46s) PASS (130318/130318 essential, min_priv=210, 0 dups); check_submission PASS. beats live 130319 and 104-cell LOO 130319; floor=130,319 (proj); diff=-223/+222.

## CA_279770_4_17_21.txt

Christopher Smolen (Zenodo 24271941, CC BY 4.0). Parent CA_279837_4_24_21_4b907d41770f.txt.gz. Projection or column extension with local row repair. ca_verify (0.68s,8t) & indep (0.87s) PASS (279770/279770 essential, min_priv=71, 0 dups); check_submission PASS. beats live 279837 and 104-cell LOO 279837; floor=279,837 (proj); diff=-6,014/+5,947.

## CA_105975_4_19_15.txt

Justus Jeserigk. Parent CA_106063_4_19_15_6db6dbf97f4b.txt.gz. Projection or column extension with local row repair. ca_verify (0.21s,8t) & indep (0.44s) PASS (105975/105975 essential, min_priv=72, 0 dups); check_submission PASS. beats live 106063 and 104-cell LOO 106063; floor=106,060; diff=-8,507/+8,421.

## CA_43897_4_54_10.txt

Kianoosh Shokri, Lucia Moura and Brett Stevens (arXiv 2510.13122, Theorem 5.1), and Bai XunDi (Zenodo 23787055). Parent CA_43919_4_61_10.txt. Projection or column extension with local row repair. ca_verify (1.17s,8t) & indep (6.92s) PASS (43897/43897 essential, min_priv=138, 0 dups); check_submission PASS. beats live 43919 and 104-cell LOO 43899; floor=43,919 (proj); diff=-4,630/+4,608.

## CA_222923_6_14_6.txt

Bai XunDi. Parent CA_223223_6_14_6_a3762166a641.txt.gz. Projection or column extension with local row repair. ca_verify (4.04s,8t) & indep (0.71s) PASS (222923/222923 essential, min_priv=1, 0 dups); check_submission PASS. beats live 222949 and 104-cell LOO 222949; floor=223,223; diff=-575/+275.  The starting array was Bai XunDi’s. T. N. Sitjar held the live incumbent with 222949 rows.

## CA_228713_6_15_6.txt

Bai XunDi. Parent CA_229013_6_15_6_3de2a6ce33be.txt.gz. Projection or column extension with local row repair. ca_verify (6.09s,8t) & indep (1.09s) PASS (228713/228713 essential, min_priv=1, 0 dups); check_submission PASS. beats live 228773 and 104-cell LOO 228773; floor=229,013; diff=-589/+289.  The starting array was Bai XunDi’s. T. N. Sitjar held the live incumbent with 228773 rows.

## CA_887_7_23_2.txt

Willy Nilsson. Parent CA_906_7_23_2.txt. Projection or column extension with local row repair. ca_verify (0.16s,8t) & indep (0.20s) PASS (887/887 essential, min_priv=4, 0 dups); check_submission PASS. beats live 906 and 104-cell LOO 906; floor=906; diff=-906/+887.

## CA_1260_7_30_2.txt

Willy Nilsson. Parent CA_906_7_23_2.txt. Projection or column extension with local row repair. ca_verify (0.86s,8t) & indep (1.53s) PASS (1260/1260 essential, min_priv=1, 0 dups); check_submission PASS. beats live 8120 and 104-cell LOO 1304; floor=ext +7 col; diff=902/906 orig pref.

## CA_1304_7_31_2.txt

Willy Nilsson. Parent CA_906_7_23_2.txt. Projection or column extension with local row repair. ca_verify (1.09s,8t) & indep (2.64s) PASS (1304/1304 essential, min_priv=1, 0 dups); check_submission PASS. beats live 8990 and 104-cell LOO 1337; floor=ext +8 col; diff=902/906 orig pref.

## CA_1337_7_32_2.txt

Willy Nilsson. Parent CA_906_7_23_2.txt. Projection or column extension with local row repair. ca_verify (1.30s,8t) & indep (3.39s) PASS (1337/1337 essential, min_priv=1, 0 dups); check_submission PASS. beats live 9920 and 104-cell LOO 1542; floor=ext +9 col; diff=900/906 orig pref.

## CA_2998_8_32_2.txt

Willy Nilsson. Parent CA_2003_8_23_2.txt. Projection or column extension with local row repair. ca_verify (22.37s,8t) & indep (19.71s) PASS (2998/2998 essential, min_priv=1, 0 dups); check_submission PASS. beats live 40920 and 104-cell LOO 3084; floor=ext +9 col; diff=1,977/2,003 orig pref.

## CA_3084_8_33_2.txt

Willy Nilsson. Parent CA_2003_8_23_2.txt. Projection or column extension with local row repair. ca_verify (28.91s,8t) & indep (30.04s) PASS (3084/3084 essential, min_priv=1, 0 dups); check_submission PASS. beats live 46376 and 104-cell LOO 3870; floor=ext +10 col; diff=1,974/2,003 orig pref.

## CA_5885_9_29_2.txt

Willy Nilsson. Parent CA_4192_9_23_2.txt. Projection or column extension with local row repair. ca_verify (131.31s,8t) & indep (41.73s) PASS (5885/5885 essential, min_priv=1, 0 dups); check_submission PASS. beats live 47502 and 104-cell LOO 6112; floor=ext +6 col; diff=4,162/4,192 orig pref.

## CA_6112_9_30_2.txt

Willy Nilsson. Parent CA_4192_9_23_2.txt. Projection or column extension with local row repair. ca_verify (181.79s,8t) & indep (59.75s) PASS (6112/6112 essential, min_priv=1, 0 dups); check_submission PASS. beats live 54810 and 104-cell LOO 6326; floor=ext +7 col; diff=4,155/4,192 orig pref.

## CA_6326_9_31_2.txt

Willy Nilsson. Parent CA_4192_9_23_2.txt. Projection or column extension with local row repair. ca_verify (247.65s,8t) & indep (90.53s) PASS (6326/6326 essential, min_priv=1, 0 dups); check_submission PASS. beats live 62930 and 104-cell LOO 8556; floor=ext +8 col; diff=4,148/4,192 orig pref.

## CA_595_3_14_7.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_595_3_14_7.json.

## CA_297_4_27_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_297_4_27_3.json.

## CA_11264_4_27_8.txt

Craig Vander Galien. Independently searched starters. aligned cphf. See CA_11264_4_27_8.json. Uses the CPHF expansion of Sherwood, Martirosyan and Colbourn, subspace restrictions of Colbourn and Lanus, and restricted entries of Torres-Jiménez and Izquierdo-Márquez. Degree-four 19-point arcs in PG(2,8) were reported in 2012.

## CA_18225_4_30_9.txt

Craig Vander Galien. Independently searched starters. aligned cphf. See CA_18225_4_30_9.json. Uses the CPHF expansion of Sherwood, Martirosyan and Colbourn, subspace restrictions of Colbourn and Lanus, and restricted entries of Torres-Jiménez and Izquierdo-Márquez. Degree-four 19-point arcs in PG(2,8) were reported in 2012.

## CA_336_4_38_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_336_4_38_3.json.

## CA_390_4_44_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_390_4_44_3.json.

## CA_441_4_49_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_441_4_49_3.json.

## CA_444_4_50_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_444_4_50_3.json.

## CA_90112_5_19_8.txt

Craig Vander Galien. Independently searched starters. aligned cphf. See CA_90112_5_19_8.json. Uses the CPHF expansion of Sherwood, Martirosyan and Colbourn, subspace restrictions of Colbourn and Lanus, and restricted entries of Torres-Jiménez and Izquierdo-Márquez. Degree-four 19-point arcs in PG(2,8) were reported in 2012.

## CA_978_5_25_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_978_5_25_3.json.

## CA_1353_5_26_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_1353_5_26_3.json.

## CA_1392_5_29_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_1392_5_29_3.json.

## CA_1395_5_30_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_1395_5_30_3.json.

## CA_1488_5_33_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_1488_5_33_3.json.

## CA_1722_5_42_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_1722_5_42_3.json.

## CA_1803_5_44_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_1803_5_44_3.json.

## CPHF_4_16_4_6.txt

Craig Vander Galien. Independently searched starters. aligned cphf. See CA_15868_6_16_4.json. Uses the CPHF expansion of Sherwood, Martirosyan and Colbourn, subspace restrictions of Colbourn and Lanus, and restricted entries of Torres-Jiménez and Izquierdo-Márquez. Degree-four 19-point arcs in PG(2,8) were reported in 2012.

## CA_4680_6_27_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_4680_6_27_3.json.

## CA_5076_6_28_3.txt

Craig Vander Galien. Independently searched starters. group orbit. See CA_5076_6_28_3.json.

## Group development and CPHF antecedents


Craig Vander Galien searched for the numerical witnesses with AI assistance. Meagher and Stevens established group development. Colbourn's cyclotomy is pertinent to the multiplicative coset families. The integer program selects starter orbits, and an optimal solver status applies only to its finite search instance. Column generation for the 595-row witness is a search method. The strength-three LFSR constructions of Shokri and Moura are prior art for comparison. Their underlying 2q³−1 family gives 685 rows at q=7. The comparison inventory also checks published improvements represented in the tables. [Group constructions and ternary search](https://doi.org/10.1155/2012/897027) · [Colbourn](https://doi.org/10.1007/s10623-009-9333-8) · [Shokri and Moura](https://doi.org/10.1002/jcd.21963)

The aligned witnesses build on Sherwood, Martirosyan and Colbourn's CPHF expansion, Colbourn and Lanus's subspace restrictions, and Torres-Jiménez and Izquierdo-Márquez's restricted entries. Repeated projective-line points and 19-point degree-four arcs are geometric ingredients. The program searches for the plane arc. A 2012 paper already reports (19,4)-arcs in PG(2,8). The search constructed its own point sets. Bai's Singer-cycle families are a comparison and a precedent for certificate submission. The recipes generate their starters independently. Searches included “PG(2,8) (19,4) arcs”, the three aligned row counts with “covering perfect hash families”, and “ternary covering arrays 978 25 cyclotomy”. No same-or-better endpoint surfaced in the searched sources. [Arc construction](https://iasj.rdd.edu.iq/journals/uploads/2024/12/16/1130c99331669db8958ec5906d3595b6.pdf) · [Colbourn and Lanus](https://doi.org/10.26493/2590-9770.1220.3a1) · [Restricted entries](https://www.sciencedirect.com/science/article/abs/pii/S0096300319308185) · [Bai](https://doi.org/10.5281/zenodo.23787053)


The native certificate uses full affine pairs 4,4. From 16,372 unfiltered rows, the two shared prefixes each deduct 252 rows, giving 15,868.
