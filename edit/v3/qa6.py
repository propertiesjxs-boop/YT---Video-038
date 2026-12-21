import numpy as np,importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
M=r3.MASK;H=r3.HOOKX
x0,y0,x1,y1=r3.bbox_of(H['card_body']); print('card box',x0,y0,x1,y1)
for T in np.arange(H['card'][0],H['card'][1]+0.25,0.1):
    z=r3.talk_zoom(T); sc,tx,ty=r3.talk_xform(z)
    m=M[r3.base_index(T)]>110; ys,xs=np.nonzero(m); X=xs*8*sc+tx; Y=ys*8*sc+ty
    dx=np.maximum(np.maximum(x0-X,X-x1),0); dy=np.maximum(np.maximum(y0-Y,Y-y1),0); d=np.sqrt(dx**2+dy**2)
    k=d.argmin(); print(round(T,1),z,round(d.min()),int(X[k]),int(Y[k]))
