const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+process.cwd()+'/carousel14.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);
await p.addStyleTag({content:'@page{size:1080px 1350px;margin:0}body{background:none!important}.slide{margin:0!important;page-break-after:always;break-after:page}'});
await p.pdf({path:'Reading-the-City-EXPRESS.pdf',width:'1080px',height:'1350px',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});await b.close();})();
