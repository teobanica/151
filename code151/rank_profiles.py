"""Independent integer check for the comparisons in Section 9. Python 3, no packages."""
def profiles(budget, bounds, cap):
    for r, upper in enumerate(bounds):
        for ell in range(r, budget // 2 + 1):
            for C in range(2 * ell, budget + 1):
                u = budget - C
                for g in range(7):
                    for a in range(2 * u + 1):
                        m = 36 - g - a
                        limit = min(upper, m)
                        if g:
                            R0 = max(0, 5 - a // g)
                            if ell < R0:
                                continue
                            if ell == R0:
                                limit = min(limit, cap * ell)
                        if m + 2 * ell + 5 * r - (7 * C // 2) <= limit:
                            yield (g, u, a, ell, r, C)

if __name__ == "__main__":
    refined = (0, 3, 7, 15, 20, 25, 33)
    original = (0, 3, 10, 17, 24, 30)
    expected = [(0, 0, 0, 0, 0, 11), (0, 0, 0, 1, 0, 11),
                (0, 1, 1, 0, 0, 10), (0, 1, 2, 0, 0, 10)]
    for B in (original, refined):
        assert sorted(profiles(11, B, 3)) == expected
    P = sorted(p for p in profiles(12, refined, 3) if p[4] >= 2)
    print("Budget 11: four profiles with either table")
    print("Budget 12, rank >= 2: g u a ell r C")
    for profile in P:
        print(*profile)
    assert len(P) == 12
