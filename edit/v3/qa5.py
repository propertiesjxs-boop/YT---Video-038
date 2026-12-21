import numpy as np,json,cv2
import importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
M=r3.MASK; s,tx,ty=r3.SPL
caps=json.load(open('caps.json'))
hits=[]
for c in caps:
    if c['style']!='std': continue
    T0=c['s']
    if r3.split_factor((c['s']+c['e'])/2)<0.5: continue
    L=r3.cap_render([tuple(w) for w in c['words']],'dark'); w=L.shape[1]-60
    x0,x1=395-w/2-20,395+w/2+20
    top=1e9
    for T in np.arange(c['s'],c['e'],0.08):
        m=M[r3.base_index(T)]>110; ys,xs=np.nonzero(m); X=xs*8*s+tx; Y=ys*8*s+ty
        sel=(X<x1)&(X>x0)&(Y>940)&(Y<1020)
        if sel.any(): top=min(top,Y[sel].min())
    if top<1030: hits.append((c['s'],round(top),' '.join(t for t,g in c['words'])))
print(len(hits)); [print(h) for h in hits]
