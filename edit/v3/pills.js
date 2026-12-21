const {chromium}=require('playwright');const fs=require('fs');const D='/home/user/work/v3/';
const css=`@font-face{font-family:P;font-weight:800;src:url(fonts/Poppins-800.ttf)}*{margin:0;padding:0}html,body{width:1920px;height:1080px;background:transparent;font-family:P}
.p{position:absolute;right:120px;top:110px;background:#0F203C;color:#C09A2B;font-weight:800;font-size:26px;letter-spacing:.16em;border-radius:40px;padding:12px 30px 12px 32px;box-shadow:0 8px 22px rgba(15,32,60,.28);border-left:6px solid #C09A2B}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
for(const n of ['01','02','03']){fs.writeFileSync(D+'_p.html',`<meta charset=utf-8><style>${css}</style><div class=p>OBJECTION ${n}</div>`);await p.goto('file://'+D+'_p.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+`png/pill${n}.png`,omitBackground:true});}
await b.close();})();
