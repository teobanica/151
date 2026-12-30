"""Exact substitutions for the two-omission and relation arguments, order 36."""
from math import isqrt


def verify():
    for offset, bounds in ((1, (7, 5, 4, 2, 1, 0)), (-1, (None, 4, 3, 2))):
        for ell in range(4, 10):
            size = 4 * ell + offset
            threshold = isqrt(36 * (2 * ell + offset))
            for q in range(1, 37):
                if q * q < 36 * size:
                    continue
                for p in range(q // (q - 20) + 1):
                    misses = 2 * q - 2 * p * (q - 20)
                    if offset == -1 and p >= 4:
                        assert ell == 4 and 24 <= q <= 26 and p <= 6
                        assert misses // (q - 18) <= (2 if p == 4 else 1)
                    elif p or offset == 1:
                        assert misses // (q - threshold) <= bounds[p]
    for q, minimum, upper, diagonal in ((24, 8, 16, []), (25, 7, 18, [9]), (26, 6, 19, [8])):
        possible = []
        equal = []
        best = 12
        for a in range(1, q):
            for b in range(1, q - a + 1):
                if a * (q-b) < 108 or b * (q-a) < 144:
                    continue
                if max(a * (q-a), b * (q-b)) > 144 or a*q > 252 or b*q > 288:
                    continue
                assert a <= b
                possible.append(a)
                if a == b:
                    equal.append(a)
                for r in range(2, 6):
                    for n in range(r+1, 36//r+1):
                        if (q-n-r)*(q-a) + r*(q-n) >= 144:
                            best = max(best, n+r)
        assert min(possible) == minimum and equal == diagonal
        assert best == upper and 4 * (q-best) > q
        print('sites', q, 'minimum blue', minimum, 'possible a=b', equal, 'leading pair support at most', best)
    for third, shift, limit, nxt in ((3, 1, 22, 34), (4, -2, 19, 36)):
        for b in range(1, 37):
            cost = 13 - sum(36-b >= j for j in (1, 2, third, 5, 8, 11))
            if b <= 3 * cost + shift:
                assert b <= limit or b >= nxt
        print('union size at most', limit, 'or at least', nxt)
    for j in range(4):
        p = min(2, j)
        for t in range(max(1, p), 11):
            assert j + t - p + (10-t)//2 < 4 + 2*t


if __name__ == '__main__':
    verify()
