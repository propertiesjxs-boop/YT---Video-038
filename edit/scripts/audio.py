import sys, json, subprocess, numpy as np
sys.path.insert(0,'/home/user/work/build')
import spec
from tl import K, out, TOTAL
SR=48000
def load(path):
    raw=subprocess.run(['ffmpeg','-v','error','-i',path,'-map','0:a:0','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2).copy()
src=load('/home/user/work/src/video038.mp4')
F=int(0.004*SR); ramp=np.linspace(0,1,F)[:,None]
parts=[]
for a,b in K:
    seg=src[int(round(a*SR)):int(round(b*SR))].copy()
    seg[:F]*=ramp; seg[-F:]*=ramp[::-1]; parts.append(seg)
voice=np.concatenate(parts); N=len(voice)
print('voice dur',N/SR, 'TOTAL',TOTAL)
def lufs(x):
    p='/tmp/claude-0/s/674384503424/scratchpad/m.f32'; x.astype(np.float32).tofile(p)
    r=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i',p,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    return float(r.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])
lv=lufs(voice); g=10**((-16-lv)/20); voice*=g; print('voice LUFS',lv,'gain',g)
# music bed
m=load('/home/user/work/music/lofi_fusion.mp3')
lm=lufs(m); m*=10**((-41-lm)/20)
xf=int(2*SR); bed=m.copy()
while len(bed)<N:
    a=np.linspace(1,0,xf)[:,None]
    bed=np.concatenate([bed[:-xf], bed[-xf:]*a+m[:xf]*(1-a), m[xf:]])
bed=bed[:N]
fi=int(1.0*SR); bed[:fi]*=np.linspace(0,1,fi)[:,None]
fo=int(3.0*SR); bed[-fo:]*=np.linspace(1,0,fo)[:,None]
mix=voice+bed
# sfx
cache={}
for t,f in spec.sfx:
    if f not in cache:
        s=load(f); pk=np.abs(s).max(); cache[f]=s*(10**(-17/20)/pk)
    s=cache[f]; i=int(out(t)*SR)
    j=min(N,i+len(s)); mix[i:j]+=s[:j-i]
# end card audio (logo sting) appended, + silence to make 10 s
endc=load('/home/user/yt---video-037/assets/logo/JxS_Logo_Card_End_6.5s.mp4')
le=lufs(endc[:int(2.4*SR)]); endc*=10**((-18-le)/20)
tail=np.zeros((int(10*SR),2),np.float32); tail[:len(endc)]=endc[:int(10*SR)]
full=np.concatenate([mix,tail]).astype(np.float32)
full.tofile('/home/user/work/build/mix.f32')
print('final dur',len(full)/SR,'peak',np.abs(full).max(),'LUFS',lufs(full))
