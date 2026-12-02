const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:1754}});
await p.goto('file://'+process.cwd()+'/layouts.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const id of ['A','B','C','D'])await (await p.$('#'+id)).screenshot({path:`layout-${id}.png`});await b.close();})();
