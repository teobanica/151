"""Finite implications of the inequalities in Sections 4-6. Run with Python 3."""
from itertools import product

if not __debug__:
    raise SystemExit("Enable assertions")

def cost(n):
    return sum(n >= k for k in (1, 2, 3, 5, 7, 11, 13))

def singletons(j):
    return cost(j) + int(j >= 16)

# A derivative of rank 2r gives a fibre of dimension s-2r.
# The strict half property and the conditional estimates are inputs.
for r, s in enumerate((3, 7, 13), 1):
    assert s >= 4*r - 2 and cost(s) > 2*r
caps = (0, 2, 6, 12, 20)
for j in range(1,21):
    assert 2*j-5*singletons(j) <= (-3 if j <= 12 else 0)

checked = 0
for u in range(3):
    for a in range((u+1 if u else 0), 2*u+1):
        for g in range(6):
            m, C = 25-g-a, 9-u
            for ell in range(C//2+1):
                if g:
                    R = 4-min(a//2,a//g)
                    if g == 2 and a == 4:
                        R = max(R,3)
                    if R > ell:
                        continue
                    if R == ell and C <= 2*ell+1:
                        assert m > 4*ell+1
                        continue
                elif ell <= int(u != 2):
                    continue
                for j in range(caps[ell]+1):
                    for t in range(singletons(j),C+1):
                        checked += 1
                        L = m-3*C+2*ell+2*t
                        if L > j+t-singletons(j)+(C-t)//2:
                            continue
                        if g:
                            assert not j and not t
                        assert j <= 1 and t <= 1
                        if t == 0:
                            assert L >= 2 and 2*7 > C
                        else:
                            assert L-j >= 3 and 9 > C-t
print("Count tests",checked)

mins = {}
for u,a in ((0,0),(1,2),(2,3),(2,4)):
    m, C = 25-a,9-u
    assert m-C > m//2
    for r in range(5,m-1):
        c = C-cost(m-r)
        if c<2 or (u==0 and r<=8):
            continue
        mins[u,c] = min(r,mins.get((u,c),r))
        assert r > 3*c+1
        if u == 2:
            continue
        H = r-3*c+2
        # First use the preliminary bound and then the two units of loss.
        assert H-c//2>0 and H+1-(c-1)//2>=2
        for t in range(2,c+1):
            for s in range(H+t+2-(c-t)//2,9):
                assert s>=6 and (s-1)*(2 if s==8 else 1)>26-r
for u,values in enumerate(((9,13,15,19,21,23),(11,13,17,19,21),(11,15,17,19))):
    assert tuple(mins[u,c] for c in range(2,len(values)+2))==values
    print("u",u,"row minima",*values)

for k in range(2,26):
    for b in range(9,26):
        if k==2 and b>14:
            continue
        if k>=3 and k*(b-8)>b:
            continue
        assert 2+(k-1)*(1+int(b-8>=3)) > 9-cost(25-b)
for b in range(5,9):
    assert 25-b-7 > (25-b)//2
print("Sparse union and one-omission bounds verified.")
