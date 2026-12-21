import sys, os
sys.path.insert(0,'/home/user/work/build')
import spec
from tl import out, TOTAL
HOOK_END=36.08  # v2: opening hook is pre-rendered by hook/hook.py
spec.ov=[o for o in spec.ov if out(o[0])>=HOOK_END-1e-3]
spec.full=[w for w in spec.full if out(w['start'])>=HOOK_END-1e-3]
spec.zoom=[z for z in spec.zoom if out(z[0])>=HOOK_END-1e-3]
P='/home/user/work/gfx/png/'
LOGO='/home/user/yt---video-037/assets/logo/'
args=['-i','/home/user/work/build/base_cut.mp4']
nin=1
def img(path,dur):
    global nin
    args.extend(['-loop','1','-framerate','25','-t',f'{dur:.3f}','-i',path]); nin+=1; return nin-1
f=[]
# zoom
Z=1.12; cw,ch=round(1920/Z/2)*2,round(1080/Z/2)*2
zx,zy=max(0,min(1920-cw,990-cw//2)),max(0,min(1080-ch,470-ch//2))
zen='+'.join(f'between(t,{out(a):.3f},{out(b)-0.001:.3f})' for a,b,_ in spec.zoom)
f.append(f'[0:v]split=3[b0][b1][b2]')
f.append(f'[b1]crop={cw}:{ch}:{zx}:{zy},scale=1920:1080:flags=lanczos[zm]')
f.append(f"[b0][zm]overlay=enable='{zen}'[m]")
cur='m'; k=0
def ov(src,x='0',y='0',extra=''):
    global cur,k
    k+=1; f.append(f"[{cur}][{src}]overlay=x='{x}':y='{y}':eof_action=pass:eval=frame{extra}[o{k}]"); cur=f'o{k}'
# full-screen assets
fen=[]
for w in spec.full:
    s,e=out(w['start']),out(w['end']); fen.append((s,e))
    L=w['layers']
    for i,(t,p) in enumerate(L):
        ls=out(t); le=out(L[i+1][0]) if i+1<len(L) else e
        if i+1<len(L): le+=0.6  # keep under next layer while it fades in
        d=le-ls; n=img(p,d)
        fi=0.2 if i==0 else (0.5 if 'floorplan.png' in p else 0.15)
        fo=f',fade=out:st={d-0.15:.3f}:d=0.15:alpha=1' if i==len(L)-1 else ''
        f.append(f'[{n}:v]format=rgba,fade=in:st=0:d={fi}:alpha=1{fo},setpts=PTS-STARTPTS+{ls:.3f}/TB[i{n}]')
        ov(f'i{n}')
    for t,p in w['extra']:
        ls=out(t); d=e-ls; n=img(p,d)
        f.append(f'[{n}:v]format=rgba,fade=in:st=0:d=0.3:alpha=1,fade=out:st={d-0.15:.3f}:d=0.15:alpha=1,setpts=PTS-STARTPTS+{ls:.3f}/TB[i{n}]')
        ov(f'i{n}')
# circle face-cam
cen='+'.join(f'between(t,{s:.3f},{e-0.001:.3f})' for s,e in fen)
mk=img(P+'cmask.png',TOTAL+1); rg=img(P+'ring.png',TOTAL+1)
f.append(f'[{mk}:v]crop=600:600:0:0,scale=582:582,format=gray[mask]')
f.append(f'[b2]crop=720:720:600:40,scale=582:582:flags=lanczos,format=rgba[cv]')
f.append(f'[cv][mask]alphamerge[cir]')
# fade circle in/out with windows: build alpha via enable only (hard), ring same
ov('cir','1309','264',f":enable='{cen}'")
f.append(f'[{rg}:v]format=rgba[ring]'); ov('ring','0','0',f":enable='{cen}'")
# text overlays
for s0,e0,p,anim in spec.ov:
    s,e=out(s0),out(e0); d=e-s
    if d<=0.05: continue
    n=img(p,d)
    fl='format=rgba'
    if anim in('slide','fade'): fl+=',fade=in:st=0:d=0.22:alpha=1'
    if anim in('slide','fade','out'): fl+=f',fade=out:st={max(0,d-0.2):.3f}:d=0.2:alpha=1'
    f.append(f'[{n}:v]{fl},setpts=PTS-STARTPTS+{s:.3f}/TB[i{n}]')
    y=f'if(lt(t,{s+0.3:.3f}),28*pow(1-(t-{s:.3f})/0.3,2),0)' if anim=='slide' else '0'
    ov(f'i{n}','0',y)
# v2 hook (0..36.08) over everything
args.extend(['-i','/home/user/work/hook/hook.mp4']); hk=nin; nin+=1
f.append(f'[{hk}:v]format=yuv420p,setpts=PTS-STARTPTS[hk]'); ov('hk')
# end screen: logo card (5.0s) xfade into still -> 10 s
args.extend(['-i',LOGO+'JxS_Logo_Card_End_6.5s.mp4']); ec=nin; nin+=1
st=img(LOGO+'JxS_Logo_Still_1920x1080.png',5.4)
f.append(f'[{ec}:v]trim=0:5.0,setpts=PTS-STARTPTS,fps=25,format=yuv420p[ec]')
f.append(f'[{st}:v]fps=25,format=yuv420p[es]')
f.append(f'[ec][es]xfade=transition=fade:duration=0.4:offset=4.6,trim=0:10,setpts=PTS-STARTPTS[endv]')
f.append(f'[{cur}]trim=0:{TOTAL:.3f},setpts=PTS-STARTPTS,format=yuv420p[mainv]')
f.append('[mainv][endv]concat=n=2:v=1:a=0[vout]')
open('/home/user/work/build/graph.txt','w').write(';\n'.join(f))
open('/home/user/work/build/args.txt','w').write('\n'.join(args))
print('inputs',nin,'filters',len(f))
