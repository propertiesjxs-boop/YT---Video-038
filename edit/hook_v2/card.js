const {chromium}=require('playwright');const fs=require('fs');
const css=`*{margin:0;padding:0;box-sizing:border-box}
@font-face{font-family:P;font-weight:400;src:url(fonts/Poppins-400.ttf)}@font-face{font-family:P;font-weight:600;src:url(fonts/Poppins-600.ttf)}
@font-face{font-family:P;font-weight:700;src:url(fonts/Poppins-700.ttf)}@font-face{font-family:P;font-weight:800;src:url(fonts/Poppins-800.ttf)}
html,body{width:1920px;height:1080px;background:transparent;font-family:P;color:#1B263A}
.k{position:absolute;left:1460px;top:80px;width:364px;background:#fff;border-radius:16px;box-shadow:0 10px 30px rgba(15,32,60,.22);border-top:6px solid #C09A2B;padding:24px 26px 18px}
.e{font-weight:700;font-size:19px;letter-spacing:.18em;color:#C09A2B}
h3{font-weight:800;font-size:38px;line-height:1.05;margin:6px 0 10px}h3 g{color:#C09A2B}
.r{display:flex;gap:14px;align-items:flex-start;padding:10px 0;border-top:1px solid #E6E9EE}
.n{font-weight:800;font-size:22px;color:#C09A2B;min-width:30px;line-height:1.45}
.t{font-weight:600;font-size:23px;line-height:1.3}
/* titles: Asset 02 slide title */
.st{position:absolute;left:118px;top:138px;color:#1B263A}
.st .e2{font-weight:700;font-size:22px;letter-spacing:.18em;color:#C09A2B;margin-bottom:8px}
.st .t2{font-weight:700;font-size:54px;line-height:1.1}.st .t2 g{color:#C09A2B}.w{display:inline-block}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const H='/home/user/work/hook/';
fs.writeFileSync(H+'_card.html',`<meta charset=utf-8><style>${css}</style><div class=k><div class=e>IN THIS VIDEO</div><h3><g>3</g> OBJECTIONS</h3>
<div class=r><span class=n>01</span><span class=t>Who will buy from me?</span></div>
<div class=r><span class=n>02</span><span class=t>Why not City Square Residences?</span></div>
<div class=r><span class=n>03</span><span class=t>If you know, you know</span></div></div>`);
await p.goto('file://'+H+'_card.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:H+'card.png',omitBackground:true});
const L={card:await p.evaluate(()=>{const k=document.querySelector('.k').getBoundingClientRect();
 return {card:[k.left,k.top,k.right,k.bottom],rows:[...document.querySelectorAll('.r')].map(r=>{const b=r.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]})}})};
fs.writeFileSync(H+'_title.html',`<meta charset=utf-8><style>${css}</style><div class=st><div class=e2>OBJECTION 02</div><div class=t2>${'Why not <g>City</g> <g>Square</g> Residences?'.split(' ').map(w=>'<span class=w>'+w+'</span>').join(' ')}</div></div>`);
await p.goto('file://'+H+'_title.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:H+'title02.png',omitBackground:true});
L.title=await p.evaluate(()=>({eye:(b=>[b.left,b.top,b.right,b.bottom])(document.querySelector('.e2').getBoundingClientRect()),words:[...document.querySelectorAll('.w')].map(w=>{const b=w.getBoundingClientRect();return [b.left,b.top,b.right,b.bottom]})}));
fs.writeFileSync(H+'card_layout.json',JSON.stringify(L));await b.close();console.log(JSON.stringify(L))})();
