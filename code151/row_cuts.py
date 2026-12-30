"""A small integer check for two conditional cuts at order 25. Standard library."""
def candidates(M,d):
    l=d//2-1
    m=d-2-l
    for t in range(1,25):
        if t*t<25*M:continue
        for a in range(1,t):
            for b in range(1,t-a+1):
                if a*(t-b)<25*l or b*(t-a)<25*m:continue
                for p in range(l+1,M-m):
                    if 25*(p-l)<a*(t-a) or not t*a<=25*p<=t*(t-b):continue
                    for z in range(m+1,M-p+1):
                        if 25*(z-m)<b*(t-b) or not t*b<=25*z<=t*(t-a):continue
                        ceiling=25*((t-b+a)*p+(t-a+b)*z)-t*(a*(t-b)+b*(t-a))
                        yield (ceiling-25*(d-1)*t,t,a,b,p,z)
if __name__=='__main__':
    for M,d in ((17,10),(16,10),(15,9)):
        v=list(candidates(M,d))
        print('M',M,'d',d,'valid',len(v),'best',max(v,default=None))
        assert all(row[0]<25 for row in v)
