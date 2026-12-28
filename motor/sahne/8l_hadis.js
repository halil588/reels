// Yalnız YouTube: hadis videoları (Peygamber Efendimiz yalnız nur)
const hnur=(st=GECE)=>(t,u)=>{cam(1.02+.07*u,540,1200);medine(t,st);beam(540,1330,.7,130);pool(540,1500,480,1);nur(540,1310,58,t,1,0,1.5);bless(540,1300,.8,t)};
const hgures=(k=0)=>(t,u)=>{cam(1.03+.05*u,540,1350);ZM.koy(t);el(540,1880,330,40,'rgba(60,40,20,.35)');gures(t,u,'e1','e2');if(k){karart(k);vign(.4)}};
SC.h_ofke=[
[0,hgures()],
[1,hnur()],
[2,hgures(.42)],
[3,(t,u)=>{cam(1.04+.08*u,540,1300);const k=E(s0(3)+1.3,s0(3)+2.6,t);ZM.oda(t);karart(.35*(1-k));rad(540,1500,620,[[0,'rgba(255,60,30,.5)'],[1,'rgba(255,40,20,0)']],1-k);isikli(540,1450,560,t,.75*k);ki(t,u,'e1',540,1.65,k<.5?'kz':'se',{golge0:1,bak:0,goz:k<.5?1.1:.6,basr:.05*Math.sin(t*20)*(1-k)},2050)}],
[4,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.dag(t);isikli(540,1480,460,t,.6);ki(t,u,'e1',540,1.5,'mu',{golge0:1,bak:.1,yr:1,sag:[-26,40]},1960)}],
[5,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koa(t);const k=E(.35,.7,u);ki(t,u,'e1',330-90*k,1.32,'!kz',{bak:.8,yr:1,sag:[120,20]},1890);ki(t,u,'e3',740+130*k,1.3,'ag',{bak:k>.5?.8:-.7},1890);vign(.45)}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);sahil(t);dune(ridge(1290,14,5),'#8cac6c','#4a6a40');dune(ridge(1420,10,8),'#a8b070','#42542c');cicek(t,1600,1900,18,6);isikli(540,1400,480,t,.5);ki(t,u,'e1',540,1.4,'mu',{golge0:1,bak:.2,goz:.6},1920)}]];
const hgolet=(t,k,y=1640)=>{el(540,y,mix(60,470,k),mix(14,120,k),'#2c5a78');el(540,y-6,mix(50,440,k),mix(10,104,k),'#5a9cb8');for(let i=0;i<4;i++){const v=(t*.5+i/4)%1;g.strokeStyle=`rgba(255,255,255,${(1-v)*.6})`;g.lineWidth=5;g.beginPath();g.ellipse(540,y-6,20+v*mix(40,380,k),5+v*mix(8,88,k),0,0,PI2);g.stroke()}};
const hdamla=(t,y0,y1)=>{const v=(t*.8)%1,y=mix(y0,y1,v*v);g.fillStyle='#bfe8ff';g.beginPath();g.moveTo(540,y-46);g.bezierCurveTo(566,y-6,562,y+18,540,y+18);g.bezierCurveTo(518,y+18,514,y-6,540,y-46);g.fill();rad(540,y,90,[[0,'rgba(200,235,255,.5)'],[1,'rgba(200,235,255,0)']])};
SC.h_az=[
[0,(t,u)=>{cam(1.03+.05*u,540,1300);ZM.oda(t);karart(.18);ki(t,u,'e3',540,1.55,'uz',{golge0:1,bak:-.2,goz:.7},1990);vign(.4)}],
[1,hnur()],
[2,(t,u)=>{cam(1.02+.06*u,540,1300);sky(TAN);dune(ridge(1060,56,5),'#a88c9a','#8a6a70');dune(ridge(1240,24,9),'#a8b070','#54683c');dune(ridge(1400,10,3),'#8aa05a','#3a4c28');kaya(540,1130,1.1);hgolet(t,.25+.35*u);hdamla(t,1150,1620);isikli(540,1500,380,t,.5)}],
[3,(t,u)=>{cam(1.02+.04*u,540,1250);sky(GECE);stars(t,.5);const k=E(0,.85,u)*30;for(let i=0;i<30;i++){const x=190+(i%6)*140,y=880+Math.floor(i/6)*150,a=cl(k-i);g.strokeStyle='rgba(255,230,170,.35)';g.lineWidth=4;g.beginPath();g.arc(x,y,40,0,PI2);g.stroke();if(a>0){rad(x,y,90,[[0,'rgba(255,220,130,.8)'],[.4,'rgba(255,205,115,.3)'],[1,'rgba(255,200,110,0)']],a);el(x,y,30*a,30*a,'#ffe6a0')}}}],
[4,(t,u)=>{cam(1.03+.06*u,540,1250);sky([[0,'#1c1430'],[.5,'#5a3a48'],[1,'#1c1018']]);isikli(540,1250,640,t,.6);mushaf(540,1330,1.25,t,{isik:.8});zerre(t,16)}],
[5,(t,u)=>{cam(1.02+.05*u,540,1300);sky(GUNDUZ);dag(220,1330,460,330,'#8aa0a8','#6a8088');dag(840,1330,500,390,'#8aa0a8','#6a8088');dune(ridge(1320,18,5),'#9cb468','#5c7c40');hgolet(t,E(0,.8,u),1660);hdamla(t,1100,1640);cicek(t,1790,1900,14,6)}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);ki(t,u,'e3',320,1.35,'mu',{bak:.7,yr:1,sag:[110,60]},1900);ekmek(440,1590,1.2);ki(t,u,'nin',760,1.22,'mu',{bak:-.7,yl:-1,sol:[-100,70]},1890);kpl(560,1300)(t,u)}]];
SC.h_dil=[
[0,(t,u)=>{cam(1.02+.06*u,540,1300);ZM.koy(t);[['e1',170,1.1],['k1',390,1.08],['iht',640,1.14],['e3',880,1.1]].forEach(([w,x,s])=>ki(t,u,w,x,s,'se',{},1870))}],
[1,hnur()],
[2,(t,u)=>{cam(1.02+.06*u,540,1300);ZM.koy(t);isikli(540,1450,560,t,.7);[['ana',180,1.12],['e1',420,1.2],['iht',670,1.2],['k2',900,1.1]].forEach(([w,x,s])=>ki(t,u,w,x,s,'mu',{},1880));ki(t,u,'coc',545,.84,'mu',{},1900)}],
[3,(t,u)=>{cam(1.05+.1*u,540,1300);ZM.oda(t);ki(t,u,'e2',540,1.7,'!se',{golge0:1,bak:.1},2070);vign(.35)}],
[4,(t,u)=>{cam(1.03+.05*u,540,1300);ZM.koa(t);ki(t,u,'e2',250,1.2,'!kz',{bak:.8,yr:1,sag:[110,10]},1880);ki(t,u,'k1',700,1.45,'ag',{golge0:1,bak:-.2,goz:.6},1950);vign(.5)}],
[5,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koa(t);ki(t,u,'e2',150,1.12,'!se',{bak:.6},1870);ki(t,u,'k2',350,1.1,'!se',{bak:.3},1870);ki(t,u,'e3',540,1.12,'!se',{bak:-.4},1870);fisil(240,1190,5)(t);fisil(470,1190,5)(t);ki(t,u,'k1',890,1.25,'ag',{bak:.7},1900);vign(.5)}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);isikli(540,1480,520,t,.6);ki(t,u,'iht',540,1.38,'mu',{otur:1,bak:.1},1860);ki(t,u,'coc',270,.95,'mu',{bak:.6},1900);ki(t,u,'kzc',810,.92,'mu',{bak:-.6},1900);kpl(540,1200)(t,u)}]];
SC.h_kolay=[
[0,(t,u)=>{cam(1.02+.06*u,540,1300);ZM.oda(t);ki(t,u,'iht',340,1.35,'!se',{bak:.6,yr:1,sag:[100,30]},1890);ki(t,u,'coc',730,1.02,'se',{bak:-.7},1890)}],
[1,hnur()],
[2,(t,u)=>{const k=E(.2,.75,u);cam(1.02+.05*u,540,1300);sky(TAN);dune(ridge(1060,56,5),'#a88c9a','#8a6a70');dune(ridge(1230,20,9),'#a8b070','#54683c');g.fillStyle=lg(0,1240,0,1920,'#e0c898','#a8845a');g.beginPath();g.moveTo(490,1240);g.lineTo(590,1240);g.lineTo(980,2000);g.lineTo(100,2000);g.fill();for(const[x,y,s,d]of[[520,1420,.6,-1],[600,1560,.9,1],[440,1720,1.2,-1]])kaya(x+d*k*520,y,s,{});isikli(540,1200,420,t,.4+.5*k);ki(t,u,'e3',[540,540],[1.1,.9],'mu',{bak:0,sirt:1},[1900,1700])}],
[3,(t,u)=>{const k=E(.05,.7,u);cam(1.02+.1*u,540,1250);sky(DW);rad(540,1080,800,[[0,'rgba(255,235,170,.9)'],[.4,'rgba(255,215,130,.35)'],[1,'rgba(255,205,115,0)']],.4+.6*k);dune(ridge(1190,20,9),'#b89c88','#7a5e58');cicek(t,1500,1900,40,6);for(let i=0;i<5;i++)bird(260+i*130+80*u,900-i%2*60-100*u,.55,t,i);isikli(540,1100,500,t,.6*k)}],
[4,(t,u)=>{const k=E(.45,.75,u);cam(1.02+.05*u,540,1300);ZM.koy(t);karart(.3*(1-k));isikli(560,1480,480,t,.6*k);ki(t,u,'iht',330,1.35,k<.4?'!kz':'mu',{bak:.7,yr:1,sag:k<.4?[110,-30]:[110,90]},1900);ki(t,u,'coc',mix(860,590,k),1,k<.4?'uz':'mu',{bak:-.6},1900)}],
[5,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);ki(t,u,'e1',240,1.2,'mu',{},1880);ki(t,u,'k1',470,1.16,'mu',{},1880);ki(t,u,'kzc',640,.86,'mu',{},1890);ki(t,u,'iht',860,1.2,'mu',{yl:-1,sol:[-60,-60]},1890)}],
[6,(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koy(t);isikli(540,1450,520,t,.6);ki(t,u,'e1',330,1.35,'mu',{bak:.7,yr:1,sag:[110,60]},1900);gul(470,1530,.9)(t,u);ki(t,u,'k1',730,1.3,'mu',{bak:-.7},1900);kpl(560,1250)(t,u)}]];
SC.h_tebessum=[
[0,(t,u)=>{cam(1.03+.05*u,540,1300);ZM.koy(t);ki(t,u,'e3',540,1.55,'uz',{golge0:1,bak:-.2,sol:[-70,70],sag:[70,70],yl:-1,yr:1},1990)}],
[1,hnur()],
[2,(t,u)=>{cam(1.02+.06*u,540,1300);ZM.koy(t);isikli(540,1450,500,t,.6);ki(t,u,'e3',330,1.4,'mu',{bak:.7,biyik:0,agiz:1.2,yr:1,sag:[100,50]},1910);ki(t,u,'e1',750,1.4,'mu',{bak:-.7,biyik:0,agiz:1.2,yl:-1,sol:[-100,50]},1910)}],
[3,(t,u)=>{const k=E(.35,.7,u);cam(1.02+.05*u,540,1250);sky(GECE);stars(t,.7);g.save();g.globalAlpha=1-k;for(let i=0;i<5;i++)coin(300+i*120,1200+30*Math.sin(t*2+i),46,t*3+i);g.restore();isikli(540,1230,560,t,k);kalpler(t,540,1330,k)}],
[4,(t,u)=>{const k=E(.45,.85,u);cam(1.02+.05*u,540,1300);ZM.yol(t);ki(t,u,'coc',930,.95,'mu',{bak:-.6,yl:-1,sol:[-60,-60]},1880);ki(t,u,'e3',mix(520,300,k),1.35,'mu',{bak:.3,biyik:0,agiz:1,iy:mix(26,4,k),yr:1,yl:1,sag:[70,100],sol:[40,110]},1900);kaya(mix(610,390,k),mix(1880,1700,k),.62,{})}],
[5,(t,u)=>{const k=E(.45,.65,u);cam(1.02+.06*u,540,1300);ZM.koy(t);isikli(560,1450,520,t,.7*k);ki(t,u,'coc',300,1.08,'mu',{bak:.7,yr:1,sag:[96,30]},1900);gul(400,1600,.75)(t,u);ki(t,u,'iht',720,1.4,k<.5?'uz':'mu',{bak:-.7},1910)}]];
