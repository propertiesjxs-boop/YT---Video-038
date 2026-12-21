import numpy as np,sys
import importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
M=r3.MASK
Ts=[];
for w in r3.SPLITS:
    for T in np.arange(w['s'],w['e'],0.2):
        if r3.split_factor(T)>=0.999: Ts.append(T)
mins=[]; rights=[]
for T in Ts:
    m=M[r3.base_index(T)]>110; ys,xs=np.nonzero(m)
    mins.append(np.sort(xs)[3]*8 if len(xs)>4 else 960)
    rights.append(np.sort(xs)[-4]*8+8 if len(xs)>4 else 960)
mins=np.array(mins); rights=np.array(rights)
print(len(Ts))
for s,cx in [(1.08,1390),(1.04,1410),(1.04,1430),(1.0,1430),(1.0,1450)]:
    tx=cx-s*960
    L=mins*s+tx; R=rights*s+tx
    print(s,cx,'behind panel',(L<866).sum(),'deep(<760)',(L<760).sum(),'cut right',(R>1920).sum())
