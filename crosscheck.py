"""Independent integer tests using spin transfer recursion and Schur reduction."""
from random import Random
from math import gcd

def mul(a,b):
    p=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): p[i+j]+=x*y
    return p

def add(a,b):
    return [x+y for x,y in zip(a+[0]*max(0,len(b)-len(a)),b+[0]*max(0,len(a)-len(b)))]

def theta(paths):
    # variable x=q-1, integer couplings in quarters, one factor 4 per edge
    A=B=[1]
    for path in paths:
        f,g=[1],[0]
        for a in path:
            f,g=add(mul([4-a],f),mul([0,4],g)),add(mul([4],f),mul([-a,4],g))
        A,B=mul(A,f),mul(B,g)
    p=mul([1,1],add(A,[0]+B))
    while not p[-1]: p.pop()
    return p

def inside(a,r):
    n=len(a)-1
    p=[v*r**i*1000**(n-i) for i,v in enumerate(a)]
    while len(p)>1:
        if abs(p[0])>=abs(p[-1]): return False
        p=[p[-1]*x-p[0]*y for x,y in zip(p[1:],p[-2::-1])]
        g=gcd(*p)
        p=[x//g for x in p]
    return True

rng=Random(8516)
for k in range(3,11):
    ref=theta([[4,4]]*k)
    lo,hi=0,10000
    assert inside(ref,hi)
    while hi-lo>1:
        mid=(lo+hi)//2
        if inside(ref,mid): hi=mid
        else: lo=mid
    tests=[[[a,b]]+[[4,4]]*(k-1) for a in range(5) for b in range(5) if a+b<8]
    tests+=[[[4]*j]+[[4,4]]*(k-1) for j in (1,3,4,5)]
    tests+=[[[rng.randrange(5) for _ in range(rng.randrange(1,4))] for _ in range(k)] for _ in range(12)]
    for paths in tests: assert inside(theta(paths),lo),paths
    print(k,lo,hi,len(tests),'PASS',flush=True)
