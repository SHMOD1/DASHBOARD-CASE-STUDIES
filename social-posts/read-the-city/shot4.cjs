const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/urban.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
for(const id of ['A','B','C','D'])await (await p.$('#s'+id)).screenshot({path:`urban-${id}.png`});await b.close();})();
