# Changes to the table's files

This file announces changes to the files that programs read (`table/ca_table.csv` and the files
named in `table/CONVENTIONS.md`, section 5): new columns and new values of a closed list, each at
least 30 days before its first use.

## 2026-11-28: new columns lb, lb_rule and lb_reference in table/ca_frame.csv

- `table/ca_frame.csv` gains three columns, added at the end: `lb` (an integer, the proven lower
  bound on N at the step's t, k and v), `lb_rule` (the rule that proves it, a value of the closed
  list R0, R2, R3, R5 to R17 of `tools/lower_bounds.py`) and `lb_reference` (the ids of
  `table/references.csv` behind the bound, separated by `;`). The values are those of
  `table/lower_bounds.csv`. N = lb means the step is optimal.
- Added at once, without the 30 days' notice, at the request of the maintainer of the CAs package,
  the file's main reader, for its lower bound function. The existing columns keep their names,
  order and meaning.

## 2026-11-24: new column ai_tools, first used no earlier than 2026-12-25

- `table/ca_table.csv` gains one column, `ai_tools`, added at the end of the file. The existing
  columns keep their names, order and meaning.
- Values: `yes`, or empty. `yes` means the person responsible for the submission says that AI
  tools were used to find or build the array. Empty means that nothing has been stated.
- Where it comes from: the line `AI tools used: yes` or `AI tools used: no` in the submission's
  `HOW.md` (`submissions/README.md`, "How it was built"). For a row entered before the column
  exists, it is filled only when the person responsible for that submission says so.
- The column says only whether AI tools were used. Which tools, and any run records, are not
  recorded in the table.
