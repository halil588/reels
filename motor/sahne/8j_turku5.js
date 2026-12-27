// Türkülerin Hikâyeleri 31-36: Huma Kuşu, Mağusa Limanı, İki Keklik, Uyan Alim, Ormancı, Çayda Çıra (metinler 27.12.2026'da onaylandı). Kan ve yara gösterilmez.
const huma=(x,y,s)=>(t,u)=>{const X=arasi(x,u),Y=arasi(y,u),f=Math.sin(t*2.4);isikli(X,Y,260*s,t,.7);g.save();g.translate(X,Y);g.scale(s,s);for(const k of[-1,1])for(let i=0;i<6;i++){const a=k*(.25+i*.14)+k*f*.16,l=230-i*22;yol(['#f0b83c','#e88a3c','#d8583c','#c84a5a','#8a4a8c','#4a6aa8'][i],()=>{g.moveTo(0,0);g.quadraticCurveTo(k*l*.5,-l*.5*Math.cos(a)-40,k*l*Math.cos(a*.6),-l*.55*Math.cos(a*2)+i*26);g.quadraticCurveTo(k*l*.5,-10+i*14,0,26)})}for(let i=-2;i<3;i++){cz([[0,40],[i*26,150+10*f],[i*44,240+14*Math.sin(t*2+i)]],10,i%2?'#e88a3c':'#f0b83c');el(i*44,244+14*Math.sin(t*2+i),13,18,'#4a6aa8')}el(0,10,34,54,'#f0c050');el(0,-56,26,24,'#f4d070');yol('#c8583c',()=>{g.moveTo(18,-62);g.lineTo(48,-50);g.lineTo(18,-46)});for(const k of[-8,2,12])cz([[k,-76],[k*1.6,-106]],4,'#d8583c');el(9,-60,4,4,'#1a1010');g.restore()};
const keklik=(x,y,s=1,f=1)=>t=>{g.save();g.translate(x,y);g.scale(s*f,s);const n=5*Math.max(0,Math.sin(t*3+x));cz([[-8,0],[-10,34]],6,'#d8483c');cz([[12,0],[12,34]],6,'#d8483c');yol('#7a6a5c',()=>{g.moveTo(-90,-46);g.lineTo(-40,-24);g.lineTo(-40,-56)});el(0,-34,62,42,'#a89080');el(-14,-40,44,28,'#8a7464');for(let i=0;i<4;i++)cz([[20+i*11,-58+i*4],[14+i*11,-18]],5,i%2?'#f0e4d0':'#5a3a30');el(48,-82-n,25,24,'#a89484');el(54,-72-n,15,13,'#f8f0e2');cz([[34,-92-n],[66,-84-n]],6,'#2a1a18');yol('#d8382c',()=>{g.moveTo(70,-86-n);g.lineTo(94,-78-n);g.lineTo(70,-72-n)});el(56,-86-n,5,5,'#d8382c');el(56,-86-n,3,3,'#120a08');g.restore()};
const zeytin=(x,y,s=1)=>t=>{agac(x,y,s,t,'#8a9c6c','#5a6c48');for(let i=0;i<14;i++){const a=(i*83)%300-150,b=-280-(i*57)%190;el(x+(a+4*Math.sin(t+i))*s,y+b*s,9*s,12*s,i%3?'#3a3428':'#6a7a3c')}};
const zsepet=(x,y,s=1)=>()=>{g.save();g.translate(x,y);g.scale(s,s);for(let i=0;i<11;i++)el(-62+i*12.5,-88-(i%3)*9,11,13,i%3?'#3a3428':'#6a7a3c');yol(lg(-90,0,90,0,'#c8985c','#8a5e30'),()=>{g.moveTo(-90,-84);g.lineTo(-62,0);g.lineTo(62,0);g.lineTo(90,-84)});for(let i=0;i<3;i++)cz([[-84+i*8,-64+i*24],[84-i*8,-64+i*24]],5,'rgba(70,40,16,.5)');g.strokeStyle='#a87840';g.lineWidth=11;g.beginPath();g.arc(0,-84,84,Math.PI,0);g.stroke();g.restore()};
const ygemi=(x,y,s=1,i=0)=>(t,u)=>{const X=arasi(x,u),Y=y+5*Math.sin(t+i);g.save();g.translate(X,Y);g.scale(s,s);yol('#7a2c28',()=>{g.moveTo(-320,-20);g.lineTo(330,-20);g.lineTo(290,50);g.lineTo(-280,50)});yol('#2a3240',()=>{g.moveTo(-330,-100);g.lineTo(350,-110);g.lineTo(326,-16);g.lineTo(-316,-16)});g.fillStyle='#e8dcc4';g.fillRect(-250,-210,180,110);for(let k=0;k<3;k++){g.fillStyle='#4a6478';g.fillRect(-232+k*54,-186,36,36)}g.fillStyle='#b8443a';g.fillRect(-190,-320,56,112);g.fillStyle='#1a1a20';g.fillRect(-190,-320,56,24);cz([[120,-105],[120,-380]],12,'#6a4a30');cz([[120,-360],[270,-130]],6,'#6a5a48');cz([[120,-360],[-20,-130]],6,'#6a5a48');for(const k of[60,130,200]){g.fillStyle='#a87a48';g.fillRect(k,-154,58,46)}g.restore();duman(X-162*s,y-330*s,t,.5)};
const sandikk=(x,y,s=1)=>()=>{g.fillStyle=lg(x-60*s,0,x+60*s,0,'#b88a54','#7a5630');g.fillRect(x-60*s,y-100*s,120*s,100*s);g.strokeStyle='#5a3c20';g.lineWidth=7*s;g.strokeRect(x-58*s,y-98*s,116*s,96*s);cz([[x-54*s,y-94*s],[x+54*s,y-6*s]],7*s,'#5a3c20')};
const yuk=om=>{g.fillStyle='#a87a48';g.fillRect(-84,om-190,168,110);g.strokeStyle='#5a3c20';g.lineWidth=7;g.strokeRect(-84,om-190,168,110);cz([[-84,om-190],[84,om-80]],6,'#5a3c20')};
const damat=X=>{yol('#a8202c',()=>{g.moveTo(-54,-44);g.lineTo(-44,-112);g.quadraticCurveTo(0,-122,44,-112);g.lineTo(54,-44);g.quadraticCurveTo(0,-62,-54,-44)});cz([[0,-114],[42,-92],[46,-56]],5,'#1a1418')};
const secde=(x,y,s,o={})=>t=>{g.save();g.translate(x,y);g.scale(s,s);el(10,8,240,20,'rgba(10,6,10,.35)');g.fillStyle='#8a2430';g.fillRect(-230,-6,470,16);g.fillStyle='#e0a63c';g.fillRect(-230,-6,470,4);const n=o.sabit?0:2*Math.sin(t*1.6);yol('#3e3a46',()=>{g.moveTo(-190,-8);g.lineTo(-170,-44);g.quadraticCurveTo(-120,-150+n,-50,-140+n);g.lineTo(-30,-6)});yol(lg(-90,-150,120,-20,'#f0e6d0','#bcae94'),()=>{g.moveTo(-90,-142+n);g.bezierCurveTo(0,-150+n,80,-110,120,-52);g.lineTo(96,-20);g.bezierCurveTo(50,-60,-10,-60,-40,-40);g.quadraticCurveTo(-110,-60,-90,-142+n)});yol('#2c3a5a',()=>{g.moveTo(-84,-142+n);g.bezierCurveTo(-10,-150+n,56,-122,92,-84);g.lineTo(60,-52);g.bezierCurveTo(20,-78,-20,-76,-56,-60);g.quadraticCurveTo(-96,-90,-84,-142+n)});cz([[70,-60],[110,-14],[170,-8]],28,'#e8dcc4');el(182,-8,20,11,'#e9b48c');g.save();g.translate(140,-46);g.rotate(1.95);el(0,0,44,46,'#e9b48c');g.scale(.72,.72);damat(0);g.restore();el(-196,-12,30,13,'#2e2018');g.restore()};
const damatahta=(x,y,s=1,dag=0)=>(t,u)=>{g.save();g.translate(x,y);g.scale(s,s);g.fillStyle='#5a3820';g.fillRect(-250,0,500,24);g.fillRect(-220,24,26,220);g.fillRect(194,24,26,220);g.save();g.transform(1,0,-.25,.42,0,-6);for(let j=0;j<6;j++)for(let i=0;i<8;i++){g.fillStyle=(i+j)%2?'#4a2c18':'#e8cc98';g.fillRect(-152+i*38,-200+j*34,38,34)}g.restore();const k=dag?E(.2,.7,u):0;for(let i=0;i<12;i++){const a=-130+(i%6)*50+(i>5?20:0),b=-28-(i>5?34:0);el(a+(a*1.2)*k,b-120*Math.sin(k*Math.PI)+k*k*330,16,9,i%2?'#1c1614':'#f4ead4')}g.restore()};
const ormansapka=X=>{yol('#3e5230',()=>{g.moveTo(-68,-40);g.bezierCurveTo(-76,-112,76,-112,68,-40)});yol('#1c1a16',()=>{g.moveTo(-64,-46);g.quadraticCurveTo(X,-22,66,-46);g.quadraticCurveTo(0,-62,-64,-46)});el(X*.6,-74,9,9,'#e0b04a')};
const tepsi=n=>om=>{el(0,om+118,96,22,'#8a6a3c');el(0,om+112,86,17,'#d8ac58');for(let i=0;i<n;i++){const x=(i-(n-1)/2)*40;g.fillStyle='#f4ead4';g.fillRect(x-8,om+70,16,42);el(x,om+56,8,17,'#ffb040');el(x,om+60,4,9,'#fff4c0')}rad(0,om+60,330,[[0,'rgba(255,196,100,.3)'],[.35,'rgba(255,160,70,.1)'],[1,'rgba(255,150,60,0)']])};
const tutulma=(x,y,r,k)=>{rad(x,y,r*4,[[0,'rgba(200,215,255,.5)'],[1,'rgba(170,195,255,0)']],1-k*.85);el(x,y,r,r,'#f4f0e0');el(x-r*.3,y-r*.2,r*.2,r*.16,'#dcd6c4');g.save();g.beginPath();g.arc(x,y,r+1,0,PI2);g.clip();el(x+mix(2.4,0,k)*r,y-mix(.5,0,k)*r,r*1.06,r*1.06,'#241824');g.restore();if(k>.8){g.strokeStyle=`rgba(220,90,60,${(k-.8)*3})`;g.lineWidth=6;g.beginPath();g.arc(x,y,r+2,0,PI2);g.stroke()}};
Object.assign(ZM,{lim:t=>{sky(TAN);sun(840,1000,66,t,.7);deniz(t,1130,['#7ab0c0','#5a94ac','#3e7890'],'#1c4460',8,5);g.fillStyle=lg(0,1000,0,1160,'#d8b88c','#a07c58');g.fillRect(-60,1010,300,150);for(let i=0;i<5;i++)g.fillRect(-60+i*64,980,38,34);g.fillStyle=lg(0,1560,0,1920,'#a08c74','#40342a');g.fillRect(-200,1560,1500,900);g.fillStyle='#6e5e4c';g.fillRect(-200,1560,1500,16);for(const x of[120,960]){g.fillStyle='#2c2a30';g.fillRect(x-16,1510,32,56);el(x,1510,24,10,'#3c3a42')}},
mey:t=>{oda(t,{d1:'#4a3430',d2:'#6e4c3c'});lamba(300,900,t,.8);lamba(800,900,t,.8);for(const y of[1080,1200]){g.fillStyle='#3a2218';g.fillRect(560,y,520,14);for(let i=0;i<9;i++){const c=['#4a7a5a','#8a5a2c','#5a4a7a'][i%3];g.fillStyle=c;g.fillRect(580+i*54,y-70,26,70);g.fillRect(588+i*54,y-94,10,28)}}},
zey:t=>{sky(GUNDUZ);dune(ridge(1080,50,5),'#a8b088','#84906c');dune(ridge(1220,34,12),'#b0a878','#8a8458');for(const[x,y,s]of[[60,1330,.5],[420,1300,.42],[760,1310,.46]])zeytin(x,y,s)(t);dune(ridge(1360,14,3),'#c0ac74','#5a4c30');zeytin(930,1620,1.15)(t);for(const[x,y,s]of[[90,1560,.5],[200,1600,.35]])kaya(x,y,s)},
zea:t=>{sky(AKS);stars(t,.3);dune(ridge(1080,50,5),'#8a6a7c','#5e4660');dune(ridge(1220,34,12),'#705464','#46344a');dune(ridge(1360,14,3),'#5a4850','#1e161e');zeytin(860,1640,1.3)(t);for(const[x,y,s]of[[90,1560,.5],[200,1600,.35]])kaya(x,y,s)},
kah:t=>{oda(t,{d1:'#7a6048',d2:'#a8866a'});pencere(730,790,230,270,t,()=>{sky(GUNDUZ);dune(ridge(1000,30,5),'#8aa070','#5a7048')});g.fillStyle='#4a2e20';g.fillRect(40,1110,420,16);for(let i=0;i<7;i++){el(80+i*56,1096,15,12,'#f0e6d4');g.fillStyle='#a83c3c';g.fillRect(68+i*56,1090,24,4)}},
mey2:t=>{sky(GECE);stars(t,.9);evler(33,1330,'#5a4a68','#30263e',1,1);minare(250,1330,230,'#5a4a68');dune(ridge(1326,8,8),'#4a3a4c','#140e18')}});
const mumlar=(n=14,k=1)=>(t,u)=>{for(let i=0;i<n;i++){const kk=k===2?E(i/n*.8,i/n*.8+.1,u):1;if(kk<.05)continue;const x=70+(i*173)%960,y=1430+((i*97)%7)*62,s=.45+(y-1430)/700;g.save();g.translate(x,y);g.scale(s,s);el(0,0,40,12,'#d8ac58');g.fillStyle='#f4ead4';g.fillRect(-8,-46,16,46);el(0,-62,8*kk,18*kk*(1+.1*Math.sin(t*9+i)),'#ffb040');rad(0,-60,170,[[0,'rgba(255,196,100,.5)'],[1,'rgba(255,150,60,0)']],kk);g.restore()}};
Object.assign(KR,{HMU:erk('#4a5a7a','#b83a3a','#5a5048',{p:.5}),HGU:kiz('#c83a50','#2c6a5a','#fbeee0'),HKP:{sakal:'#d8d0c8',sac:'#d8d0c8',ust:k2('#4a4038'),kusak:'#8a5a34'},
 HAM:erk('#4a6a7a','#b83a3a','',{kasket:0,sac:'#1e140e',kolr:'#e8d8b8',kolr2:'#bca888',p:.6}),HAK:kiz('#5a6a8a','#8a4a3a','#f4e4d0'),
 SOH:kiz('#6a4a7a','#3a4a5a','#f0e8f0',{sac:'#5a4a40'}),MSB:{biyik:1,sac:'#6a5a50',ust:k2('#3a3a4c'),kaftan:0,kusak:0,kolr:'#f4eee0',kolr2:'#c4bcac',pant:k2('#3a3a4c'),kasket:0,bas:fes},
 ALI:erk('#2c3a5a','#b83a3a','',{kasket:0,bas:damat,sac:'#1e140e',sirma:1,p:.7}),KIN:erk('#3a2c34','#4a3a3a','#2c2428',{sac:'#140e0a',p:2}),GLI:kiz('#c8283c','#8c2440','#f7efe0'),GLD:kiz('#c8283c','#8c2440','#f7efe0',{bas:duvak}),
 OMS:erk('#5a3c2c','#b88a3c','',{kasket:0,sac:'#1c120c',p:.5}),OTE:erk('#4a5a6a','#7a3a34','#5a5048',{p:1.6}),ORM:{gomlek:1,kolr:'#5c7448',kolr2:'#3e5230',pant:k2('#4a5a3a'),kusak:'#4a3018',kasket:0,bas:ormansapka,biyik:1,sac:'#8a5a2c',p:2.3},PTU:erk('#d8ccb8','#8a7a6a','#e8e0d0',{sac:'#6a5e54'}),
 CAN:kiz('#5a3a7a','#7a2c3c','#f7efe0',{sac:'#7a6e68'}),CDA:erk('#5a1c2c','#e0a63c','',{kasket:0,bas:damat,sirma:1,sac:'#1e140e'})});
const asker2=(x,y=1880)=>(t,u)=>{for(let i=0;i<3;i++)karalti(arasi(x,u)+i*110,y+(i%2)*40,1,t,-1,i)};
SC.huma=dizi([
Sn('dag',(t,u)=>ki(t,u,'HKP',300,1.45,'!ag',{golge0:1},1950),(t,u)=>ki(t,u,'HGU',860,1,'uz',{sirt:0,bak:.7},1800),vg(.4)),
Sn('koy',davulcu(130,1780,.9),['HMU',420,1.28,'mu',{},1890],['HGU',700,1.22,'mu',{bas:duvak},1890],kpl(560,1200),yz('Çiğdemli köyü',830)),
Sn('koy',davulcu(780,1880,1.25,12),['HMU',220,1.15,'uz',{bak:.6}],['HGU',440,1.12,'uz',{bak:.6}],yz('Seferberlik!',830,'#ffe2a0',76)),
Sn('yol',['HGU',250,1.25,'uz',{yr:1,sag:[90,-40]},1890],['HMU',[560,860],1.25,'se',{on:cantas},1890]),
Sn('aks',['HMU',340,1.35,'!mu',{bak:.6},1920],['HGU',740,1.3,'mu',{bak:-.6},1920]),
(t,u)=>{cam(1.02+.05*u,540,1300);const k=E(.42,.56,u);ZM[u<.5?'aks':'kis'](t);if(k>.4)kar(t,90,k,1,30);ki(t,u,'HGU',540,1.45,'uz',{golge0:1,sirt:0,bak:.7},1950);yz(u<.5?'1 ay':'1 yıl',800,'#ffe2a0',80,u<.5?.08:.52)(t,u)},
Sn('koa',ask(0,240,1.15,'uz',{},1850),ask(0,460,1.15,'uz',{p:2,on:om=>cz([[-60,om+30],[40,om+170]],24,'#f4ece0')},1870),['HGU',830,1.25,'uz',{bak:-.7,goz:1.2},1890]),
Sn('odg',['MAN',320,1.35,'uz',{otur:1},1870],['HKP',740,1.35,'uz',{otur:1},1870],(t,u)=>mum(540,1500,1-E(.4,.8,u),t),vg(.5)),
Sn('dag',isk(840,1100,260,.6),['HGU',420,1.4,'uz',{golge0:1,bak:.7,goz:1.1},1930]),
(t,u)=>{cam(1.03+.06*u,540,1200);ZM.odg(t);pencere(500,780,420,480,t,()=>{sky(TAN);dune(ridge(1100,30,5),'#a88c9a','#8a6a70');ki(t,0,'HGU',710,.52,'uz',{golge0:1,bak:.7},1300)});ki(t,u,'HKP',250,1.45,'uz',{golge0:1,bak:.8},1960)},
Sn('odg',['HKP',540,1.65,'ag',{golge0:1,sag:[-24,40],yr:1},2040],vg(.5)),
Sn('dag',(t,u)=>ki(t,u,'HKP',540,1.45,'!ag',{otur:1},1880),nt(700,1200),krd(.1)),
Sn('aks',huma([380,700],[1250,1080],1.1)),
Sn('aks',huma([540,820],[1100,900],.6),['HGU',360,1.35,'uz',{golge0:1,bak:.7,iy:-5},1930])],
Sn('aks',huma([700,860],[1150,1000],.7),['HGU',320,1.35,'ag',{golge0:1},1930],nt(620,1400)));
SC.magusa=dizi([
Sn('lim',ygemi(720,1300,.7),['HAM',540,1.5,'se',{golge0:1,kas:-.3},1980]),
Sn('lim',ygemi([800,700],1290,.75),sandikk(860,1840,1.2),sandikk(960,1840,1),sandikk(910,1720,1),['HAM',380,1.35,'mu',{},1910],yz('Mağusa, Kıbrıs',830)),
Sn('lim',ygemi(760,1290,.6),['HAK',820,1.15,'mu',{},1860],['coc',980,.8,'mu',{},1850],['HAM',[200,480],1.3,'mu',{on:yuk,sol:[-30,-110],sag:[30,-110],yl:-1,yr:1,egil:.05},1900]),
Sn('mey',(t,u)=>masa(540,1640,460),['HAM',250,1.3,'!kz','R',1900],asker2(760,1880)),
(t,u)=>{cam(1.04+.06*u,540,1400);ZM.mey(t);g.translate(5*Math.sin(t*30)*(1-u),0);g.save();g.translate(540,1740);g.rotate(E(.1,.4,u)*.5);masa(0,-100,440);g.restore();for(let i=0;i<4;i++)el(300+i*150,1850,20,9,'#a8c8b0');krd(.3)();vign(.6)},
Sn('lim',krd(.2),['e1',230,1.25,'!uz',{bak:.7,yr:1,sag:[110,60]},1890],['e2',860,1.25,'!uz',{bak:-.7},1890],['HAM',540,1.3,'se',{},1900]),
Sn('lim',ygemi(780,1290,.65),['HAM',540,1.6,'!se',{golge0:1,kas:-.4,yr:1,sag:[-20,60]},2030]),
Sn('lim',krd(.35),['HAM',250,1.3,'se',{bak:.8},1900],asker2([1000,680]),vg(.5)),
Sn('lim',krd(.4),(t,u)=>ki(t,u,'HAM',540,1.4,'uz',{golge0:1,egil:.1*E(.3,.8,u),basr:.12},1940),vg(.65)),
Sn('lim',ygemi(720,1290,.7),krd(.45),(t,u)=>{for(let i=0;i<4;i++)ki(t,u,['e1','iht','e3','k2'][i],160+i*250,1,'uz',{p:i,basr:.1},1820)},vg(.6)),
Sn('lim',krd(.3),(t,u)=>ki(t,u,'HAM',400,1.3,'uz',{otur:1,goz:.1,basr:.18,golge0:0},1860),['HAK',620,1.3,'ag',{otur:1,bak:-.7,yl:-1,sol:[-120,80]},1860],vg(.55)),
Sn('lim',ygemi([500,800],1290,.8),sandikk(540,1840,1.3),(t,u)=>{for(const x of[180,900])ki(t,u,'e1',x,1.1,'uz',{p:x},1850)}),
Sn('koa',(t,u)=>ki(t,u,'KZN',260,1.2,'ag',{otur:1,...sazcal(t),ac:soyle(t)},1860),['k1',520,1.1,'!ag'],['iht',720,1.1,'uz'],['k2',920,1.08,'ag'],nt(540,1200)),
Sn('lim',isk(540,1300,480,.7),(t,u)=>{g.save();g.globalAlpha=.85;ki(t,u,'HAM',540,1.5,'mu',{golge0:1},1980);g.restore()})],
Sn('lim',ygemi([760,680],1290,.7),['HAK',320,1.35,'ag',{golge0:1},1930],nt(640,1350)));
SC.keklik=dizi([
Sn('zey',keklik(560,1780,1.3,-1),keklik(720,1810,1.2,-1),['SOH',280,1.4,'uz',{golge0:1},1950]),
Sn('koy',['SOH',540,1.5,'mu',{golge0:1},1980],yz('Balıkesir',800)),
Sn('kon',['MSB',360,1.35,'mu',{},1910],['SOH',720,1.28,'mu',{},1900]),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.oda(t);g.fillStyle='#5a3420';g.fillRect(330,1040,210,270);g.fillStyle='#e8dcc4';g.fillRect(346,1056,178,238);g.save();g.beginPath();g.rect(346,1056,178,238);g.clip();KR.ASG=HAS_({});ki(t,0,'ASG',435,.62,'mu',{golge0:1},1560);g.restore();ki(t,u,'SOH',790,1.35,'uz',{bak:-.8},1910)},
Sn('zey',['SOH',[220,520],1.35,'uz',{},1910],zsepet(700,1850,1)),
Sn('zey',keklik(620,1700,1,-1),keklik(760,1740,.95,-1),keklik(560,1820,1.1,-1),['SOH',260,1.35,'!mu',{yr:1,sag:[100,110]},1910]),
Sn('zey',keklik(640,1800,1.7,-1),(t,u)=>ki(t,u,'SOH',290,1.4,'!uz',{otur:1},1880)),
Sn('zey',['SOH',540,1.4,'uz',{yr:1,sag:[70,-60],iy:-3},1920],zsepet(330,1860,1.1)),
Sn('zey',keklik(230,1800,1.2),keklik(380,1850,1.1),zsepet(560,1840,1),['SOH',780,1.35,'mu',{bak:-.6},1910]),
Sn('zea',ask(0,[120,280],1.2,'uz',{on:om=>kagit(0,om+120,.8,0)},1880),['SOH',700,1.4,'uz',{bak:-.8,goz:1.25,kas:1.4},1920]),
(t,u)=>{cam(1.02+.05*u,540,1350);ZM.zea(t);g.save();g.translate(330,1860);g.rotate(-1.1*E(.05,.3,u));zsepet(0,0,1.2)();g.restore();for(let i=0;i<12;i++)el(330-60*i*.5*E(.2,.5,u)-40,1862+(i%3)*14,10,11,'#3a3428');ki(t,u,'SOH',640,1.5,'ag',{golge0:1},1960);vign(.45)},
Sn('zea',keklik(700,1800,1.2,-1),keklik(840,1840,1.1,-1),(t,u)=>ki(t,u,'SOH',350,1.45,'!ag',{otur:1},1880),nt(640,1300),vg(.4)),
Sn('koy',davulcu(140,1780,1),['e2',400,1.15,'mu',{yl:-1,yr:1,sol:[-90,-60],sag:[90,-60]},1850],['k1',640,1.12,'mu',{},1850],['e3',890,1.15,'mu',{yl:-1,yr:1,sol:[-90,-60],sag:[90,-60]},1850],nt(540,1150)),
Sn('zea',isk(640,1500,420,.6),(t,u)=>ki(t,u,'SOH',560,1.35,'uz',{otur:1,sac:'#a89c94'},1860),keklik(260,1840,1.1),keklik(380,1870,1)),
Sn('aks',t=>direk(820,1640,560,230,t),['SOH',330,1.3,'uz',{},1900],['ana',620,1.2,'uz',{},1880],isk(480,1300,420,.4))],
Sn('zea',keklik(640,1810,1.3,-1),keklik(790,1850,1.2,-1),['SOH',300,1.35,'ag',{golge0:1},1930],nt(640,1350)));
SC.uyan=dizi([
Sn('odg',secde(400,1800,1.35),['GLI',840,1.25,'mu',{bak:-.7},1880],vg(.45)),
Sn('koy',davulcu(170,1840,1.1),['e2',430,1.05,'mu',{},1830],['iht',670,1.05,'mu',{},1830],['e3',900,1.05,'mu',{},1830],(t,u)=>masa(670,1660,680),(t,u)=>{for(let i=0;i<4;i++)tencere(440+i*150,1656,.5,t,i%2)},yz('Konya',830)),
Sn('koy',['e1',130,1,'mu'],['ALI',400,1.3,'mu',{},1890],['GLD',640,1.24,'mu',{},1890],['KIN',920,1.15,'kz',{bak:-.8},1880],kpl(520,1180)),
Sn('koa',['k1',150,1.05,'mu',{bak:.6}],['KIN',540,1.5,'kz',{golge0:1},1970],['e3',930,1.05,'mu',{bak:-.6}],vg(.5)),
Sn('koa',['ALI',540,1.35,'mu',{},1900],['e2',270,1.2,'!mu',{bak:.7,yr:1,sag:[130,20+50*Math.abs(Math.sin(3))]},1880],['e1',830,1.2,'!mu',{bak:-.7,yl:-1,sol:[-130,30]},1880]),
(t,u)=>{cam(1.04+.06*u,540,1300);ZM.koa(t);krd(.3)();ki(t,u,'ALI',620,1.4,'mu',{golge0:1,sirt:0,bak:.7},1920);ki(t,u,'KIN',330,1.4,'kz',{golge0:1,bak:.8,yr:1,sag:[110,50]},1930);vign(.65)},
Sn('koa',['ALI',540,1.65,'uz',{golge0:1,ter:1,agiz:.5,kas:.9},2040],['k1',130,.95,'mu',{},1800],['e3',950,.95,'mu',{},1800]),
Sn('odg',(t,u)=>{g.fillStyle='#8a2430';g.fillRect(260,1880,560,24)},['ALI',540,1.4,'uz',{sol:[60,86],sag:[-60,92],goz:.4},1890],vg(.35)),
Sn('odg',secde(540,1790,1.6,{sabit:1}),(t,u)=>krd(.3*u)(),vg(.55)),
Sn('odg',secde(360,1820,1.05,{sabit:1}),['GLI',800,1.35,'mu',{bak:-.7,kas:.6},1900]),
Sn('odg',secde(360,1830,1.05,{sabit:1}),['GLI',740,1.35,'!uz',{bak:-.8,yl:-1,sol:[-110,120],egil:-.08},1910]),
Sn('odg',krd(.3),['GLI',540,1.7,'uz',{golge0:1,goz:1.3,kas:1.5,yas:1},2060],vg(.6)),
Sn('koa',krd(.25),['ana',180,1.12,'ag'],['iht',420,1.12,'uz'],['GLI',660,1.2,'ag',{ortu:'#3a3040',ortu2:'#241c2c'},1870],['k1',910,1.08,'ag'],vg(.45)),
Sn('aks',isk(540,1300,460,.5),['GLI',540,1.6,'!ag',{golge0:1},2020],nt(720,1200))],
Sn('odg',['GLI',330,1.4,'ag',{golge0:1},1940],(t,u)=>mum(800,1600,1,t),nt(640,1250)));
SC.ormanci=dizi([
Sn('kah',(t,u)=>masa(540,1620,560),(t,u)=>damatahta(540,1620,1)(t,u),['OTE',190,1.3,'uz',{golge0:1,bak:.7},1960],['OMS',890,1.3,'uz',{golge0:1,bak:-.7},1960],krd(.15),vg(.4)),
Sn('kog',(t,u)=>sun(820,960,70,t,.9),['iht',260,1.1,'mu'],['coc',480,.9,'mu'],['k1',840,1.1,'mu'],yz('Gevenes, Muğla',830),yz('Temmuz 1946',890,'#ffe2a0',46)),
Sn('kah',['OTE',200,1.3,'mu',{golge0:1,bak:.7,yr:1,sag:[100,120]},1950],['OMS',880,1.3,'mu',{golge0:1,bak:-.7},1950],damatahta(540,1620,1)),
Sn('kah',['OTE',170,1.2,'se',{golge0:1,bak:.6},1940],['OMS',420,1.2,'se',{golge0:1,bak:.6},1940],damatahta(300,1680,.8),['ORM',830,1.35,'se',t=>({bak:-.6,egil:.05*Math.sin(t*1.6),goz:.6}),1910]),
Sn('kah',['ORM',290,1.35,'!kz',{yr:1,sag:[110,50]},1910],['OTE',780,1.35,'!se',{bak:-.6,yl:-1,sol:[-60,20]},1910]),
(t,u)=>{cam(1.04+.05*u,540,1300);g.translate(7*Math.sin(t*36)*(1-E(.1,.4,u)),0);ZM.kah(t);ki(t,u,'ORM',240,1.35,'kz',{golge0:1,bak:.7,yr:1,sag:[120,110]},1940);ki(t,u,'OMS',860,1.35,'!kz',{golge0:1,bak:-.7,yl:-1,sol:[-120,40]},1940);damatahta(540,1640,1.05,1)(t,u)},
Sn('kog',['ORM',220,1.25,'!kz',{bak:.7},1890],['iht',420,1.08,'!uz',{bak:-.6},1870],['e1',620,1.12,'!uz',{bak:.6},1880],['OMS',860,1.28,'kz',{bak:-.7,yr:1,sag:[-90,70]},1900],vg(.35)),
Sn('kog',['ORM',200,1.2,'kz',{bak:.7},1880],['OTE',500,1.3,'!uz',{yl:-1,yr:1,sol:[-110,20],sag:[110,20]},1900],['OMS',870,1.28,'kz',{bak:-.7},1900],vg(.4)),
(t,u)=>{cam(1.02+.05*u,540,1400);ZM.kog(t);krd(.35+.15*u)();yol('#5a5048',()=>{g.moveTo(420,1790);g.bezierCurveTo(400,1700,600,1690,610,1780);g.lineTo(680,1800);g.lineTo(420,1806)});const k=E(.04,.1,u)*(1-E(.12,.4,u));for(let i=0;i<5;i++)bird(300+i*110+u*300,1100-u*260-i*30,.6,t,i);g.fillStyle=`rgba(255,240,200,${k})`;g.fillRect(-200,-300,1500,2500);vign(.65)},
Sn('yol',(t,u)=>{for(const[x,w]of[[190,'e1'],[880,'e3']])ki(t,u,w,x,1.15,'uz',{bak:.7,yuru:t*6+x},1860);cz([[170,1560],[900,1560]],18,'#5a3a22');cz([[170,1600],[900,1600]],18,'#5a3a22');for(let i=0;i<9;i++)cz([[260+i*70,1552],[260+i*70,1608]],12,'#7a5230');yol('#8a4a3c',()=>{g.moveTo(290,1558);g.bezierCurveTo(320,1480,740,1480,800,1558)})}),
(t,u)=>{cam(1.02+.05*u,540,1300);cell(t);krd(.15)();ki(t,u,'OMS',540,1.5,'uz',{otur:1,sac:u>.5?'#a8a09a':'#1c120c'},1880);vign(.5)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.irm(t);tasev(560,1560,400,320,'#b89c84','#7a6450',0,t,{pen:[.6],kapi:.25});const a=t*1.1;for(let i=0;i<8;i++){const q=a+i*PI2/8;cz([[560,1500],[560+Math.cos(q)*130,1500+Math.sin(q)*130]],12,'#5a3a22')}g.strokeStyle='#5a3a22';g.lineWidth=14;g.beginPath();g.arc(560,1500,130,0,PI2);g.stroke();ki(t,u,'PTU',270,1.35,'uz',{...sazcal(t),ac:soyle(t)},1910);cuval(860,1840,1)();cuval(980,1850,.9)();notalar(t,300,1180,6,200)},
Sn('kah',damatahta(540,1640,1.1),(t,u)=>ki(t,u,'OMS',860,1.35,'ag',{golge0:1,bak:-.7,sac:'#b8b0aa'},1960),krd(.2),vg(.5))],
Sn('aks',['OMS',330,1.4,'uz',{golge0:1,sac:'#b8b0aa'},1940],damatahta(800,1700,.55),nt(660,1300)));
SC.cayda=dizi([
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);tutulma(780,860,90,mix(.5,.95,u));ki(t,u,'CAN',540,1.5,'se',{golge0:1,on:tepsi(3),sol:[12,120],sag:[-12,120]},1990)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);tutulma(800,900,90,0);isikli(540,1500,620,t,.25);ki(t,u,'CDA',400,1.25,'mu',{},1890);ki(t,u,'GLD',640,1.2,'mu',{},1890);davulcu(150,1760,.95)(t,u);ki(t,u,'iht',910,1.05,'mu',{},1840);yz('Harput',800,'#ffe2a0',70)(t,u)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);tutulma(820,860,80,0);davulcu(140,1800,1)(t,u);['e1','e2','k1','e3'].forEach((w,i)=>ki(t,u,w,350+i*190+30*Math.sin(t*1.6),1.12,'mu',{egil:.05*Math.sin(t*3.2),yl:-1,yr:1,sol:[-90,40],sag:[90,40],yuru:t*4+i},1860))},
(t,u)=>{cam(1.04+.05*u,540,1100);ZM.mey2(t);tutulma(540,950,130,E(0,.95,u)*.8);krd(.35*u)();[['e1',160],['k2',400],['e2',680],['iht',920]].forEach(([w,x],i)=>ki(t,u,w,x,1,'se',{iy:-6,basr:-.08,bak:.1,p:i},1900))},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);tutulma(800,880,80,.9);krd(.3)();ki(t,u,'iht',330,1.3,'!uz',{bak:.7},1900);ki(t,u,'nin',690,1.25,'!uz',{bak:-.7},1890);vign(.45)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);tutulma(800,880,80,.95);krd(.3)();ki(t,u,'GLI',400,1.4,'uz',{},1920);ki(t,u,'e3',[720,860],1.12,'uz',{},1860);ki(t,u,'k1',[880,1010],1.08,'uz',{},1860);vign(.45)},
(t,u)=>{cam(1.03+.07*u,540,1300);ZM.mey2(t);krd(.25)();ki(t,u,'CAN',540,1.6,'!se',{golge0:1,kas:-.2,yr:1,sag:[40,-60]},2030);vign(.45)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.odg(t);masa(720,1660,560);for(let i=0;i<5;i++){const k=E(.1+i*.12,.2+i*.12,u),x=520+i*100;el(x,1656,40,11,'#d8ac58');g.fillStyle='#f4ead4';g.fillRect(x-9,1600,18,54);el(x,1582,9*k,20*k*(1+.1*Math.sin(t*9+i)),'#ffb040');isikli(x,1585,170,t,.4*k)}ki(t,u,'CAN',260,1.35,'mu',{golge0:1,bak:.7,yr:1,sag:[110,90]},1940)},
(t,u)=>{cam(1.02+.06*u,540,1300);ZM.mey2(t);krd(.35)();mumlar(22,2)(t,u)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);tutulma(860,840,60,1);krd(.15)();mumlar(8)(t,u);davulcu(130,1760,.9)(t,u);['k1','GLI','CDA','e2'].forEach((w,i)=>ki(t,u,w,330+i*200+26*Math.sin(t*1.6),1.15,'mu',{egil:.05*Math.sin(t*3.2+i),on:tepsi(1),sol:[12,120],sag:[-12,120],yuru:t*4+i},1870))},
(t,u)=>{cam(1.02+.06*u,540,1300);ZM.mey2(t);tutulma(800,880,80,mix(.9,.1,u));krd(.1)();mumlar(16)(t,u);ki(t,u,'CAN',540,1.35,'mu',{on:tepsi(3),sol:[12,120],sag:[-12,120]},1900)},
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.mey2(t);krd(.1)();[['kzc',180,1.05],['GLD',420,1.22],['k2',660,1.18],['coc',900,1]].forEach(([w,x,s],i)=>ki(t,u,w,x,s,'mu',{on:tepsi(1),sol:[12,120],sag:[-12,120],p:i},1870));yz('Elazığ',830,'#ffe2a0',72)(t,u)},
(t,u)=>{cam(1.03+.07*u,540,1300);ZM.mey2(t);krd(.3)();isikli(540,1500,560,t,.6);ki(t,u,'CAN',540,1.65,'mu',{golge0:1,on:tepsi(1),sol:[12,120],sag:[-12,120]},2040)}],
(t,u)=>{cam(1.02+.04*u,540,1300);ZM.mey2(t);mumlar(10)(t,u);ki(t,u,'CAN',330,1.35,'mu',{golge0:1,on:tepsi(3),sol:[12,120],sag:[-12,120]},1930);notalar(t,680,1250,7,260)});
