"""Integer implications for comparison with Section 6, with the weaker B(7)=4.
The geometric exclusions are hypotheses of this enumeration, proved in the paper.
"""
if not __debug__: raise SystemExit("Enable assertions")
def B(j):
    return sum(j>=b for b in (1,2,3,5,8,11))
def test(u,m,r,c):
    assert r>3*c+1, (u,m,r,c)
    if u>=2:return
    H=r-3*c+2
    assert H-c//2>=1
    smin=H+4-(c-2)//2
    for t in range(2,c+1):
        for s in range(H+t+2-(c-t)//2,min(r,8)+1):
            assert s>=smin and s>=6
            Emax=25-r+(u!=0)
            Emin={8:14,7:6,6:3}[s]
            if Emin<=Emax:
                assert (u,m,r,c,s,t)==(0,25,11,3,8,2)
                assert r>s and t==2 and c-t<2
    return smin
for u in range(4):
    for a in range(u+1 if u else 0,2*u+1):
        m=25-a
        C=9-u
        assert m-C>m//2+2
        L=(10,8,0,0)[u]
        tests=[]
        for r in range(max(5,L+1),m-1):
            c=C-B(m-r)
            if c>=2:tests.append((r,c,test(u,m,r,c)))
        if u==0:
            assert [test(u,m,r,2) for r in (9,10)]==[9,10]
        print('deletion',u,a,'excluded rows (r, c, singleton minimum or None)',tests)
        if L==0:continue
        for k in range(3,m+1):
            for b in range(L+1,m+1):
                if k*(b-L)>b:continue
                assert 2+(k-1)*(1+(b-L>=3))>C-B(m-b)
        # Pairs, checking both orders of addition.
        for x in range(5,L+1):
            for y in range(5,L+1):
                for join in range(2 if u==0 else 0,min(x,y)+1):
                    b=x+y-join
                    if b<=L or (u==0 and join==2):continue
                    if (u,x,y,join)==(1,8,8,0):continue # two independent relations
                    cost=max(2+(x>=9)+1+(y-join>=3),2+(y>=9)+1+(x-join>=3))
                    assert cost>C-B(m-b)
        last=[]
        for r in range(5,L+1):
            M=m-r
            for d in range(M-C+2+(r>=9),M+1):
                if M>=2*d-4+d%2:last.append((r,M,d))
        assert last==([(8,17,10),(9,16,10),(10,15,9)] if u==0 else [(7,16,10),(8,15,9)])
        print('last cases (r, M, d)',last)
print('PASS. All final pairs occur in row_cuts.py.')
