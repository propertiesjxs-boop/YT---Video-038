import json, subprocess, numpy as np
K=json.load(open('/home/user/work/build/edl2.json'))
SR=48000
raw=subprocess.run(['ffmpeg','-v','error','-i','/home/user/work/src/video038.mp4','-map','0:a:0','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
src=np.frombuffer(raw,np.float32).reshape(-1,2)
F=int(0.004*SR); ramp=np.linspace(0,1,F)[:,None]; parts=[]
for a,b in K:
    s=src[int(round(a*SR)):int(round(b*SR))].copy(); s[:F]*=ramp; s[-F:]*=ramp[::-1]; parts.append(s)
np.concatenate(parts).astype(np.float32).tofile('/home/user/work/build/voice1x.f32')
# de-click (mouth clicks) + 1.25x tempo, pitch preserved
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','/home/user/work/build/voice1x.f32',
  '-af','adeclick=w=55:o=75:a=2:t=2,atempo=1.25','-f','f32le','/home/user/work/build/voice125.f32'],check=True)
sel='+'.join(f'between(t,{a:.3f},{b-0.001:.3f})' for a,b in K)
open('/home/user/work/build/sel2.txt','w').write(f"select='{sel}',setpts=N/(25*TB),setpts=PTS/1.25,fps=25")
subprocess.run(['ffmpeg','-v','error','-y','-i','/home/user/work/src/video038.mp4','-filter_script:v','/home/user/work/build/sel2.txt','-an',
  '-c:v','libx264','-crf','15','-preset','fast','-pix_fmt','yuv420p','/home/user/work/build/base125.mp4'],check=True)
print('done')
