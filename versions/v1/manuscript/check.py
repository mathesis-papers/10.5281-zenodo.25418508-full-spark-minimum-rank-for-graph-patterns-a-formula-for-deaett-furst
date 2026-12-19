"""Exact small-graph checks. Run with Python 3.9 or later."""
from itertools import combinations
from functools import reduce
from operator import or_


def families(n):
    if n == 0:
        yield ()
        return
    x = 1 << (n - 1)
    for f in families(n - 1):
        yield f
        yield f + (x,)
        for i, a in enumerate(f):
            yield f[:i] + (a | x,) + f[i+1:]


def bits(s):
    while s:
        yield (s & -s).bit_length() - 1
        s &= s - 1


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def connected(n, edges):
    seen = {0}
    for _ in range(n):
        for u, v in edges:
            if u in seen or v in seen:
                seen.update((u, v))
    return len(seen) == n


def check(n, edges, blocks):
    rows = [0] * n
    for u, v in edges:
        rows[u] |= 1 << v
        rows[v] |= 1 << u
    degree = min(bin(x).count('1') for x in rows)
    masks = range(1 << n)
    boundary = [bin(reduce(or_, (rows[i] for i in bits(s)), 0) & ~s).count('1')
                for s in masks]
    h = min([degree] + [sum(boundary[x] for x in f) // (len(f)-1)
                        for f in blocks])
    for k in range(degree + 1):
        feasible = any(all(boundary[j] >= k for j in masks if j and j & s == j)
                       for s in masks if bin(s).count('1') == n-k)
        assert feasible == (k <= h)
    trees = sum(connected(n, t) for t in combinations(edges, n-1))
    answer = (0 if not edges else 1 if len(edges) == n*(n-1)//2
              else n - trees % 2)
    ranks = []
    for diagonal in masks:
        a = [x | (diagonal & (1 << i)) for i, x in enumerate(rows)]
        r = rank(a)
        if all(rank(x & c for x in a) == r for c in masks if bin(c).count('1') == r):
            ranks.append(r)
    assert min(ranks) == answer
    return degree + 1, h, answer


if __name__ == '__main__':
    graphs = tests = diagonals = 0
    for n in range(1, 6):
        blocks = [f for f in families(n) if len(f) > 1]
        pairs = list(combinations(range(n), 2))
        for m in range(1 << len(pairs)):
            tests += check(n, [pairs[i] for i in bits(m)], blocks)[0]
            graphs += 1
            diagonals += 1 << n
    print(graphs, 'graphs,', tests, 'selection tests,', diagonals, 'binary matrices')
    for s, sizes in [(1, [2, 2]), (1, [3, 3]), (2, [2, 2, 2]), (2, [3, 3]), (1, [1, 2, 3])]:
        parts = [0]*s + [i for i, a in enumerate(sizes, 1) for _ in range(a)]
        n = len(parts)
        edges = [(u, v) for u, v in combinations(range(n), 2)
                 if not parts[u] or parts[u] == parts[v]]
        h = check(n, edges, [f for f in families(n) if len(f) > 1])[1]
        assert h == s + min(min(sizes)-1, s//(len(sizes)-1))
        print('core', s, 'outer sizes', sizes, 'minimum over infinite fields', n-h)

