const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/layers.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await (await p.$('#s1')).screenshot({path:'l.png'});await b.close();})();
