import json, numpy as np
db=np.load('/home/user/work/db10ms.npy'); d=np.convolve(db,np.ones(3)/3,'same')
FPS=25
CUTS=[(29.65,33.10),(37.30,41.30),(56.80,58.70),(78.70,80.95),(133.20,147.30),(309.95,312.35),
(360.90,363.15),(435.90,436.78),(441.00,445.90),(535.50,540.40),(549.65,551.10),(637.20,639.95),
(777.70,779.00),(890.40,893.60),(1039.85,1043.90),(1084.25,1087.12)]
START,END=0.40,1109.30
def quiet_point(t,win=0.25):
    i0=int((t-win)*100); i1=int((t+win)*100)
    seg=d[max(i0,0):i1]; return (max(i0,0)+int(np.argmin(seg)))/100
cuts=[(quiet_point(a),quiet_point(b)) for a,b in CUTS]
# silences
TH,MINL,PAD=-34,0.15,0.07
sil=d<TH; n=len(sil); i=0; sils=[]
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        if (j-i)/100>=MINL: sils.append((i/100+PAD,j/100-PAD))
        i=j
    else: i+=1
remove=sorted(cuts+sils+[(0,START),(END,1e9)])
# merge
keep=[];t=0.0
merged=[]
for a,b in remove:
    if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
    else: merged.append([a,b])
for a,b in merged:
    if a>t: keep.append([t,a])
    t=max(t,b)
# snap to frames, drop tiny
snap=lambda x: round(x*FPS)/FPS
K=[]
for a,b in keep:
    a,b=snap(a),snap(b)
    if b-a>=0.16:
        if K and a-K[-1][1]<0.081: K[-1][1]=b
        else: K.append([a,b])
tot=sum(b-a for a,b in K)
print(len(K),'segments',round(tot,2),'s',f'{int(tot//60)}:{tot%60:04.1f}')
json.dump(K,open('/home/user/work/build/edl.json','w'))
