"""Rebuild CA(15856; 3, 768, 16) and CA(15854; 3, 768, 15) from the ca-tools table arrays.

Usage (from the ca-tools repository root):
    python3 submissions/kimdohyeon-t3-v15-v16-k768-2026-12/programs/rebuild.py table/arrays OUTDIR
Deterministic; the outputs are identical to the submitted files.
"""
import sys
from pathlib import Path
from construct import read, write
from algebra import triangle_replication

def fuse_two_rows(rows, source_v, target_v):
    """Colbourn, Keri, Rivas Soriano and Schlage-Puchta 2010, Lemma 3.1: CA(N; t, k, v) -> CA(N - 2; t, k, v - 1)."""
    for top in range(source_v - 1, target_v - 1, -1):
        a, b, *tail = rows
        def swap(x, y):
            return top if x == y else y if x == top else x
        partner = tuple(0 if x == y else swap(x, y) for x, y in zip(b, a))
        rows = [tuple(z if x == y else swap(x, y) for x, y, z in zip(row, a, partner)) for row in tail]
    return rows

def main(src, out):
    src, out = Path(src), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    base = read(src / "CA_8176_3_258_16.txt.gz")
    pair = read(src / "CA_256_2_17_16.txt")
    rows16 = triangle_replication(base, pair, 16, 17)
    write(out / f"CA_{len(rows16)}_3_{len(rows16[0])}_16.txt", rows16)
    rows15 = fuse_two_rows(rows16, 16, 15)
    write(out / f"CA_{len(rows15)}_3_{len(rows15[0])}_15.txt", rows15)
    print(len(rows16), len(rows15))

if __name__ == "__main__":
    main(*sys.argv[1:3])
