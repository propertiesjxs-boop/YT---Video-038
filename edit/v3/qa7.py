import numpy as np,cv2,importlib.util
spec=importlib.util.spec_from_file_location('r3','/home/user/work/v3/render3.py'); r3=importlib.util.module_from_spec(spec); spec.loader.exec_module(r3)
M=r3.MASK; s,tx,ty=r3.SPL; hits=[]
for w in r3.SPLITS:
    for T in np.arange(w['s'],w['e'],0.04):
        if r3.split_factor(T)<0.5: continue
        m=(M[r3.base_index(T)]>110).astype(np.uint8)
        n,lab,st,_=cv2.connectedComponentsWithStats(m)
        if n<=2: continue
        big=1+st[1:,4].argmax()
        for k in range(1,n):
            if k==big: continue
            x=st[k,0]*8*s+tx
            if x<800: hits.append((round(T,2),st[k,4]))
print(len(hits),hits[:20])
