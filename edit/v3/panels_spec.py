# Split-layout key-point panels (graphics left, Surya right) + section cards.
# Each element: (kind, html, reveal_time_src or None=panel start)
import sys; sys.path.insert(0,'/home/user/work/v3')
from tl3 import F, E
G=lambda s: f'<em>{s}</em>'
P=[]   # dict(id,start,end,els)
def panel(pid,start,end,els): P.append(dict(id=pid,start=start,end=end,els=els))
SEC=[] # section cards (id,t,dur,label,headline)

panel('p01',F('This video is for you if',58.8),E('not too far off',67.5),[
 ('eyebrow','Who is it for?',None),('title',f'This video is for {G("you")} if you like…',None),
 ('item','Brand new',F('brand new',59.6)),('item','Near MRT',F('near MRT',60.3)),
 ('item','Near good primary schools',F('near Go Prime School',61.0)),('item','City fringe · not too near, not too far',F('if you like city fringe',63.3))])
panel('p02',F('Official prices not out yet',126.4),E('matrix later.',132.6),[
 ('eyebrow',"My estimate · not official",None),('stat','$2,600 – $3,100',None),('sub','PSF · average about <b>$2,800 PSF</b>',F('average about',130.0)),
 ('note',"Surya's estimate. Official prices are not out yet.",None)])
SEC.append(('s1',F("Now let's address",170.8),'OBJECTION 1',f'Who will {G("buy")} from you?'))
panel('p03',F('First things first',178.4),E('in terms of pricing.',189.1),[
 ('eyebrow','Disclaimer',None),('title',f'One of my {G("top 3")} new launches of 2027',None),
 ('sub',"So yes, I'm biased. Here's why, in terms of pricing.",F("so I'm very biased",184.6))])
panel('p04',F('Number one in terms of exit',192.6),E('CT View at Moon King.',203.5),[
 ('eyebrow','Reason 1 · Exit',None),('title',f"Who's around {G('Dorset Gardens')}?",None),
 ('item','Boon Keng MRT · one stop away',F("there's Moon King",199.2)),('item','City View @ Boon Keng (HDB)',F("And there's this HDB",200.5))])
panel('p05',F("So let's be conservative.",221.3),E('quite fair.',231.7),[
 ('eyebrow','Record prices, discounted',None),('title',f'Be {G("conservative")}',None),
 ('item',f'4-room: {G("~$1M")}',F("Let's assume that",222.9)),('item',f'5-room: {G("~$1.3M")}',F('and 5',226.0,4)),
 ('note','About $200K–$300K below the record prices',F('So we give',228.5))])
panel('p06',F('they want to stay nearby',241.0),E('same friends, everything.',252.7),[
 ('eyebrow','HDB upgraders',None),('title',f'They want to {G("stay nearby")}',None),
 ('item','Same MRT',F('same MRT',246.0)),('item','Same primary school',F('same primary',247.0)),('item','Same friends, same familiarity',F('same familiarity',251.2))])
panel('p07',F("Number two, let's compare",267.1),E('Common sense,',291.9),[
 ('eyebrow','Reason 2 · Compare resale',None),('title',f'Resale is {G("always")} cheaper',None),
 ('item','iPhone 14 < iPhone 18. That\'s normal.',F('Same as how iPhone',276.0)),('item',f'The question: {G("how much")} cheaper?',F('The question is',282.5))])
panel('p08',F('you either buy cheap',486.0),E('quite rare',496.3),[
 ('eyebrow','My rule',None),('title',f'Buy {G("cheap")} or buy {G("rare")}',None),
 ('item','Cheap: as illogical as it sounds',F('as weird as',489.1)),('item','Rare: hard to find another like it',F("Then it's also quite rare",494.8))])
panel('p09',F('For example, you find me',497.0),E('quite rarely.',516.9),[
 ('eyebrow','How rare?',None),('title',f'Find me another project {G("like this")}',None),
 ('item','Near MRT · city fringe',F('near MRT,',499.0)),('item','Near top schools, amenities, mall',F('near top school',500.5)),
 ('item','Exit: HDB + condo upgraders',F('in terms of exit potential',505.2)),('note','Maybe only Thomson Reserve',F('Probably only',514.6))])
panel('p10',F('So take note',521.0),E('new launch in 2027.',529.8),[
 ('eyebrow','If it sticks to my price matrix',None),('title',f'My {G("top 3")} new launch of 2027',None)])
panel('p11',F('So if you read up',557.4),E('same method,',574.9),[
 ('eyebrow','P1 registration 2027 · MOE',None),('title',f'New {G("Phase 2C")} rule',None),
 ('item','More slots, split in half',F('more slots',561.5)),('item',f'Half: kids {G("within 2km")}',F('half is for kids',564.8)),
 ('item',f'Half: kids {G("beyond 2km")}',F('another half',566.5)),('item','No more distance priority',F('So now there\'s no more',568.6))])
panel('p12',F('And Dorset Gardens are essentially',576.0),E('four top schools here.',594.0),[
 ('eyebrow','Schools near Dorset Gardens',None),('title',f'{G("4")} top schools around',None),
 ('item',f'Within 2km: {G("ACS (Junior)")}, {G("St. Margaret\'s")}',F('So we did 2KM',581.1)),('item',f'Within 1km: {G("Hong Wen")}, {G("SJI")}',F('So within 1KM',591.1)),
 ('note','About 1.3–1.5 km to ACS (Junior) and St. Margaret\'s',F('So we did 2KM',581.1))])
panel('p13',F('But take note, because',594.9),E('pinch of salt.',613.5),[
 ('eyebrow','Take note',None),('title',f'Mostly for kids starting {G("P1 in 2029")} or later',None),
 ('note','Still a ballot. Not a guaranteed place. Not confirmed.',F('So it\'s all not confirmed',611.2,5))])
SEC.append(('s2',F('Now I personally',640.06),'OBJECTION 2',f'Why not {G("City Square")} Residences?'))
panel('p14',659.8,E('very fair.',673.6),[
 ('eyebrow','City Square Residences',None),('title',f'A {G("fair")} alternative',None),
 ('item','Freehold, next to MRT',659.8),('item','Near school',F('near school',662.5)),
 ('item','Bigger units, cheaper PSF',F('bigger',663.8)),('item','Quite well maintained',F('well maintained',667.3))])
panel('p15',F('So from a different perspective',746.0),E('20 years older already.',760.3),[
 ('eyebrow','Resale vs new launch',None),('title',f'Two very {G("different")} products',None),
 ('item','City Square: TOP 2009',F('City Square got its',753.8)),('item',f'By ~2030: {G("~20 years old")}',F('but at the time',757.1))])
panel('p16',F('But the thing, have you planned',768.8),E('for chibet room.',783.3),[
 ('eyebrow','Hidden cost of resale',None),('title',f'Have you planned for {G("renovation")}?',None),
 ('item','Kitchen, toilets, flooring',F('kitchen',774.0,4)),('item',f'{G("$150K–$200K")} for a 3-bedroom',F('They spent about',780.0)),
 ('note','What my clients spent at City Square',F('They spent about',780.0))])
panel('p17',F("It's like today you want",835.6),E('are you sure you want that?',842.0),[
 ('eyebrow','Different products',None),('title',f'iPhone {G("vs")} Nokia',None),
 ('item','Nokia is cheaper…',F('You want Nokia',840.4)),('item',f'…but is that {G("what you want")}?',F('but are you sure',841.0,4))])
panel('p18',F('Older buildings generally',846.8),E('not so straightforward',861.1),[
 ('eyebrow','Older buildings',None),('title',f'Need {G("more repairs")}',None),
 ('item','Lifts, pipes, pool…',F('The leaf',849.0,4)),('item','Freehold ≠ no ageing',F('But freehold will not stop',853.2))])
panel('p19',F('So which one is better',862.3),E('want to achieve?',869.3),[
 ('eyebrow','City Square vs Dorset Gardens',None),('title',f'Which is {G("better")} for you?',None),
 ('item','Your main goal',F('your main goal',865.5)),('item','Your holding period',F('holding period',867.0)),('item','Your end goal',F('end goal',868.2))])
panel('p20',F('If for example, just to simplify',870.2),E('very different product',886.5),[
 ('eyebrow','To simplify',None),('title',f'Pick by your {G("situation")}',None),
 ('item',f'Move in now, OK to renovate → {G("City Square")}',F('if you have to move in now',871.5,4)),
 ('item',f'Brand new, progressive payment, can wait → {G("Dorset Gardens")}',F('But if you want to move back',876.5,4))])
SEC.append(('s3',F('This is the Farabak area',893.5),'OBJECTION 3',f'{G("Farrer Park")}'))
panel('p21',F('before you come to an early',910.3),E('see, explore,',921.1),[
 ('eyebrow','My advice',None),('title',f'Walk the {G("ground")} first',None),
 ('item','City Square Mall',F('Go to City Square Mall',915.8)),('item','Farrer Park MRT',F('go to Fair Park MRT',917.5)),('item','Walk around, explore',F('walk around',919.0))])
panel('p22',F('Because personally, right',926.3),E('Upland Fair,',935.6),[
 ('eyebrow','Areas I know well',None),('title',f'Our clients in {G("Farrer Park")}',None),
 ('item','Kerrisdale',F('like Chorizo',931.5)),('item','City Square Residences',F('City Square, Sergio',932.5)),
 ('item','Sturdee Residences',F('Sergio Hensa',933.0)),('item','Kentish area · Uptown @ Farrer',F('Candice area',934.0))])
panel('p23',F('Decide based on what you see',961.2),E('in general to be honest with you.',970.8),[
 ('eyebrow','Bottom line',None),('quote',f'Decide based on {G("what you see")}, not just what other people say.',None)])
panel('p24',F('in the whole video I covered',972.5),E('last one right.',977.5),[
 ('eyebrow','Recap',None),('title',f'{G("3")} objections',None),
 ('item','01 · Pricing & exit',F('the cost of our pricing',974.0,4)),('item','02 · City Square Residences',F('city square and also',975.8,4)),('item','03 · Farrer Park',F('last one',976.9,4))])
panel('p25',F('So target preview is',996.3),E('as of now, it\'s 20th February.',1005.1),[
 ('eyebrow','Target preview · TBC',None),('stat','20 Feb 2027',None),('note','Around Chinese New Year. Subject to developer.',F('which is around',998.5))])
panel('p26',F('coming up in the first two months',1015.5),E('very ready yet right',1042.0),[
 ('eyebrow','Launching early in 2027',None),('title',f'Some buyers may {G("not be ready")}',None),
 ('item','Market usually picks up after CNY',F('because usually the market',1032.0)),('item','This launch comes very early',F('but this time',1038.4))])
panel('p27',F('my suggestion is this',1044.1),E('what makes sense for you.',1068.0),[
 ('eyebrow','My suggestion',None),('title',f'A {G("30–45 min")} Zoom with me or my team',None),
 ('item','Your budget, goals, timeline',F('your budget',1050.5,5)),('item',"What you're OK with, and what you're not",F("what you're okay",1054.0,5)),
 ('item','New launch, upcoming & resale options',F('but all the options',1058.0,5))])
