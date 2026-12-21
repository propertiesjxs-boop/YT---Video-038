import numpy as np,json
import importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
M=r3.MASK; s,tx,ty=r3.SPL
LAY=json.load(open('panels_layout.json'))
caps=json.load(open('caps.json')); moved=[];stuck=[]
for c in caps:
    c.pop('by',None)
    if c['style']!='std' or r3.split_factor((c['s']+c['e'])/2)<0.5: continue
    w=r3.cap_render([tuple(x) for x in c['words']],'dark').shape[1]-60
    x0,x1=395-w/2-20,395+w/2+20
    pts=[]
    for T in np.arange(c['s'],c['e'],0.08):
        m=M[r3.base_index(T)]>110; ys,xs=np.nonzero(m); X=xs*8*s+tx; Y=ys*8*s+ty
        sel=(X<x1)&(X>x0); pts.append(Y[sel])
    Ys=np.concatenate(pts) if pts else np.array([])
    def free(b): return not ((Ys>b-60)&(Ys<b+22)).any()
    if free(1004): continue
    mid=(c['s']+c['e'])/2; pid=None
    for sp in r3.SPLITS:
        if sp['s']-0.5<=mid<=sp['e']+0.5: pid=sp['id']
    cb=max(b[3] for b in LAY[pid]) if pid in LAY else 830
    ok=None
    for b in range(984,int(cb)+90,-12):
        if free(b): ok=b;break
    if ok: c['by']=ok; moved.append((c['s'],ok))
    else: stuck.append(c['s'])
json.dump(caps,open('caps.json','w'),indent=0)
print('moved',len(moved),moved[:30]); print('stuck',stuck)
