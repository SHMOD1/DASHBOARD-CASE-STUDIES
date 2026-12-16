import sys
ov = open(sys.argv[1]).read()
html = '''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Bebas;src:url(bebas.woff2)}
@font-face{font-family:Fira;font-weight:400;src:url(fira-400.woff2)}
@font-face{font-family:Fira;font-weight:600;src:url(fira-600.woff2)}
@font-face{font-family:InterB;font-weight:700;src:url(inter-700.woff2)}
:root{--pur:#463790;--pink:#E22977;--cream:#F4F0E8;--ink:#2a2340}
*{box-sizing:border-box}body{margin:0;background:#777}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;background:#ddd}
svg.ph{position:absolute;left:0;top:0}
.tb{position:absolute;left:0;right:190px}
.t{display:inline;background:var(--cream);color:var(--pink);font:400 84px/1.12 'Bebas Neue Pro',Bebas;padding:6px 18px 0 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.p{display:inline;background:var(--cream);color:var(--ink);font:700 24px/1.65 InterB;letter-spacing:-.2px;padding:5px 16px 5px 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.q{display:inline;background:var(--pur);color:#fff;font:700 24px/1.65 InterB;letter-spacing:-.2px;padding:5px 16px 5px 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.q b{color:#FFD43B;font-style:normal}
.gap{height:12px}
.l{display:inline;background:var(--pink);color:#fff;font:700 27px/1.6 InterB;letter-spacing:-.2px;padding:5px 16px 5px 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.k{color:var(--pink)!important}
.cap{position:absolute;font:400 30px/1 'Bebas Neue Pro',Bebas;letter-spacing:3px;color:#fff;background:var(--pur);padding:7px 12px 3px}
.chev{position:absolute;right:26px;top:650px;width:130px}
.pill{position:absolute;background:#fff;border:3px solid var(--pur);border-radius:40px;font:400 42px/1 'Bebas Neue Pro',Bebas;color:var(--pur);letter-spacing:2px;padding:16px 30px 10px;box-shadow:0 6px 0 var(--pur)}
.pill i{color:var(--pink);font-style:normal}
</style></head><body><div id="out"></div>
<script>
'''
J = r'''
const S=[
 {cover:1,ph:'51',w:1506,h:2000},
 {intro:1},
 {t:'The City in Layers',ph:'49',w:2000,h:1500,pos:'bottom',
  labels:[['TRAIN',540,215,600,90],['STATION',1180,360,1080,110],['SKYWALK',1260,610,1450,470],['STAIRS',1215,880,1020,800],['FOOTPATH',1470,1130,1460,1000]],
  l:'A city is rarely experienced at just one level.',
  p:"At Bangkok's busiest junctions, trains run overhead, traffic moves below, and skywalks weave through the spaces in between. Each layer has its own routes, rules and ways of guiding movement.",
  k:'The city is not just built upwards; it is organised across levels.',
  q:'How do these layers come together to make a city work?'},
 {t:'The District as a Network',ph:'53',w:2000,h:1125,pos:'bottom',
  labels:[['YOU ARE HERE',1210,400,1290,250],['THE SKYWALK SPINE',800,440,760,250],['STATION',1005,150,1130,80]],
  l:'A city is understood through its connections.',
  p:'The R-Walk map draws a continuous pedestrian network linking stations, malls, hotels and shrines. Individual destinations become part of a larger system of connections.',
  k:'The focus shifts from where places are to how they connect.',
  q:'What would Bengaluru look like if we mapped it through the connections people make on foot?'},
 {t:'The Route in Minutes',ph:'54',w:2000,h:1125,pos:'bottom',
  rects:[[690,440,150,85],[990,410,125,80]],
  bubbles:[{x:800,y:200,w:440,text:'TWO MINUTES. I CAN WALK THAT.',to:[760,430]}],
  l:'Distance is more than a number on a map.',
  p:'Along the walkway, destinations are marked in walking minutes rather than metres. A shrine is two minutes away; a station, five. The city translates distance into something people can relate to and act on.',
  q:'Do we measure our journeys in Bengaluru by the distance we walk, or the time we spend getting there?'},
 {t:'The Threshold',ph:'60',w:1506,h:2000,pos:'bottom',
  rects:[[160,150,1050,260]],
  l:'Sometimes, the public realm passes through private space.',
  p:'A corridor through a building connects directly to the BTS station. A private development becomes part of a larger pedestrian network, allowing movement to continue beyond the street.',
  k:'The boundary between the building and the city becomes a point of connection.',
  q:'What makes a route public: who owns the space, or who can access it?'},
 {t:'A Pause Above the Street',ph:'48',w:1506,h:2000,pos:'bottom',
  marks:[{cx:930,cy:640,rx:390,ry:90}],
  l:'Not every urban space needs to take us somewhere.',
  p:'Where pedestrian routes meet, the skywalk widens into a public space. Shade, seating and planting make room for people to pause, meet and spend time.',
  k:'A connection becomes a destination in itself.',
  q:'Can the spaces that move us also give us reasons to stay?'},
 {t:'The Street Below',ph:'59',w:1506,h:2000,pos:'bottom',
  labels:[['SKYWALK',700,690,470,560],['STAIRS',1440,960,1180,1000]],
  marks:[{cx:1345,cy:825,rx:55,ry:70}],
  bubbles:[{x:900,y:420,w:440,text:'THE STAIRS TAKE LONGER THAN THE SIGNAL.',to:[1240,800]}],
  l:'The same junction can offer very different experiences.',
  p:'Above, people move along the skywalk. Below, others wait at the signal. Both are part of the same urban network, but not everyone can access it in the same way.',
  k:'The question is not just how well a network connects, but who it connects.',
  q:'Who gets to move freely, and who is left to navigate the street below?'},
 {t:'The Crossing',ph:'35',w:1506,h:2000,pos:'top',
  marks:[{cx:1280,cy:1600,rx:190,ry:150}],
  bubbles:[{x:520,y:1330,w:480,text:'I WAIT FOR THE PAINT, BUT I STILL WATCH THE BIKES.',to:[880,1580]},{x:1200,y:1330,w:440,text:"EVERYONE CUTS ACROSS HERE. IT'S QUICKER.",to:[1240,1450]}],
  l:'A street is a shared space, but are its rules shared?',
  p:'Painted markings divide the road into spaces for pedestrians and vehicles. They make movement visible and establish expectations between different users.',
  k:'But a marking works only when people recognise it and respect it.',
  q:'What does it take for a street to become truly shared?'},
 {t:'The Neighbourhood',ph:'37',w:1506,h:2000,pos:'bottom',
  rects:[[760,330,130,300]],
  bubbles:[{x:1190,y:460,w:480,text:"THE SHRINE IS JUST 200 METRES. I'LL WALK.",to:[1390,700]}],
  l:'Every neighbourhood has its own way of giving directions.',
  p:"Maps, signboards and landmarks help people find their way through Bangkok's older neighbourhoods. New digital markers sit alongside familiar, sometimes fading, forms of information.",
  k:'Different systems coexist, each offering a way to understand the place.',
  q:'Can a map tell us everything we need to know about a neighbourhood?'},
 {t:'The Ground',split:[['27','50% 50%','GUIDE'],['58','50% 70%','QUEUE']],pos:'bottom',
  l:'Not all directions are meant to be seen.',
  p:'Tactile paving guides people with low vision, while floor markings organise queues and movement. Information is embedded in the ground, communicating through touch as much as sight.',
  k:'Accessibility begins with recognising that people experience the same space differently.',
  q:'How many ways does a city need to communicate to be accessible to everyone?'},
 {t:'The Detail',split:[['29','50% 15%','A LIGHT AT THE KERB'],['36','50% 30%','A TRACE OF PLACE']],pos:'bottom',
  l:'Sometimes, the smallest details say the most.',
  p:'A light at the kerb catches the attention of a passing pedestrian. A manhole cover carries a trace of local identity. Small interventions respond to specific needs, while adding character to everyday infrastructure.',
  k:'The details are easy to overlook, but they shape how a place is experienced.',
  q:'What might we notice if we looked a little closer?'},
 {t:'After Dark',split:[['55','50% 40%','THE NEW PATH'],['56','50% 40%','THE LANE BELOW']],pos:'bottom',
  l:"A city's connections don't end when the sun goes down.",
  p:'Elevated walkways extend pedestrian movement into the night, passing over residential lanes and everyday neighbourhood life. From above, new routes offer a different view of the city, revealing the places and lives they pass through.',
  q:'When a city introduces a new connection, what changes for the neighbourhood around it?'},
 {t:'Back in Bengaluru',text:1,
  l:'Every city has its own language of directions.',
  p:'In Bengaluru, we often navigate through shared references. Left after the darshini. Opposite the big tree. Near the temple bus stop.',
  k:"These landmarks make the city familiar to those who know it, but can leave newcomers relying on someone else's knowledge to find their way.",
  q:'How do we make Bengaluru easier to navigate without losing the local knowledge that makes it unique?'},
 {t:'The Closing',ph:'50',w:1506,h:2000,pos:'top',last:1,
  l:'To read a city is to understand how it works.',
  p:'Through its networks, signs, streets, landmarks and smallest details, a city communicates who can move, where they can go and how they experience the spaces in between.',
  k:'Looking closer helps us recognise not just how a city is organised, but who it is organised for.',
  q:"If Bengaluru's streets could communicate better, what would you want them to tell you?"},
];
const out=document.getElementById('out');
const Qh=t=>`<span class="q"><b>?</b>&nbsp; ${t}</span>`;
const chev=`<svg class="chev" viewBox="0 0 120 100"><path d="M10 5h28l40 45-40 45H10l40-45z" fill="#E22977"/><path d="M52 5h28l40 45-40 45H52l40-45z" fill="#E22977"/></svg>`;
const cell=(ph,x,w,pos,cap)=>`<div style="position:absolute;left:${x}px;top:0;width:${w}px;height:1350px;overflow:hidden"><img src="photos/${ph}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:${pos}"><span class="cap" style="left:${x?24:50}px;top:40px">${cap}</span></div>`;
const textblock=s=>`<span class="t">${s.t.toUpperCase()}</span><div class="gap"></div><span class="l">${s.l}</span><div class="gap"></div><span class="p">${s.p}</span>${s.k?`<div class="gap"></div><span class="p k">${s.k}</span>`:''}<div class="gap"></div>${Qh(s.q)}`;
S.forEach((s,i)=>{let body='';
 if(s.intro){body=`<div style="position:absolute;inset:0;background:var(--cream)"></div>
   <div style="position:absolute;left:0;top:150px"><span class="t" style="font-size:150px;background:var(--pink);color:var(--cream)">CITIES ARE FULL<br>OF INSTRUCTIONS.</span></div>
   <div style="position:absolute;left:50px;right:170px;top:560px;font:700 36px/1.5 InterB;color:var(--ink);letter-spacing:-.3px">They tell us where to go, where to stop, what to notice and how to share space. Some are written into maps and signs. Others are learnt through familiarity and everyday experience.</div>
   <div style="position:absolute;left:0;top:930px"><span class="l" style="font-size:40px;background:var(--pur)">Reading the city is learning to notice them.</span></div>`}
 else if(s.cover){body=`<svg class="ph" width="1080" height="1350" viewBox="0 0 ${s.w} ${s.h}" preserveAspectRatio="xMidYMid slice"><image href="photos/${s.ph}.jpg" width="${s.w}" height="${s.h}"/></svg>
   <div class="tb" style="top:50px;right:60px"><span class="t" style="font-size:150px">READING THE CITY</span><div class="gap"></div><span class="p" style="font:700 32px/1.5 InterB;color:var(--pink)">How cities communicate, and<br>how we learn to navigate them.</span></div>`}
 else if(s.text){body=`<div style="position:absolute;inset:0;background:var(--cream)"></div><div style="position:absolute;left:0;top:110px"><span class="t" style="background:var(--pink);color:var(--cream);font-size:140px">BACK IN<br>BENGALURU</span></div>
   <div class="pill" style="left:70px;top:470px;transform:rotate(-3deg)"><i>&lsaquo;</i> LEFT AFTER THE DARSHINI</div>
   <div class="pill" style="left:380px;top:595px;transform:rotate(2deg)">OPPOSITE THE BIG TREE <i>^</i></div>
   <div class="pill" style="left:130px;top:720px;transform:rotate(-1deg)">NEAR THE TEMPLE BUS STOP <i>&rsaquo;</i></div>
   <div class="tb" style="top:860px"><span class="l">${s.l}</span><div class="gap"></div><span class="p" style="background:transparent">${s.p}</span><div class="gap"></div><span class="p k" style="background:transparent">${s.k}</span><div class="gap"></div>${Qh(s.q)}</div>`}
 else{
  if(s.split)body=cell(s.split[0][0],0,537,s.split[0][1],s.split[0][2])+cell(s.split[1][0],543,537,s.split[1][1],s.split[1][2])+`<div style="position:absolute;left:537px;top:0;width:6px;height:1350px;background:#463790"></div>`;
  else{const sc=Math.max(1080/s.w,1350/s.h),k=1/sc;body=`<svg class="ph" width="1080" height="1350" viewBox="0 0 ${s.w} ${s.h}" preserveAspectRatio="xMidYMid slice"><image href="photos/${s.ph}.jpg" width="${s.w}" height="${s.h}"/>${overlay(s,k)}</svg>`}
  body+=`<div class="tb" style="${s.pos=='top'?'top:50px':'bottom:60px'}">${textblock(s)}</div>`}
 out.insertAdjacentHTML('beforeend',`<div class="slide" id="s${i+1}">${body}${s.last?'':chev}</div>`)});
</script></body></html>'''
open('full.html', 'w').write(html + ov + J)
