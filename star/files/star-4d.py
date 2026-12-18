# The 4D star: the 24-cell. Corners: 8 of type (+-1,0,0,0) and 16 of type (+-1/2 four times).
import itertools, random, collections
V=[tuple(2*s if i==k else 0 for i in range(4)) for k in range(4) for s in(1,-1)]+list(itertools.product((1,-1),repeat=4))   # doubled, whole numbers
d=lambda a,b:sum((p-q)**2 for p,q in zip(a,b))
E=[(a,b) for a,b in itertools.combinations(V,2) if d(a,b)==4]
print('corners',len(V),'edges',len(E),'edges at each corner',set(sum(v in e for e in E) for v in V))
W=[n for n in itertools.product((-1,0,1),repeat=4) if sum(map(abs,n))==2]        # wall directions
walls=[[v for v in V if sum(p*q for p,q in zip(n,v))==2] for n in W]
print('walls',len(W),'corners on each wall',set(map(len,walls)),'edges on each wall',{sum(a in w and b in w for a,b in E) for w in walls})
# copies centred on whole-number points whose four numbers add to an even number
M=1000003; random.seed(2); hits=collections.Counter()
C=[c for c in itertools.product(range(-2,4),repeat=4) if sum(c)%2==0]
for _ in range(3000):
    x=[random.randrange(M) for _ in range(4)]; n=0
    for c in C:
        a=sorted(abs(p-M*q) for p,q in zip(x,c)); n+=a[3]+a[2]<M
    hits[n]+=1
print('random points: how many copies each lies in',dict(hits))
# one walk over every edge once (Hierholzer)
adj=collections.defaultdict(set)
for a,b in E: adj[a].add(b);adj[b].add(a)
st=[V[0]];out=[]
while st:
    v=st[-1]
    if adj[v]: w=adj[v].pop();adj[w].discard(v);st.append(w)
    else: out.append(st.pop())
print('one walk over all edges:',len(out)-1==len(E),'| closed:',out[0]==out[-1])
