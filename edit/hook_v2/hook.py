"""Render the v2 opening hook (output 0 .. 36.08 s) frame by frame.
usage: python3 hook.py render            -> hook.mp4
       python3 hook.py stills t1 t2 ...  -> stills/hk_<t>.jpg
"""
import sys, json, subprocess, numpy as np, cv2
H='/home/user/work/hook/'; G='/home/user/work/gfx/png/'
FPS=25; END=36.08; NF=round(END*FPS)
HOLD5=float(__import__('os').environ.get('HOLD5','21.40'))

def rgba(p):
    im=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    return im[:,:,[2,1,0,3]].astype(np.float32)/255.  # RGBA float
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def back(x):
    x=min(max(x,0),1); c=1.9; return 1+(c+1)*(x-1)**3+c*(x-1)**2

# ---------------- word layers ----------------
LAY=json.load(open(H+'blocks_layout.json'))
def word_layers(name):
    img=rgba(H+f'blk_{name}.png'); a=img[:,:,3]
    ys,xs=np.nonzero(a>0.003)
    ws=LAY[name]['words']
    # assign each painted pixel to its nearest word box
    d=np.stack([np.hypot(np.maximum(0,np.maximum(w['x']-xs,xs-(w['x']+w['w']))),
                         np.maximum(0,np.maximum(w['y']-ys,ys-(w['y']+w['h'])))) for w in ws])
    lab=d.argmin(0); out=[]
    for i,w in enumerate(ws):
        sel=lab==i; yy,xx=ys[sel],xs[sel]
        x0,y0,x1,y1=xx.min()-24,yy.min()-24,xx.max()+25,yy.max()+25
        L=np.zeros((y1-y0,x1-x0,4),np.float32)
        L[yy-y0,xx-x0]=img[yy,xx]
        out.append(dict(w=w,x=x0,y=y0,L=L))
    return out
# timing per block: list of (word-index groups, time)
B={
 'B1':dict(t0=0.00,t1=2.62,times=[0.00,0.16,0.40,0.66,0.90,1.24,2.14,2.14,2.14,2.14]),
 'B2':dict(t0=2.84,t1=5.82,times=[2.84,3.06,3.42,3.68,4.02,4.36,4.78,4.90,5.24,5.54]),
 'B3':dict(t0=6.02,t1=9.00,times=[6.02,6.02,6.48,6.72,7.74,7.92,8.06,8.32,8.50]),
 'B5':dict(t0=15.84,t1=HOLD5,times=[15.84,15.84,16.68,16.84,19.54,19.60,19.88,20.02,20.08]),
}
for k,v in B.items():
    v['words']=word_layers(k)
    assert len(v['words'])==len(v['times']),(k,len(v['words']),[w['w']['text'] for w in v['words']])
    bx=LAY[k]['box']; v['box']=bx

def comp(F,L,x,y,alpha=1.0):
    h,w=L.shape[:2]; x=int(round(x)); y=int(round(y))
    X0,Y0=max(x,0),max(y,0); X1,Y1=min(x+w,1920),min(y+h,1080)
    if X1<=X0 or Y1<=Y0: return
    s=L[Y0-y:Y1-y,X0-x:X1-x]; a=s[:,:,3:4]*alpha
    F[Y0:Y1,X0:X1]=F[Y0:Y1,X0:X1]*(1-a)+s[:,:,:3]*a

def blur(L,r):
    if r<0.4: return L
    k=int(r*3)|1
    pm=L.copy(); pm[:,:,:3]*=pm[:,:,3:4]
    pm=cv2.GaussianBlur(pm,(k,k),r)
    a=pm[:,:,3:4]; pm[:,:,:3]/=np.maximum(a,1e-4); return pm

GOLD=np.array([0xCE,0x9F,0x29],np.float32)/255.
NAVY=np.array([0x0F,0x20,0x3C],np.float32)/255.

def draw_block(F,name,t):
    v=B[name]
    if t<v['t0']-0.06 or t>v['t1']+0.22: return 0.0
    ex=ease((t-v['t1'])/0.2) if t>v['t1'] else 0.0
    ba=1-ex; dy_ex=-12*ex
    # gold accent bar grows with the block
    bx=v['box']; g=ease((t-v['t0']+0.05)/0.32)
    if g>0:
        # bar follows the revealed text: it never reaches lower than the content on screen
        bot=bx[1]+4
        for wl,tw in zip(v['words'],v['times']):
            p=ease((t-(tw-0.05))/0.32)
            if p>0: w=wl['w']; bot=max(bot,w['y']+(w['h']-2)*p)
        hgt=int((bot-bx[1]-4)*g)
        bar=np.zeros((hgt,5,4),np.float32); bar[:,:,:3]=GOLD; bar[:,:,3]=1
        if hgt>0: comp(F,bar,1436,bx[1]+4+dy_ex,ba)
    for wl,tw in zip(v['words'],v['times']):
        p=(t-(tw-0.05))/0.28
        if p<=0: continue
        e=ease(p); L=wl['L']; x,y=wl['x'],wl['y']
        if wl['w']['cls']=='num':
            sc=0.55+0.45*back(p/0.9) if p<0.9 else 1.0
            if sc!=1.0:
                h,w=L.shape[:2]; L=cv2.resize(L,(max(1,int(w*sc)),max(1,int(h*sc))),interpolation=cv2.INTER_LINEAR)
                x=x+(w-L.shape[1])/2; y=y+(h-L.shape[0])/2
            comp(F,blur(L,8*(1-e)+6*ex),x,y+dy_ex,min(1,p*2.5)*ba)
        else:
            comp(F,blur(L,12*(1-e)+6*ex),x,y+18*(1-e)+dy_ex,e*ba)
    return ba*ease((t-v['t0']+0.1)/0.35)

# ---------------- navy wall gradient (cut around Surya) ----------------
yy,xx=np.mgrid[0:1080,0:1920].astype(np.float32)
def sst(x): x=np.clip(x,0,1); return x*x*(3-2*x)
GR=(sst((xx-1180)/640)*(1-sst((yy-430)/420))*0.58).astype(np.float32)
MASK=np.load('/home/user/work/seg/clean540.npy',mmap_mode='r')
KD=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))
def person(fi):
    m=np.mean([MASK[min(max(j,0),len(MASK)-1)] for j in (fi-1,fi,fi+1)],0).astype(np.float32)/255.
    m=cv2.resize(m,(1920,1080)); m=cv2.dilate((m>0.5).astype(np.float32),KD)
    return cv2.GaussianBlur(m,(61,61),18)

# ---------------- objection 02 slide ----------------
ASSET=rgba(G+'fit_02-citysq.png')[:,:,:3]
TL=json.load(open(H+'card_layout.json'))
TT=rgba(H+'title02.png')
def crop_box(img,b,pad=22):
    x0,y0,x1,y1=[int(round(v)) for v in b]; x0-=pad;y0-=pad;x1+=pad;y1+=pad
    return dict(x=x0,y=y0,L=img[y0:y1,x0:x1].copy())
T_EYE=crop_box(TT,TL['title']['eye'],10)
# words: split at midpoints so shadows/descenders don't double draw
tw=TL['title']['words']; T_W=[]
for i,b in enumerate(tw):
    x0=b[0]-6 if i==0 else (tw[i-1][2]+b[0])/2; x1=b[2]+8 if i==len(tw)-1 else (b[2]+tw[i+1][0])/2
    T_W.append(crop_box(TT,[x0,b[1],x1,b[3]],0) | {'pad':0})
T_TIMES=[9.62,9.74,9.86,9.98,10.10]
CM=cv2.resize(cv2.imread(G+'cmask.png',0)[0:600,0:600],(582,582)).astype(np.float32)/255.
RING=rgba(G+'ring.png')[232:902,1264:1920]
A0,A1=9.24,15.76
def draw_slide(F,raw,t):
    if t<A0 or t>=A1+0.24: return
    if t<A1: a=ease((t-A0)/0.28); sc=1.035-0.035*a
    else: a=1-ease((t-A1)/0.24); sc=1+0.03*(1-a)
    A=ASSET
    if sc!=1:
        M=np.float32([[sc,0,960*(1-sc)],[0,sc,540*(1-sc)]]); A=cv2.warpAffine(ASSET,M,(1920,1080),borderMode=cv2.BORDER_REPLICATE)
    F[:]=F*(1-a)+A*a
    # title
    pe=ease((t-9.42)/0.28)
    if pe>0: comp(F,blur(T_EYE['L'],10*(1-pe)),T_EYE['x'],T_EYE['y']+14*(1-pe),pe*a)
    for w,tt in zip(T_W,T_TIMES):
        p=ease((t-tt)/0.3)
        if p>0: comp(F,blur(w['L'],12*(1-p)),w['x'],w['y']+18*(1-p),p*a)
    # gold underline sweeps under "City Square" when he says it
    u=ease((t-12.40)/0.35)
    if u>0:
        x0=tw[2][0]; x1=tw[3][2]; wdt=int((x1-x0)*u)
        if wdt>0:
            bar=np.zeros((6,wdt,4),np.float32); bar[:,:,:3]=GOLD; bar[:,:,3]=1
            comp(F,bar,x0,tw[2][3]+4,a)
    # circle face-cam pops in
    c=0.82+0.18*ease((t-A0-0.06)/0.3) if t<A1 else 1.0
    if t>=A0+0.06:
        cv=cv2.resize(raw[40:760,600:1320],(582,582),interpolation=cv2.INTER_LANCZOS4)
        L=np.dstack([cv,CM]); R=RING.copy()
        if abs(c-1)>1e-3:
            s=c; cx,cy=1309+291,264+291
            L=cv2.resize(L,(max(2,int(582*s)),)*2); R=cv2.resize(R,(max(2,int(R.shape[1]*s)),max(2,int(R.shape[0]*s))))
            ca=a*ease((t-A0-0.06)/0.2)
            comp(F,L,cx-L.shape[1]/2,cy-L.shape[0]/2,ca); comp(F,R,cx-336*s,cy-323*s,ca)
        else:
            comp(F,L,1309,264,a); comp(F,R,1264,232,a)

# ---------------- "in this video" card ----------------
CARD=rgba(H+'card.png'); CL=TL['card']
cb=CL['card']; rows=CL['rows']
# body = card background up to bottom without row text: rebuild by masking rows out
BODY=CARD.copy()
for r in rows: BODY[int(r[1])+1:int(r[3]),int(r[0]):int(r[2])]=np.array([1,1,1,1],np.float32)
ROWS=[crop_box(CARD,[r[0],r[1]+1,r[2],r[3]],0) for r in rows]
C0,C1=32.92,35.86; R_T=[33.62,34.32,35.02]
def draw_card(F,t):
    if t<C0 or t>C1+0.22: return
    ex=ease((t-C1)/0.2) if t>C1 else 0
    p=ease((t-C0)/0.34); a=p*(1-ex); dy=26*(1-p)-10*ex
    comp(F,BODY,0,dy,a)
    for r,tt in zip(ROWS,R_T):
        q=ease((t-tt+0.04)/0.26)
        if q>0: comp(F,blur(r['L'],8*(1-q)),r['x']+20*(1-q),r['y']+dy,q*a)

# ---------------- zoom (only where no text) ----------------
ZW=[(HOLD5+0.22,23.28),(26.72,31.64)]
Z=1.12; cw,ch=round(1920/Z/2)*2,round(1080/Z/2)*2
zx,zy=max(0,min(1920-cw,990-cw//2)),max(0,min(1080-ch,470-ch//2))

def frame(fi,raw):
    t=fi/FPS
    F=raw.astype(np.float32)/255.
    if any(a<=t<b for a,b in ZW):
        F=cv2.resize(F[zy:zy+ch,zx:zx+cw],(1920,1080),interpolation=cv2.INTER_LANCZOS4)
    # gradient strength follows active text block
    gs=0
    for k in ('B1','B2','B3','B5'):
        v=B[k]
        if v['t0']-0.1<=t<=v['t1']+0.25:
            gi=ease((t-v['t0']+0.1)/0.35); go=1-ease((t-v['t1'])/0.25) if t>v['t1'] else 1
            gs=max(gs,gi*go)
    # B1->B2 and B2->B3 are back to back: keep gradient up between them
    if t<=6.1: gs=max(gs,1.0)
    if gs>0:
        al=(GR*gs*(1-person(fi)))[:,:,None]
        F=F*(1-al)+NAVY*al
    rawf=raw.astype(np.float32)/255.
    draw_slide(F,rawf,t)
    for k in ('B1','B2','B3','B5'): draw_block(F,k,t)
    draw_card(F,t)
    return (np.clip(F,0,1)*255+0.5).astype(np.uint8)

def reader():
    p=subprocess.Popen(['ffmpeg','-v','error','-i','/home/user/work/build/base_cut.mp4','-frames:v',str(NF),
        '-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    for i in range(NF):
        b=p.stdout.read(1920*1080*3)
        if len(b)<1920*1080*3: break
        yield i,np.frombuffer(b,np.uint8).reshape(1080,1920,3)
    p.stdout.close(); p.wait()

if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        want={round(float(x)*FPS):x for x in sys.argv[2:]}
        import os; os.makedirs(H+'stills',exist_ok=True)
        for i,raw in reader():
            if i in want: cv2.imwrite(H+f'stills/hk_{want[i]}.jpg',frame(i,raw)[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,92])
            if i>max(want): break
    else:
        enc=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-',
            '-c:v','libx264','-crf','14','-preset','medium','-pix_fmt','yuv420p',H+'hook.mp4'],stdin=subprocess.PIPE)
        for i,raw in reader():
            enc.stdin.write(frame(i,raw).tobytes())
            if i%100==0: print(i,flush=True)
        enc.stdin.close(); enc.wait()
