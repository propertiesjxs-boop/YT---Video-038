import sys, json, subprocess, numpy as np
sys.path.insert(0,'/home/user/work/v3'); sys.path.insert(0,'/home/user/work/build')
from tl3 import OUT, TH, LOGO, MAIN_END
import panels_spec as PS, spec
SR=48000; END_LEN=10.0
S='/home/user/yt---video-037/assets/sfx/'; LG='/home/user/yt---video-037/assets/logo/'
def load(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-map','0:a:0','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
def lufs(x):
    p='/tmp/claude-0/s/674384503424/scratchpad/m.f32'; x.astype(np.float32).tofile(p)
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
voice=np.fromfile('/home/user/work/build/voice125.f32',np.float32).reshape(-1,2).copy()
voice*=10**((-16-lufs(voice))/20)
N=int(round((MAIN_END+END_LEN)*SR))
mix=np.zeros((N,2),np.float32)
ih=int(round(TH*SR)); il=int(round(LOGO*SR))
mix[:ih]+=voice[:ih]; rest=voice[ih:]; mix[ih+il:ih+il+len(rest)]+=rest[:N-ih-il]
# logo sting on the mid card (original file, synced to frame 0)
st=load(LG+'JxS_Logo_Card_Mid_3s.mp4'); st*=10**((-18-lufs(st[:int(2.4*SR)]))/20)
mix[ih:ih+len(st)]+=st[:N-ih]
# end card sting
ec=load(LG+'JxS_Logo_Card_End_6.5s.mp4'); ec*=10**((-18-lufs(ec[:int(2.4*SR)]))/20)
ie=int(round(MAIN_END*SR)); mix[ie:ie+len(ec)]+=ec[:N-ie]
# music bed throughout, low under speech
m=load('/home/user/work/music/lofi_fusion.mp3'); m*=10**((-30-lufs(m))/20)
xf=int(2*SR); bed=m.copy()
while len(bed)<N:
    a=np.linspace(1,0,xf)[:,None]; bed=np.concatenate([bed[:-xf],bed[-xf:]*a+m[:xf]*(1-a),m[xf:]])
bed=bed[:N]
g=np.ones(N,np.float32)
def duck(t0,t1,db,ramp=0.4):
    a,b=int(t0*SR),int(t1*SR); r=int(ramp*SR); lv=10**(db/20)
    g[a:b]=np.minimum(g[a:b],lv)
    g[max(a-r,0):a]=np.minimum(g[max(a-r,0):a],np.linspace(1,lv,a-max(a-r,0)))
    g[b:b+r]=np.minimum(g[b:b+r],np.linspace(lv,1,len(g[b:b+r])))
duck(TH,TH+2.6,-8); duck(MAIN_END,MAIN_END+END_LEN,-6)
g[:int(0.6*SR)]*=np.linspace(0,1,int(0.6*SR))
fo=int(4*SR); g[-fo:]*=np.linspace(1,0,fo)
mix+=bed*g[:,None]
# sparse SFX (guide: whoosh on screen changes, click on small elements, about one per 30-60 s; never on the sting)
cand=[]
cand.append((OUT(12.32),S+'Whoosh 2.mp3',True))                  # hook: objection 2 slide
for sid,t,lab,hl in PS.SEC: cand.append((OUT(t),S+'Whoosh 2.mp3',True))
for w in spec.full:
    if w['start']>60: cand.append((OUT(w['start']),S+'Whoosh.mp3',False))
for p in PS.P: cand.append((OUT(p['start']),S+'Click.mp3',False))
cand.append((OUT(206.0),S+'Ka ching.mp3',False)); cand.append((OUT(812.5),S+'Ka ching.mp3',False))
cand.sort()
chosen=[]; last=-1e9
for t,f,must in cand:
    if TH-0.5<t<TH+LOGO+0.5: continue
    if must or t-last>=28:
        if chosen and t-chosen[-1][0]<1.0: continue
        chosen.append((t,f)); last=t
cache={}
for t,f in chosen:
    if f not in cache:
        s=load(f); cache[f]=s*(10**(-19/20)/np.abs(s).max())
    s=cache[f]; i=int(t*SR); j=min(N,i+len(s)); mix[i:j]+=s[:j-i]
json.dump(chosen,open('/home/user/work/v3/sfx_used.json','w'))
mix.astype(np.float32).tofile('/home/user/work/v3/mix3.f32')
print('dur',N/SR,'sfx',len(chosen),'LUFS',lufs(mix),'peak',np.abs(mix).max())
