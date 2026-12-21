"""v3 renderer: full timeline at 1.25x, frame by frame.
usage: python3 render3.py chunk <i> <n>     -> chunks/c<i>.mp4  (frames split evenly)
       python3 render3.py stills t1 t2 ...  -> stills/<t>.jpg
"""
import sys, os, json, subprocess, numpy as np, cv2
sys.path.insert(0,'/home/user/work/v3'); sys.path.insert(0,'/home/user/work/build')
from tl3 import OUT, TH, LOGO, MAIN_END, SPEED, K, cut
import panels_spec as PS
from caps import render as cap_render
V='/home/user/work/v3/'; PNG=V+'png/'; G1='/home/user/work/gfx/png/'; HK='/home/user/work/hook/'
LOGOF='/home/user/yt---video-037/assets/logo/'
FPS=25
END_LEN=10.0
TOTAL=MAIN_END+END_LEN
NF=int(round(TOTAL*FPS))

def ease(x): x=min(max(x,0.0),1.0); return 1-(1-x)**3
def eio(x): x=min(max(x,0.0),1.0); return 4*x**3 if x<.5 else 1-(-2*x+2)**3/2
_img={}
def rgba(p):
    if p not in _img:
        im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
        if im.ndim==2: im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
        if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
        _img[p]=im[:,:,[2,1,0,3]].astype(np.float32)/255.
    return _img[p]
_bbox={}
def bbox_of(p):
    if p not in _bbox:
        a=rgba(p)[:,:,3]; ys,xs=np.nonzero(a>0.002)
        _bbox[p]=(xs.min(),ys.min(),xs.max()+1,ys.max()+1) if len(xs) else (0,0,1,1)
    return _bbox[p]
def comp(F,L,x,y,alpha=1.0):
    if alpha<=0.002: return
    h,w=L.shape[:2]; x=int(round(x)); y=int(round(y))
    X0,Y0=max(x,0),max(y,0); X1,Y1=min(x+w,1920),min(y+h,1080)
    if X1<=X0 or Y1<=Y0: return
    s=L[Y0-y:Y1-y,X0-x:X1-x]; a=s[:,:,3:4]*alpha
    F[Y0:Y1,X0:X1]=F[Y0:Y1,X0:X1]*(1-a)+s[:,:,:3]*a
def comp_png(F,p,dx=0,dy=0,alpha=1.0):
    x0,y0,x1,y1=bbox_of(p); comp(F,rgba(p)[y0:y1,x0:x1],x0+dx,y0+dy,alpha)
def blur(L,r):
    if r<0.4: return L
    pm=L.copy(); pm[:,:,:3]*=pm[:,:,3:4]; pm=cv2.GaussianBlur(pm,(0,0),r)
    pm[:,:,:3]/=np.maximum(pm[:,:,3:4],1e-4); return pm

# ---------------------------------------------------------------- timeline
SPLITS=[]
for p in PS.P:
    s,e=OUT(p['start']),OUT(p['end'])+0.35
    els=[(k,(OUT(t) if t else s)) for k,h,t in p['els']]
    SPLITS.append(dict(id=p['id'],s=s,e=e,els=els))
SPLITS.sort(key=lambda d:d['s'])
for a,b in zip(SPLITS,SPLITS[1:]):      # never overlap; back-to-back panels hand over directly
    if a['e']>b['s']-0.05: a['e']=b['s']-0.05
TR=0.45
def split_factor(T):
    f=0.0
    for i,w in enumerate(SPLITS):
        if T<w['s']-0.01 or T>w['e']+TR: continue
        prev_close=i>0 and w['s']-SPLITS[i-1]['e']<1.6
        nxt_close=i+1<len(SPLITS) and SPLITS[i+1]['s']-w['e']<1.6
        fi=1.0 if prev_close else (T-w['s'])/TR
        fo=1.0 if nxt_close else 1-(T-w['e'])/TR
        f=max(f,min(fi,fo,1.0))
    # gap between close panels: stay split
    for a,b in zip(SPLITS,SPLITS[1:]):
        if b['s']-a['e']<1.6 and a['e']<=T<=b['s']: f=1.0
    return max(0.0,min(1.0,f))

import spec   # v1 cue sheet (source times)
FULLS=[]
for w in spec.full:
    if w['start']<60: continue                      # hook slide is rebuilt below
    s,e=OUT(w['start']),OUT(w['end'])
    L=[(OUT(t),p) for t,p in w['layers']]; X=[(OUT(t),p) for t,p in w['extra']]
    FULLS.append(dict(s=s,e=e,layers=L,extra=X))
# hook slide (objection 2)
_h2s=OUT(12.32); _h2e=OUT(19.76)
FULLS.append(dict(s=_h2s,e=_h2e,layers=[(_h2s,G1+'fit_02-citysq.png')],extra=[],hook=True))
FULLS.sort(key=lambda d:d['s'])

SECS=[(sid,OUT(t),1.9) for sid,t,lab,hl in PS.SEC]

OVS=[]   # (s,e,png,dx,dy)
for s0,e0,p,anim in spec.ov:
    name=os.path.basename(p)
    if name=='l09.png': OVS.append((OUT(s0),OUT(e0),p,0,0))
    if name.startswith('s24_'): OVS.append((OUT(s0),OUT(e0),p,-595,-710))   # subscribe pill -> upper-left wall
    if name=='n37.png': OVS.append((OUT(s0),OUT(e0),p,50,50))               # name tag inside title-safe

CAPS=json.load(open(V+'caps.json'))   # list of dict(s,e,words[[t,gold]],style)
HOOKX=json.load(open(V+'hook_items.json'))  # pills / card timing

# ---------------------------------------------------------------- talk zoom schedule
SEGSTART=[]; c=0
for a,b in K: SEGSTART.append(OUT(a+1e-4) if True else 0); c+=b-a
ZOOMS=[]  # (s,e,z0,z1)
def build_zoom():
    busy=[(w['s']-0.5,w['e']+TR+0.5) for w in SPLITS]+[(w['s']-0.3,w['e']+0.3) for w in FULLS]+[(t-0.2,t+d+0.2) for _,t,d in SECS]
    def free(t): return all(not(a<=t<=b) for a,b in busy)
    cuts=sorted(set(round(t,2) for t in SEGSTART if TH+LOGO+0.5<t<MAIN_END-1))
    t0=TH+LOGO; lvl=0
    pts=[t0]
    for t in cuts:
        if t-pts[-1]>=6.5: pts.append(t)
    pts.append(MAIN_END)
    for a,b in zip(pts,pts[1:]):
        z=[1.0,1.12][lvl%2]; lvl+=1
        ZOOMS.append((a,b,z,z+0.04 if z==1.0 else z))
build_zoom()
HOOKZ=HOOKX['zoom']   # [[s,e,z]]
def talk_zoom(T):
    if T<TH:
        for s,e,z in HOOKZ:
            if s<=T<e: return z
        return 1.0
    for a,b,z0,z1 in ZOOMS:
        if a<=T<b: return z0+(z1-z0)*(T-a)/max(b-a,1e-3)
    return 1.0
def talk_xform(z):
    cw,ch=1920/z,1080/z
    zx=max(0,min(1920-cw,990-cw/2)); zy=max(0,min(1080-ch,470-ch/2))
    return z,-z*zx,-z*zy
SPL=(1.04,1400-1.04*960,1080-1.04*1080)

# ---------------------------------------------------------------- circle follows Surya
MASK=np.load('/home/user/work/seg/mask125.npy',mmap_mode='r')
def head_track():
    n=len(MASK); hx=np.full(n,960.0); ht=np.full(n,190.0)
    for i in range(n):
        m=MASK[i]>110
        rows=np.nonzero(m.any(1))[0]
        if len(rows)==0: continue
        top=rows[0]; band=m[top:top+14]           # head band (~110px tall at full res)
        xs=np.nonzero(band.any(0))[0]
        hx[i]=(xs.min()+xs.max()+1)/2*8; ht[i]=top*8
    k=np.ones(31)/31
    pad=lambda a: np.convolve(np.pad(a,15,mode='edge'),k,'valid')
    return pad(hx),pad(ht)
_track=V+'headtrack.npy'
if os.path.exists(_track): HX,HT=np.load(_track)
else:
    HX,HT=head_track(); np.save(_track,np.stack([HX,HT]))
CM=cv2.resize(cv2.imread(G1+'cmask.png',0)[0:600,0:600],(582,582)).astype(np.float32)/255.
RING=rgba(G1+'ring.png')[232:902,1264:1920]
def circle(F,raw,bi,alpha):
    S=960; cx=float(np.clip(HX[min(bi,len(HX)-1)],S/2,1920-S/2)); top=float(np.clip(HT[min(bi,len(HT)-1)]-150,0,1080-S))
    x0=int(round(cx-S/2)); y0=int(round(top))
    cv=cv2.resize(raw[y0:y0+S,x0:x0+S],(582,582),interpolation=cv2.INTER_AREA).astype(np.float32)/255.
    comp(F,np.dstack([cv,CM]),1309,264,alpha); comp(F,RING,1264,232,alpha)

# ---------------------------------------------------------------- caption placement
_capcache={}
_light={}
def draw_caps(F,T,split_f):
    for c in CAPS:
        if c['s']-0.02<=T<c['e']:
            key=(c['s'],c['style'])
            if key not in _capcache: _capcache[key]=cap_render([tuple(w) for w in c['words']],c['style'])
            L=_capcache[key]; h,w=L.shape[:2]
            a=min(1,(T-c['s']+0.02)/0.08)
            if c['style']=='hook':
                p=ease((T-c['s'])/0.18); sc=0.86+0.14*p
                Ls=cv2.resize(L,(int(w*sc),int(h*sc))) if sc<0.999 else L
                cx=960; base=1012
                comp(F,Ls,cx-Ls.shape[1]/2,base-Ls.shape[0]+18+10*(1-p),a)
            else:
                cx=960+(395-960)*split_f
                dk=split_f
                fw=full_state(T)
                if fw and not fw.get('hook'):
                    kk=fw['layers'][0][1]
                    if kk not in _light: _light[kk]=float(rgba(kk)[930:1020,560:1360,:3].mean())>0.55
                    if _light[kk]:
                        fa=ease((T-fw['s'])/0.28) if T<fw['s']+0.28 else (1-ease((T-fw['e'])/0.2) if T>fw['e'] else 1.0)
                        dk=max(dk,fa)
                for sid,t,d in SECS:
                    if t<=T<=t+d+0.25: dk=max(dk,ease((T-t)/0.22) if T<t+0.22 else (1-ease((T-t-d)/0.25) if T>t+d else 1.0))
                if dk<1: comp(F,L,cx-w/2,1004-h+16,a*(1-dk))
                if dk>0:
                    kd=(c['s'],'dark')
                    if kd not in _capcache: _capcache[kd]=cap_render([tuple(w) for w in c['words']],'dark')
                    Ld=_capcache[kd]; comp(F,Ld,cx-Ld.shape[1]/2,1004-Ld.shape[0]+16,a*dk)
            return

# ---------------------------------------------------------------- hook extras
def draw_hook(F,T):
    for it in HOOKX['pills']:            # objection pills, top right
        s,e,p=it
        if s-0.05<=T<=e+0.25:
            pi=ease((T-s)/0.3); po=1-ease((T-e)/0.25) if T>e else 1
            comp_png(F,p,dx=24*(1-pi),alpha=pi*po)
    cs,ce,rows=HOOKX['card']
    if cs<=T<=ce+0.25:
        pr=ease((T-cs)/0.34); po=1-ease((T-ce)/0.25) if T>ce else 1
        comp_png(F,HOOKX['card_body'],dy=26*(1-pr),alpha=pr*po)
        for t,p in rows:
            q=ease((T-t)/0.26)
            if q>0: comp_png(F,p,dx=20*(1-q),dy=26*(1-pr),alpha=q*pr*po)

TT02=rgba(HK+'title02.png'); TL02=json.load(open(HK+'card_layout.json'))['title']
GOLD=np.array([0xC0,0x9A,0x2B],np.float32)/255.
def draw_hook_slide_title(F,T,s,a):
    pe=ease((T-s-0.15)/0.3)
    x0,y0,x1,y1=[int(v) for v in TL02['eye']]; comp(F,TT02[y0-10:y1+10,x0-10:x1+10],x0-10,y0-10+14*(1-pe),pe*a)
    tw=TL02['words']; pt=ease((T-s-0.35)/0.3)
    X0=int(tw[0][0])-8; X1=int(tw[-1][2])+10; Y0=int(tw[0][1])-6; Y1=int(tw[0][3])+14
    comp(F,TT02[Y0:Y1,X0:X1],X0,Y0+18*(1-pt),pt*a)
    u=ease((T-HOOKX['citysq_said'])/0.35)
    if u>0:
        ux0=tw[2][0]; ux1=tw[3][2]; wd=int((ux1-ux0)*u)
        if wd>0:
            bar=np.zeros((6,wd,4),np.float32); bar[:,:,:3]=GOLD; bar[:,:,3]=1; comp(F,bar,ux0,tw[2][3]+4,a)

# ---------------------------------------------------------------- per-frame composition
PANEL_BG=rgba(PNG+'panel_bg.png')[:, :800]
def draw_split_content(F,T,f,panel_dx):
    for w in SPLITS:
        if not(w['s']-0.05<=T<=w['e']+0.3): continue
        out_a=1-ease((T-w['e'])/0.25) if T>w['e'] else 1.0
        for i,(k,rt) in enumerate(w['els']):
            p=ease((T-max(rt,w['s']+0.25))/0.32)
            if p<=0: continue
            png=PNG+f"{w['id']}_{i}.png"
            x0,y0,x1,y1=bbox_of(png); L=rgba(png)[y0:y1,x0:x1]
            if p<1: L=blur(L,6*(1-p))
            comp(F,L,x0+panel_dx,y0+20*(1-p),p*out_a)

def full_state(T):
    for w in FULLS:
        if w['s']<=T<w['e']+0.2: return w
    return None

def frame(T,raw,bi,logo_frame=None):
    """raw: base RGB uint8 (1080,1920,3) for this output time"""
    if logo_frame is not None:
        F=logo_frame.astype(np.float32)/255.
        lt=T-TH
        if lt>LOGO-0.32 and raw is not None:     # dissolve into content
            a=ease((lt-(LOGO-0.32))/0.32); Fc=frame_main(T,raw,bi)
            F=F*(1-a)+cv2.GaussianBlur(Fc,(0,0),14*(1-a)+0.01)*a if a<1 else Fc
        return F
    return frame_main(T,raw,bi)

def frame_main(T,raw,bi):
    R=raw.astype(np.float32)/255.
    # footage transform: talk zoom <-> split
    f=split_factor(T)
    z=talk_zoom(T); s0,tx0,ty0=talk_xform(z)
    fe=eio(f)
    s=s0+(SPL[0]-s0)*fe; tx=tx0+(SPL[1]-tx0)*fe; ty=ty0+(SPL[2]-ty0)*fe
    if T<0.5:                                   # open: blur -> sharp, gentle settle
        q=ease(T/0.5); ex=1.06-0.06*q; s=s*ex; tx=tx*ex+960*(1-ex); ty=ty*ex+540*(1-ex)
    if abs(s-1)<1e-4 and abs(tx)<0.5 and abs(ty)<0.5: F=R.copy()
    else:
        M=np.float32([[s,0,tx],[0,s,ty]]); F=cv2.warpAffine(R,M,(1920,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    if T<0.5: F=cv2.GaussianBlur(F,(0,0),12*(1-ease(T/0.5))+0.01)
    # hook exit: push + blur into the logo
    if TH-0.4<T<TH:
        q=ease((T-(TH-0.4))/0.4); sc=1+0.12*q
        M=np.float32([[sc,0,960*(1-sc)],[0,sc,540*(1-sc)]]); F=cv2.warpAffine(F,M,(1920,1080),borderMode=cv2.BORDER_REFLECT)
        F=cv2.GaussianBlur(F,(0,0),16*q+0.01)
    # split panel
    pdx=0
    if f>0:
        pe=ease(f) if f<1 else 1.0
        pdx=-800*(1-pe)
        XR=int(min(1920,max(0,800+pdx+12)))
        Ffoot=F[:,:XR].copy() if XR>0 else None
        comp(F,PANEL_BG,pdx,0,1.0)
        draw_split_content(F,T,f,pdx)
        if XR>0:                                 # hand pop-out: Surya's arm stays in front of the panel
            mk=MASK[min(bi,len(MASK)-1)].astype(np.float32)/255.
            Mm=np.float32([[s*8,0,tx+s*3.5],[0,s*8,ty+s*3.5]])
            mk=cv2.warpAffine(mk,Mm,(XR,1080),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
            mk=np.clip((mk-0.40)/0.30,0,1); mk[1030:]*=np.linspace(1,0,50)[:,None]; mk=cv2.GaussianBlur(mk,(0,0),2.5)[:,:,None]
            if mk.max()>0.02: F[:,:XR]=F[:,:XR]*(1-mk)+Ffoot*mk
    # full-screen slides with circle
    w=full_state(T)
    if w:
        a=ease((T-w['s'])/0.28) if T<w['s']+0.28 else (1-ease((T-w['e'])/0.2) if T>w['e'] else 1.0)
        sc=1.025-0.025*ease((T-w['s'])/0.35)
        L=w['layers']; base=None
        for i,(t,p) in enumerate(L):
            if T>=t: base=i
        lay=np.zeros((1080,1920,3),np.float32)
        b0=rgba(L[0][1])[:,:,:3]; lay[:]=b0
        if base is not None:
            for i in range(1,base+1):
                t,p=L[i]; fi=0.5 if 'floorplan.png' in p else 0.25
                aa=ease((T-t)/fi); im=rgba(p); lay=lay*(1-aa*im[:,:,3:4])+im[:,:,:3]*aa*im[:,:,3:4]
        for t,p in w['extra']:
            if T>=t: comp_png(lay,p,alpha=ease((T-t)/0.3))
        if abs(sc-1)>1e-4:
            M=np.float32([[sc,0,960*(1-sc)],[0,sc,540*(1-sc)]]); lay=cv2.warpAffine(lay,M,(1920,1080),borderMode=cv2.BORDER_REPLICATE)
        if w.get('hook'): draw_hook_slide_title(lay,T,w['s'],1.0)
        F=F*(1-a)+lay*a
        ca=a*ease((T-w['s']-0.08)/0.25) if T<w['e'] else a
        circle(F,raw,bi,ca)
    # section cards
    for sid,t,d in SECS:
        if t<=T<=t+d+0.25:
            a=ease((T-t)/0.22) if T<t+0.22 else (1-ease((T-t-d)/0.25) if T>t+d else 1.0)
            comp(F,rgba(PNG+f'{sid}_bg.png'),0,0,a)
            p1=ease((T-t-0.08)/0.3); p2=ease((T-t-0.22)/0.35)
            comp_png(F,PNG+f'{sid}_pill.png',dy=-18*(1-p1),alpha=a*p1)
            comp_png(F,PNG+f'{sid}_hl.png',dy=22*(1-p2),alpha=a*p2)
    # overlays on footage
    for s_,e_,p,dx,dy in OVS:
        if s_<=T<=e_+0.2:
            a=ease((T-s_)/0.25) if T<s_+0.25 else (1-ease((T-e_)/0.2) if T>e_ else 1.0)
            comp_png(F,p,dx,dy+18*(1-ease((T-s_)/0.3)),a)
    if T<TH: draw_hook(F,T)
    draw_caps(F,T,ease(f) if f<1 else 1.0)
    return F

# ---------------------------------------------------------------- frame sources
def base_index(T):
    if T<TH: return int(round(T*FPS))
    return int(round((T-LOGO)*FPS))
def logo_frames():
    p=subprocess.run(['ffmpeg','-v','error','-i',LOGOF+'JxS_Logo_Card_Mid_3s.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,1080,1920,3)
def end_frames():
    p=subprocess.run(['ffmpeg','-v','error','-i',LOGOF+'JxS_Logo_Card_End_6.5s.mp4','-t','5.0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    E=np.frombuffer(p,np.uint8).reshape(-1,1080,1920,3)
    still=cv2.imread(LOGOF+'JxS_Logo_Still_1920x1080.png')[:,:,::-1]
    return E,still

class BaseReader:
    def __init__(s,start_idx):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{start_idx/FPS:.3f}','-i','/home/user/work/build/base125.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
        s.idx=start_idx-1; s.cur=None
    def get(s,i):
        while s.idx<i:
            b=s.p.stdout.read(1920*1080*3)
            if len(b)<1920*1080*3: return s.cur
            s.cur=np.frombuffer(b,np.uint8).reshape(1080,1920,3); s.idx+=1
        return s.cur

def run(frames,emit):
    LOG=None; EN=None
    first=frames[0]
    rd=BaseReader(max(0,base_index(first/FPS)))
    for fi in frames:
        T=fi/FPS
        if T>=MAIN_END:
            if EN is None: EN=end_frames()
            et=T-MAIN_END; E,still=EN
            k=int(et*FPS)
            if et<4.6: img=E[min(k,len(E)-1)]
            else:
                a=min(1,(et-4.6)/0.4); img=(E[min(k,len(E)-1)].astype(np.float32)*(1-a)+still.astype(np.float32)*a).astype(np.uint8) if et<5.0 else still
            emit(np.ascontiguousarray(img)); continue
        if TH<=T<TH+LOGO:
            if LOG is None: LOG=logo_frames()
            lf=LOG[min(int((T-TH)*FPS),len(LOG)-1)]
            bi=base_index(TH+LOGO)
            raw=rd.get(bi) if T>TH+LOGO-0.33 else None
            F=frame(T,raw,bi,logo_frame=lf)
        else:
            bi=base_index(T); raw=rd.get(bi)
            F=frame(T,raw,bi)
            if TH-0.25<T<TH:                       # cross into the logo card
                if LOG is None: LOG=logo_frames()
                a=ease((T-(TH-0.25))/0.25); F=F*(1-a)+LOG[0].astype(np.float32)/255.*a
        emit((np.clip(F,0,1)*255+0.5).astype(np.uint8))

if __name__=='__main__':
    if sys.argv[1]=='stills':
        os.makedirs(V+'stills',exist_ok=True)
        for t in sys.argv[2:]:
            fi=int(round(float(t)*FPS))
            def emit(img,t=t): cv2.imwrite(V+f'stills/{t}.jpg',img[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,90])
            run([fi],emit)
    elif sys.argv[1]=='chunk':
        i,n=int(sys.argv[2]),int(sys.argv[3])
        a=NF*i//n; b=NF*(i+1)//n
        os.makedirs(V+'chunks',exist_ok=True)
        enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-',
            '-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p',V+f'chunks/c{i}.mp4'],stdin=subprocess.PIPE)
        cnt=[0]
        def emit(img):
            enc.stdin.write(img.tobytes()); cnt[0]+=1
            if cnt[0]%500==0: print(i,cnt[0],b-a,flush=True)
        run(list(range(a,b)),emit)
        enc.stdin.close(); enc.wait(); print('chunk done',i)
