# Covering array constructions

AI tools used: yes

Construction: The per-array entries below describe the original construction and row reductions.

Built from: The entries name each starting array and its contributors.

Program: From this submission directory, run these commands with Python 3, NumPy, and a C++ compiler. The row edit recipes replay the final changes deterministically.

```sh
set -eu
repo=$(git rev-parse --show-toplevel)
out=$(mktemp -d)
gunzip -c "$repo/table/arrays/CA_8176_3_258_16.txt.gz" > "$out/CA_8176_3_258_16.txt"
c++ -O2 format.cpp -o format
python3 family_replay.py R2_8171_3_65_14.json "$repo" "$out/CA_8171_3_65_14.txt"
python3 family_replay.py R2_279838_4_17_22.json "$repo" "$out/CA_279838_4_17_22.txt"
python3 family_replay.py R2_279835_4_20_21.json "$repo" "$out/CA_279835_4_20_21.txt"
python3 family_replay.py R2_279832_4_23_20.json "$repo" "$out/CA_279832_4_23_20.txt"
python3 family_replay.py R2_279833_4_24_20.json "$repo" "$out/CA_279833_4_24_20.txt"
python3 family_replay.py R2_279836_4_24_21.json "$repo" "$out/CA_279836_4_24_21.txt"
python3 family_replay.py R3_531197_4_28_22.json "$repo" "$out/CA_531197_4_28_22.txt"
python3 family_replay.py R3_1048532_5_12_15.json "$repo" "$out/CA_1048532_5_12_15.txt"
python3 family_replay.py R3_320768_5_21_10.json "$repo" "$out/CA_320768_5_21_10.txt"
```



## CA_8171_3_65_14.txt

C. J. Colbourn, C. Ingalls, J. Jedwab, M. Saaltink, K. W. Smith and B. Stevens 2024 (the construction and the size), T. N. Sitjar (the array). Parent CA_8176_3_258_16.txt.gz. column-wise symbol partitions with certified row deletion. Parent floor prior_review_vetted. Parent row difference prior_review_vetted.

## CA_279838_4_17_22.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_23_4. column-wise symbol partitions with certified row deletion. Parent floor prior_review_vetted. Parent row difference prior_review_vetted.

## CA_279835_4_20_21.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_23_4. column-wise symbol partitions with certified row deletion. Parent floor prior_review_vetted. Parent row difference prior_review_vetted.

## CA_279832_4_23_20.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_23_4. column-wise symbol partitions with certified row deletion. Parent floor prior_review_vetted. Parent row difference prior_review_vetted.

## CA_279833_4_24_20.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_23_4. column-wise symbol partitions with certified row deletion. Parent floor prior_review_vetted. Parent row difference prior_review_vetted.

## CA_279836_4_24_21.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_23_4. column-wise symbol partitions with certified row deletion. Parent floor prior_review_vetted. Parent row difference prior_review_vetted.

## CA_531197_4_28_22.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_27_4. balanced symbol fusion with exact row deletion. Parent floor algebraic/product. Parent row difference n/a.

## CA_1048532_5_12_15.txt

K. A. Bush; R. C. Bose (field orthogonal array). Parent Bush_16_5. balanced symbol fusion with exact row deletion. Parent floor algebraic/product. Parent row difference n/a.

## CA_320768_5_21_10.txt

Bai XunDi, two-block covering arrays from genus-two curves, supplement C. Parent supplement_C/genus2/certificates/cert_g2_t5_q11_n23.json. two-block fusion with row deletion certified on singular column sets. Parent floor algebraic/product. Parent row difference n/a.

The column projections follow the precedent indexed as proj-c2008. The 8,171-row witness starts from the 8,176-row table array supplied by T. N. Sitjar. Its parent construction is due to Colbourn, Ingalls, Jedwab, Saaltink, Smith and Stevens. The genus-two ingredient for the 320,768-row witness is in [Bai’s supplement C](https://doi.org/10.5281/zenodo.24055371).
