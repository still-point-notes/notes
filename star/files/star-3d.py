# The star: two triangular pyramids crossed through each other, fitted corner to corner in a cube of side 1.
import random, itertools
M=2*500009                      # whole-number steps along a side, so no rounding
H=M//2
def tet(x,y,z): return x+y>=z and y+z>=x and x+z>=y and x+y+z<=2*M
def star(x,y,z): return tet(x,y,z) or tet(M-x,M-y,M-z)
def gaps(x,y,z):                # one eight-sided piece on each cube edge, reaching half a side out
    n=0
    for ax in range(3):
        for c in itertools.product((0,M),repeat=2):
            p=list(c); p.insert(ax,H)
            n+=abs(x-p[0])+abs(y-p[1])+abs(z-p[2])<H
    return n
random.seed(1); N=100000; s=bad=edge=0
for _ in range(N):
    p=[random.randrange(1,M) for _ in range(3)]
    i=star(*p); s+=i; bad+= i+gaps(*p)!=1
print('points',N,'| inside a star',s/N,'| not covered exactly once',bad)
h=0.5
V=[(h,h,0),(h,h,1),(h,0,h),(h,1,h),(0,h,h),(1,h,h)]
E=[(a,b) for a,b in itertools.combinations(V,2) if abs(sum((p-q)**2 for p,q in zip(a,b))-.5)<1e-9]
print('grooves on one star',len(E),'| meeting at each corner',[sum(v in e for e in E) for v in V])
def walk(v,left,path):
    if not left: return path
    for e in left:
        if v in e:
            w=e[1] if e[0]==v else e[0]; r=walk(w,[f for f in left if f!=e],path+[w])
            if r: return r
p=walk(V[0],E,[V[0]]);print('every groove once without lifting:',bool(p),'| ends where it began:',p[0]==p[-1])
# every face centre belongs to two neighbouring cubes, so the walk can cross from star to star
