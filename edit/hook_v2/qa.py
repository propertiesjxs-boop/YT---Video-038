import sys; sys.argv=['x','none']
exec(open('/home/user/work/hook/hook.py').read().split("if __name__")[0])
from scipy.ndimage import distance_transform_edt as edt
CL=np.load('/home/user/work/seg/clean540.npy',mmap_mode='r')
MR=np.load('/home/user/work/seg/mask540.npy',mmap_mode='r')
class _D:
    def __getitem__(s,i):
        from scipy.ndimage import label, binary_dilation
        lab,n=label(MR[i]>140); core=binary_dilation(CL[i]>0,iterations=4)
        keep=np.unique(lab[core&(lab>0)]); m=np.isin(lab,keep)&(lab>0)
        return edt(~m)
D=_D()
res=[]
for fi in range(NF):
    t=fi/FPS; boxes=[]
    if A0<=t<A1+0.24: continue
    for k,v in B.items():
        if t<v['t0']-0.06 or t>v['t1']+0.22: continue
        for wl,tw in zip(v['words'],v['times']):
            if t>=tw-0.05:
                w=wl['w']; boxes.append((w['x'],w['y'],w['x']+w['w'],w['y']+w['h']+18)); boxes.append((1436,v['box'][1],1441,w['y']+w['h']))
    if C0<=t<=C1+0.22: boxes.append(tuple(cb))
    if not boxes: continue
    d=D[fi].astype(np.float32); m=1e9
    for x0,y0,x1,y1 in boxes:
        m=min(m,d[int(y0)//2:int(y1)//2+1,int(x0)//2:int(x1)//2+1].min()*2)
    res.append((t,m))
r=np.array(res); print('frames',len(r),'min',r[:,1].min(),'p5',np.percentile(r[:,1],5))
for t,m in r[r[:,1]<110]: print(f'{t:.2f} {m:.0f}')
