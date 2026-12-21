// Render semua *.html di folder ini menjadi PNG transparan 1920x1080 di ./out
// Pakai: node render.js   (butuh playwright)
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
fs.mkdirSync('out',{recursive:true});
for(const f of fs.readdirSync('.').filter(f=>/^\d\d_.*\.html$/.test(f))){
 await p.goto('file://'+path.resolve(f));await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:'out/'+f.replace('.html','.png'),omitBackground:true});console.log('ok',f)}
await b.close()})();
