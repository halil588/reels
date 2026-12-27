// Türkülerin Hikâyeleri 25-30: Ziya, Drama Köprüsü, Kırmızı Gül, Sarı Gelin, Yemen, Kara Tren (metinler 27.12.2026'da onaylandı). Kan ve yara gösterilmez.
const dizi=(L,son)=>[...L.map((f,i)=>[i,f]),[()=>S[L.length-1][1]+1.2,(t,u)=>koyodasi(t,u)],[()=>S[L.length-1][1]+10.5,son]];
const krd=(a=.25)=>()=>karart(a),yz=(s,y=1010,c='#fff',n=66,a=.15)=>(t,u)=>txt(s,540,y,F(n),c,E(a,a+.15,u)),isk=(x,y,r=300,k=.6)=>t=>isikli(x,y,r,t,k);
const radyo=(x,y,s=1)=>t=>{g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=lg(0,-170,0,0,'#9a5e34','#5a321a');g.beginPath();g.roundRect(-150,-170,300,170,26);g.fill();g.fillStyle='#e0c48c';g.beginPath();g.roundRect(-128,-146,150,122,12);g.fill();for(let i=0;i<7;i++)cz([[-120,-132+i*16],[14,-132+i*16]],4,'#a8804c');g.fillStyle='#ffe8a8';g.fillRect(40,-144,90,46);cz([[70+20*Math.sin(t*.4),-142],[70+20*Math.sin(t*.4),-100]],4,'#c8302c');for(const a of[60,112])el(a,-58,18,18,'#2e1a10');g.restore();rad(x+85*s,y-120*s,170*s,[[0,'rgba(255,226,150,.45)'],[1,'rgba(255,220,140,0)']])};
const dikis=om=>{g.fillStyle='#f6efe2';g.beginPath();g.ellipse(0,om+150,64,42,0,0,PI2);g.fill();g.strokeStyle='#a8743c';g.lineWidth=9;g.stroke();for(let i=0;i<5;i++)el(-24+i*12,om+146+(i%2)*10,6,6,i%2?'#4a8246':'#c8344a')};
const orak=(x,y,s=1)=>()=>{g.strokeStyle='#b8c0c8';g.lineWidth=10*s;g.beginPath();g.arc(x,y,46*s,-2.6,.6);g.stroke();cz([[x+38*s,y+26*s],[x+60*s,y+70*s]],14*s,'#6a4428')};
const deste=(x,y,s=1,k=1)=>(t,u)=>{for(const[a,b,r]of[[-34,8,-.25],[34,8,.25],[0,-14,0],[-16,26,-.1],[18,26,.12]])gul(x+a*s,y+b*s,.62*s,r)(t,u);el(x,y+122*s,20*s,11*s,'#d8b878')};
const vazo=(x,y,s=1)=>(t,u)=>{deste(x,y-190*s,s)(t,u);yol(lg(x-40*s,0,x+40*s,0,'#7aa8b8','#3e6a7c'),()=>{g.moveTo(x-30*s,y-110*s);g.quadraticCurveTo(x-64*s,y-40*s,x-34*s,y);g.lineTo(x+34*s,y);g.quadraticCurveTo(x+64*s,y-40*s,x+30*s,y-110*s)})};
const deve=(x,y,s,c='#7a5638',n=1,dx=260)=>(t,u)=>{for(let i=0;i<n;i++)camel(arasi(x,u)-i*dx,y+(i%2)*12,s,t+i,c)};
const tasko=(x,y,s=1)=>()=>{g.save();g.translate(x,y);g.scale(s,s);const y1=()=>{g.moveTo(-420,0);g.lineTo(-420,-70);g.quadraticCurveTo(0,-330,420,-70);g.lineTo(420,0);g.lineTo(230,0);g.arc(0,0,230,0,Math.PI,true)};yol(lg(0,-260,0,20,'#b8a48c','#6e5c4c'),y1);g.save();g.beginPath();y1();g.clip();const r=rnd(8);for(let i=0;i<90;i++){g.fillStyle=r()>.5?'rgba(255,240,214,.14)':'rgba(30,20,16,.16)';g.fillRect(-420+r()*840,-270+r()*280,54,22)}g.restore();g.strokeStyle='#54463a';g.lineWidth=12;g.beginPath();g.moveTo(-420,-72);g.quadraticCurveTo(0,-332,420,-72);g.stroke();g.restore()};
const tkirik=(x,y,s)=>()=>{g.save();g.globalAlpha*=.55;tasko(x,y,s)();g.restore()};
Object.assign(ZM,{sut:t=>{ZM.har(t);yol(lg(0,1560,0,1920,'#6a9cb0','#2e566e'),()=>{g.moveTo(-200,1640);g.bezierCurveTo(300,1560,700,1740,1300,1640);g.lineTo(1300,2000);g.lineTo(-200,2000)});for(let i=0;i<9;i++)cz([[(i*170+t*60)%1400-160,1730+(i%4)*44],[(i*170+t*60)%1400-90,1730+(i%4)*44]],5,'rgba(230,246,255,.5)')},
col:t=>{sky(HOT);sun(790,930,80,t,.9);dune(ridge(1140,50,5),'#d89a5c','#b87440');dune(ridge(1290,60,12),'#c88648','#9a5e30');dune(ridge(1480,40,3),'#b8743c','#5a3018')},
colg:t=>{night(t);moon(830,820,50);dune(ridge(1400,40,3),'#3a2c50','#120c20')},
revan:t=>{eskisehir(t,AKS,'#c89a78','#7e5644',1);dune(ridge(1420,8,8),'#8a6450','#38221c')},
kis2:t=>{oda(t,{d1:'#4e4a44',d2:'#6a6256'});pencere(110,790,210,270,t,()=>{sky(GECE);stars(t,1)});for(const y of[1180,1330])cz([[620,y],[1300,y]],20,'#3a2a24')},
ist:t=>{sky(t.k||SOGUK);dune(ridge(1060,40,5),'#8a94a4','#6a7484');dune(ridge(1180,24,12),'#8c8c84','#66645c');g.fillStyle=lg(0,900,0,1400,'#d8b48c','#a07858');g.fillRect(-60,1010,420,430);g.fillStyle='#7a3a2c';g.beginPath();g.moveTo(-90,1014);g.lineTo(150,900);g.lineTo(400,1014);g.fill();for(const x of[20,240]){g.fillStyle='#4a5e70';g.beginPath();g.roundRect(x,1110,80,130,[40,40,0,0]);g.fill()}g.fillStyle='#4a2c1c';g.fillRect(130,1240,90,200);g.fillStyle='#f4ead2';el(150,960,34,34,'#4a2c1c');el(150,960,28,28,'#f4ead2');cz([[150,960],[150,940]],5,'#222');cz([[150,960],[166,966]],5,'#222');g.fillStyle='#5a5450';g.fillRect(-200,1440,1500,110);for(let i=0;i<14;i++){g.fillStyle='#4a3426';g.fillRect(-160+i*100,1470,30,80)}cz([[-200,1488],[1300,1488]],9,'#b8bcc4');cz([[-200,1534],[1300,1534]],9,'#b8bcc4');g.fillStyle=lg(0,1550,0,1920,'#a89c88','#4e463c');g.fillRect(-200,1550,1500,900)}});
const tren=(x,s=1,y=1540)=>(t,u)=>{const X=arasi(x,u),yr=Array.isArray(x);g.save();g.translate(X,y);g.scale(s,s);for(let k=0;k<2;k++){const a=-560-k*500;g.fillStyle=lg(0,-260,0,-40,'#5a3a30','#33201c');g.fillRect(a,-270,460,230);g.fillStyle='#22161a';g.fillRect(a-14,-290,488,24);for(let i=0;i<4;i++){g.fillStyle='#ffdf9a';g.fillRect(a+34+i*108,-230,70,80)}for(const q of[80,380])el(a+q,-34,40,40,'#141216')}g.fillStyle=lg(0,-240,0,-60,'#3a3a44','#121218');g.fillRect(-60,-230,330,160);el(270,-150,24,80,'#4a4a56');g.fillStyle='#22222a';g.fillRect(-70,-330,150,270);g.fillStyle='#ffdf9a';g.fillRect(-44,-300,96,80);g.fillStyle='#1c1c24';g.fillRect(190,-320,46,100);el(213,-322,34,12,'#2c2c36');yol('#8a2c2c',()=>{g.moveTo(270,-60);g.lineTo(340,0);g.lineTo(250,0)});for(const[q,r]of[[-10,46],[90,46],[190,46],[262,28]]){el(q,-r+6,r,r,'#141216');el(q,-r+6,r*.6,r*.6,'#7a2424');const a=yr?t*8:0;cz([[q,-r+6],[q+Math.cos(a)*r*.7,-r+6+Math.sin(a)*r*.7]],7,'#c8ccd4')}cz([[-10+20*Math.cos(yr?t*8:0),-30],[190+20*Math.cos(yr?t*8:0),-30]],10,'#c8ccd4');rad(292,-170,260,[[0,'rgba(255,236,170,.8)'],[1,'rgba(255,220,140,0)']]);g.restore();for(let i=0;i<9;i++){const v=(t*.3+i/9)%1;g.save();g.globalAlpha=.6*(1-v);el(X+213*s-(yr?320:60)*v*s,y-(330+280*v)*s,(30+90*v)*s,(24+70*v)*s,'#2c2830');g.restore()}};
const ask=(w,x,s,m,e,y)=>(t,u)=>{KR.ASG=HAS_({});ki(t,u,'ASG',x,s,m,e,y)};
const fes=X=>{yol('#a8202c',()=>{g.moveTo(-54,-44);g.lineTo(-44,-118);g.quadraticCurveTo(0,-130,44,-118);g.lineTo(54,-44);g.quadraticCurveTo(0,-62,-54,-44)});cz([[0,-120],[40,-96],[46,-56]],5,'#1a1418')};
const cantas=om=>{cz([[-50,om+8],[52,om+140]],11,'#5a3420');g.fillStyle='#8a6a44';g.beginPath();g.roundRect(32,om+126,80,66,8);g.fill();g.fillStyle='#6a4c2c';g.fillRect(32,om+126,80,24)};
Object.assign(KR,{ZIY:erk('#2c4a6a','#b83a3a','',{kasket:0,sac:'#22160f',p:.7}),ZIH:{...erk('#7a8c98','','',{kasket:0,sac:'#22160f'}),ten:['#ecd0b8','#c8a088'],kusak:0},FIK:kiz('#b8405a','#2c5a5a','#fdf2e4'),FKY:kiz('#5a4a5a','#4a3a44','#ece6de',{orgu:0,sirma:0,sac:'#b8b0aa',kusak:'#544c5c'}),IMM:{sakal:'#7a6e64',sac:'#6a5e54',ust:k2('#4a5a4a'),kusak:'#8a7a5a',kasket:0,bas:sarik('#f0e8d8','#5a6a5a')},
 DEB:erk('#5a2c24','#c88a34','',{kasket:0,bas:X=>{fes(X);g.fillStyle='#e0c890';g.beginPath();g.ellipse(0,-50,64,16,0,0,PI2);g.fill()},sirma:1,sac:'#1e140e',p:.6}),KKD:erk('#2c2c34','#5a4a3a','#22222a',{sac:'#140e0a'}),FKR:erk('#8a7a5c','#7a5a3c','#8a7a64',{biyik:0}),DSV:kiz('#7a3a6a','#3a5a4a','#fbeee0'),KMT:{...OSM,sirma:1,p:2},
 MEH:erk('#3c6a4a','#b83a3a','',{kasket:0,biyik:0,sac:'#2a1a12',p:.9}),MAN:kiz('#5a4a6a','#4a3a3a','#e8dccc',{orgu:0,sirma:0,sac:'#8a827c',kusak:'#7a5a3a'}),
 SDE:erk('#2c3a5a','#b83a3a','',{kasket:0,sac:'#1e140e',p:.8}),SAR:kiz('#d8a83c','#8a3a2c','#fff4dc',{orgu:0,sac:'#e0a83c',bas:X=>{for(const k of[-1,1])yol(k<0?'#ecbc50':'#d89c34',()=>{g.moveTo(X*.4,-66);g.bezierCurveTo(k*50,-70,k*78,-30,k*70,30);g.bezierCurveTo(k*66,80,k*90,120,k*66,170);g.bezierCurveTo(k*50,130,k*44,80,k*50,30);g.bezierCurveTo(k*50,-10,k*36,-40,X*.4,-44)})},on:om=>{for(const k of[-1,1])for(let i=0;i<8;i++)el(k*58,om+30+i*17,10,12,i%2?'#e8b84c':'#d09a34')}}),SBY:{biyik:0,sakal:'#8a6a3c',sac:'#8a6a3c',kaftan:k2('#4a2c5a'),desen:'#c89a3c',ust:k2('#4a2c5a'),sirma:1,kusak:'#c89a3c',kasket:k2('#6a4a2c')},
 YRD:{...OSM,bas:fes,on:cantas,kolr:'#4a5a7a',kolr2:'#303c56',pant:k2('#3a4660'),p:1.1},GEL:kiz('#8c2c44','#3a4a5a','#f4e8d8')});
const kalaba=(n,y,s,m='se',w='YRD',e={})=>(t,u)=>{for(let i=0;i<n;i++)ki(t,u,w,[40+i*960/n-40,40+i*960/n+90],s,m,[{p:i,bak:.7,...e}],y+(i%2)*46)};
SC.ziya=dizi([
Sn('odg',radyo(800,1640,1.15),(t,u)=>masa(800,1640,420),['FKY',340,1.45,'ag',{golge0:1},1960],nt(780,1300),vg(.4)),
Sn('koy',['ZIY',540,1.42,'mu',{},1920],yz('Karacalar köyü',790),yz('Yozgat',850,'#ffe2a0',44)),
Sn('har',bin('ZIY',[180,760],1740,1.15,'#e6ddd2','mu'),t=>duman(180,1700,t,.4)),
Sn('koa',['ZIY',220,1.25,'uz',{bak:.7},1880],['IMM',540,1.15,'se',{},1840],['FIK',860,1.2,'uz',{bak:-.7},1880]),
(t,u)=>{cam(1.02+.05*u,540,1300);kayan(t);atl([620,760],1740,.95,'#7a4a30',1,1)(t,u);cuval(690,1590,.6)();ki(t,u,'e2',[330,430],1.25,'mu',{},1880)},
Sn('sut',['e1',760,1,'mu',{otur:1},1620],['e3',950,1,'mu',{otur:1},1620],['ZIY',330,1.3,'mu',{yl:-1,yr:1,sol:[-20,150],sag:[100,90],on:om=>{el(100,om+120,56,16,'#c8904c');el(100,om+108,44,20,'#e8c888')}},1880]),
(t,u)=>{cam(1.02+.06*u,540,1300);ZM.har(t);ki(t,u,'ZIY',500,1.4,'mu',{golge0:1,yr:1,sag:[80,130]},1920);yol(lg(0,1700,0,1960,'rgba(110,164,186,.94)','rgba(40,84,108,1)'),()=>{g.moveTo(-200,1720);for(let x=-200;x<1300;x+=40)g.lineTo(x,1716+7*Math.sin(x*.02+t*2));g.lineTo(1300,2100);g.lineTo(-200,2100)});for(const k of[0,1]){g.strokeStyle='rgba(235,248,255,.6)';g.lineWidth=4;g.beginPath();g.ellipse(500,1740,140+k*70+20*Math.sin(t*2),18+k*10,0,0,PI2);g.stroke()}},
Sn('oda',yatak('ZIH'),['ana',900,1.05,'ag',{bak:-.7},1880]),
Sn('odg',yatak('ZIH'),(t,u)=>{g.save();g.globalAlpha=.6*E(.1,.4,u);isikli(790,1250,260,t,.8);ki(t,u,'FIK',790,.8,'uz',{golge0:1},1500);g.restore()}),
Sn('odg',['FIK',340,1.4,'ag',{golge0:1,bak:-.7},1940],['IMM',800,1.3,'uz',{bak:-.6},1920],vg(.45)),
Sn('odg',['FIK',220,1.2,'se',{otur:1,iy:5,on:dikis},1820],['IMM',560,1.15,'!se',{bak:.6},1850],['e2',880,1.2,'uz',{bak:-.6},1870]),
(t,u)=>{cam(1.04+.08*u,540,1350);ZM.odg(t);karart(.2);ki(t,u,'FIK',540,1.7,'uz',{golge0:1,goz:1.2,on:dikis,kas:1.3},2060);const v=E(.25,.6,u);el(610,1500+360*v,20,15,'#d8dce4',v*4);vign(.5)},
Sn('gec',['FIK',540,1.42,'!ag',{golge0:1},1930],['k1',200,1.02,'uz',{},1840],['k2',890,1.02,'uz',{},1840],nt(540,1200)),
Sn('aks',isk(540,1300,520,.5),['FIK',540,1.6,'uz',{golge0:1,yas:1},2020],yz('Fikriye',790,'#ffe2a0',78,.35))],
Sn('aks',atl(760,1760,.95,'#e6ddd2'),['FIK',330,1.4,'ag',{golge0:1},1940],nt(620,1350)));
SC.drama=dizi([
Sn('dag',['DEB',330,1.45,'se',{golge0:1,yr:1,sag:[120,70],on:om=>tuf(0,om+230,.7,-.7)(0)},1960],kese(470,1520,.55),['FKR',820,1.25,'uz',{bak:-.7},1900]),
Sn('dag',['DEB',540,1.65,'se',{golge0:1,kas:-.3},2040],yz('Debreli Hasan',790,'#ffe2a0',70)),
Sn('aks',(t,u)=>{evler(17,1430,'#c8a08c','#7a5450',1,.8);minare(330,1430,260);minare(800,1430,230);dune(ridge(1430,8,8),'#6a4854','#1a1020')},yz('Drama',1010,'#fff',72)),
Sn('kis2',['KMT',780,1.4,'!kz',{yl:-1,sol:[-120,40]},1920],ask(0,300,1.35,'kz',{bak:.6},1920)),
(t,u)=>{cam(1.03+.05*u,540,1300);ZM.kis2(t);karart(.4);KR.ASG=HAS_({});ki(t,u,'ASG',360,1.5,'uz',{golge0:1,goz:1.2},1980);yol('#a8202c',()=>{g.moveTo(690,1790);g.lineTo(780,1770);g.lineTo(800,1830);g.lineTo(700,1850)});duman(720,1500,t,.5);const k=E(.1,.14,u)*(1-E(.14,.32,u));g.fillStyle=`rgba(255,240,200,${k})`;g.fillRect(-200,-300,1500,2500);vign(.6)},
Sn('gec',ask(0,[240,800],1.3,'uz',t=>({yuru:t*8,egil:.08}),1880),vg(.4)),
Sn('dag',['DEB',300,1.35,'se',{},1900],['FKR',800,1.25,'uz',{bak:-.6},1900]),
Sn('yol',(t,u)=>inek(730,1800,.95,t,'#a86a3c','#6a3e22',1),['FKR',300,1.35,'uz',{yr:1,sag:[110,90]},1900],(t,u)=>cz([[470,1580],[590,1590]],6,'#8a6a44')),
Sn('dag',['DEB',290,1.35,'!mu','R',1900],kese(545,1560,.7),['FKR',800,1.3,'mu',{bak:-.6,yl:-1,sol:[-110,90]},1900]),
Sn('koy',['FKR',360,1.15,'mu',{},1840],['k1',560,1.1,'mu',{bas:duvak},1840],davulcu(860,1840,1.05),['iht',130,1,'mu'],kpl(460,1180)),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.irm(t);tasko(540,1640,1.05)();ki(t,u,'e2',[430,560],.52,'mu',{golge0:1},1370);ki(t,u,'FKY',[300,420],.5,'mu',{golge0:1},1400)},
Sn('koa',['DSV',720,1.3,'ag',{bak:.6},1890],['DEB',[380,180],1.35,'uz',{bak:-.7},1910],vg(.35)),
Sn('dag',['DEB',[420,760],.85,'uz',{sirt:1},1680],krd(.15),vg(.5)),
Sn('aks',()=>kaya(540,1780,1),isk(540,1600,300,.4),vg(.5)),
Sn('ira',tasko(540,1640,.95),(t,u)=>{g.save();g.globalAlpha=.6;ki(t,u,'DEB',540,1.2,'uz',{golge0:1},1880);g.restore()}),
Sn('dag',['DEB',540,1.6,'se',{golge0:1,kas:mix(.8,-.6,.5)},2020],yz('Kahraman mı?',790,'#ffe2a0',64,.1),yz('Eşkıya mı?',870,'#fff',64,.4))],
Sn('ira',tasko(620,1600,.9),['DEB',250,1.3,'uz',{golge0:1},1920],nt(660,1250)));
SC.kirmizi_gul=dizi([
Sn('koa',['MAN',330,1.45,'uz',{golge0:1},1940],deste(790,1500,1.6),vg(.4)),
Sn('koy',['MAN',350,1.25,'mu',{},1880],['MEH',700,1.35,'mu',{bak:-.5},1910],yz('Erzurum',790)),
Sn('oda',['MAN',330,1.3,'mu','R',1890],['MEH',690,1.35,'mu',{bak:-.6,yl:-1,sol:[-90,80]},1900],isk(520,1300,380,.4)),
Sn('kog',(t,u)=>{for(const x of[120,300,860,1000])deste(x,1560,.9)(t,u)},['MEH',[420,660],1.35,'mu',{yr:1,sag:[70,80],on:om=>deste(110,om+20,.7)(0,0)},1900]),
Sn('odg',(t,u)=>masa(730,1640,480),vazo(730,1640,1.15),['MAN',320,1.4,'mu',{golge0:1,bak:.7},1940]),
Sn('yol',deve([700,860],1760,.95,'#7a5638',2,330),['MEH',[260,420],1.2,'mu',{},1890],yz('Revan yolu',1000)),
Sn('koy',['MAN',300,1.35,'uz',{yr:1,sag:[110,70]},1900],(t,u)=>{el(480,1500,34,40,'#b8743c');for(let i=0;i<12;i++){const v=(t*.8+i/12)%1;el(520+180*v,1500+260*v*v,7,11,'#bfe4f4')}},['MEH',[740,900],1.15,'uz',{},1840]),
Sn('revan',deve([420,560],1800,.7,'#4a3428',2,300),t=>duman(300,1330,t,.7),t=>duman(800,1300,t+2,.7),krd(.15),yz('Revan',960)),
(t,u)=>{cam(1.02+.06*u,540,1300);const k=E(.5,.65,u);ZM.colg(t);g.save();g.globalAlpha=1-k;tent(760,1560,1,t);ki(t,u,'MEH',340,1.35,'uz',{golge0:1,ter:1,hasta:1,goz:.6,basr:.1},1920);g.restore();if(k>0){g.save();g.globalAlpha=k;kabir(540,1720,1.1);g.restore()}vign(.5)},
Sn('koa',['MAN',300,1.35,'uz',{bak:.8},1900],deve([1000,820],1740,.6,'#3e2a26',2,-280)),
Sn('koa',['MAN',260,1.35,'ag',{bak:.8,goz:1.2},1900],['e1',660,1.15,'uz',{},1850],['e3',890,1.15,'uz',{},1850],krd(.15)),
Sn('dag',['MAN',[260,640],1.3,'ag',{yr:1,sag:[70,80],on:om=>deste(110,om+20,.7)(0,0)},1900],vg(.4)),
Sn('dag',['MAN',540,1.45,'!ag',{golge0:1,on:om=>deste(0,om+70,.9)(0,0)},1960],nt(720,1250),krd(.12)),
Sn('aks',isk(540,1450,460,.6),deste(540,1500,2))],
Sn('dag',['MAN',330,1.4,'ag',{golge0:1},1940],deste(780,1500,1.5),nt(700,1250)));
SC.sari_gelin=dizi([
Sn('ira',['SDE',310,1.45,'uz',{golge0:1},1950],['SAR',780,1.4,'uz',{golge0:1},1950]),
Sn('irm',['SDE',[180,360],1.3,'se',{goz:1.1},1900],['SAR',820,1.15,'mu',{bak:-.4},1860],yz('Çoruh boyu',1000)),
Sn('irm',isk(540,1150,520,.8),['SAR',540,1.7,'mu',{golge0:1,bak:.1},2050]),
Sn('kon',['SBY',340,1.3,'se',{},1890],['SAR',720,1.25,'mu',{bak:-.5},1880]),
Sn('oda',['SDE',260,1.3,'!uz','R',1890],['iht',620,1.2,'!kz',{},1870],['ana',880,1.15,'uz',{},1870]),
Sn('oda',['iht',540,1.6,'!kz',{golge0:1,yr:1,sag:[60,-20]},2020],vg(.4)),
Sn('kog2',['SDE',280,1.3,'uz',{bak:.7},1900],['SBY',780,1.38,'!kz',{bak:-.7,yl:-1,sol:[-120,40]},1910]),
Sn('gec',['SAR',[380,740],1.2,'se',t=>({yuru:t*7}),1890],['SDE',[180,540],1.28,'se',t=>({yuru:t*7+1}),1900]),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.gec(t);for(let i=0;i<4;i++)karalti(120+i*110+40*u,1700+(i%2)*40,.75,t,1,i);for(let i=0;i<3;i++)isikli(200+i*140+50*u,1460,90,t+i,.9);ki(t,u,'SDE',[720,860],1,'uz',t=>({yuru:t*8}),1870);ki(t,u,'SAR',[860,1000],.95,'uz',t=>({yuru:t*8+1}),1870)},
Sn('dag',kbr(790,1720,1),['SAR',360,1.45,'ag',{golge0:1,ortu:'#3a3040',ortu2:'#241c2c'},1950],vg(.5)),
Sn('yay',(t,u)=>ki(t,u,'e1',200,1.15,'mu',{...sazcal(t)},1860),['k2',540,1.15,'!mu',{},1860],(t,u)=>ki(t,u,'KZN',880,1.15,'mu',{...sazcal(t),ac:soyle(t)},1860),nt(540,1180)),
Sn('aks',isk(540,1300,500,.6),['k1',230,1.05,'mu'],['e2',440,1.1,'mu'],['nin',650,1.05,'mu'],['e3',860,1.1,'mu'],nt(540,1200)),
Sn('irg',['SDE',240,1.25,'uz',{bak:.7},1890],['SAR',860,1.2,'uz',{bak:-.7},1880],(t,u)=>{yol(lg(0,1500,0,1960,'#3a4a7a','#121a3c'),()=>{g.moveTo(470,1500);g.lineTo(610,1500);g.lineTo(700,2000);g.lineTo(380,2000)})}),
Sn('oda',(t,u)=>ki(t,u,'KZN',540,1.5,'uz',{otur:1,...sazcal(t),ac:soyle(t)},1880),nt(620,1200)),
Sn('aks',isk(540,1300,480,.5),['SAR',540,1.6,'uz',{golge0:1},2030])],
Sn('ira',['SAR',330,1.4,'ag',{golge0:1},1950],nt(680,1350)));
SC.yemen=dizi([
Sn('koa',kalaba(6,1560,.55),['MAN',540,1.4,'uz',{golge0:1,sirt:0},1960],vg(.3)),
Sn('col',(t,u)=>{tasev(640,1420,260,200,'#c89868','#8a5c38',0,t,{pen:[.3],kapi:.6,baca:0});minare(600,1420,260,'#c89868')},['YRD',300,1.35,'uz',{ter:1},1910],yz('Yemen',1000,'#fff',76)),
Sn('kog',['e1',540,1.25,'!se',{yl:1,yr:1,sol:[40,90],sag:[-40,90],on:om=>kagit(0,om+120,.9,0)},1890],['iht',180,1.1,'uz'],['MAN',820,1.1,'uz'],['coc',980,.85,'uz']),
Sn('yol',kalaba(5,1800,.95),yz('Muş',1000)),
Sn('kis2',(t,u)=>{masa(540,1600,720);g.save();g.translate(360,1580);fes(0);g.restore();for(const x of[600,740])yol('#3a2418',()=>{g.moveTo(x-50,1600);g.lineTo(x-50,1520);g.lineTo(x,1520);g.lineTo(x+10,1560);g.quadraticCurveTo(x+66,1566,x+66,1600)})},isk(540,1480,420,.35)),
Sn('col',kalaba(4,1800,1,'uz','YRD',{ter:1,egil:.05}),vg(.3)),
Sn('colg',t=>tent(780,1540,1.1,t),['YRD',300,1.3,'uz',{otur:1,ter:1,hasta:1,goz:.6,basr:.1},1860],['YRD',560,1.05,'uz',{otur:1,uyku:.8,p:3},1800],vg(.5)),
Sn('koy',['MAN',[240,360],1.3,'uz',{goz:1.15},1900],['GEL',[60,160],1.15,'uz',{},1880],['e2',860,1.2,'du',{bak:-.6},1880]),
Sn('odg',(t,u)=>masa(760,1640,420),(t,u)=>mum(860,1640,1,t),['MAN',340,1.4,'uz',{golge0:1},1950],kgt(700,1610,.7,1.2)),
(t,u)=>{cam(1.02+.08*u,700,1350);sky(GECE);stars(t,1);tasev(260,1720,640,560,'#6a5a5c','#3a2e38',1,t,{pen:[.12],kapi:.5});dune(ridge(1716,8,8),'#2a2440','#0a0814');yol('#ffce7a',()=>{g.moveTo(700,1720);g.lineTo(700,1480);g.lineTo(740,1490);g.lineTo(740,1720)});isikli(720,1600,300,t,.7);vign(.4)},
Sn('aks',['iht',300,1.3,'!mu','R',1890],['e1',780,1.35,'!mu','L',1900],yz('Muş mu, Huş mu?',800,'#ffe2a0',66)),
Sn('aks',(t,u)=>{evler(33,1440,'#a08098','#5c4664',1,1);minare(300,1440,220);dune(ridge(1440,8,8),'#6a5c74','#241c30')},yz('Elazığ',1010,'#fff',72)),
Sn('koa',['MAN',170,1.1,'uz'],['nin',400,1.15,'ag'],['ana',650,1.12,'uz'],['GEL',900,1.12,'ag'],vg(.35)),
Sn('colg',(t,u)=>{for(const[x,y,s]of[[250,1680,.7],[540,1620,.55],[820,1700,.75]])kabir(x,y,s);direk(540,1560,420,190,t)},isk(540,1450,420,.4))],
Sn('col',['YRD',330,1.4,'uz',{golge0:1},1950],nt(680,1300)));
const bekle=(m='uz',y=1840)=>(t,u)=>{[['MAN',150,1.1],['GEL',360,1.1],['nin',570,1.08],['coc',740,.85],['k2',920,1.08]].forEach(([w,x,s],i)=>ki(t,u,w,x,s,m,{bak:.7,p:i},y+(i%2)*40))};
SC.kara_tren=dizi([
Sn('ist',tren([-300,620],.95),bekle('se')),
Sn('ist',tren(720,1),ask(0,250,1.15,'mu',{},1880),ask(0,470,1.1,'mu',{p:2},1840),['GEL',820,1.15,'uz',{},1880],yz('1914-1918',830,'#ffe2a0',62)),
Sn('ist',tren([700,1700],.95),bekle()),
Sn('ist',['MAN',330,1.35,'uz',{bak:.7},1910],['e1',740,1.3,'se',{bak:-.6,kasket:k2('#22283c'),ust:k2('#22283c')},1910]),
Sn('ist',tren(780,.95),ask(0,300,1.3,'!uz',{basr:.08,on:om=>cz([[-60,om+30],[40,om+170]],24,'#f4ece0')},1910),['MAN',760,1.2,'uz',{bak:-.7},1890]),
Sn('ist',(t,u)=>{[['MAN',200],['GEL',470],['nin',760]].forEach(([w,x],i)=>ki(t,u,w,x,1.15,'uz',{otur:i!=1,bak:.8,p:i},1840))},ky(60)),
Sn('ist',(t,u)=>{for(let i=0;i<9;i++){const v=(t*.14+i/9)%1;g.save();g.globalAlpha=.7*(1-v);el(980-160*v,1200-240*v,24+60*v,18+46*v,'#2c2830');g.restore()}},bekle('se')),
Sn('ist',tren(860,1),ask(0,400,1.25,'mu',{yl:-1,sol:[-90,80]},1890),['MAN',220,1.2,'mu',{yas:1,yr:1,sag:[100,60]},1890]),
Sn('ist',tren(860,1),bekle('ag',1880),krd(.15)),
Sn('ist',['GEL',300,1.3,'mu',{on:om=>kagit(0,om+120,.8,.1)},1900],['nin',780,1.3,'ag',{on:om=>kagit(0,om+120,.8,-.1)},1900]),
Sn('ist',['MAN',540,1.55,'uz',{golge0:1,goz:.9},2010],krd(.2),vg(.5)),
Sn('ist',bekle('se'),(t,u)=>sun(860,960,60,t,.6)),
Sn('ist',tren([200,900],1.15,1600),krd(.35),vg(.5)),
Sn('ist',(t,u)=>{g.save();g.globalAlpha=.55;KR.ASG=HAS_({});ki(t,u,'ASG',760,1.3,'mu',{golge0:1},1900);g.restore()},['MAN',330,1.35,'ag',{golge0:1},1920],isk(760,1400,360,.5))],
Sn('ist',tren([300,900],.95),['MAN',250,1.25,'ag',{golge0:1},1920],nt(620,1250)));
