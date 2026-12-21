import sys; sys.path.insert(0,'/home/user/work/build')
from tl import *
A='/home/user/work/assets/'; P='/home/user/work/gfx/png/'
S='/home/user/yt---video-037/assets/sfx/'
POP,WH,DING,CLICK,KA=S+'Pop.mp3',S+'Whoosh 2.mp3',S+'Ding.mp3',S+'Click.mp3',S+'Ka ching.mp3'
F=find; E=fend
full=[]   # dict(start,end,layers=[(t,png)],extra=[(t,png)])
ov=[]     # (start,end,png,anim)
import os as _o
def FT(p):
    q=P+'fit_'+_o.path.basename(p)
    return q if _o.path.exists(q) else p
sfx=[]    # (t,file)
zoom=[]   # (start,end,factor)  src times
def FULL(start,end,layers,extra=(),s=WH):
    full.append(dict(start=start,end=end,layers=[(t,FT(p)) for t,p in layers],extra=[(t,FT(p)) for t,p in extra]))
    if s: sfx.append((start,s))
def OV(start,end,png,anim='slide',s=None,st=None):
    ov.append((start,end,png,anim))
    if s: sfx.append((st if st is not None else start,s))
def CARD(name,times,end,s=POP,title_first=False):
    off=0 if title_first else 1
    n=len(times)
    for k,t in enumerate(times):
        t2=times[k+1] if k+1<n else end
        anim='slide' if k==0 else ('out' if k==n-1 else 'none')
        ov.append((t,t2,f'{P}{name}_{k+off}.png',anim))
        if not(title_first and k==0): sfx.append((t,s))
# ---------- Section 1: hook ----------
OV(F('Number 1',7.86),E('next time?',11.0)+0.3,P+'f01.png',s=POP)
t=F('Number 2',12.32); FULL(t,E('bigger, cheaper.',18.5)+0.3,[(t,A+'02-citysq.png')])
t=F('Number 3',20.88); OV(t,E('right?',26.32)+0.1,P+'f03.png',s=POP)
zoom+= [(F('you probably have',3.9),F('Number 1',7.86),1.10),(F("So I've had",26.44),33.1,1.12),(41.3,F('but if you know',48.84),1.12)]
t=F('So in this video',50.72); CARD('c04',[t,t+0.7,t+1.4,t+2.1],E('concerns honestly',52.68)+0.6,title_first=True)
# ---------- Section 2 ----------
zoom+= [(58.70,F('and if you like city',62.36),1.15),(F('there is not too',64.5),F('You want something',71.0),1.10)]
t=F('District 8.',77.5); FULL(t,E('90% sold',93.6)+0.3,[(t,A+'06-developers.png')],[(F('Sky Holland day',90.0),P+'b06.png')])
t=F('So this project four',97.7); FULL(t,F('Official prices',126.4),[(t,A+'07-glance.png')])
t=F('my estimate is',128.0); OV(t,t+3.8,P+'f08.png',s=DING)
# ---------- Section 3 CTA ----------
t=F("I'll also prepare",149.3); FULL(t,E('quick zoom with your solar.',168.1)+0.4,[(t,A+'09-cover.png')],s=CLICK)
OV(t+0.5,E('quick zoom with your solar.',168.1)+0.4,P+'l09.png')
# ---------- Section 4: Objection 1 ----------
t=F("Now, let's address",170.66); OV(t,t+3.2,P+'f10.png',s=WH); zoom.append((t,F('First things first are',178.4),1.12))
t=F('In October,',204.18); FULL(t,E('1.21 million.',217.5)+0.3,[(t,A+'11-boonkeng.png')],s=None); sfx.append((F('1.6 million',206.0),KA))
t=F("So let's be conservative.",221.28); CARD('c12',[t,F('four room will',224.0),F('five room set',226.3)],E('quite fair.',230.9)+0.3,title_first=True)
t=F('same MRT,',248.0); OV(t-0.3,E('everything, right?',252.5)+0.2,P+'f13.png',s=POP,st=t-0.3)
t=F('Same as how iPhone',276.0); OV(t,t+3.6,P+'f14.png',s=POP)
t=F('It launched in May',305.0); FULL(t,E('profit already,',315.2)+0.3,[(t,A+'15-piccadilly.png')],[(F('on average.',308.6),P+'b15.png')])
t=F('So for a two bedroom,',322.0); FULL(t,E('million only.',333.5)+0.3,[(t,A+'16-matrix.png')])
t1=F('Now if you compare',335.18); t2=F('So if your harmonised',345.24); t3=F("Then there's a 4 year",353.24); t4=F('brings',375.0)
FULL(t1,F('Especially the higher floors',384.56),[(t1,P+'a17_1.png'),(t2,P+'a17_2.png'),(t3,P+'a17_3.png'),(t4,P+'a17_4.png')]); sfx.append((t4,DING))
t0=F('Number three,',403.44)
FULL(t0,F('Can you imagine,',466.0),[(t0,P+'a18_0.png'),(F('1338',407.0),P+'a18_1.png'),(F('Tanameira alone',414.0),P+'a18_2.png'),(F('like in the upper',447.5),P+'a18_3.png'),(F('City Finch is',455.8),P+'a18_4.png')])
t=F('you either buy cheap',486.0); OV(t,t+3.8,P+'f19.png',s=POP)
t=F('this is probably my top 3',527.5); OV(t,t+3.4,P+'f20.png',s=DING)
t=F('So from the 2027',544.0); FULL(t,F('So if you read up',557.0),[(t,A+'21-schools.png')],[(F('ACS Junior',552.0),P+'b21.png')])
t=F('So if you read up',557.0); CARD('c22',[t,F('half is for kids',563.5),F('another half',566.0),F('no more distance',569.0)],E('same method.',574.4)+0.3,title_first=True)
t=F('But take note, because',594.92); OV(t,E('pinch of salt.',613.5)+0.3,P+'l23.png','fade',s=CLICK)
# ---------- Section 5: subscribe ----------
t=F('please subscribe',633.0); t2=t+1.6; OV(t,t2,P+'s24_0.png','fade'); OV(t2,E('like this.',636.0)+0.6,P+'s24_1.png','none',s=CLICK,st=t2)
# ---------- Section 6: Objection 2 ----------
t=F('Now I personally',640.0); OV(t,t+3.4,P+'f25.png',s=WH); zoom.append((t,F('And a lot of my clients',647.1),1.12))
t=F('And the last two years',679.18); FULL(t,E('this year',688.2)+0.3,[(t,A+'26-citysq.png')],[(F('2000 PSF.',684.0),P+'b26.png')])
t=F('Look at the full plan',696.06); ty=F('You see the yellow',698.68)
FULL(t,E('you cannot use.',738.8)+0.3,[(t,A+'27-floorplan-plain.png'),(ty+0.4,A+'27-floorplan.png')]); sfx.append((ty+0.4,DING))
t=F('got its key corrector 2009',753.9); OV(t,t+3.8,P+'f28.png',s=POP)
t=F('At $2 million,',796.2); tr=F('into a new launch,',806.5)
FULL(t,E('amount of money anyways?',819.5)+0.3,[(t,P+'a29_1.png'),(tr,P+'a29_2.png')]); sfx.append((F('$2.6 to $2.7',812.5),KA))
t=F("It's like today you want",835.64); OV(t,t+3.6,P+'f30.png',s=POP)
t=F('So which one is better',862.3); CARD('c31',[t,F('your main goal?',865.5),F('holding period?',867.0),F('end goal you want',868.2)],E('want to achieve?',868.6)+1.2,title_first=True)
# ---------- Section 7: Objection 3 ----------
t=F('This far apart area,',893.66); OV(t,t+3.4,P+'f32.png',s=WH); zoom.append((t,F('Let\'s put it that way',898.32)+0.9,1.12))
t=F('please walk the ground',913.5); OV(t,t+4.2,P+'f33.png',s=DING)
t=F('like Currissey,',931.5); CARD('c34',[t,F('City Square, Studio',932.4),F('Studio residences,',933.0),F('Candice area,',933.8),F('Uptown Fair,',934.6)],E('similar concerns',936.5)+0.5)
# ---------- Section 8 ----------
zoom.append((F('Okay, so basically',972.26),F('So now what do I do',977.7),1.12))
t=F('So target preview',996.48); OV(t,t+3.8,P+'f35.png',s=POP)
t=F("Let's jump into",1046.9); OV(t,E('over zoom also.',1102.6)+0.3,P+'l36.png','fade',s=CLICK)
t=F('My name is Surya',1105.0); OV(t,E('next video.',1108.6)+0.2,P+'n37.png','slide')
