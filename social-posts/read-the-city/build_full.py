import sys
ov = open(sys.argv[1]).read()
html = '''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Bebas;src:url(bebas.woff2)}
@font-face{font-family:Fira;font-weight:400;src:url(fira-400.woff2)}
@font-face{font-family:Fira;font-weight:600;src:url(fira-600.woff2)}
:root{--pur:#463790;--pink:#E22977;--cream:#F4F0E8;--ink:#2a2340}
*{box-sizing:border-box}body{margin:0;background:#777}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;margin-bottom:20px;background:#ddd}
svg.ph{position:absolute;left:0;top:0}
.tb{position:absolute;left:0;right:190px}
.t{display:inline;background:var(--cream);color:var(--pink);font:400 84px/1.12 Bebas;padding:6px 18px 0 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.p{display:inline;background:var(--cream);color:var(--ink);font:400 27px/1.6 Fira;padding:5px 16px 5px 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.q{display:inline;background:var(--pur);color:#fff;font:italic 600 27px/1.6 Fira;padding:5px 16px 5px 50px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.q b{color:#FFD43B;font-style:normal}
.gap{height:16px}
.cap{position:absolute;font:400 30px/1 Bebas;letter-spacing:3px;color:#fff;background:var(--pur);padding:7px 12px 3px}
.chev{position:absolute;right:26px;top:650px;width:130px}
.pill{position:absolute;background:#fff;border:3px solid var(--pur);border-radius:40px;font:400 42px/1 Bebas;color:var(--pur);letter-spacing:2px;padding:16px 30px 10px;box-shadow:0 6px 0 var(--pur)}
.pill i{color:var(--pink);font-style:normal}
</style></head><body><div id="out"></div>
<script>
'''
J = r'''
const S=[
 {cover:1,ph:'51',w:1506,h:2000},
 {t:'The City in Layers',ph:'49',w:2000,h:1500,pos:'bottom',
  labels:[['TRAIN',540,215,600,90],['STATION',1180,360,1080,110],['SKYWALK',1260,610,1450,470],['STAIRS',1215,880,1020,800],['FOOTPATH',1470,1130,1460,1000],['ROAD',760,1180,560,1000]],
  p:"At Bangkok's busiest junctions, movement unfolds across different levels. Trains run overhead, traffic flows below, and skywalks connect the spaces in between. Platforms, stairs, paving and paint each play a part in organising how people move.",
  q:'How do the different layers of a city come together?'},
 {t:'The District as a Network',ph:'53',w:2000,h:1125,pos:'bottom',
  labels:[['YOU ARE HERE',1210,400,1290,250],['THE SKYWALK SPINE',800,440,760,250],['STATION',1005,150,1130,80]],
  p:'The R-Walk map connects stations, malls, hotels and shrines through a continuous pedestrian network. Rather than showing individual buildings, it makes the connections between them visible.',
  q:'What would Bengaluru look like if we mapped the city through its pedestrian connections?'},
 {t:'The Threshold',ph:'60',w:1506,h:2000,pos:'bottom',
  rects:[[160,150,1050,260]],
  p:"A walkway passes through a private building, connecting directly to the BTS station. Here, the boundary between a public route and a private space becomes less defined. The building becomes part of the city's pedestrian network.",
  q:'What makes a space public: who owns it, or who can move through it?'},
 {t:'A Pause Above the Street',ph:'48',w:1506,h:2000,pos:'bottom',
  marks:[{cx:930,cy:640,rx:390,ry:90}],
  bubbles:[{x:400,y:820,w:460,text:"THE COOLEST ROUTE TO THE STATION.",to:[690,960]}],
  p:'Where pedestrian routes meet, the walkway opens into a public space. Shade, seating and planting offer room to pause. What begins as a connection also becomes a place to spend time.',
  q:'Can the infrastructure that moves us also give us a reason to stay?'},
 {t:'The Street Below',ph:'59',w:1506,h:2000,pos:'bottom',
  labels:[['SKYWALK',700,690,470,560],['STAIRS',1440,960,1180,1150]],
  marks:[{cx:1345,cy:825,rx:55,ry:70}],
  bubbles:[{x:900,y:420,w:440,text:'THE STAIRS TAKE LONGER THAN THE SIGNAL.',to:[1240,800]}],
  p:'Above, people move along the skywalk. Below, others wait at the signal. Both are part of the same junction, but experience it differently. Not every destination is connected above, and not everyone can take the stairs.',
  q:'Who gets to use the city at each level?'},
 {t:'The Crossing',ph:'35',w:1506,h:2000,pos:'top',
  marks:[{cx:1280,cy:1600,rx:190,ry:150}],
  bubbles:[{x:520,y:1240,w:480,text:'I WAIT FOR THE PAINT, BUT I STILL WATCH THE BIKES.',to:[880,1560]},{x:1200,y:1250,w:440,text:"EVERYONE CUTS ACROSS HERE. IT'S QUICKER.",to:[1240,1440]}],
  p:'Painted markings divide the street into spaces for different users. They offer a visual language for sharing the road, but their effectiveness depends on how people interpret and respect them.',
  q:'How do we learn to share the street?'},
 {t:'The Neighbourhood',ph:'37',w:1506,h:2000,pos:'bottom',
  rects:[[760,330,130,300]],
  bubbles:[{x:1190,y:520,w:480,text:"THE SHRINE IS JUST 200 METRES. I'LL WALK.",to:[1390,760]}],
  p:'In older neighbourhoods, landmarks, maps and signboards help people find their way. New digital markers sit alongside older forms of information, each offering a different way to understand the place.',
  q:'How much of a neighbourhood can be understood through a map, and how much must be experienced?'},
 {t:'The Ground',split:[['27','50% 60%','GUIDE'],['58','50% 75%','QUEUE']],pos:'bottom',
  p:"Some of the city's most important directions are found underfoot. Tactile paving guides people with low vision, while floor markings organise queues and movement. The ground carries information that isn't always visible at first glance.",
  q:'What does the city communicate to someone who cannot rely on signs?'},
 {t:'The Detail',split:[['29','50% 20%','A LIGHT AT THE KERB'],['36','50% 35%','A TRACE OF PLACE']],pos:'bottom',
  p:'A light at the kerb catches the attention of a passing pedestrian. A manhole cover carries a trace of local identity. Small details often reveal how much thought goes into the everyday experience of a street.',
  q:'What might we discover if we paid closer attention to the details?'},
 {t:'After Dark',split:[['55','50% 50%','THE NEW PATH'],['56','50% 50%','THE LANE BELOW']],pos:'bottom',
  p:'Elevated walkways extend the pedestrian network into the night, passing over residential streets and everyday neighbourhood life. From above, the city reveals another layer of activity, often hidden from the main road.',
  q:'When a new route is introduced, how does it change the neighbourhood around it?'},
 {t:'Back in Bengaluru',text:1,
  p:'In Bengaluru, directions often begin with a landmark. Left after the darshini. Opposite the big tree. Near the temple bus stop. Local knowledge makes the city familiar and navigable, but not always to someone encountering it for the first time.',
  q:'How can we make a city easier to read without taking away what makes its neighbourhoods unique?'},
 {t:'Closing',ph:'50',w:1506,h:2000,pos:'top',last:1,
  p:'A city communicates in many ways: through its streets, signs, landmarks, surfaces and the spaces between buildings. Reading these everyday elements helps us understand not just how a city works, but <b>who it works for.</b>',
  q:"If Bengaluru's streets could tell us something, what would we want them to say?"},
];
const out=document.getElementById('out');
const Qh=t=>`<span class="q"><b>?</b>&nbsp; ${t}</span>`;
const chev=`<svg class="chev" viewBox="0 0 120 100"><path d="M10 5h28l40 45-40 45H10l40-45z" fill="#E22977"/><path d="M52 5h28l40 45-40 45H52l40-45z" fill="#E22977"/></svg>`;
const cell=(ph,x,w,pos,cap)=>`<div style="position:absolute;left:${x}px;top:0;width:${w}px;height:1350px;overflow:hidden"><img src="photos/${ph}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:${pos}"><span class="cap" style="left:${x?24:50}px;top:40px">${cap}</span></div>`;
const textblock=s=>`<span class="t">${s.t.toUpperCase()}</span><div class="gap"></div><span class="p">${s.p}</span><div class="gap"></div>${Qh(s.q)}`;
S.forEach((s,i)=>{let body='';
 if(s.cover){body=`<svg class="ph" width="1080" height="1350" viewBox="0 0 ${s.w} ${s.h}" preserveAspectRatio="xMidYMid slice"><image href="photos/${s.ph}.jpg" width="${s.w}" height="${s.h}"/></svg>
   <div class="tb" style="top:50px;right:60px"><span class="t" style="font-size:150px">READING THE CITY</span><div class="gap"></div><span class="p" style="font:600 36px/1.5 Fira;color:var(--pink)">How a city communicates<br>with the people who walk it.</span></div>`}
 else if(s.text){body=`<div style="position:absolute;inset:0;background:var(--cream)"></div><div style="position:absolute;left:0;top:110px"><span class="t" style="background:var(--pink);color:var(--cream);font-size:140px">BACK IN<br>BENGALURU</span></div>
   <div class="pill" style="left:70px;top:470px;transform:rotate(-3deg)"><i>&lsaquo;</i> LEFT AFTER THE DARSHINI</div>
   <div class="pill" style="left:380px;top:595px;transform:rotate(2deg)">OPPOSITE THE BIG TREE <i>^</i></div>
   <div class="pill" style="left:130px;top:720px;transform:rotate(-1deg)">NEAR THE TEMPLE BUS STOP <i>&rsaquo;</i></div>
   <div class="tb" style="top:900px"><span class="p" style="background:transparent">${s.p}</span><div class="gap"></div>${Qh(s.q)}</div>`}
 else{
  if(s.split)body=cell(s.split[0][0],0,537,s.split[0][1],s.split[0][2])+cell(s.split[1][0],543,537,s.split[1][1],s.split[1][2])+`<div style="position:absolute;left:537px;top:0;width:6px;height:1350px;background:#463790"></div>`;
  else{const sc=Math.max(1080/s.w,1350/s.h),k=1/sc;body=`<svg class="ph" width="1080" height="1350" viewBox="0 0 ${s.w} ${s.h}" preserveAspectRatio="xMidYMid slice"><image href="photos/${s.ph}.jpg" width="${s.w}" height="${s.h}"/>${overlay(s,k)}</svg>`}
  body+=`<div class="tb" style="${s.pos=='top'?'top:50px':'bottom:60px'}">${textblock(s)}</div>`}
 out.insertAdjacentHTML('beforeend',`<div class="slide" id="s${i+1}">${body}${s.last?'':chev}</div>`)});
</script></body></html>'''
open('full.html', 'w').write(html + ov + J)
