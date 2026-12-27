// Türkülerin Hikâyeleri 37-42: Kiziroğlu, Mihriban, İzmir'in Kavakları, Ordu'nun Dereleri, Gesi Bağları, Arda Boyları (metinler 27.12.2026'da onaylandı). Kan ve yara gösterilmez. Karakoç ve Musa Eroğlu'nun kendilerine benzeyen çizimi yapılmaz.
const kalpak=(c='#3a2c24')=>X=>{yol(lg(-70,-140,70,-40,c,k2(c,.6)[1]),()=>{g.moveTo(-68,-36);g.lineTo(-74,-110);g.quadraticCurveTo(0,-146,74,-110);g.lineTo(68,-36);g.quadraticCurveTo(0,-56,-68,-36)});for(let i=0;i<16;i++)el(-60+(i*37)%122,-104+(i*23)%56,8,6,'rgba(255,240,220,.09)')};
const efebas=X=>{yol('#a8202c',()=>{g.moveTo(-50,-60);g.lineTo(-40,-124);g.quadraticCurveTo(0,-134,40,-124);g.lineTo(50,-60)});g.fillStyle='#e6c04c';g.beginPath();g.ellipse(0,-58,68,22,0,0,PI2);g.fill();for(let i=0;i<9;i++){el(-60+i*15,-40+5*Math.sin(i),6,8,['#d8483c','#f4ead4','#3c7a5a'][i%3])}cz([[0,-126],[36,-104],[44,-64]],5,'#1a1418')};
const efeon=om=>{for(const k of[-1,1])cz([[k*62,om+4],[-k*50,om+158]],13,'#4a2c18');for(let i=0;i<6;i++){el(-52+i*20,om+22+i*24,6,9,'#d8ac4c');el(52-i*20,om+22+i*24,6,9,'#d8ac4c')}g.fillStyle='#5a3018';g.fillRect(-70,om+168,140,34);cz([[-30,om+176],[34,om+150]],12,'#e0c48c')};
const cit=(y=1500,x0=560,x1=1100)=>t=>{for(let x=x0;x<x1;x+=70)cz([[x,y+120],[x,y-60]],14,'#6a4a2c');cz([[x0-10,y-30],[x1,y-30]],9,'#7a5634');['#f4f0e8','#c8dce8','#f0c8c8','#f4ead0','#d8e4c8'].forEach((c,i)=>{const x=x0+20+i*92,w=6*Math.sin(t*2+i);if(x>x1-60)return;yol(lg(0,y-34,0,y+90,c,k2(c,.82)[1]),()=>{g.moveTo(x,y-34);g.lineTo(x+68,y-34);g.quadraticCurveTo(x+72+w,y+30,x+66+w,y+84);g.lineTo(x+4+w,y+88);g.quadraticCurveTo(x+6+w,y+30,x,y-34)})})};
const zerdali=(x,y,s=1)=>t=>{agac(x,y,s,t,'#6c9a48','#3c6a30');for(const[a,b]of[[-140,-330],[-60,-420],[40,-470],[120,-380],[90,-310],[-100,-280],[10,-350],[-20,-290]])el(x+(a+5*Math.sin(t+a))*s,y+b*s,16*s,17*s,'#f0983c')};
const asma=(x,y,s=1)=>t=>{g.save();g.translate(x,y);g.scale(s,s);cz([[0,0],[-6,-60],[8,-120]],16,'#5a3a24');for(let i=0;i<9;i++)el(-70+(i*53)%150,-90-(i*37)%80+3*Math.sin(t+i),36,27,i%2?'#6c9a48':'#4e7a38',i);for(const[a,b]of[[-44,-70],[30,-60],[66,-86]])for(let j=0;j<8;j++)el(a+(j%3-1)*13+(j>5?6:0),b+Math.floor(j/3)*14,8.5,9,j%2?'#5a2c68':'#74408a');g.restore()};
const gurbetb=om=>{cz([[-50,om+10],[56,om+150]],10,'#5a3420');g.fillStyle='#8a4a2c';g.fillRect(36,om+136,74,62)};
const lambag=(x,y,s=1)=>t=>{g.save();g.translate(x,y);g.scale(s,s);yol('#b8863c',()=>{g.moveTo(-46,0);g.lineTo(46,0);g.lineTo(30,-24);g.quadraticCurveTo(54,-70,20,-86);g.lineTo(-20,-86);g.quadraticCurveTo(-54,-70,-30,-24)});g.fillStyle='rgba(255,240,210,.28)';g.beginPath();g.moveTo(-22,-86);g.bezierCurveTo(-60,-150,-26,-190,-18,-260);g.lineTo(18,-260);g.bezierCurveTo(26,-190,60,-150,22,-86);g.fill();const f=1+.12*Math.sin(t*8);el(3*Math.sin(t*6),-122,12,32*f,'#ffb040');el(3*Math.sin(t*6),-114,6,17,'#fff4c0');g.restore();isikli(x,y-120*s,420*s,t,.6)};
const defter=(x,y,s=1)=>(t,u)=>{g.save();g.translate(x,y);g.scale(s,s);yol('#f6ecd4',()=>{g.moveTo(-170,-14);g.quadraticCurveTo(-90,-44,0,-14);g.quadraticCurveTo(90,-44,170,-14);g.lineTo(196,44);g.quadraticCurveTo(100,14,0,44);g.quadraticCurveTo(-100,14,-196,44)});cz([[0,-14],[0,44]],4,'#a88c64');for(let i=0;i<4;i++){const k=E(i*.18,i*.18+.2,u);cz([[-150+i*-4,-2+i*11],[-150+120*k,-8+i*11]],3.5,'#4a3a5a')}g.restore()};
Object.assign(ZM,{kar:t=>{sky(TAN);dag(200,1230,460,420,'#8a94b4','#5c688c');dag(820,1230,520,470,'#7c88ac','#525e84');for(const[x,y,w]of[[200,810,100],[820,760,110]])yol('#f4f6fa',()=>{g.moveTo(x,y);g.lineTo(x+w*.62,y+120);g.lineTo(x+w*.2,y+84);g.lineTo(x-w*.1,y+130);g.lineTo(x-w*.62,y+110)});dune(ridge(1200,30,5),'#a8a878','#7c805c');dune(ridge(1330,18,12),'#c0a868','#54482c')},
bag:t=>{sky(TAN);dune(ridge(1060,56,5),'#a88c9a','#8a6a70');dune(ridge(1190,34,12),'#8c9464','#64703f');evler(44,1250,'#d8b890','#a07c60',0,.5,560,980);dune(ridge(1250,12,3),'#a0965c','#4c4426');for(let j=0;j<3;j++)for(let i=0;i<7-j;i++)asma(40+i*(170+j*40)-j*30,1390+j*110,.55+j*.18)(t)},
bax:t=>{sky(AKS);stars(t,.3);dune(ridge(1060,56,5),'#7a5468','#543a50');dune(ridge(1190,34,12),'#5c5048','#3c3630');dune(ridge(1250,12,3),'#54443c','#1c1614');for(let j=0;j<3;j++)for(let i=0;i<7-j;i++)asma(40+i*(170+j*40)-j*30,1390+j*110,.55+j*.18)(t);karart(.16)},
der:t=>{sky(GUNDUZ);dag(200,1230,480,330,'#5c8a6c','#3c6450');dag(840,1230,520,380,'#4e7c60','#345a48');dune(ridge(1190,30,5),'#5c9050','#3c6a3a');for(const[x,s]of[[60,.6],[1000,.7]])agac(x,1400,s,t,'#4a7e3c','#2c5628');dune(ridge(1360,16,9),'#6c9c50','#2e5228');yol(lg(0,1360,0,1960,'#8ac0cc','#2c6480'),()=>{g.moveTo(500,1360);g.bezierCurveTo(420,1460,640,1520,420,1660);g.bezierCurveTo(280,1760,260,1840,160,2000);g.lineTo(700,2000);g.bezierCurveTo(660,1840,760,1740,720,1640);g.bezierCurveTo(690,1540,560,1460,540,1360)});for(let i=0;i<9;i++){const v=(t*.16+i/9)%1;cz([[mix(520,430,v)+30*Math.sin(i*2),1380+520*v],[mix(520,430,v)+30*Math.sin(i*2)+40*v+10,1384+520*v]],4,'rgba(240,250,255,.6)')}},
dek:t=>{ZM.der(t);g.fillStyle='rgba(40,20,60,.42)';g.fillRect(-200,-300,1500,2500)}});
Object.assign(KR,{KRG:{...erk('#7a2c24','#c88a34','',{kasket:0,sac:'#1c120c',sirma:1}),bas:kalpak('#5a3a24'),p:.5},KZR:{...erk('#24506a','#b83a3a','',{kasket:0,sac:'#2a1a12',sirma:1}),bas:kalpak('#d8ccb8'),p:1.7},
 SAI:erk('#5a4a3c','','',{kasket:0,kusak:0,biyik:0,sac:'#1c140f',kolr:'#e8e0d0',kolr2:'#c0b49c',pant:k2('#3c3a46'),p:.6}),SAY:erk('#4a4a54','','',{kasket:0,kusak:0,biyik:0,sac:'#c8c2ba',kolr:'#e8e0d0',kolr2:'#c0b49c',pant:k2('#3c3a46'),p:.6}),MHB:kiz('#4a6a9a','#c86a7a','#f4ecf4',{sac:'#c88a44',sirma:0}),
 EFE:erk('#1f3a6a','#b83a3a','',{kasket:0,bas:efebas,on:efeon,sirma:1,sac:'#1c120c',p:.7}),EF2:erk('#3a5a3a','#c88a34','',{kasket:0,bas:efebas,on:efeon,sirma:1,sac:'#3a2416',p:2}),EFB:erk('#5a2c3a','#8a5a34','',{kasket:0,bas:efebas,on:efeon,sirma:1,sac:'#6a5e54',p:3}),ZAP:{...OSM,bas:fes,kolr:'#3a4466',kolr2:'#262e48',pant:k2('#2c3450'),p:1},
 OMH:erk('#3c5a7a','#c88a34','#4a4440',{sirma:1,biyik:0,p:.4}),OHC:kiz('#3c7a5a','#c84a5a','#fbeee0'),OHY:kiz('#3c6a54','#8a4a50','#ece6de',{sac:'#c8c0b8',orgu:0,sirma:0}),OAN:kiz('#5a4a5a','#4a3a44','#e8e4de',{orgu:0,sirma:0,sac:'#c8c0b8',ten:['#e4b490','#c08a68']}),
 GGE:kiz('#c8384c','#2c5a7a','#fbf0e0'),GGD:kiz('#c8384c','#2c5a7a','#fbf0e0',{bas:duvak}),GKO:erk('#4a3a34','#6a4a3a','#3c3836',{p:2}),
 REC:erk('#7a3a2c','#e0a63c','',{kasket:0,bas:fes,sac:'#1e140e',p:.6}),ZEY:kiz('#d0683c','#3a4a7a','#fbf0e0'),ZED:kiz('#d0683c','#3a4a7a','#fbf0e0',{bas:duvak}),ISM:erk('#5a2c5a','#e0c04c','',{kasket:0,bas:fes,sirma:1,sac:'#2a1a12',p:2.2}),AGA:{sakal:'#8a7e74',sac:'#7a6e66',kaftan:k2('#5a2c34'),desen:'#c89a3c',ust:k2('#5a2c34'),sirma:1,kusak:'#c89a3c',kasket:0,bas:fes}});
const gures=(t,u,a,b,x=540,y=1880)=>{const d=.03*Math.sin(t*3);ki(t,u,a,x-165,1.24,'kz',{egil:.09+d,bak:.8,yr:1,sag:[120,40],yl:-1,sol:[90,60],ter:1},y);ki(t,u,b,x+165,1.24,'kz',{egil:-.09+d,bak:-.8,yl:-1,sol:[-120,40],yr:1,sag:[-90,60],ter:1},y)};
const yere=(w,x,y,s)=>(t,u)=>{g.save();g.translate(x,y);g.rotate(-1.35);ki(t,0,w,0,s,'uz',{golge0:1,bak:.3,yl:-1,yr:1,sol:[-80,80],sag:[80,80]},300*s);g.restore()};
SC.kizir=dizi([
Sn('kar',(t,u)=>ki(t,u,'KRG',300,1.4,'!mu',{golge0:1,...sazcal(t)},1950),['KZR',780,1.4,'mu',{golge0:1,bak:-.6},1950]),
Sn('dag',bin('KRG',[300,560],1800,1.3,'#8c929c','se'),yz('Köroğlu',800,'#ffe2a0',76)),
Sn('kar',bin('KZR',540,1800,1.3,'#5a3422','mu',{},0),yz('Kiziroğlu Mustafa Bey',790,'#ffe2a0',64),yz('Susuz, Kars',850)),
Sn('kar',bin('KZR',[60,980],1760,1.1,'#5a3422','se',{egil:.1}),(t,u)=>{for(let i=0;i<8;i++){const v=(t*.8+i/8)%1;g.save();g.globalAlpha=.4*(1-v);el(mix(60,980,u)-180-160*v,1760-30*v,20+40*v,12+24*v,'#d8c8a0');g.restore()}},yz('Alapaça',820)),
Sn('kar',bin('KRG',250,1790,1,'#8c929c','kz',{},0),bin('KZR',830,1790,1,'#5a3422','kz',{},0,-1)),
Sn('kar',bin('KZR',[420,820],1660,.85,'#5a3422','se',{egil:.1}),bin('KRG',[100,420],1830,1,'#8c929c','uz',{egil:.1,ter:1})),
(t,u)=>{cam(1.03+.05*u,540,1300);ZM.kar(t);gures(t,u,'KRG','KZR');for(let i=0;i<8;i++){const v=(t*.5+i/8)%1;g.save();g.globalAlpha=.4*(1-v);el(540+(i-4)*70,1880-40*v,30+30*v,14+16*v,'#d8c8a0');g.restore()}},
Sn('kar',yere('KRG',440,1700,1.05),['KZR',850,1.25,'se',{bak:-.8,egil:-.05},1890]),
Sn('kar',yere('KRG',430,1710,1),['KZR',800,1.35,'se',{bak:-.8,golge0:1},1920],['e1',330,.7,'se',{goz:1.2},1500],['e2',960,.75,'se',{goz:1.2},1620],krd(.2),vg(.5)),
Sn('kar',(t,u)=>{ki(t,u,'KRG',320,1.28,u>.5?'mu':'uz',{bak:.7,egil:mix(-.35,0,E(.2,.7,u)),yr:1,sag:[110,60]},1900);ki(t,u,'KZR',740,1.32,'mu',{bak:-.7,yl:-1,sol:[-110,60]},1900)},isk(540,1450,300,.4)),
Sn('oda',(t,u)=>ki(t,u,'KRG',540,1.5,'!mu',{otur:1,...sazcal(t)},1880),nt(700,1200)),
Sn('oda',(t,u)=>ki(t,u,'KRG',300,1.25,'!mu',{otur:1,...sazcal(t),ac:soyle(t)},1870),['e1',640,1.1,'mu',{otur:1},1830],['iht',880,1.1,'mu',{otur:1},1850],nt(420,1200)),
Sn('kar',['KRG',370,1.35,'mu',{yr:1,sag:[90,60]},1910],['KZR',700,1.35,'mu',{bak:-.6,yl:-1,sol:[-90,60]},1910],isk(540,1300,420,.4)),
Sn('aks',bin('KZR',300,1780,.95,'#5a3422','mu',{},0),bin('KRG',760,1780,.95,'#8c929c','mu',{},0),isk(540,1300,460,.4))],
Sn('kar',(t,u)=>ki(t,u,'KRG',330,1.4,'!mu',{golge0:1,...sazcal(t),ac:soyle(t)},1940),nt(660,1250)));
SC.mihriban=dizi([
Sn('odg',(t,u)=>masa(640,1660,640),defter(560,1650,1),lambag(860,1660,1),['SAI',240,1.4,'uz',{golge0:1,bak:.7},1950]),
Sn('koy',['SAI',330,1.3,'uz',{bak:.7},1890],['MHB',[760,960],1.2,'uz',{bak:-.6},1870],yz('Maraş',820)),
(t,u)=>{cam(1.03+.07*u,540,1350);ZM.odg(t);ki(t,u,'SAI',400,1.45,'uz',{golge0:1,bak:.6,iy:5},1960);g.fillStyle='#6a4428';g.fillRect(-200,1680,1500,500);g.fillStyle='#84583a';g.fillRect(-200,1664,1500,26);defter(500,1740,1.3)(t,u);lambag(860,1690,1.1)(t);yz('1960',800,'#ffe2a0',72)(t,u)},
Sn('dag',(t,u)=>ki(t,u,'KZN',540,1.45,'mu',{...sazcal(t),ac:soyle(t)},1960),nt(700,1200)),
Sn('koa',['e1',170,1.08,'!se'],['k1',400,1.08,'!se'],['e2',660,1.08,'!se'],['k2',890,1.08,'!se'],(t,u)=>{for(let i=0;i<4;i++)txt('?',200+i*230,1140+20*Math.sin(t*2+i*2),F(110),'#ffe2a0',.9)}),
(t,u)=>{cam(1.02+.05*u,540,1300);dream(t,'#1a2050','#5a4a92','#e0a8a0');const k=E(.42,.55,u);g.save();g.globalAlpha=1-k;davulcu(180,1780,.9)(t,u);ki(t,u,'SAI',430,1.2,'mu',{bak:.6},1860);ki(t,u,'MHB',760,1.18,'mu',{bak:-.6},1860);g.restore();g.save();g.globalAlpha=k;for(let i=0;i<7;i++)kagit(200+i*115,1360+60*Math.sin(t+i*1.7)+(i%2)*160,1.1,.3*Math.sin(t*.7+i));g.restore()},
Sn('odg',['SAY',540,1.6,'!uz',{golge0:1},2020],isk(540,1300,360,.35)),
Sn('odg',lambag(820,1660,1.1),['SAY',380,1.5,'uz',{golge0:1,yr:1,sag:[-26,30],goz:.5},1970],vg(.4)),
Sn('oda',['e3',300,1.3,'!se',{yr:1,sag:[90,-20]},1890],['ana',560,1.2,'uz',{},1880],['e2',830,1.25,'se',{},1890]),
Sn('aks',defter(540,1640,1.7),isk(540,1600,460,.5),yz('2012',860,'#ffe2a0',70)),
(t,u)=>{cam(1.02+.05*u,540,1300);dream(t,'#1a2050','#5a4a92','#e0a8a0');isikli(700,1350,420,t,.7);g.save();g.globalAlpha=.75;ki(t,u,'MHB',720,1.2,'mu',{golge0:1,sirt:0,bak:-.3},1820);g.restore();ki(t,u,'SAY',320,1.4,'mu',{golge0:1,bak:.6},1940);zerre(t,16)},
Sn('gec',lambag(540,1700,1.6),(t,u)=>krd(.15)()),
Sn('aks',isk(540,1300,480,.6),['MHB',540,1.6,'mu',{golge0:1},2020])],
Sn('gec',(t,u)=>ki(t,u,'KZN',340,1.35,'uz',{golge0:1,...sazcal(t),ac:soyle(t)},1930),lambag(820,1720,1.2),nt(620,1250)));
SC.kavak=dizi([
Sn('dag',['EFE',540,1.6,'se',{golge0:1,kas:-.3},2030]),
Sn('koy',['EFE',540,1.45,'se',{},1930],yz('Çakırcalı Mehmet Efe',780,'#ffe2a0',62),yz('Ödemiş',840,'#fff',48)),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.koa(t);ki(t,u,'EFB',760,1.35,'se',{bak:-.6},1900);ki(t,u,'coc',480,.95,'uz',{bak:.5},1860);karalti(170,1900,1.1,t,1,3);krd(.12)();vign(.5)},
Sn('dag',['EFE',[260,640],1.35,'kz',{on:om=>{efeon(om);tuf(20,om+100,.62,-.5)(0)},yr:1,sag:[70,100],sol:[50,130]},1900]),
Sn('dag',['EFE',[430,720],.8,'uz',{sirt:1},1660],krd(.15),vg(.5)),
Sn('koy',['EFE',260,1.3,'mu',{yr:1,sag:[100,70]},1900],kese(420,1560,.45),['nin',560,1.12,'mu',{bak:-.6},1870],['ZAP',860,1.15,'kz',{bak:-.8},1870]),
Sn('kon',['EFE',250,1.28,'!uz',{bak:.7,yr:1,sag:[60,20]},1900],['EF2',830,1.3,'kz',{bak:-.7},1900],['k1',560,1.08,'uz',{},1860]),
Sn('koa',['EF2',540,1.65,'kz',{golge0:1},2050],vg(.5)),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.dag(t);krd(.2)();kaya(220,1840,1.2);kaya(900,1850,1.1);ki(t,u,'EF2',540,1.2,'uz',{golge0:1,egil:.12*E(.4,.9,u),goz:.4},1880);const k=E(.1,.14,u)*(1-E(.14,.3,u));g.fillStyle=`rgba(255,240,200,${k*.7})`;g.fillRect(-200,-300,1500,2500);vign(.6)},
Sn('dag',krd(.3),yz('1911',820,'#ffe2a0',80),tuf(540,1780,1.2,.1),(t,u)=>{g.save();g.translate(330,1800);g.rotate(-.3);efebas(0);g.restore()},vg(.55)),
Sn('gec',(t,u)=>{for(let i=0;i<3;i++)ki(t,u,i%2?'EF2':'EFB',240+i*290,1.1,'uz',{sirt:1,p:i},1860)},krd(.3),vg(.6)),
Sn('aks',(t,u)=>{for(let i=0;i<7;i++)kavak(90+i*150,1640-(i%2)*70,520+(i%3)*90,t,i%2?'#2c3a34':'#3a4a3c')},yz('Ödemiş',1000)),
Sn('aks',kbr(540,1720,1.1),(t,u)=>{for(const x of[180,920])kavak(x,1640,560,t,'#2c3a34')},vg(.45)),
Sn('dag',['EFE',540,1.6,'se',{golge0:1},2030],yz('Kahraman mı?',800,'#ffe2a0',68))],
Sn('aks',(t,u)=>{for(const x of[620,780,940])kavak(x,1620,560,t,'#2c3a34')},['EFE',300,1.38,'uz',{golge0:1},1930],nt(620,1350)));
const fisil=(x,y,n=5)=>t=>{for(let i=0;i<n;i++){const v=(t*.3+i/n)%1;g.save();g.globalAlpha=Math.sin(v*Math.PI)*.8;g.translate(x+(i%2?60:-60)*v+i*14,y-190*v);g.fillStyle='#f4ece0';g.beginPath();g.ellipse(0,0,34,22,0,0,PI2);g.fill();for(const k of[-12,0,12])el(k,0,3.6,3.6,'#5a4a54');g.restore()}};
SC.ordu=dizi([
Sn('der',['OMH',230,1.32,'uz',{bak:.7},1910],['OHC',860,1.28,'uz',{bak:-.7},1910]),
Sn('der',['OMH',250,1.28,'mu',{},1900],['OHC',830,1.24,'mu',{},1900],yz('Ordu',820,'#fff',76)),
(t,u)=>{cam(1.02+.05*u,540,1300);g.save();g.beginPath();g.rect(-200,-300,730,2600);g.clip();ZM.koy(t);konak(290,1500,.8,t);ki(t,u,'OMH',280,1.25,'mu',{},1890);g.restore();g.save();g.beginPath();g.rect(550,-300,800,2600);g.clip();ZM.koy(t);tasev(640,1500,330,210,'#a08a74','#665444',0,t,{pen:[.3],kapi:.62});ki(t,u,'OHC',800,1.2,'mu',{},1890);g.restore();g.fillStyle='#2a201c';g.fillRect(530,-300,20,2600)},
Sn('yay',zerdali(560,1660,1.4),['OMH',330,1.22,'mu',{},1880],['OHC',760,1.18,'mu',{},1880],kpl(550,1150)),
Sn('koy',['OHC',540,1.35,'mu',{},1910],['k1',170,1.05,'!kz',{bak:.7},1850],['k2',930,1.05,'!kz',{bak:-.7},1850],fisil(230,1180),fisil(850,1180)),
Sn('koa',['k1',150,1.05,'!se'],['e1',380,1.08,'!se',{yr:1,sag:[-20,-6]}],['k2',620,1.05,'!se'],['iht',880,1.08,'!se'],fisil(260,1190,6),fisil(540,1190,6),fisil(820,1190,6)),
Sn('yol',['OMH',[380,820],1.3,'uz',{on:gurbetb},1900],vg(.3)),
Sn('odg',yatak('OAN',{hasta:0,ter:0}),['OHC',860,1.15,'uz',{bak:-.7},1880]),
Sn('der',cit(1560,600,1100),(t,u)=>ki(t,u,'OHC',300,1.35,'!uz',{otur:1,yr:1,sag:[80,130+16*Math.sin(t*4)]},1880),nt(430,1150)),
Sn('dek',['OHC',540,1.6,'!ag',{golge0:1},2030],fisil(300,1200,3)),
Sn('der',['nin',180,1.05,'uz'],['iht',400,1.08,'!uz',{bak:.6}],['OHC',800,1.28,'ag',{bak:-.6},1900],kgt(620,1560,.01)),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM[u<.5?'der':'dek'](t);ki(t,u,u<.5?'OHC':'OHY',400,1.35,'uz',{otur:1,bak:.5},1880)},
Sn('dek',(t,u)=>ki(t,u,'OHY',400,1.4,'!ag',{otur:1},1890),nt(640,1250),vg(.4)),
Sn('der',zerdali(860,1700,1.2),isk(400,1300,360,.4),['OHY',400,1.4,'uz',{golge0:1},1950])],
Sn('dek',['OHC',320,1.38,'ag',{golge0:1},1940],nt(660,1300)));
SC.gesi=dizi([
Sn('bag',['GGD',660,1.3,'uz',{bak:-.6},1910],['ana',330,1.25,'ag',{yr:1,sag:[110,60]},1910]),
Sn('bag',['GGE',400,1.3,'mu',{},1910],['k2',760,1.1,'se',{},1870],['e2',930,1.12,'se',{},1880],yz('Gesi, Kayseri',820)),
Sn('bag',bin('GGD',[280,760],1770,1.05,'#e6ddd2','uz')),
Sn('koa',['GGE',300,1.3,'uz',{},1900],['GKO',620,1.22,'!kz',{bak:-.7},1880],['nin',900,1.15,'!kz',{bak:-.7},1880]),
Sn('oda',krd(.2),(t,u)=>ki(t,u,'GGE',300,1.35,'ag',{otur:1},1880),['nin',760,1.3,'!kz',{bak:-.7,yl:-1,sol:[-110,20]},1900],vg(.4)),
Sn('oda',bsk(330,1800),['GGE',700,1.4,'uz',{bak:-.6,iy:5},1920]),
Sn('bax',(t,u)=>uzunyol(t,'#a8846c','#4c382e'),['GGE',540,1.3,'uz',{sirt:0,yl:-1,sol:[-80,-60]},1910]),
Sn('bax',(t,u)=>{g.save();g.globalAlpha=.6;isikli(780,1010,170,t,.9);ki(t,u,'ana',780,.42,'uz',{golge0:1},1130);g.restore()},['GGE',330,1.4,'uz',{golge0:1,bak:.8},1940]),
Sn('bax',['GGE',540,1.55,'!ag',{golge0:1},2000],nt(720,1200)),
Sn('bax',['GKO',[620,900],1.15,'uz',{on:gurbetb},1880],['GGE',270,1.28,'uz',{bak:.7,yr:1,sag:[70,-50]},1900]),
Sn('gec',['GGE',540,1.6,'ag',{golge0:1},2030],vg(.4)),
(t,u)=>{cam(1.02+.05*u,540,1300);const k=E(.3,.7,u);ZM.bag(t);g.save();g.globalAlpha=k;sky(TAN);dune(ridge(1060,56,5),'#a88c9a','#8a6a70');for(let i=0;i<7;i++){const h=260+((i*71)%5)*60,x=20+i*155;g.fillStyle=lg(x,0,x+130,0,['#c8b8a8','#a8b0bc','#d0a890'][i%3],'#7a7078');g.fillRect(x,1560-h,130,h);for(let a=0;a<3;a++)for(let b=0;b<Math.floor(h/60);b++){g.fillStyle='#4a5a70';g.fillRect(x+14+a*38,1560-h+18+b*58,26,32)}}dune(ridge(1556,4,3),'#8a8078','#3a3430');g.restore();asma(540,1800,1.2)(t)},
Sn('aks',asma(780,1780,1.5),(t,u)=>ki(t,u,'KZN',340,1.4,'uz',{golge0:1,...sazcal(t)},1950),nt(560,1200)),
Sn('oda',['ana',540,1.6,'mu',{golge0:1},2020],isk(540,1300,420,.2))],
Sn('bax',['GGE',330,1.4,'ag',{golge0:1},1940],nt(660,1250)));
SC.arda=dizi([
Sn('irm',['REC',250,1.25,'mu',{},1890],['ZEY',520,1.2,'mu',{},1890],['ISM',900,1.2,'kz',{bak:-.8},1880]),
Sn('irm',['REC',360,1.32,'mu',{},1900],['ZEY',720,1.28,'mu',{},1900],yz('Arda Nehri',980)),
Sn('oda',['ZEY',360,1.35,'mu',{on:dikis,iy:5},1920],['ana',740,1.25,'mu',{},1900],(t,u)=>sandik(900,1840,.8)()),
Sn('kon',['ISM',540,1.4,'kz',{golge0:1},1930],(t,u)=>{karalti(150,1880,.95,t,1,1);karalti(940,1880,.95,t,-1,2)}),
Sn('oda',['ISM',290,1.3,'!mu',{yr:1,sag:[110,70]},1900],kese(480,1550,.5),['ana',720,1.25,'se',{bak:-.6},1890],['ZEY',960,1,'ag',{},1840]),
Sn('kog2',['REC',270,1.3,'!kz',{bak:.7},1900],['AGA',780,1.38,'!kz',{bak:-.7,yl:-1,sol:[-120,30]},1910]),
Sn('dag',['REC',[260,740],1.3,'uz',t=>({yuru:t*8,egil:.08}),1890]),
(t,u)=>{cam(1.02+.05*u,540,1300);ZM.dag(t);krd(.25)();kaya(560,1880,1.2);ki(t,u,'REC',560,1.15,'se',{golge0:1,bak:-.4},1800);karalti(130+40*u,1900,1,t,1,1);karalti(960-40*u,1900,1,t,-1,2);vign(.55)},
Sn('oda',['k1',200,1.1,'mu',{yr:1,sag:[90,80]},1870],['ZED',540,1.35,'ag',{},1910],['k2',880,1.1,'mu',{yl:-1,sol:[-90,80]},1870],vg(.3)),
Sn('kon',davulcu(190,1850,1.2),['e2',480,1.15,'mu',{yl:-1,yr:1,sol:[-90,-60],sag:[90,-60]},1870],['ISM',760,1.25,'mu',{},1890],['ZED',960,1.12,'uz',{},1880]),
Sn('koa',bin('REC',[60,620],1800,1.15,'#4a3a34','se',{egil:.06}),['ZED',900,1.12,'uz',{bak:-.8},1880]),
Sn('ira',['REC',180,1.25,'ag',{bak:.8,yr:1,sag:[110,40]},1890],['ZEY',900,1.2,'ag',{bak:-.8,yl:-1,sol:[-110,40]},1890],vg(.5)),
(t,u)=>{cam(1.02+.05*u,540,1300);sky(TAN);dune(ridge(1010,60,5),'#a88c9a','#8a6a70');dune(ridge(1120,20,9),'#a8a870','#54603a');const n=E(.05,.6,u);g.lineCap='round';for(const[p,c]of[[[[90,1240],[260,1330],[400,1440],[540,1520]],'#5f97ae'],[[[980,1240],[850,1330],[700,1420],[540,1520]],'#4a829c']]){g.strokeStyle=c;g.lineWidth=70;g.beginPath();g.moveTo(...p[0]);g.bezierCurveTo(...p[1],...p[2],...p[3]);g.stroke()}g.strokeStyle='#54889e';g.lineWidth=110;g.beginPath();g.moveTo(540,1520);g.bezierCurveTo(560,1640,470,1760,540,2000);g.stroke();txt('Arda',230,1230,F(58),'#fff',n);txt('Meriç',860,1230,F(58),'#fff',n);txt('Edirne',540,1660,F(48),'#ffe2a0',E(.5,.7,u));for(let i=0;i<8;i++){const v=(t*.2+i/8)%1;cz([[520+20*Math.sin(i),1540+400*v],[548+20*Math.sin(i),1544+400*v]],5,'rgba(240,250,255,.6)')}},
Sn('irg',(t,u)=>{g.save();g.globalAlpha=.7;ki(t,u,'REC',230,1.2,'uz',{golge0:1,bak:.8},1880);ki(t,u,'ZEY',860,1.16,'uz',{golge0:1,bak:-.8},1880);g.restore()},vg(.5)),
Sn('yol',(t,u)=>{const x=mix(420,560,u);g.save();g.translate(x,1700);g.fillStyle='#7a5232';g.fillRect(-230,-90,400,70);for(const k of[-150,90]){el(k,0,62,62,'#4a2e1c');el(k,0,48,48,'#c8a878');for(let i=0;i<6;i++){const a=t*2+i*PI2/6;cz([[k,0],[k+Math.cos(a)*50,Math.sin(a)*50]],8,'#4a2e1c')}}g.restore();cuval(x-150,1610,.7)();sandik(x+40,1612,.6)();inek(x+330,1770,.7,t,'#a88460','#6a5038',1)},['iht',[120,240],1.1,'uz',{},1900],['GEL',[820,940],1.05,'uz',{},1910]),
Sn('aks',isk(540,1300,480,.5),['nin',330,1.25,'mu',{},1890],['REC',600,1.25,'mu',{kasket:0},1900],['coc',850,.9,'mu',{},1870])],
Sn('ira',['ZEY',330,1.38,'ag',{golge0:1},1940],nt(660,1300)));
