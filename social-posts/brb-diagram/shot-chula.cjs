const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
for(const [q,w,h,name] of [['',1100,1000,'Chula-park-actors'],['?bg',1920,1080,'Chula-park-actors-background']]){
 const p=await b.newPage({viewport:{width:w,height:h}});
 await p.goto('file://'+process.cwd()+'/chula.html'+q);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 await (await p.$('#d')).screenshot({path:name+'.png',omitBackground:true});
 const svg=await p.evaluate(()=>document.getElementById('d').outerHTML.replace('font-family="Fira"','font-family="Fira Sans Condensed, Fira Sans, sans-serif"'));
 fs.writeFileSync(name+'.svg','<?xml version="1.0" encoding="UTF-8"?>\n'+svg);await p.close();}
await b.close();})();
