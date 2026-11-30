# Not added to the table

Checked again on main at 6e43245; it did not pass. Delete this file to try again (deleting it also starts the sharded exact checks of certificate-check.yml again).

```
claim 1: https://zenodo.org/records/24653969/files/CA_5622144_5_7_22.zip::CA_5622144_5_7_22.txt
note: sharded exact check on main: ca_verify 689441c99288, every one of the 21 column sets checked, in 1 shard merged by tools/ca_shard_merge.py
  PASS verified exceeds_table (previous best 6194819)
claim 2: https://zenodo.org/records/24653969/files/CA_6324912_5_8_22.zip::CA_6324912_5_8_22.txt
note: sharded exact check on main: ca_verify 689441c99288, every one of the 56 column sets checked, in 1 shard merged by tools/ca_shard_merge.py
  PASS verified exceeds_table (previous best 6436341)
claim 3: https://zenodo.org/records/24653969/files/CA_14428125_6_8_15.zip::CA_14428125_6_8_15.txt
note: ca_verify stopped (return code 2); exact count not run: C(8,6)*N above 400000000; 
  FAIL ca_verify error: ca_verify stopped (return code 2); exact count not run: C(8,6)*N above 400000000
claim 4: https://zenodo.org/records/24653969/files/CA_102102525_6_8_21.zip::CA_102102525_6_8_21.txt
note: ca_verify stopped (return code 2); exact count not run: C(8,6)*N above 400000000; 
  FAIL ca_verify error: ca_verify stopped (return code 2); exact count not run: C(8,6)*N above 400000000
Not every claim passed; nothing applied.
```
