"""Row blocks for partial replication, with optional exact completion."""
from dataclasses import dataclass
from itertools import combinations, product

from construct import base_field


@dataclass(frozen=True)
class Layer:
    strength: int
    rows: tuple
    index: tuple
    shift: tuple


def columns(profile):
    if not profile or min(profile) < 1:
        raise ValueError("copy counts must be positive")
    return [(i, u) for i, h in enumerate(profile) for u in range(h)]


def expand(layers, add):
    for layer in layers:
        for row in layer.rows:
            yield tuple(add(row[j], shift) for j, shift in zip(layer.index, layer.shift))


def grouped_layer(profile, shifts, rows, strength, pool_inactive=False):
    members = columns(profile)
    active = [i for i, offsets in enumerate(shifts) if len(set(offsets)) > 1]
    if pool_inactive:
        codes = {i: j for j, i in enumerate(active)}
        index = tuple(codes.get(i, len(active)) for i, _ in members)
    else:
        index = tuple(i for i, _ in members)
    width = max(index) + 1
    if len(profile) != len(shifts) or any(len(s) != h for s, h in zip(shifts, profile)):
        raise ValueError("shift profile mismatch")
    if not 1 <= strength <= width or not rows or any(len(r) < width for r in rows):
        raise ValueError("insufficient ingredient width")
    return Layer(strength, tuple(tuple(r[:width]) for r in rows), index,
                 tuple(shifts[i][u] for i, u in members))


def accepts(layer, projection, target, sub):
    """Sufficient certificate using only the declared strength of this block."""
    mapped = {}
    for col, symbol in zip(projection, target):
        index = layer.index[col]
        value = sub(symbol, layer.shift[col])
        if index in mapped and mapped[index] != value:
            return False
        mapped[index] = value
    return len(mapped) <= layer.strength


def projected(rows, indices):
    return {tuple(row[i] for i in indices) for row in rows}


def finite_field(profile, q, base, pair):
    """Shared quadratic completion; unreplicated columns are the leading coefficient."""
    if not 3 <= max(profile) <= q:
        raise ValueError("the quadratic rule requires 3 to q labels in the largest group")
    add, mul = base_field(q)
    members = columns(profile)
    active = {i: j for j, i in enumerate(i for i, h in enumerate(profile) if h > 1)}
    d = len(active)
    if len(base[0]) != len(profile) or len(pair[0]) < d:
        raise ValueError("wrong ingredient widths")
    result = [tuple(row[i] for i,u in members) for row in base]
    for slope in range(1, q):
        for row in pair:
            result.append(tuple(add(row[active[i]], mul(slope,u)) if i in active else 0
                                for i,u in members))
    for a, b, c in product(range(q), repeat=3):
        if c != 0:
            result.append(tuple(add(add(a, mul(b,u)), mul(c,mul(u,u))) if i in active else c
                                for i,u in members))
    return result


def block_relative(profile, q, base, blocks, add, sub):
    """Strength-three schedules with a common prefix of labels and pooled inactive groups.

    Each block is a pair (per-group shift profiles, pair covering array).
    Finish with a globally shared diagonal-development row for each selected
    label word. Greedy coverage operates only on the exact same-group leave.
    """
    zero = tuple((0,) * h for h in profile)
    layers = [grouped_layer(profile, zero, base, 3)]
    layers.extend(grouped_layer(profile, shifts, pair, 2, pool_inactive=True)
                  for shifts, pair in blocks)
    for i, h in enumerate(profile):
        for a, b in combinations(range(h), 2):
            seen = {sub(shifts[i][b], shifts[i][a]) for shifts, _ in blocks}
            if seen | {0} != set(range(q)):
                raise ValueError(f"group {i}, labels {a}, {b} miss a nonzero difference")
    hmax = max(profile)
    triples = list(combinations(range(hmax), 3))
    uncovered = {(i, j, k, x, y) for i, j, k in triples for x, y in product(range(q), repeat=2)}
    # A word from a shorter group supplies a profile only for its own prefix triples.
    # Completion is shared, so delete a requirement only if every supporting group has it.
    for i, j, k in triples:
        common = set(product(range(q), repeat=2))
        for g, h in enumerate(profile):
            if h > k:
                common &= {(0, 0)} | {(sub(s[g][j], s[g][i]), sub(s[g][k], s[g][i]))
                                      for s, _ in blocks}
        uncovered.difference_update((i, j, k, x, y) for x, y in common)
    candidates = []
    for tail in product(range(q), repeat=hmax-1):
        word = (0,) + tail
        seen = {(i, j, k, sub(word[j], word[i]), sub(word[k], word[i])) for i, j, k in triples}
        candidates.append((word, seen))
    result = list(expand(layers, add))
    chosen = []
    while uncovered:
        word, covered = max(candidates, key=lambda item: len(item[1] & uncovered))
        assert covered & uncovered
        uncovered.difference_update(covered)
        chosen.append(word)
        result.extend(tuple(add(x, word[u]) for _, u in columns(profile)) for x in range(q))
    return result, chosen
