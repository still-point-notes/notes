# Walk through walls. At each wall the map is flipped so all six shared corners match. What can the map look like back home?
import itertools, collections
import numpy as np
N=[np.array(n) for n in itertools.product((-1,0,1),repeat=4) if sum(map(abs,n))==2]
I=np.eye(4,dtype=int); key=lambda c,g:(tuple(c),tuple(g.ravel()))
R=[I-np.outer(n,n) for n in N]              # flip in a wall; whole numbers since n.n = 2
start=(np.zeros(4,int),I); seen={key(*start):0}; q=collections.deque([start]); home={}
while q:
    c,g=q.popleft(); d=seen[key(c,g)]
    if not c.any() and d: home.setdefault(tuple(g.ravel()),d)
    if d==6: continue
    for n,r in zip(N,R):
        c2=c+n
        if sum(map(abs,c2))>4: continue
        g2=r@g; k=key(c2,g2)
        if k not in seen: seen[k]=d+1; q.append((c2,g2))
H=[(np.array(h).reshape(4,4),d) for h,d in home.items()]+[(I,0)]
H={tuple(h.ravel()):(h,d) for h,d in H}
print('different maps back home',len(H),'| reversed',sum(round(np.linalg.det(h))==-1 for h,d in H.values()),'| by shortest trip',dict(collections.Counter(d for h,d in H.values())))
# a flat star: plane through two neighbouring corners of the home cell (corners doubled)
a,b=np.array([2,0,0,0]),np.array([1,1,1,1])
F=[(h,d) for h,d in H.values() if (h@a==a).all() and (h@b==b).all()]
print('maps that leave the flat star alone',len(F),'| reversed',sum(round(np.linalg.det(h))==-1 for h,d in F),'| trips',sorted(d for h,d in F))
for v in ([0,1,-1,0],[0,1,0,-1],[0,1,2,-3]): print('arrow out of the drawing',v,'tells apart',len({tuple(h@np.array(v)) for h,d in F}))
