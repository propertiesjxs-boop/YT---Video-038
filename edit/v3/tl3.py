import json, re
K=json.load(open('/home/user/work/build/edl2.json'))
SPEED=1.25; LOGO=3.0; HOOK_END_SRC=55.0
cum=[];c=0
for a,b in K: cum.append(c); c+=b-a
CUT_TOTAL=c
def cut(t):
    for (a,b),c0 in zip(K,cum):
        if t<a: return c0
        if t<=b: return c0+(t-a)
    return CUT_TOTAL
TH=cut(HOOK_END_SRC)/SPEED            # hook ends here (output s)
def OUT(t): return cut(t)/SPEED+(LOGO if t>=HOOK_END_SRC else 0.0)
MAIN_END=CUT_TOTAL/SPEED+LOGO
WS=[json.load(open('/home/user/work/words_v.json')),[tuple(w) for w in json.load(open('/home/user/work/words.json'))]]
norm=lambda s: re.sub(r'[^a-z0-9]','',s.lower())
def _find(W,phrase,approx,win):
    target=norm(phrase); best=None
    for i,w in enumerate(W):
        if abs(w[0]-approx)>win or not norm(w[2]): continue
        acc=''
        for j in range(i,min(i+25,len(W))):
            n=norm(W[j][2])
            if not n: continue
            acc+=n
            if not target.startswith(acc): break
            if acc==target:
                if best is None or abs(w[0]-approx)<abs(W[best[0]][0]-approx): best=(i,j)
                break
    return best
def F(phrase,approx,win=8,end=False):
    for W in WS:
        b=_find(W,phrase,approx,win)
        if b: return W[b[1]][1] if end else W[b[0]][0]
    raise SystemExit(f'NOT FOUND: {phrase} @{approx}')
def E(phrase,approx,win=8): return F(phrase,approx,win,end=True)
