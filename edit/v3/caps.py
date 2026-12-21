# Caption rendering in the 033-036 style: Poppins SemiBold 44px, white, soft dark shadow, 1 line, centred.
# Hook style: Poppins ExtraBold, large, uppercase, keyword in gold.
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FD='/home/user/work/v3/fonts/'
_f={}
def font(w,s):
    k=(w,s)
    if k not in _f: _f[k]=ImageFont.truetype(FD+f'Poppins-{w}.ttf',s)
    return _f[k]
GOLD=(0xCE,0x9F,0x29)
def render(words,style='std'):
    """words: list of (text, gold:bool). returns RGBA float32 array and (w,h)"""
    if style=='dark':
        f=font(600,44); sp=12
    elif style=='hook':
        f=font(800,70); words=[(t.upper(),g) for t,g in words]; sp=18
    else:
        f=font(600,44); sp=12
    widths=[f.getlength(t) for t,g in words]
    W=int(sum(widths)+sp*(len(words)-1))+60; asc,desc=f.getmetrics(); H=asc+desc+50
    txt=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(txt)
    x=30
    for (t,g),w in zip(words,widths):
        col=(0x1B,0x26,0x3A,255) if style=='dark' else (GOLD+(255,) if g else (255,255,255,255))
        d.text((x,25),t,font=f,fill=col); x+=w+sp
    a=np.array(txt).astype(np.float32)/255.
    al=a[:,:,3]
    # shadow stack: 0 0 3px #000, 0 2px 6px rgba(0,0,0,.8), +-2px 2px 0 rgba(0,0,0,.6)
    def sh(dx,dy,blur,op):
        m=np.roll(np.roll(al,dy,0),dx,1)
        if blur: m=cv2.GaussianBlur(m,(0,0),blur)
        return m*op
    if style=='dark':
        return a.astype(np.float32)
    if style=='hook':
        s=np.clip(sh(0,0,3,1.0)+sh(0,4,10,0.75)+sh(0,3,0,0.5),0,1)
    else:
        s=np.clip(sh(0,0,1.5,1.0)+sh(0,2,3,0.8)+sh(2,2,0,0.6)+sh(-2,2,0,0.6),0,1)
    outa=al+s*(1-al)
    rgb=np.where(outa[:,:,None]>0,(a[:,:,:3]*al[:,:,None])/np.maximum(outa[:,:,None],1e-4),0)
    return np.dstack([rgb,outa]).astype(np.float32)
