// Renders each hook text block (transparent PNG) + word boxes. Auto-fits big lines into column width W.
const {chromium}=require('playwright');const fs=require('fs');
const C=JSON.parse(fs.readFileSync('blocks.json'));
const css=`*{margin:0;padding:0;box-sizing:border-box}
@font-face{font-family:P;font-weight:400;src:url(fonts/Poppins-400.ttf)}
@font-face{font-family:P;font-weight:600;src:url(fonts/Poppins-600.ttf)}
@font-face{font-family:P;font-weight:700;src:url(fonts/Poppins-700.ttf)}
@font-face{font-family:P;font-weight:800;src:url(fonts/Poppins-800.ttf)}
html,body{width:1920px;height:1080px;background:transparent;font-family:P}
#b{position:absolute;left:${C.X0}px;top:${C.Y0}px;width:${C.W}px;color:#fff;text-shadow:0 2px 14px rgba(5,12,26,.45)}
.l{display:block;white-space:nowrap}
.ctx{font-weight:400;font-size:30px;line-height:1.25;margin-bottom:6px;opacity:.95}
.big{font-weight:800;font-size:76px;line-height:.98;letter-spacing:-.005em;text-transform:uppercase}
.big2{font-weight:800;font-size:48px;line-height:1.0;margin-bottom:12px}
.num{font-weight:800;font-size:184px;line-height:.86;color:#CE9F29}
.eye{font-weight:700;font-size:24px;letter-spacing:.16em;color:#CE9F29;margin:4px 0 10px}
.big+.eye{margin-top:16px}
g{color:#CE9F29}
.w{display:inline-block}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const out={};
for(const [name,lines] of Object.entries(C.blocks)){
 const html=lines.map(([c,t],i)=>{
   const words=t.replace(/<g>(.*?)<\/g>/g,(m,s)=>s.split(' ').map(x=>'\u0001'+x).join(' ')).split(' ');
   return `<span class="l ${c}" data-i="${i}">`+words.map(w=>w.startsWith('\u0001')?`<span class="w"><g>${w.slice(1)}</g></span>`:`<span class="w">${w}</span>`).join(' ')+'</span>'}).join('');
 fs.writeFileSync(`/home/user/work/hook/_${name}.html`,`<meta charset=utf-8><style>${css}</style><div id=b>${html}</div>`);await p.goto(`file:///home/user/work/hook/_${name}.html`);await p.evaluate(()=>document.fonts.ready);
 // auto-fit: shrink big lines of this block to a common size so the widest fits W
 await p.evaluate((W)=>{for(const cls of ['big','big2']){const ls=[...document.querySelectorAll('.l.'+cls)];if(!ls.length)continue;
   let fs=parseFloat(getComputedStyle(ls[0]).fontSize);while(Math.max(...ls.map(l=>l.scrollWidth))>W&&fs>30){fs-=1;ls.forEach(l=>l.style.fontSize=fs+'px')}}},C.W);
 await p.screenshot({path:`blk_${name}.png`,omitBackground:true});
 out[name]=await p.evaluate(()=>{const r=[];document.querySelectorAll('.l').forEach(l=>{const li=+l.dataset.i;
   l.querySelectorAll('.w').forEach(w=>{const b=w.getBoundingClientRect();r.push({line:li,cls:l.classList[1],text:w.textContent,x:b.left,y:b.top,w:b.width,h:b.height,fs:parseFloat(getComputedStyle(l).fontSize)})})});
   const bb=document.getElementById('b').getBoundingClientRect();return {words:r,box:[bb.left,bb.top,bb.right,bb.bottom]}});
}
fs.writeFileSync('blocks_layout.json',JSON.stringify(out,null,1));await b.close();console.log('ok')})();
