"""Profile bounds in Section 9 for all deficits from six through twelve. Standard Python 3."""
from itertools import product


B = (0, 3, 7, 14, 20, 25, 33)


def profiles(budget=12):
    assert 6 <= budget <= 12
    for g, u in product(range(7), range(budget-5)):
        C = budget - u
        for a in range(u + int(u > 0), 2 * u + 1):
            m = 36 - g - a
            R = max(0, 5 - min(a // g, a // 2)) if g else -1
            for ell in range(max(0, R), C // 2 + 1):
                if g == 2 and a >= 4 and 2 * (5 - ell) == a:
                    continue
                for j in range(min(m, B[ell], 3 * ell if ell == R else m) + 1):
                    Q = sum(j >= n for n in (1, 2, 4, 5, 9, 11))
                    for v in range(C + 1):
                        for s in range(max(0, j - 2 * v), j - v + 1):
                            for r in range(ell + 1):
                                if not r <= s <= B[r]:
                                    continue
                                for t in range(max(Q, v + 2 * r), C + 1):
                                    low = m - 3 * C + 2 * ell + 2 * t
                                    high = j + t - max(Q, v + 2 * r) + (C - t) // 2
                                    if low > high:
                                        continue
                                    if t == 0 and 6 * low > C:
                                        continue
                                    if t == 1 and 3 * (low - j) > C - t + 2 * (t - max(Q, v + 2 * r)):
                                        continue
                                    if ell == R and (s > 3 * r or 2 * j > 3 * t):
                                        continue
                                    if not (ell + g + a) and low > 1 and low > t:
                                        continue
                                    if j < m and t == C == v + 2 * r:
                                        continue
                                    if j == m and t != C:
                                        continue
                                    if not (g + a) and j == m - 1:
                                        continue
                                    yield g,u,a,ell,j,v,s,r,t


if __name__ == '__main__':
    for budget in range(6,12):
        assert not list(profiles(budget)), budget
    rows = sorted(profiles())
    assert len(rows) == 31
    # Theorem 9.1 lists pairs, not independent ranges for j and t.
    table = {
        (0, 0, 0, 0): [(0, 0)],
        (0, 0, 0, 1): [(0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2), (3, 2), (3, 3)],
        (0, 0, 0, 2): [(3, 2)],
        (0, 1, 2, 0): [(0, 0), (0, 1), (0, 2), (0, 3)],
        (0, 1, 2, 1): [(3, 2)],
        (0, 2, 4, 0): [(0, 2)],
        (6, 0, 0, 5): [(3, 2)],
        (6, 0, 0, 6): [(20, 8), (25, 10), (30, 12)],
    }
    for g in (3, 4, 5):
        table[g, 0, 0, 6] = [(36 - g, 12)]
    listed = {key + pair for key, pairs in table.items() for pair in pairs}
    projected = {row[:5] + row[-1:] for row in rows}
    assert len(listed) == 23 and listed == projected
    print('g u a ell j v s r t')
    for row in rows:
        print(*row)
    print('profiles',len(rows))
