"""Integer cases in the minimal-column exclusion at order 25.

No numerical matrix calculation. Each loop is bounded directly by the proof.
The final tuple gives u,a,g,R,ell,r,m in manuscript order.
"""
from itertools import product

def cases():
    for u,g in product(range(4),range(1,6)):
        C=9-u
        for a in range(2*u+1):
            m=25-g-a
            for R in range(4-min(a//2,a//g),5):
                for ell in range(R,C//2+1):
                    if g==2 and a in (4,6) and R==4-a//2:
                        continue
                    if R==ell and C<=2*ell+1:
                        continue
                    for r in range(ell+1):
                        limit=2*r if R==ell==r and r>0 else [0,2,7,15,m][r]
                        base2=2*m-7*C+4*ell
                        if base2+10*r>2*limit:
                            continue
                        if r==0:
                            assert base2>=-2
                            for t in range(C+1):
                                if base2+t<=0:
                                    assert t<=2
                                    if base2+3*t<=0:
                                        assert t==0
                            assert 1+m-3*C+2*ell>=3
                        else:
                            assert r==4 and C==8
                        yield u,a,g,R,ell,r,m

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Please enable assertions')
    rows=list(cases())
    assert len(rows)==8
    print('u a g R ell r m')
    for row in rows:
        print(*row)
