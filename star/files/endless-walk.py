# Can one walk cover every line of the endless pattern? The proof is in What-Crosses.md. This checks its steps. CC0.
# A room is named by its centre, four whole numbers with an even sum. Lines are doubled to stay whole.
import itertools as I,collections as C
V=[tuple(2*s*(i==k) for i in range(4)) for k in range(4) for s in(1,-1)]+list(I.product((1,-1),repeat=4))
N=[n for n in I.product((-1,0,1),repeat=4) if sum(map(abs,n))==2];add=lambda a,b:tuple(x+y for x,y in zip(a,b))
D={(0,)*4:0};L=[(0,)*4];M=9
for d in range(1,M+2):
    L2=[]
    for c in L:
        for n in N:
            w=add(c,n)
            if w not in D:D[w]=d;L2.append(w)
    L=L2
print('distance formula',all(d==max(max(map(abs,c)),sum(map(abs,c))//2) for c,d in D.items()),len(D))
sp=C.defaultdict(set)
for c,d in D.items():sp[d].add(c)
def conn(S):
    S=set(S);t=[S.pop()]
    while t:
        c=t.pop()
        for n in N:
            w=add(c,n)
            if w in S:S.remove(w);t.append(w)
    return not S
print('each shell one piece by wall steps',[conn(sp[r]) for r in range(1,M+1)],'| always a step outward',all(any(D[add(c,n)]==D[c]+1 for n in N) for c in D if D[c]<=M))
# one selection of four hexagons covering 24 corners once; connectedness of the 25-room patch
hx=set()
for a,b in I.combinations(V,2):
    if sum(x*y for x,y in zip(a,b))==2:
        c=tuple(y-x for x,y in zip(a,b));hx.add(frozenset([a,b,c]+[tuple(-x for x in z) for z in(a,b,c)]))
cov=[h for h in I.combinations(hx,4) if len(frozenset().union(*h))==24]
res=[]
for cv in cov:
    E=[e for h in cv for e in I.combinations(h,2) if sum((x-y)**2 for x,y in zip(*e))==4];assert len(E)==24
    adj=C.defaultdict(set);ne=set()
    for n in N+[(0,)*4]:
        c=tuple(2*x for x in n)
        for a,b in E:
            p,q=add(a,c),add(b,c);ne.add(frozenset((p,q)));adj[p].add(q);adj[q].add(p)
    s={next(iter(adj))};t=list(s)
    while t:
        for w in adj[t.pop()]:
            if w not in s:s.add(w);t.append(w)
    res.append((len(ne),len(s)==len(adj),all(len(x)%2==0 for x in adj.values())))
print('hexagons',len(hx),'selections',len(cov),'| patch: lines, one piece, all even',set(res))
