Construction: Extend two 256-row strength-three blocks over GF(4) whose union covers strength four on 17 columns. Assign labels 0 and 1 to the first block and labels 2 and 3 to the second. For each block, color its message points with two colors and duplicate selected points with the other color. Every four-point message line defined by fixing a triple of old columns sees both colors. Thus all triples of old columns together with the new column are covered. Keeping every original message preserves coverage of every four old columns.

Built from: Both blocks were generated from finite-field formulas. Tzanakis, Moura, Panario and Stevens give the LFSR method (Discrete Mathematics 339, 2016, 1158–1171, DOI 10.1016/j.disc.2015.10.040). See also Tzanakis' slide 34, which specifies a stride of five for the 17-column example. The use of line colors and overlapping blocking sets to add a column is related to Bai, DOI 10.5281/zenodo.23787051, especially Sections 3 and 5. Brown's “Monochromatic affine lines in finite vector spaces”, Fact 3, gives a bichromatic AG(2,4) example. Our explicit labeling below uses the triple directions of the two LFSR blocks. All array entries were computed from these mathematical ingredients.

Program: The following certificate fixes every field, coordinate, ordering and row. Rebuilding from it requires only polynomial arithmetic over GF(2). Form GF(256) with primitive element a satisfying a^8 + a^4 + a^3 + a^2 + 1 = 0. Embed GF(4) by identifying its symbols 0, 1, 2, 3 with 0, 1, a^85, a^170. Express each element of GF(256) uniquely on the ordered GF(4) basis (1,a,a^2,a^3), writing the coefficients in that order. In GF(4), addition is bitwise XOR on the symbol labels, and 2 times 2 equals 3.

Use blocks in order e=1,7. In block e, for old column j=0,...,16 use the four coordinates of a^(5*j*e), exponent reduced modulo 255, as generator column g_j. Enumerate the 256 messages m=(m0,m1,m2,m3) lexicographically with m0 changing slowest. The old entries are dot(m,g_j) in GF(4). Let u=64*m0+16*m1+4*m2+m3. Read bit u of the string below from left to right starting at zero. Append that bit in block one, or that bit plus two in block two. If u appears in the duplicate list, immediately after this row write its old entries again and complement the bit before adding the block offset.

Binary labels in message order

```text
1110100001110010010011010001101111011000101100100100111000010111101011101100100011010101010011000011001010101011000100110111010101111101100010001110101101000100001000101101011100010001101111101000100111010101011001001010111001110101001001101010101110010001
```

Duplicate message indices in both blocks

```text
4 14 17 27 36 46 49 59 76 79 89 90 101 102 112 115 137 140 141 152 153 156 163 166 167 178 179 182 194 207 215 218 229 232 240 253
```

The resulting 584-by-18 array uses ASCII spaces and LF line endings with a final LF. Its SHA-256 is `6683ccd46a1683d2f2127fc08b4138b9e809cf22ec49eecf98b18f954ee3c7f3`. A full check with `python ca_verify.py array.txt 4 4` tests all 3,060 column sets.

AI tools used: yes
