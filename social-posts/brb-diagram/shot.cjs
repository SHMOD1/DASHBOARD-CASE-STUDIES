const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:1150}});
await p.goto('file://'+process.cwd()+'/diagram.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await (await p.$('#d')).screenshot({path:'BRB-CODI-diagram.png',omitBackground:true});
const svg=await p.evaluate(()=>document.getElementById('d').outerHTML.replace(/font-family="Fira"/,'font-family="Fira Sans Condensed, Fira Sans, sans-serif"'));
fs.writeFileSync('BRB-CODI-diagram.svg','<?xml version="1.0" encoding="UTF-8"?>\n'+svg);await b.close();})();
