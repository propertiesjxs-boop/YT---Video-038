import json, re
K=json.load(open('/home/user/work/build/edl.json'))
W=json.load(open('/home/user/work/words.json'))
cum=[];c=0
for a,b in K: cum.append(c); c+=b-a
TOTAL=c
def out(t):
    for (a,b),c0 in zip(K,cum):
        if t<a: return c0
        if t<=b: return c0+(t-a)
    return TOTAL
norm=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
def _match(i,target):
    acc=''
    for j in range(i,min(i+20,len(W))):
        n=norm(W[j][2])
        if not n: continue
        acc+=n
        if not target.startswith(acc) : return None
        if acc==target: return j
    return None
def _find(phrase,approx,win):
    target=norm(phrase); best=None
    for i,w in enumerate(W):
        if abs(w[0]-approx)>win or not norm(w[2]): continue
        j=_match(i,target)
        if j is not None and (best is None or abs(w[0]-approx)<abs(W[best[0]][0]-approx)): best=(i,j)
    if best is None:
        ctx=' '.join(f"{w[2].strip()}@{w[0]:.1f}" for w in W if abs(w[0]-approx)<4)
        raise SystemExit(f'NOT FOUND: {phrase} @{approx}\n{ctx}')
    return best
def find(phrase,approx,win=6): return W[_find(phrase,approx,win)[0]][0]
def fend(phrase,approx,win=6): return W[_find(phrase,approx,win)[1]][1]
