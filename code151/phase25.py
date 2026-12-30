"""Twisted swap Jacobian over a prime field, conjugate by exponent reversal."""
from itertools import combinations
import argparse
N=25
edges=list(combinations(range(5),2))
def rref(rows,p,n):
    a=[list(v) for v in rows]; r=0;out={}
    for j in range(n):
        b=next((i for i in range(r,len(a)) if a[i][j]%p),None)
        if b is None:continue
        a[b],a[r]=a[r],a[b]
        v=pow(a[r][j],-1,p);a[r]=[x*v%p for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][j]%p:
                v=a[i][j];a[i]=[(x-v*y)%p for x,y in zip(a[i],a[r])]
        out[j]=r;r+=1
    return {j:a[i] for j,i in out.items()}
def model(p,root,cfg):
    assert pow(root,5,p)==1 and root!=1 and all(p%k for k in range(2,int(p**.5)+1))
    def z(x):return pow(root,x%5,p)
    def vec(m,n,sg):
        return [z(sg*a*n) if i==m else 0 for i in range(5) for a in range(5)]
    def columns(sg):
        cols=[[z(sg*(u*i+a*i)) for i in range(5) for a in range(5)] for u in range(5)]
        for sign in [1,-1]:
            off=[[a+sign*b for a,b in zip(vec(i,j,sg),vec(j,i,sg))] for i,j in edges]
            if cfg==1:
                pairs=[(0,5),(1,6),(2,7),(3,8),(4,9)] if sign==1 else [(0,8),(1,7),(2,6),(3,5),(4,9)]
                for i,j in pairs:
                    u,v=off[i],off[j]
                    off[i]=[3*x+4*y for x,y in zip(u,v)]
                    off[j]=[-4*x+3*y for x,y in zip(u,v)]
            if cfg==2:
                for d in [1,2]:
                    block=[edges.index(tuple(sorted((i,(i+d)%5)))) for i in range(5)]
                    old=[off[k] for k in block]
                    for r,k in enumerate(block):
                        off[k]=[sum(z(sg*r*s)*old[s][j] for s in range(5)) for j in range(N)]
            cols.extend(off)
        return cols
    u,v=columns(1),columns(-1)
    norms=[sum(a*b for a,b in zip(x,y))%p for x,y in zip(u,v)]
    assert all(norms)
    assert all(sum(a*b for a,b in zip(u[i],v[j]))%p==0 for i in range(N) for j in range(i))
    ev=lambda a,sg:1 if a<5 else z(sg)*(1 if a<15 else -1)
    rows=[]
    for l in range(N):
        i,a=divmod(l,5)
        for m in range(N):
            j,b=divmod(m,5)
            f=a*j-b*i+(i!=j)
            t=[u[k][l]*v[k][m]*ev(k,1)*pow(norms[k],-1,p)%p for k in range(N)]
            w=[v[k][l]*u[k][m]*ev(k,-1)*pow(norms[k],-1,p)%p for k in range(N)]
            assert (5*sum(t)-z(f))%p==0 and (5*sum(w)-z(-f))%p==0
            rows.append([(x*z(-f)-y*z(f))%p for x,y in zip(t,w)])
    out=rref(rows,p,N)
    free=[i for i in range(N) if i not in out]
    ker=[[(-out[i][j])%p if i in out else int(i==j) for j in free] for i in range(N)]
    assert all(sum(x*y for x,y in zip(row,col))%p==0 for row in rows for col in zip(*ker))
    return ker
if __name__=="__main__":
    a=argparse.ArgumentParser()
    a.add_argument('--prime',type=int,default=101)
    a.add_argument('--output',default='kernel25.txt')
    opt=a.parse_args()
    p=opt.prime
    root=next(x for x in range(2,p) if pow(x,5,p)==1)
    with open(opt.output,'w') as file:
        print(p,root,3,file=file)
        for cfg in range(3):
            ker=model(p,root,cfg)
            print('model',cfg,'p',p,'zeta',root,'rank',N-len(ker[0]),'kernel',len(ker[0]))
            print(cfg,len(ker[0]),file=file)
            for row in ker:print(*row,file=file)
