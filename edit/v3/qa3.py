import numpy as np,json,sys
sys.argv=['x','none']
import importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
M=r3.MASK; FPS=25
def person_xy(bi,s,tx,ty):
    m=M[min(bi,len(M)-1)]>110
    ys,xs=np.nonzero(m)
    return xs*8*s+tx, ys*8*s+ty
worst=[]
for w in r3.SPLITS:
    mn=1e9
    for T in np.arange(w['s'],w['e'],0.2):
        if r3.split_factor(T)<0.999: continue
        bi=r3.base_index(T); X,Y=person_xy(bi,*r3.SPL)
        if len(X): mn=min(mn,X.min())
    worst.append((w['id'],round(mn)))
print('split min person x (panel edge 866):',sorted(worst,key=lambda x:x[1])[:8])
H=r3.HOOKX
def box_hit(box,s,e):
    x0,y0,x1,y1=box; hits=0;mind=1e9
    for T in np.arange(s,e,0.1):
        z=r3.talk_zoom(T); sc,tx,ty=r3.talk_xform(z)
        X,Y=person_xy(r3.base_index(T),sc,tx,ty)
        dx=np.maximum(np.maximum(x0-X,X-x1),0); dy=np.maximum(np.maximum(y0-Y,Y-y1),0)
        d=np.sqrt(dx**2+dy**2).min(); mind=min(mind,d)
    return round(mind)
for s,e,p in H['pills']:
    print('pill',p[-10:],'min dist',box_hit(r3.bbox_of(p),s,e))
print('card min dist',box_hit(r3.bbox_of(H['card_body']),H['card'][0],H['card'][1]))
print('---')
bad=[]
for w in r3.SPLITS:
    for T in np.arange(w['s'],w['e'],0.2):
        if r3.split_factor(T)<0.999: continue
        X,Y=person_xy(r3.base_index(T),*r3.SPL)
        n=(X<880).sum()
        if n>3: bad.append((round(T,1),w['id'],int(n),round(X.min()),round(Y[X<880].mean())))
print(len(bad)); print(bad[:40])
