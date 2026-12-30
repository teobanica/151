"""Replay the raw inequality grid as a Python generator. No geometry here."""
from collections import Counter
from pathlib import Path
from equality36 import profiles as original
B = (0, 3, 7, 14, 20, 25, 33, 36)
def rows(budget):
    for u in range(budget-5):
        C = budget-u
        for a in range(u+int(u>0), 2*u+1):
            for g in range(7):
                m = 36-g-a
                R = max(0, 5-min(a//g, a//2)) if g else -1
                for ell in range(max(R,0), C//2+1):
                    if g==2 and a>=4 and 2*(5-ell)==a: continue
                    for j in range(min(B[ell], m, 3*ell if ell==R else m)+1):
                        if j==m-1 and not g+a: continue
                        Q = sum(j>=i for i in (1,2,4,5,9,11))
                        for t in range(Q,C+1):
                            L = m-3*C+2*ell+2*t
                            if j==m and t!=C: continue
                            if not ell+g+a and L>max(1,t): continue
                            if not t and 6*L>C: continue
                            if ell==R and 2*j>3*t: continue
                            for r in range(min(ell,t//2)+1):
                                for v in range(t-2*r+1):
                                    p = max(Q,v+2*r)
                                    if L>j+t-p+(C-t)//2: continue
                                    if t==1 and 3*(L-j)>C-t+2*(t-p): continue
                                    if j<m and t==C==v+2*r: continue
                                    for s in range(max(r,j-2*v), min(j-v,B[r])+1):
                                        if ell!=R or s<=3*r:
                                            yield g,u,a,ell,j,v,s,r,t

for D in range(6, 13):
    grid = sorted(rows(D))
    assert grid == sorted(original(D)), D
    assert len(grid) == (31 if D == 12 else 0), D
out = ["budget g l0 l1 l2 l3 l4 l5 l6 l7"]
for budget in (12,13,14):
    c = Counter((r[0],r[3]) for r in rows(budget))
    print("budget",budget,"raw tuples",sum(c.values()))
    for g in range(7):
        out.append(' '.join(map(str,[budget,g]+[c[g,i] for i in range(8)])))
print(*out,sep='\n')
assert out == Path('profile_grid.txt').read_text().splitlines()[1:]
