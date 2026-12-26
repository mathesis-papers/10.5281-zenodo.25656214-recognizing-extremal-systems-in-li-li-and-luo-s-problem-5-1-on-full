"""Check the full spectrum, the prescribed characters and single omissions over F_2."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
from math import comb


def span(points):
    space = {0}
    for x in points:
        if x not in space:
            space.update([y ^ x for y in space])
    return frozenset(space)


def check(k, r):
    points = range(1, 2**k)
    d = k - r
    spaces = {span(b) for b in combinations(points, d)}
    flats = [u - {0} for u in spaces if len(u) == 2**d]
    profile = [1]*r + [2**i for i in range(1, d+1)]
    for extra in (0, 1):
        n = sum(profile) + extra
        target = set(range(n-r+1))
        tests = [n-r+1-2**i for i in range(d+1)]
        prescribed = set(tests)
        omissions = Counter()
        spanning = full = 0
        for m in combinations_with_replacement(points, n):
            if len(span(m)) != 2**k:
                continue
            spanning += 1
            weights = Counter(m)
            actual = {sum(weights[p] for p in u) for u in flats}
            predicted = extra == 0 and sorted(weights.values()) == profile
            missing = prescribed - actual
            assert (actual == target) == predicted == (not missing), (k, r, m)
            if len(missing) == 1:
                omissions.update(missing)
            full += actual == target
        assert bool(full) == (extra == 0)
        if not extra and d >= 2:
            assert all(omissions[v] > 0 for v in tests)
        counts = ','.join(str(omissions[v]) for v in tests) if not extra else '-'
        print(k, r, n, len(flats), comb(len(points)+n-1, n), spanning, full, counts)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions.")
    print("k r n flats multisets spanning full single_omissions")
    for pair in [(2, 2), (2, 1), (3, 2), (3, 1), (4, 2)]:
        check(*pair)
