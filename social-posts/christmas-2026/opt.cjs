const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/options.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(let i=0;i<4;i++)await (await p.$('#o'+i)).screenshot({path:`o${i}.png`});await b.close();})();
