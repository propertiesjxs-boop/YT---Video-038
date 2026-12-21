from PIL import Image, ImageDraw
import numpy as np
A='/home/user/work/assets'; P='/home/user/work/gfx/png'
def white(img,boxes,color=(255,255,255)):
    im=img.copy(); d=ImageDraw.Draw(im)
    for b in boxes: d.rectangle(b,fill=color)
    return im
im=Image.open(f'{A}/17-harmonise.png').convert('RGB')
rows=[(120,285,1370,375),(120,415,1370,505),(120,545,1370,635),(120,660,1370,770)]
for k in range(1,5): white(im,rows[k:]).save(f'{P}/a17_{k}.png')
im=Image.open(f'{A}/18-landchart.png').convert('RGB')
R={'bedok':(110,295,1400,405),'dorset':(110,440,1400,550),'nuc':(110,586,1400,696),'lor':(110,730,1400,842)}
order=['dorset','bedok','nuc','lor']
for k in range(0,5): white(im,[R[o] for o in order[k:]]).save(f'{P}/a18_{k}.png')
im=Image.open(f'{A}/29-downpayment.png').convert('RGB')
a=np.array(im); col=a[:,1650:1651,:]  # clean background column
b=a.copy(); b[120:930,760:1440,:]=np.repeat(col[120:930],680,axis=1)
Image.fromarray(b).save(f'{P}/a29_1.png'); im.save(f'{P}/a29_2.png')
def boxes(name,bxs):
    o=Image.new('RGBA',(1920,1080),(0,0,0,0)); d=ImageDraw.Draw(o)
    for x0,y0,x1,y1 in bxs: d.rounded_rectangle((x0,y0,x1,y1),radius=12,outline=(217,59,59,255),width=6)
    o.save(f'{P}/{name}.png')
boxes('b06',[(455,645,575,730),(655,645,825,730)])
boxes('b15',[(655,595,850,680)])
boxes('b26',[(655,610,850,692)])
boxes('b21',[(462,426,762,566),(762,426,1060,566)])
# ---- fit wide assets clear of the face-cam circle (scale .87, anchor x=40, centered y)
import os
S=0.87; X0,Y0=40,round((1080-1080*S)/2)
def fit(src,dst,rgba=False):
    im=Image.open(src).convert('RGBA' if rgba else 'RGB')
    sm=im.resize((round(1920*S),round(1080*S)),Image.LANCZOS)
    c=Image.new('RGBA' if rgba else 'RGB',(1920,1080),(0,0,0,0) if rgba else (244,245,247))
    c.paste(sm,(X0,Y0),sm if rgba else None); c.save(dst)
W=['02-citysq','11-boonkeng','15-piccadilly','16-matrix','26-citysq','27-floorplan','27-floorplan-plain']
for f in W: fit(f'{A}/{f}.png',f'{P}/fit_{f}.png')
for f in os.listdir(P):
    if f[:4] in('a17_','a18_','a29_'): fit(f'{P}/{f}',f'{P}/fit_{f}')
for f in ('b15','b26'): fit(f'{P}/{f}.png',f'{P}/fit_{f}.png',rgba=True)
