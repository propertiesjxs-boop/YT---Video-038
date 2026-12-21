import json, os, subprocess
H='/home/user/work/gfx/html'; P='/home/user/work/gfx/png'
items={}
HEAD='<!doctype html><meta charset=utf-8><link rel=stylesheet href=tokens.css><style>{css}</style>'
def add(name,css,body): items[name]=HEAD.format(css=css)+body
G=lambda s:f'<span class="gold">{s}</span>'
# ---------- floating punch text (top, gradient) ----------
PCSS=""".g{left:0;top:0;width:1920px;height:430px;background:linear-gradient(rgba(10,18,34,.62),rgba(10,18,34,0))}
.e{left:0;top:40px;width:1920px;text-align:center;font-size:34px;font-weight:700;letter-spacing:.16em;color:var(--gold)}
.b{left:110px;width:1700px;text-align:center;font-weight:800;color:#fff;line-height:1.04}
.s{left:0;width:1920px;text-align:center;font-size:28px;font-weight:400;color:#fff;opacity:.92}"""
def punch(name,big,eyebrow=None,small=None,size=104):
    top=88 if eyebrow else 58
    body='<div class="abs g"></div>'
    if eyebrow: body+=f'<div class="abs e shadowtxt">{eyebrow}</div>'
    body+=f'<div class="abs b shadowtxt" style="top:{top}px;font-size:{size}px">{big}</div>'
    if small: body+=f'<div class="abs s shadowtxt" style="top:{top+size*1.1+8}px">{small}</div>'
    add(name,PCSS,body)
punch('f01',f'WHO WILL {G("BUY")} FROM ME?')
punch('f03',f'IF YOU KNOW, {G("YOU KNOW")}')
punch('f08',f'EST. {G("$2,600 – $3,100")} PSF',small="Surya's estimate · official prices not out yet")
punch('f10',f'WHO WILL {G("BUY")} FROM YOU?',eyebrow='OBJECTION 1')
punch('f13',f'SAME {G("MRT")} · SAME {G("SCHOOL")} · SAME {G("FRIENDS")}',size=78)
punch('f14',f'iPHONE 14 {G("vs")} iPHONE 18')
punch('f19',f'BUY {G("CHEAP")} OR BUY {G("RARE")}')
punch('f20',f'{G("TOP 3")} NEW LAUNCH 2027?')
punch('f25',f'WHY NOT {G("CITY SQUARE RESIDENCES")}?',eyebrow='OBJECTION 2',size=84)
punch('f28',f'TOP 2009 · {G("~20 YEARS OLD")} BY 2030',size=88)
punch('f30',f'iPHONE {G("vs")} NOKIA')
punch('f32',f'IF YOU KNOW, {G("YOU KNOW")}',eyebrow='OBJECTION 3')
punch('f33',f'WALK THE {G("GROUND")} FIRST')
punch('f35',f'PREVIEW: {G("20 FEB 2027")} (TBC)',size=96,small='Target date · subject to developer')
# ---------- white side card, line-by-line builds ----------
CCSS=""".k{left:1225px;top:170px;width:640px;border-top:7px solid var(--gold);padding:30px 36px 26px}
.k h3{font-size:40px;font-weight:700;margin:4px 0 12px;line-height:1.1}
.k li{list-style:none;font-size:31px;font-weight:600;margin:12px 0;display:flex;gap:16px;align-items:center;line-height:1.2}
.n{width:40px;height:40px;border-radius:50%;background:var(--navy);color:#fff;font-size:22px;font-weight:700;display:flex;align-items:center;justify-content:center;flex:none}
.hid{visibility:hidden}.li b{font-weight:800}.li .gold{font-weight:800}"""
def card(name,eyebrow,title,lines,numbered=True):
    for k in range(len(lines)+1):
        lis=''.join(f'<li class="{"" if i<k else "hid"}"><span class="n">{i+1 if numbered else "•"}</span><span>{l}</span></li>' for i,l in enumerate(lines))
        add(f'{name}_{k}',CCSS,f'<div class="abs card k"><div class="eyebrow">{eyebrow}</div><h3>{title}</h3><ul>{lis}</ul></div>')
card('c04','In this video',f'3 {G("OBJECTIONS")}',['Who will buy from you?','Why not City Square Residences?','If you know, you know'])
card('c12','Record prices, discounted',f'BE {G("CONSERVATIVE")}',[f'4-room: {G("~$1M")}',f'5-room: {G("~$1.3M")}'])
card('c22','P1 registration · MOE',f'NEW {G("PHASE 2C")} RULE (2027)',[f'Half: {G("within 2km")}',f'Half: {G("beyond 2km")}','No distance priority inside each half'])
card('c31','City Square vs Dorset Gardens',f"IT'S NOT {G('WHICH IS BETTER')}",['Your goal','Your holding period','Your end goal'])
card('c34','Walk the ground',f'OUR CLIENTS IN {G("FARRER PARK")}',['Kerrisdale','City Square Residences','Sturdee Residences','Kentish area','Uptown @ Farrer'],numbered=False)
# ---------- lower thirds ----------
LCSS=""".p{left:460px;top:836px;width:1000px;background:var(--navy);color:#fff;border-radius:14px;padding:16px 28px;text-align:center;box-shadow:0 8px 24px rgba(0,0,0,.3);border-top:5px solid var(--gold)}
.p b{font-size:34px;font-weight:700;display:block;line-height:1.25}.p small{font-size:22px;color:#cfd6e0}"""
add('l23',LCSS,'<div class="abs p"><b>Mostly for kids starting <span class="gold">P1 in 2029</span> or later</b><small>Still a ballot · not a guaranteed place</small></div>')
add('l36',LCSS,'<div class="abs p"><b>FREE <span class="gold">30–45 MIN</span> ZOOM</b><small>Pinned comment · WhatsApp Surya</small></div>')
# ebook lower third, right column under the circle
add('l09',LCSS.replace('left:460px;top:836px;width:1000px','left:1300px;top:880px;width:600px'),'<div class="abs p"><b>FREE <span class="gold">E-BOOK</span></b><small>Pinned comment · WhatsApp Surya</small></div>')
# ---------- subscribe ----------
SCSS=""".sb{top:860px;height:84px;border-radius:42px;display:flex;align-items:center;justify-content:center;gap:16px;font-weight:700;font-size:34px;letter-spacing:.04em;box-shadow:0 8px 24px rgba(0,0,0,.3);color:#fff}
.bell{width:34px;height:34px}"""
bell='<svg class="bell" viewBox="0 0 24 24" fill="currentColor"><path d="M12 22a2.5 2.5 0 0 0 2.45-2h-4.9A2.5 2.5 0 0 0 12 22zm7-6V11a7 7 0 0 0-5.5-6.84V3a1.5 1.5 0 0 0-3 0v1.16A7 7 0 0 0 5 11v5l-2 2v1h18v-1z"/></svg>'
add('s24_0',SCSS,f'<div class="abs sb" style="left:735px;width:450px;background:#E02B2B">{bell}SUBSCRIBE</div>')
add('s24_1',SCSS,f'<div class="abs sb" style="left:735px;width:450px;background:#6B7280">{bell}SUBSCRIBED</div>')
# ---------- name tag ----------
add('n37','.tag{left:60px;top:60px;background:var(--navy);color:#fff;font-weight:700;font-size:30px;letter-spacing:.08em;border-radius:10px;padding:12px 26px;border-left:6px solid var(--gold)}','<div class="abs tag">SURYA · <span class="gold">JxS REALTY</span></div>')
# ---------- circle ring + mask ----------
add('ring','.c{left:1300px;top:255px;width:600px;height:600px;border-radius:50%;border:9px solid #fff;box-shadow:0 12px 34px rgba(15,32,60,.28)}','<div class="abs c"></div>')
add('cmask','html,body{background:#000}.m{left:0;top:0;width:600px;height:600px;border-radius:50%;background:#fff}','<div class="abs m"></div>')
for n,h in items.items(): open(f'{H}/{n}.html','w').write(h)
json.dump(list(items),open(f'{H}/list.json','w'))
