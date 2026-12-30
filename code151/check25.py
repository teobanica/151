"""Exact verification of the three tangent spaces and their subset counts."""
from collections import Counter
from pathlib import Path
from math import comb
from phase25 import model
import subprocess, sys, tempfile
here=Path(__file__).resolve().parent
if not __debug__: raise SystemExit("Enable Python assertions.")
def check():
    saved=(here/'gpu25.txt').read_text().splitlines()
    assert "backend=cuda fallback=false" in saved[0]
    actual={}
    for line in saved:
        if line.startswith("bin "):
            _,i,m,u,v=line.split()
            key=tuple(map(int,(i,m,u)))
            assert key not in actual
            actual[key]=int(v)
    with tempfile.TemporaryDirectory() as tmp:
        for p in (101,151):
            f=Path(tmp)/'out.txt'
            subprocess.run([sys.executable,str(here/'phase25.py'),'--prime',str(p),'--output',str(f)],check=True,stdout=subprocess.DEVNULL)
            assert f.read_text()==(here/('kernel25.txt' if p==101 else 'kernel151.txt')).read_text()
    for i,blocks in enumerate(((5,)+(2,)*10,(5,8,8,4),(5,10,10))):
        for p,w in ((101,36),(151,8)):
            k=model(p,w,i)
            assert len(k[0])==len(blocks)
            assert all(sum(r)==1 and all(x in (0,1) for x in r) for r in k)
            assert sorted(map(sum,zip(*k)))==sorted(blocks)
            assert len(set(tuple(r) for r in k[:5]))==1 and k[5:15]==k[15:]
            labels=[set(h for h,r in enumerate(k[5:15]) if r[j]) for j in range(len(blocks))]
            expected=([{v} for v in range(10)] if i==0 else
                [{0,3,5,8},{1,2,6,7},{4,9}] if i==1 else [{0,3,4,7,9},{1,2,5,6,8}])
            assert all(block in labels for block in expected)
        # Each block contributes one dimension exactly when entirely free.
        poly=Counter({(0,0):1})
        for b in blocks:
            new=Counter()
            for (m,u),cnt in poly.items():
                for j in range(b+1):new[m+j,u+int(j==b)]+=cnt*comb(b,j)
            poly=new
        assert poly==Counter({(m,u):v for (tag,m,u),v in actual.items() if tag==i})
        assert sum(poly.values())==(1<<25)
        assert not any(u*2>m for m,u in poly)
        print('model',i,'kernel',len(blocks),'subsets',sum(poly.values()),'tight_nonempty',sum(v for (m,u),v in poly.items() if m and 2*u==m))
    print("All GPU bins verified by independent generating functions.")
if __name__=='__main__':
    check()
