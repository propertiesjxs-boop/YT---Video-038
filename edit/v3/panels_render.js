const {chromium}=require('playwright');const fs=require('fs');
const D='/home/user/work/v3/'; const O=D+'png/'; fs.mkdirSync(O,{recursive:true});
const J=JSON.parse(fs.readFileSync(D+'panels.json'));
const css=`
@font-face{font-family:P;font-weight:400;src:url(fonts/Poppins-400.ttf)}@font-face{font-family:P;font-weight:600;src:url(fonts/Poppins-600.ttf)}
@font-face{font-family:P;font-weight:700;src:url(fonts/Poppins-700.ttf)}@font-face{font-family:P;font-weight:800;src:url(fonts/Poppins-800.ttf)}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;background:transparent;font-family:P;color:#1B263A;overflow:hidden}
em{font-style:normal;color:#C09A2B}
.bg{position:absolute;left:0;top:0;width:790px;height:1080px;background:linear-gradient(135deg,#F7F8FA,#ECF0F3)}
.bg:after{content:'';position:absolute;right:0;top:0;width:6px;height:1080px;background:#C09A2B}
.lines{position:absolute;left:530px;top:0;width:250px;height:210px}
.col{position:absolute;left:100px;top:130px;width:590px;height:780px;display:flex;flex-direction:column;justify-content:center}
.eyebrow{font-weight:700;font-size:24px;letter-spacing:.14em;text-transform:uppercase;color:#C09A2B;margin-bottom:14px}
.title{font-weight:700;font-size:58px;line-height:1.12;margin-bottom:30px}
.sub{font-weight:400;font-size:32px;line-height:1.35;color:#3b4658;margin:6px 0 20px}.sub b{font-weight:700;color:#1B263A}
.stat{font-weight:800;font-size:104px;line-height:1.05;color:#C09A2B;letter-spacing:-.01em;margin:4px 0 12px}
.item{background:#fff;border-radius:16px;box-shadow:0 6px 20px rgba(15,32,60,.10);padding:20px 26px;margin:0 0 16px;display:flex;gap:20px;align-items:center;font-weight:600;font-size:32px;line-height:1.25}
.item .n{flex:none;width:44px;height:44px;border-radius:50%;background:#1B263A;color:#fff;font-size:22px;font-weight:700;display:flex;align-items:center;justify-content:center}
.note{font-weight:400;font-size:24px;line-height:1.4;color:#5a6577;margin-top:12px;border-left:4px solid #C09A2B;padding-left:16px}
.quote{font-weight:700;font-size:56px;line-height:1.2}.quote:before{content:'“';display:block;font-size:120px;line-height:.7;color:#C09A2B}
/* section card */
.sc{position:absolute;left:0;top:0;width:1920px;height:1080px;background:linear-gradient(135deg,#F7F8FA,#ECF0F3)}
.sc .lines2{position:absolute;left:1620px;top:0;width:300px;height:250px}
.pill{position:absolute;left:0;width:1920px;top:400px;text-align:center}
.pill span{display:inline-block;background:#111;color:#C09A2B;font-weight:800;font-size:32px;letter-spacing:.14em;border-radius:40px;padding:12px 40px}
.hl{position:absolute;left:160px;width:1600px;top:478px;text-align:center;font-size:88px;font-weight:800;letter-spacing:-.02em;color:#111;line-height:1.1}`;
const LINES=`<svg class="lines" viewBox="0 0 280 240"><g stroke="#C09A2B" fill="none"><line x1="150" y1="0" x2="30" y2="160" stroke-width="2" opacity=".5"/><line x1="215" y1="0" x2="95" y2="170" stroke-width="2" opacity=".6"/><line x1="280" y1="0" x2="160" y2="170" stroke-width="3"/></g></svg>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const shot=async(html,path)=>{fs.writeFileSync(D+'_t.html',`<meta charset=utf-8><style>${css}</style>${html}`);await p.goto('file://'+D+'_t.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path,omitBackground:true});};
await shot(`<div class=bg>${LINES}</div>`,O+'panel_bg.png');
const L={};
for(const P of J.panels){
  let n=0;
  const els=P.els.map(([k,h],i)=>{ if(k==='item'){n++; return `<div class="${k}" data-i=${i}><span class=n>${n}</span><span>${h}</span></div>`;} return `<div class="${k}" data-i=${i}>${h}</div>`});
  // drop numbering for single-concept panels where text already carries a number
  const html=`<div class=col>${els.join('')}</div>`;
  fs.writeFileSync(D+'_t.html',`<meta charset=utf-8><style>${css}</style>${html}`);await p.goto('file://'+D+'_t.html');await p.evaluate(()=>document.fonts.ready);
  const boxes=await p.evaluate(()=>[...document.querySelectorAll('[data-i]')].map(e=>{const r=e.getBoundingClientRect();return [r.left,r.top,r.right,r.bottom]}));
  for(let i=0;i<P.els.length;i++){
    await p.evaluate(i=>document.querySelectorAll('[data-i]').forEach((e,j)=>e.style.visibility=(j==i?'visible':'hidden')),i);
    await p.screenshot({path:O+`${P.id}_${i}.png`,omitBackground:true});
  }
  L[P.id]=boxes;
}
for(const [id,label,hl] of J.sec){
  await shot(`<div class=sc><svg class="lines2" viewBox="0 0 280 240"><g stroke="#C09A2B" fill="none"><line x1="150" y1="0" x2="30" y2="160" stroke-width="2" opacity=".5"/><line x1="215" y1="0" x2="95" y2="170" stroke-width="2" opacity=".6"/><line x1="280" y1="0" x2="160" y2="170" stroke-width="3"/></g></svg></div>`,O+`${id}_bg.png`);
  await shot(`<div class=pill><span>${label}</span></div>`,O+`${id}_pill.png`);
  await shot(`<div class=hl>${hl}</div>`,O+`${id}_hl.png`);
}
fs.writeFileSync(D+'panels_layout.json',JSON.stringify(L));await b.close();console.log('ok')})();
