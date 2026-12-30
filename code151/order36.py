"""Order-36 integer cases for the auxiliary comparison in Section 9. Standard library only.

The rank tables and both deletion inequalities are assumptions, not outputs
of the search. No enumeration of eigenbases is involved.
"""
from fractions import Fraction


def cases(deficit, bounds):
    tested = 0
    survivors = []
    for g in range(7):
        for u in range(deficit + 1):
            C = deficit - u
            for a in range(2*u + 1):
                m = 36 - g - a
                R0 = max(0, 5 - a // g) if g else 0
                for ell in range(R0, C // 2 + 1):
                    for r in range(ell + 1):
                        tested += 1
                        lo = m - Fraction(7*C, 2) + 2*ell + 5*r
                        hi = min(m, bounds[r])
                        if g and ell == R0:
                            hi = min(hi, bounds[1]*ell)
                        if lo <= hi:
                            survivors.append((g, u, a, ell, r, C))
    return tested, survivors


def main():
    if not __debug__:
        raise SystemExit("Use Python without -O or PYTHONOPTIMIZE.")
    count, old = cases(10, (0, 4, 12, 19, 26, 35))
    assert old == []
    print("Deficit 10:", count, "tests and no survivors")
    count, new = cases(11, (0, 3, 10, 17, 24, 30))
    expected = [(0, 0, 0, 0, 0, 11), (0, 0, 0, 1, 0, 11),
                (0, 1, 1, 0, 0, 10), (0, 1, 2, 0, 0, 10)]
    assert new == expected
    print("Deficit 11:", count, "tests with the coarser inequalities")
    print("g u a ell r C")
    for row in new:
        print(*row)
    # Check the final elementary costs, conditional on the arguments in print.
    for t in range(12):
        # No loss between parts in either of the last two subcases.
        if 5 + 2*t <= t + Fraction(11-t, 2):
            assert t == 0
        if 5 + 2*t <= 1 + t + Fraction(10-t, 2):
            assert t == 0
    assert 4*5 > 11


if __name__ == "__main__":
    main()
