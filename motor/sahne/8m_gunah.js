// 2 Ocak 2027: yoldaki taş hadisi ve "Küçük görünen büyük günahlar" 1-2
const hmezar=(s=1)=>{kabir(330,1700,1.25);kabir(770,1740,1.25)};
SC.h_tas=[[0,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);ki(t,u,'iht',340,1.35,'!mu',{bak:.6,yr:1,sag:[100,30]},1890);ki(t,u,'coc',730,1.02,'se',{bak:-.7},1890)}],
[1,hnur()],
[2,(t,u)=>{cam(1.02+.05*u,540,1300);sky(GECE);stars(t,.5);g.strokeStyle='#8a6a48';g.lineCap='round';const k=E(0,.75,u)*72;[[540,1800,540,1300,46],[540,1480,330,1180,22],[540,1440,750,1160,22],[540,1320,440,980,18],[540,1320,650,970,18]].forEach(a=>{g.lineWidth=a[4];g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(a[2],a[3]);g.stroke()});for(let i=0;i<72;i++){const r=Math.sqrt((i+.5)/72),h=i*2.4,x=540+r*380*Math.cos(h),y=1080+r*270*Math.sin(h),a=cl(k-i);if(a>0){rad(x,y,62,[[0,'rgba(255,225,140,.8)'],[1,'rgba(255,200,110,0)']],a);el(x,y,15*a,15*a,'#ffe6a0')}}}],
[3,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);g.fillStyle=lg(0,1240,0,1920,'#e0c898','#a8845a');g.beginPath();g.moveTo(490,1240);g.lineTo(590,1240);g.lineTo(980,2000);g.lineTo(100,2000);g.fill();kaya(540,1760,.8,{});ki(t,u,'e1',250,1.25,'se',{bak:.7},1880);isikli(540,1740,300,t,.5)}],
[4,(t,u)=>{const k=E(.25,.8,u);cam(1.02+.05*u,540,1300);ZM.koy(t);g.fillStyle=lg(0,1240,0,1920,'#e0c898','#a8845a');g.beginPath();g.moveTo(490,1240);g.lineTo(590,1240);g.lineTo(980,2000);g.lineTo(100,2000);g.fill();kaya(mix(600,900,k),mix(1830,1790,k),.62,{});ki(t,u,'e1',mix(400,690,k),1.3,'mu',{bak:.5,iy:mix(24,8,k),yr:1,sag:[90,110]},1900)}],
[5,(t,u)=>{cam(1.04+.1*u,540,1500);ZM.koy(t);g.fillStyle=lg(0,1240,0,1920,'#e0c898','#a8845a');g.beginPath();g.moveTo(490,1240);g.lineTo(590,1240);g.lineTo(980,2000);g.lineTo(100,2000);g.fill();isikli(540,1640,480,t,.9);kaya(540,1720,1.1,{})}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);g.fillStyle=lg(0,1240,0,1920,'#e0c898','#a8845a');g.beginPath();g.moveTo(490,1240);g.lineTo(590,1240);g.lineTo(980,2000);g.lineTo(100,2000);g.fill();isikli(540,1500,480,t,.5);ki(t,u,'e1',230,1.2,'mu',{bak:.6},1880);ki(t,u,'nin',560,1.12,'mu',{bak:-.4},1880);ki(t,u,'coc',830,.95,'mu',{bak:-.6},1900);kpl(540,1180)(t,u)}]];
SC.h_laf=[[0,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koa(t);ki(t,u,'e2',360,1.4,'!se',{bak:.7,yr:1,sag:[100,10]},1890);ki(t,u,'e3',740,1.4,'se',{bak:-.7},1890);fisil(560,1150,5)(t);vign(.45)}],
[1,(t,u)=>{cam(1.05+.1*u,540,1300);ZM.oda(t);ki(t,u,'e2',540,1.7,'mu',{golge0:1,bak:.1},2070);vign(.35)}],
[2,(t,u)=>{cam(1.02+.05*u,540,1300);medine(t,GECE);hmezar();beam(540,1250,.6,120);nur(540,1230,52,t,1,0,1.4)}],
[3,(t,u)=>{cam(1.04+.08*u,540,1500);sky(GECE);stars(t,.5);dune(ridge(1340,20,7),'#4a4038','#221c1a');hmezar();karart(.12+.2*u);rad(540,1680,560,[[0,'rgba(200,60,30,.28)'],[1,'rgba(200,40,20,0)']],u);vign(.5)}],
[4,(t,u)=>{const k=E(.3,.7,u);cam(1.02+.05*u,540,1300);ZM.koa(t);ki(t,u,'e1',170,1.2,'se',{bak:.6},1880);ki(t,u,'k1',910,1.2,'se',{bak:-.6},1880);ki(t,u,'e2',mix(390,690,k),1.25,'!se',{bak:mix(-.8,.8,k)},1890);fisil(mix(290,790,k),1180,5)(t);vign(.45)}],
[5,(t,u)=>{const k=E(.3,.85,u);cam(1.02+.05*u,540,1300);ZM.oda(t);karart(.2);g.save();g.globalAlpha=.55;el(540,1400,mix(90,430,k),mix(120,620,k),'#120a0c');g.restore();ki(t,u,'e2',540,1.05,k>.6?'uz':'se',{golge0:1,bak:0},1890);vign(.45)}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koa(t);const k=E(.35,.7,u);ki(t,u,'e1',330-90*k,1.32,'!kz',{bak:.8,yr:1,sag:[120,20]},1890);ki(t,u,'e3',740+130*k,1.3,'ag',{bak:k>.5?.8:-.7},1890);vign(.45)}],
[7,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.dag(t);isikli(540,1480,460,t,.6);ki(t,u,'e1',540,1.5,'mu',{golge0:1,bak:.1,yr:1,sag:[-26,40]},1960)}]];
SC.h_giybet=[[0,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koa(t);ki(t,u,'e2',170,1.15,'!se',{bak:.6},1870);ki(t,u,'k2',400,1.12,'se',{bak:-.3},1870);fisil(290,1180,5)(t);ki(t,u,'k1',860,1.25,'ag',{bak:.7},1900);vign(.45)}],
[1,(t,u)=>{cam(1.05+.1*u,540,1300);ZM.oda(t);ki(t,u,'e2',540,1.7,'!se',{golge0:1,bak:.1},2070);vign(.35)}],
[2,hnur()],
[3,hnur(TAN)],
[4,hnur(TAN)],
[5,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.oda(t);karart(.2);ki(t,u,'e2',540,1.6,'uz',{golge0:1,bak:-.1,goz:.6},2000);vign(.45)}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);isikli(540,1480,520,t,.6);ki(t,u,'e2',290,1.25,'!mu',{bak:.5},1880);ki(t,u,'iht',560,1.25,'mu',{bak:-.3},1880);ki(t,u,'k2',830,1.15,'mu',{bak:-.5},1880);kpl(540,1150)(t,u)}]];
