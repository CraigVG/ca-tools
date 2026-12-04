"""Rebuild CA(284; 3, 110, 4) from the ca-tools table arrays.

Usage (from the ca-tools repository root):
    python3 submissions/kimdohyeon-t3-v4-k110-2026-12/programs/rebuild.py table/arrays OUTDIR
Deterministic; the output is identical to the submitted file.
"""
import sys
from pathlib import Path
from construct import read, write
from layers import finite_field

def main(src, out):
    src, out = Path(src), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    base = read(src / 'CA_152_3_38_4.txt')   # strength 3, 38 columns
    pair = read(src / 'CA_28_2_24_4.txt')    # strength 2, 24 columns
    profile = (4,) * 24 + (1,) * 14          # 24 groups of four copies, 14 singleton groups
    rows = finite_field(profile, 4, base, pair)
    name = f'CA_{len(rows)}_3_{len(rows[0])}_4.txt'
    write(out / name, rows)
    print(name)

if __name__ == '__main__':
    main(*sys.argv[1:3])
