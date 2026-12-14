const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/carousel14.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);
for(let i=1;i<=14;i++)await (await p.$('#s'+i)).screenshot({path:`c-${String(i).padStart(2,'0')}.png`});await b.close();})();
