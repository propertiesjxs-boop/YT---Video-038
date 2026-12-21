import json,re,difflib,sys
sys.path.insert(0,'/home/user/work/v3')
from caps_fix import FIX
import tl3
TH=tl3.TH; SP=1.25
W=json.load(open('/home/user/work/cut_words_med.json'))
L=[]
for ln in open('/home/user/work/med_lines.txt'):
    a,b=ln.split('|',1); i,s=a.split(); L.append((int(i),float(s),b.strip()))
FILL={'lah','la','leh','eh','ah','um','uh','lor','hmm','mm'}
def toks(s): return s.split()
def norm(t): return re.sub(r'[^a-z0-9$]','',t.lower())
# assign words to lines by start time
out_words=[]   # (start,end,text)
for k,(i,s,txt) in enumerate(L):
    e=L[k+1][1] if k+1<len(L) else 1e9
    ws=[w for w in W if s-0.05<=w[0]<e-0.05]
    if not ws: continue
    corr=FIX.get(i)
    if corr is None:
        corr=' '.join(t for t in txt.replace(' -','-').split() if norm(t) not in FILL)
        corr=re.sub(r'\s+,',',',corr)
    ct=toks(corr); wt=[norm(w[2]) for w in ws]
    sm=difflib.SequenceMatcher(None,[norm(t) for t in ct],wt,autojunk=False)
    tim=[None]*len(ct)
    for a,b,n in sm.get_matching_blocks():
        for j in range(n): tim[a+j]=(ws[b+j][0],ws[b+j][1])
    # interpolate gaps
    t0,t1=ws[0][0],ws[-1][1]
    idx=[j for j,x in enumerate(tim) if x]
    for j in range(len(ct)):
        if tim[j]: continue
        p=max([q for q in idx if q<j],default=None); n=min([q for q in idx if q>j],default=None)
        ps=tim[p][1] if p is not None else t0; ns=tim[n][0] if n is not None else t1
        pi=p if p is not None else -1; ni=n if n is not None else len(ct)
        f=(j-pi)/(ni-pi); f2=(j+1-pi)/(ni-pi)
        tim[j]=(ps+(ns-ps)*f, ps+(ns-ps)*f2) if ns>ps else (ps,ps+0.15)
    for t,(a,b) in zip(ct,tim): out_words.append([a,b,t])
def OUT(c):
    t=c/SP
    return max(t,TH)+3 if t>=TH-0.1 else min(t,TH-0.05)
GOLDW={'1','2','3','expensive','city','square','residences','farrer','park','freehold','objections','mrt','cheaper','bigger'}
import importlib.util,numpy as np
_sp=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(r3)
def in_split(t): return r3.split_factor(t)>0.3
caps=[]
WEAK={'in','at','the','a','an','to','of','my','your','and','but','i','can','just','so','is','are','for','with','on','from','that','which','if','be','gonna','will','you','we','this','like','very','not','also','about','by','or','as','it','its','their','our','what','where','who','when','i\'ll','i\'m','don\'t','i\'ve','go','into','up','near','than','then','more','both','because','do'}
def flush(ch,style):
    if not ch: return
    s=OUT(ch[0][0]); e=OUT(ch[-1][1])
    words=[[w[2],style=='hook' and norm(w[2]) in GOLDW] for w in ch]
    caps.append({'s':round(s,3),'e':round(e,3),'words':words,'style':style})
def clen(ch): return len(' '.join(w[2] for w in ch))
def split_clause(ws,style):
    mx,tgt,mxw=(24,14,4) if style=='hook' else (32,24,7)
    if style=='std' and any(r3.split_factor(OUT(ws[0][0])+(OUT(ws[-1][1])+0.6-OUT(ws[0][0]))*q/6)>0 for q in range(7)): mx,tgt,mxw=27,19,6
    n=len(ws); INF=1e18; best=[INF]*(n+1); prv=[0]*(n+1); best[0]=0
    for j in range(1,n+1):
        for i in range(max(0,j-mxw),j):
            ch=ws[i:j]; L=clen(ch)
            if L>mx and j-i>1: continue
            c=(L-tgt)**2
            if j<n and norm(ch[-1][2]) in WEAK: c+=150
            if j<n and ws[j][0]-ch[-1][1]>0.35: c-=60
            if j<n and re.search(r'[,…;]$',ch[-1][2]): c-=50
            if j<n and ch[-1][2][:1].isupper() and ws[j][2][:1].isupper() and not re.search(r'[,.?!]$',ch[-1][2]): c+=250
            if j-i<(3 if style=='std' else 2) and n>=3: c+=120
            if best[i]+c<best[j]: best[j]=best[i]+c; prv[j]=i
    out=[];j=n
    while j>0: out.append(ws[prv[j]:j]); j=prv[j]
    return out[::-1]
# segment into clauses
seq=[]
for w in out_words:
    st='hook' if w[0]/SP<TH-0.1 else 'std'
    seq.append((w,st))
clauses=[];cur=[];cs=None
for w,st in seq:
    if cur and (st!=cs or w[0]-cur[-1][1]>0.7): clauses.append((cur,cs)); cur=[]
    cur.append(w); cs=st
    if re.search(r'[.?!:]$',w[2]) or (re.search(r'[,…]$',w[2]) and (st=='hook' or clen(cur)>=14)):
        clauses.append((cur,cs)); cur=[]
if cur: clauses.append((cur,cs))
# merge tiny clauses with neighbour
mg=[]
for ws,st in clauses:
    mx=24 if st=='hook' else 32
    endp=bool(mg) and re.search(r'[.?!]$',mg[-1][0][-1][2])
    if mg and mg[-1][1]==st and ((not endp and (clen(ws)<10 or clen(mg[-1][0])<10)) or (endp and clen(ws)<8 and norm(ws[0][2]) in ('right','yeah','okay','ok'))) and clen(mg[-1][0]+ws)<=mx and ws[0][0]-mg[-1][0][-1][1]<0.5:
        mg[-1]=(mg[-1][0]+ws,st)
    else: mg.append((ws,st))
for ws,st in mg:
    for ch in split_clause(ws,st): flush(ch,st)
# merge flashes
def cl(c): return len(' '.join(t for t,g in c['words']))
changed=True
while changed:
    changed=False
    for k,c in enumerate(caps):
        mx,md=(24,0.4) if c['style']=='hook' else (34,0.55)
        if c['style']=='std' and max(r3.split_factor(c['s']-0.3+(c['e']-c['s']+0.9)*q/6) for q in range(7))>0: mx=27
        if c['e']-c['s']>=md: continue
        nb=[]
        if k+1<len(caps): nb.append(k+1)
        if k>0: nb.append(k-1)
        nb.sort(key=lambda q: cl(caps[q]))
        for q in nb:
            o=caps[q]; a,b=(c,o) if q>k else (o,c)
            if o['style']==c['style'] and cl(a)+cl(b)+1<=mx and b['s']-a['e']<0.15 and not re.search(r'[.?!]$',a['words'][-1][0]):
                a['words']+=b['words']; a['e']=b['e']; caps.remove(b); changed=True; break
        if changed: break
# tails: hold until next caption (max +0.6s), min duration
for k,c in enumerate(caps):
    nx=caps[k+1]['s'] if k+1<len(caps) else c['e']+0.6
    c['e']=round(min(max(c['e']+0.25,c['s']+0.6),nx-0.02),3)
    if c['style']=='std':  # strip trailing commas/periods per 033-036 look? keep punctuation except trailing comma
        c['words'][-1][0]=c['words'][-1][0].rstrip(',')
    else:
        c['words']=[[t.rstrip(',.?!'),g] for t,g in c['words']]
for c in caps:
    if c['style']=='hook': c['e']=min(c['e'],round(TH-0.42,3))
    c['e']=min(c['e'],round(tl3.MAIN_END-0.05,3))
json.dump(caps,open('/home/user/work/v3/caps.json','w'),indent=0)
print(len(caps))
for c in caps[:40]+caps[300:310]: print(f"{c['s']:7.2f}-{c['e']:7.2f} {c['style']} "+' '.join(t for t,g in c['words']))
