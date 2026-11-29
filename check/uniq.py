#!/usr/bin/env python3
"""Good colorings of the doubled triangle T(n) (Fernando-Dhananjaya-Ranasinghe-Priyadarshani, arXiv:2611.12065)
with the minimum number 3n of folds: exhaustive search. Claim: exactly two (B_n and its color swap)."""
import sys
def build(n):
    faces=[]                                     # (kind, i, j, side)
    for s in (0,1):
        for i in range(n):
            for j in range(n-i):
                faces.append(('U',i,j,s))
        for i in range(n-1):
            for j in range(n-1-i):
                faces.append(('D',i,j,s))
    idx={f:k for k,f in enumerate(faces)}
    def verts(f):
        k,i,j,s=f
        return [(i,j),(i+1,j),(i,j+1)] if k=='U' else [(i+1,j),(i,j+1),(i+1,j+1)]
    def bnd(p): a,b=p; return a==0 or b==0 or a+b==n
    vfaces={}
    for f in faces:
        for p in verts(f):
            key=(p,None) if bnd(p) else (p,f[3])
            vfaces.setdefault(key,[]).append(idx[f])
    edges=set()
    for f in faces:                              # edges inside one side
        vs=verts(f)
        for a in range(3):
            e=frozenset((vs[a],vs[(a+1)%3]))
            for g in faces:
                if g!=f and g[3]==f[3] and e<=set(verts(g)): edges.add(frozenset((idx[f],idx[g])))
    for f in faces:                              # boundary edges: front and back copies of the same up triangle
        if f[0]=='U' and f[3]==0:
            vs=verts(f)
            for a in range(3):
                p,q=vs[a],vs[(a+1)%3]
                if (p[0]==0 and q[0]==0) or (p[1]==0 and q[1]==0) or (sum(p)==n and sum(q)==n):
                    edges.add((idx[f],idx[(f[0],f[1],f[2],1)],a))   # keep multiplicity per boundary edge
    E=[]
    for e in edges:
        if isinstance(e,frozenset): a,b=tuple(e); E.append((a,b))
        else: E.append((e[0],e[1]))
    return faces,list(vfaces.values()),E
def search(n):
    faces,V,E=build(n); F=len(faces); assert F==2*n*n and len(E)==3*F//2, (F,len(E))
    assert sorted(len(v) for v in V)==[2,2,2]+[6]*(len(V)-3)
    adj=[[] for _ in range(F)]
    for a,b in E: adj[a].append(b); adj[b].append(a)
    vof=[[] for _ in range(F)]
    for vi,v in enumerate(V):
        for f in v: vof[f].append(vi)
    col=[-1]*F; sols=[]; bound=3*n
    # order faces by BFS for early pruning
    order=[0]; seen={0}
    for f in order:
        for g in adj[f]:
            if g not in seen: seen.add(g); order.append(g)
    def ok_vertex(vi):
        v=V[vi]; cs=[col[f] for f in v]
        if -1 in cs: return True
        b=sum(cs); return (2*b-len(v))%3==0
    def rec(t,folds):
        if folds>bound: return
        if t==F:
            sols.append(col[:]); return
        f=order[t]
        for c in ((0,) if t==0 else (0,1)):       # face 0 fixed to 0: counts colorings up to color swap
            col[f]=c
            nf=folds+sum(1 for g in adj[f] if col[g]!=-1 and col[g]!=c)
            if nf<=bound and all(ok_vertex(vi) for vi in vof[f]): rec(t+1,nf)
            col[f]=-1
    rec(0,0)
    res=[]
    for s in sols:
        folds=sum(1 for a,b in E if s[a]!=s[b])
        front={s[k] for k,f in enumerate(faces) if f[3]==0}; back={s[k] for k,f in enumerate(faces) if f[3]==1}
        res.append((folds,len(front)==1 and len(back)==1 and front!=back))
    return res
for n in range(1,int(sys.argv[1])+1):
    r=search(n)
    print("n=%d: good colorings with at most %d folds (up to color swap): %d; fold counts %s; all equal to B_n: %s"%(n,3*n,len(r),sorted(set(x[0] for x in r)),all(x[1] for x in r)))
