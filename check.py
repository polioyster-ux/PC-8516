from fractions import Fraction as Q
from math import factorial

def log_lower(x):
    t = (x-1)/(x+1)
    return 2*sum(t**(2*j+1)/(2*j+1) for j in range(6))

def cosine(x,n):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(n+1))

c,h=Q(11,20),Q(3,10)
assert (1-2*h*c+h*h)**9<h*h and 2*c*c<1
assert cosine(Q(49,50),3)>c>cosine(Q(1),2)
assert 1-c*c>Q(167,200)**2
assert log_lower(Q(72,19))>c*Q(19,8)
assert log_lower(Q(5))>Q(8,5)
assert Q(49,50)+Q(167,200)*min(Q(8,5)/c,Q(19,8)*(1+c/5-Q(1,75)))>Q(22,7)
assert 1+h/(1-h)<Q(3,2)
assert 1/(1-h*h)+h/(1-h**3)<Q(71,50)
assert 2*c-h>=Q(4,5) and (Q(71,50)-Q(4,25))*h<Q(2,5)
assert 2*h/(1-h*h)+3*h*h/(1-h**3)<1
print("PASS: reference sector, phase and modulus constants (exact fractions)")
from math import comb


def mul(z,w):
    a,b=z
    x,y=w
    return (a*x-b*y,a*y+b*x)

def power(z,k):
    w=(1,0)
    for _ in range(k):
        w=mul(w,z)
    return w

def norm2(z):
    return sum(x*x for x in z)

centres=[(337641,562280),(272864,430014),(235116,352472),
         (209333,300507),(190142,262870),(175074,234174)]
eps=Q(1,100000)
for k,((x,y),m) in enumerate(zip(centres,[656,510,424,367,325,293]),3):
    R=Q(m,1000)
    x,y=Q(x,10**6),Q(y,10**6)
    w=(1-x,-y)
    a,b=power(w,k)
    assert norm2((x+a,y+b))<(eps/2)**2
    a,b=power(w,k-1)
    assert norm2((1-k*a,-k*b))>1
    assert norm2(w)<1 and 2**k*eps< Q(1,2)
    assert norm2((x,y))<(R-eps)**2 and x-eps>R/2
    assert k*R<4
    if k==3:
        assert norm2((x,y))>(Q(655,1000)+eps)**2
        assert x+eps<Q(52,100)*Q(655,1000)
        assert norm2(w)<(Q(20,23)-eps)**2
    else:
        assert x-eps>R*R
    if k<=6:
        X=(1+R*R)**(k-2)*(1+R**3)-1
        Y=sum(comb(k-1,j)*R**(j+1)*sum(R**i for i in range(j-1))
              for j in range(2,k))
        assert X<1 and Y**2<1-R*R
        B=0
        for j in range(2,k+1):
            C=sum(R**i for i in range(j-1))
            if k==6 and j==3:
                C=Q(107,100)
                assert C*C>1+R*R
            B+=C*R**(j+1)*(comb(k-1,j)+R*comb(k-1,j-1))
        assert B<[Q(m,1000) for m in (854,891,952,949)][k-3]
        if k==6:
            assert 1+R*R<Q(107,100)**2
            assert 1+R*R*Q(107,100)/(1-R**3)<Q(116,100)
            assert R*Q(116,100)**6<1
        print(k,'direct and long, flow bounds PASS',float(X),float(Y),float(B))
    else:
        assert R*((1+R*R)/(1-R**3))**k<1
        assert R**2/(1-R**2)+R**3/(1-R**3)<Q(1,4)
        print(k,'long path bounds PASS')
R=Q(656,1000)
d=Q(37,100)
assert 1-d*d>Q(92,100)**2 and 1-Q(52,100)**2>Q(85,100)**2
assert d+Q(2,5)*Q(85,100)>R
assert Q(655,1000)*Q(85,100)>Q(2,15)
for U,lower in [(Q(9,64),1-d*d),(Q(1,4),1-d*R/2)]:
    assert 1+2*U*R*d+(U*R)**2<lower*Q(23,20)**2
print("PASS: six Rouche disks, angular sectors and k=3 cutoff")
assert R/(8*Q(92,100))<Q(1,10)<Q(3,23)
assert 1-2*R*R>0
assert 2*d>R
