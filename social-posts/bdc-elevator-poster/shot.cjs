const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:1754}});
await p.goto('file://'+process.cwd()+'/poster.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await (await p.$('#p')).screenshot({path:'out.png'});await b.close();})();
