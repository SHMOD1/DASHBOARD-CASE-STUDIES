const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1240,height:1754}});
await p.goto('file://'+process.cwd()+'/poster-minimal.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await (await p.$('#poster')).screenshot({path:'Resilient-Bengaluru-intro-poster.png'});
await p.pdf({path:'Resilient-Bengaluru-intro-poster.pdf',width:'1240px',height:'1754px',printBackground:true,pageRanges:'1'});await b.close();})();
