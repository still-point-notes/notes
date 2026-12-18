# Is the basket weave really made of lines of the 4D grid? Points m*u+n*v, everything doubled to stay whole.
import collections
P=lambda m,n:(2*m+n,n,n,n)
corner=lambda p:(all(x%2 for x in p)) or (all(x%2==0 for x in p) and sum(p)//2%2==1)
centre=lambda p:all(x%2==0 for x in p) and sum(p)//2%2==0
R=range(-12,13); bad=0; deg=collections.Counter(); tri=0
for m in R:
    for n in R:
        c=corner(P(m,n)); bad+= c!=(m%2==1 or n%2==1) or centre(P(m,n))==c
        if c: deg[sum(corner(P(m+a,n+b)) for a,b in((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)))]+=1
# a unit step between two corners is a grid line when some star has both as its own corners
own=lambda d:sorted(map(abs,d)) in([0,0,0,2],[1,1,1,1])
import itertools
C=[c for c in itertools.product(range(-4,5,2),repeat=4) if sum(c)//2%2==0]
miss=0
for m in(0,1):
    for n in(0,1):
        p=P(m,n)
        for a,b in((1,0),(0,1),(-1,1)):
            q=P(m+a,n+b)
            if corner(p) and corner(q) and not any(own([x-y for x,y in zip(p,c)]) and own([x-y for x,y in zip(q,c)]) for c in C): miss+=1
print('points out of place',bad,'| lines at each corner',dict(deg),'| steps that are not grid lines',miss)
