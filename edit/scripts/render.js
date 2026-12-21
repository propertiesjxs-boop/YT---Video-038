const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const H='/home/user/work/gfx/html',P='/home/user/work/gfx/png';
for(const n of JSON.parse(fs.readFileSync(H+'/list.json'))){await p.goto('file://'+H+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:P+'/'+n+'.png',omitBackground:n!=='cmask'});}
await b.close();console.log('done')})();
