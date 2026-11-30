# Not added to the table

Checked again on main at 7f522b4; it did not pass. Delete this file to try again (deleting it also starts the sharded exact checks of certificate-check.yml again).

```
note: builds_on: added polychrome-bai2026: the construction text names this method
note: builds_on: added polychrome-bai2026: the construction text names this method
note: builds_on: added polychrome-bai2026: the construction text names this method
note: builds_on: added polychrome-bai2026: the construction text names this method
note: builds_on: added polychrome-bai2026: the construction text names this method
claim 1: https://zenodo.org/records/23787055/files/arrays_t5.zip::arrays/CA_2756193_5_26_17.txt
note: sharded exact check on main: ca_verify 689441c99288, every one of the 65780 column sets checked, in 7 shards merged by tools/ca_shard_merge.py
  PASS verified exceeds_table (previous best 2839697)
claim 2: https://zenodo.org/records/23787055/files/arrays_t5.zip::arrays/CA_8808854_5_25_20.txt
note: ca_verify on 1 thread(s), to stay within 14 GB
  FAIL full verification did not finish within the budget and the array is too narrow to screen
claim 3: https://zenodo.org/records/23787055/files/arrays_t5b.zip::arrays/CA_12687420_5_27_20.txt
  FAIL its check with ca_verify needs 15.2 GB on one thread (12687420 rows x 27 columns), above the 14 GB a GitHub runner can give it, so it cannot be checked here
claim 4: https://zenodo.org/records/23787055/files/arrays_t5b.zip::arrays/CA_9088709_5_25_21.txt
note: ca_verify on 1 thread(s), to stay within 14 GB
  FAIL full verification did not finish within the budget and the array is too narrow to screen
claim 5: https://zenodo.org/records/23787055/files/arrays_t5b.zip::arrays/CA_9368568_5_25_22.txt
  FAIL its check with ca_verify needs 14.2 GB on one thread (9368568 rows x 25 columns), above the 14 GB a GitHub runner can give it, so it cannot be checked here
claim 6: https://zenodo.org/records/23787055/files/arrays_t5b.zip::arrays/CA_14249976_5_27_24.txt
  FAIL its check with ca_verify needs 27.2 GB on one thread (14249976 rows x 27 columns), above the 14 GB a GitHub runner can give it, so it cannot be checked here
claim 7: https://zenodo.org/records/23787055/files/arrays_t6.zip::arrays/CA_3382071_6_18_11.txt
  FAIL full verification did not finish within the budget and the array is too narrow to screen
claim 8: https://zenodo.org/records/23787055/files/arrays_t6.zip::arrays/CA_9282325_6_21_13.txt
  FAIL its check with ca_verify needs 34.6 GB on one thread (9282325 rows x 21 columns), above the 14 GB a GitHub runner can give it, so it cannot be checked here
Not every claim passed; nothing applied.
```
