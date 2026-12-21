# v3 EDL: v1 retake cuts + new repeat/false-start cuts, tighter pause removal
import json, numpy as np
db=np.load('/home/user/work/db10ms.npy'); d=np.convolve(db,np.ones(3)/3,'same')
FPS=25
# (start,end,snap_window)  source seconds
CUTS=[
 (23.15,23.72,.06),            # "the the crowd" -> "the crowd"
 (29.65,33.10,.2),             # "...because I've worked with many clients in ..., everything"
 (38.95,45.88,.12),            # "If you want me to find out more x2, I don't want to get cancelled if" (repeat)
 (56.80,58.70,.2),             # false start "This video is for you."
 (67.66,80.95,.12),            # "like areas like ... Developers are UOL SingLand," (trailing + retake)
 (133.20,147.30,.2),           # CNY preview tangent (covered again in the recap)
 (194.00,196.02,.08),          # false start "let's look at the"
 (253.82,255.56,.08),          # "So these people, these HDB owners" -> "So these HDB owners"
 (331.84,331.98,.03),          # "is is"
 (309.95,312.35,.2),
 (360.92,363.28,.08),          # "And there's a long story for this."
 (435.10,436.60,.08),          # "I mean it's so obvious,"
 (441.02,445.55,.03),          # repeat: "but generally apple to apple Dorset is so much better than Tanamera"
 (535.40,540.40,.15),          # "But for primary school, basically, I'm sorry, short,"
 (549.75,551.30,.08),          # "If you know that you know that, basically,"
 (637.20,639.95,.15),          # "And okay, moving on to Objection Number 2" (shown as section card)
 (644.70,647.00,.08),          # fragment "and personally I know my team."
 (729.60,731.26,.08),          # repeat "you are paying about like"
 (679.22,679.95,.03),          # restart "And the last two, the last two years"
 (777.70,779.00,.12),          # "I'm not saying it's not good." (said again later)
 (833.95,835.55,.08),          # repeat "So it's just a very different product."
 (890.30,893.55,.12),          # "Now, objection number 3" (shown as section card)
 (947.16,954.50,.04),          # "I mean, look at my name, right. Yeah, I'm personally okay. So if after" (Section 7 rule + repeats)
 (1039.85,1043.90,.15),        # repeat "some of the buyers might not be ready yet..."
 (1084.25,1087.12,.15),        # false start "So if you feel like, so I'm this kind of agent now."
]
START,END=0.40,1109.30
def quiet_point(t,win):
    i0=int(round((t-win)*100)); i1=int(round((t+win)*100))+1
    seg=d[max(i0,0):i1]; return (max(i0,0)+int(np.argmin(seg)))/100
cuts=[(quiet_point(a,w),quiet_point(b,w)) for a,b,w in CUTS]
for (a,b,w),(qa,qb) in zip(CUTS,cuts): assert qb-qa>0.05,(a,b,qa,qb)
TH,MINL,PAD=-34,0.12,0.06
sil=d<TH; n=len(sil); i=0; sils=[]
while i<n:
    if sil[i]:
        j=i
        while j<n and sil[j]: j+=1
        if (j-i)/100>=MINL: sils.append((i/100+PAD,j/100-PAD))
        i=j
    else: i+=1
remove=sorted(cuts+sils+[(0,START),(END,1e9)])
merged=[]
for a,b in remove:
    if merged and a<=merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
    else: merged.append([a,b])
keep=[];t=0.0
for a,b in merged:
    if a>t: keep.append([t,a])
    t=max(t,b)
snap=lambda x: round(x*FPS)/FPS
K=[]
for a,b in keep:
    a,b=snap(a),snap(b)
    if b-a>=0.12:
        if K and a-K[-1][1]<0.081: K[-1][1]=b
        else: K.append([a,b])
tot=sum(b-a for a,b in K)
print(len(K),'segments',round(tot,2),'s',f'{int(tot//60)}:{tot%60:04.1f}','at 1.25x:',f'{int(tot/1.25//60)}:{tot/1.25%60:04.1f}')
json.dump(K,open('/home/user/work/build/edl2.json','w'))
