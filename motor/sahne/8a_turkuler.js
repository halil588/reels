// Türkülerin Hikâyeleri 6-22: ortak kişiler, mekânlar ve eşyalar
const k2=(c,f=.6)=>{const n=parseInt(c.slice(1),16);return[c,'#'+[n>>16,n>>8&255,n&255].map(v=>Math.round(v*f).toString(16).padStart(2,'0')).join('')]};
const erk=(u,ks='#b83a3a',kp='#5a5048',x={})=>({biyik:1,ust:k2(u),kusak:ks,kasket:kp?k2(kp):0,...x});
const kiz=(e,u,o='#f7efe0',x={})=>({kadin:1,orgu:1,sirma:1,etek:k2(e),ust:k2(u),ortu:o,ortu2:k2(o,.78)[1],kusak:'#e0a63c',kolr:'#f4ead4',kolr2:'#d6c6a6',...x});
const KR={iht:{sakal:'#e6e0d8',sac:'#e6e0d8',ust:k2('#5a4636')},bab:{sakal:'#4a382c',sac:'#3a2a20',ust:k2('#5a4636'),kusak:'#8a3a34'},ana:kiz('#4c5a7a','#5c4636','#efe6d8',{orgu:0,sirma:0,sac:'#8a827c',kusak:'#6a4a3a'}),nin:kiz('#4a4452','#3a3640','#e8e4de',{orgu:0,sirma:0,sac:'#b8b0aa',ten:['#e4b490','#c08a68'],kusak:'#544c5c',oya:['#8a8494']}),
 e1:erk('#6a3c30','#d8a03c','#4a5660'),e2:erk('#3c5a68','#b83a3a','#7a6248'),e3:erk('#4a6a4a','#c88a34','#544a44'),k1:kiz('#3e6a5a','#5a4a3a','#e8b8c0',{orgu:0}),k2:kiz('#6a4a78','#4a3a4a','#c8d4e8',{orgu:0}),coc:VOCUK,kzc:kiz('#d8763c','#2c5a7a','#f8e8d4',{kb:1.3,sirma:0})};
const RH={uz:{kas:1.1,agiz:-.7},ag:{kas:1.1,agiz:-.7,yas:1},mu:{kas:.1,agiz:.8},se:{kas:.8,agiz:-.2},kz:{kas:-.9,agiz:-.7},du:{}};
const JS={R:{yr:1,sag:[108,78]},L:{yl:-1,sol:[-108,78]},Y:{sol:[-26,176],sag:[26,176]},O:{otur:1,golge0:0}};
const arasi=(a,u)=>Array.isArray(a)?mix(a[0],a[1],u):a;
function ki(t,u,w,x,s=1.22,m='se',e={},y){const S1=arasi(s,u),X=arasi(x,u),yu=Array.isArray(x),k=m[0]=='!'?1:0,r=RH[k?m.slice(1):m]||RH.se;let o={...KR[w],p:(X*.013)%3,bak:yu?(x[1]>x[0]?.75:-.75):X<540?.5:-.5,...(yu?{yuru:t*4.6+x[0]*.01}:elde),...r};if(k)o.ac=Math.max(0,Math.sin(t*6.6+X))*.55;for(const q of Array.isArray(e)?e:[e])o={...o,...(typeof q=='string'?JS[q]:typeof q=='function'?q(t,u):q)};kisi(X,arasi(y??(o.otur?1850:S1>1.5?2050:S1>1.05?1850:1790),u),S1,t,o)}
function kopru(y,k=0){for(let i=0;i<5;i++){const x=60+i*240,d=(i==2?1:0)*k*420;cz([[x-14,y+d*.6],[x+8*k,y+330+d]],26,'#4a2e1c')}for(let i=-3;i<20;i++){const x=i*66,o=Math.max(0,1-Math.abs(x-540)/330)*k;g.save();g.translate(x+33,y+o*520);g.rotate(o*(i%2?1:-1)*1.1);g.fillStyle=i%2?'#7a5030':'#6a4428';g.fillRect(-33,-12,64,26);g.restore();if(o<.1&&i%2==0)cz([[x+10,y-10],[x+10,y-84]],10,'#5a3826')}if(k<.1)cz([[-200,y-80],[1300,y-80]],9,'#5a3826');else{cz([[-200,y-80],[190,y-80]],9,'#5a3826');cz([[890,y-80],[1300,y-80]],9,'#5a3826')}}
const kayan=(t)=>{sky(TAN);const p=t*80;dune(ridge(1050,60,5),'#a88c9a','#8a6a70',p*.15);dune(ridge(1180,46,12),'#a4826e','#86684c',p*.35);dune(ridge(1290,20,3),'#b89460','#6a4e34',p*.6);for(let i=0;i<4;i++)kavak(1240-((p*.8+i*380)%1520),1420,430,t,'#465a40');yol('#d2b488',()=>{g.moveTo(-200,1560);g.lineTo(1300,1540);g.lineTo(1300,2000);g.lineTo(-200,2000)});const r=rnd(9);for(let i=0;i<34;i++)el(1240-((p*1.9+r()*1500)%1500),1580+r()*330,8+r()*12,5+r()*5,'rgba(110,80,54,.5)')};
const yarbas=(t,st,a,b,su,sd)=>{sky(st);dune(ridge(1050,60,9),a,k2(a,.8)[1]);dune(ridge(1170,40,2),b,k2(b,.65)[1]);for(const[x,h]of[[70,380],[165,310],[935,360],[1015,430]])kavak(x,1290,h,t,k2(b,.5)[1]);deniz(t,1290,su,sd,16,5)};
const kiyi=(c='#8a7a54')=>dune(ridge(1640,18,6),c,k2(c,.4)[1]);
const ZM={oda:t=>{oda(t);pencere(730,790,230,270,t,()=>{sky(TAN);dune(ridge(1020,30,5),'#a88c9a','#8a6a70')});kilim(90,750,360,330,4);lamba(570,880,t,.7)},
odg:t=>{oda(t,{d1:'#544458',d2:'#6e5660'});pencere(110,790,210,270,t,()=>{sky(GECE);stars(t,1);moon(220,890,28)});g.fillStyle='#4a2e20';g.fillRect(800,1430,230,20);mum(910,1430,1,t)},
koy:t=>koymeydan(t,TAN,KY1),kog:t=>koymeydan(t,GUNDUZ,KY1),koa:t=>koymeydan(t,AKS,KY2,1),yol:kayan,yay:t=>yayla(t,{cadir:0}),yac:t=>yayla(t),
gec:t=>{night(t);moon(830,820,56);agac(80,1620,1.3,t,'#2e2c50','#1c1a36');dune(ridge(1500,12,8),'#2a2450','#0c0a1c')},
aks:t=>{sky(AKS);stars(t,.3);sun(780,1050,110,t,.9);dune(ridge(1150,46,5),'#a06078','#6a3e5c');dune(ridge(1300,34,12),'#74465e','#3c2440');kavak(80,1430,430,t,'#33203a');dune(ridge(1440,20,3),'#4c3048','#160c1a')},
kis:t=>{sky(SOGUK);dune(ridge(1080,56,5),'#94a0b0','#74808e');dune(ridge(1230,34,12),'#a8b0b8','#7c848c');evler(71,1262,'#8c8c94','#5c5a66',0,.5,60,420);dune(ridge(1400,16,3),'#c8ced4','#7c848e');agac(930,1560,1.2,t,'#7c7c84','#5c5c68')},
irm:t=>{yarbas(t,TAN,'#a88c9a','#94805e',['#7fb0c0','#5f97ae','#4a829c'],'#1e4a64');kiyi()},ira:t=>{yarbas(t,AKS,'#a06078','#74465e',['#a8707c','#7c5474','#5c4468'],'#241c3c');kiyi('#5a3c4c')},irg:t=>{yarbas(t,N.map((c,i)=>[i*.2,c]),'#3b3260','#2c254c',['#3a4a7a','#2c3a68','#243058'],'#0c1230');moon(830,820,52);kiyi('#2c2648')},
har:t=>{sky(GUNDUZ);dune(ridge(1080,50,5),'#a8a878','#84845c');dune(ridge(1200,30,12),'#d8b45c','#a07c38');for(let i=0;i<5;i++){const x=90+i*230;yol('#d8a83c',()=>{g.moveTo(x-80,1360);g.quadraticCurveTo(x-60,1200,x,1180);g.quadraticCurveTo(x+60,1200,x+80,1360)})}dune(ridge(1350,12,3),'#d4ac54','#6e5024')},
dag:t=>{sky(AKS);stars(t,.3);dag(220,1260,480,430,'#6a5a80','#44385c');dag(840,1260,520,500,'#5e5078','#3a3054');dune(ridge(1230,34,5),'#4a4a5c','#2c3040');const r=rnd(5);for(let i=0;i<20;i++){const x=r()*1240-80,y=1270+i*12,h=130+r()*90;yol(i%2?'#26383a':'#1e2e32',()=>{g.moveTo(x,y-h);g.lineTo(x+h*.3,y);g.lineTo(x-h*.3,y)})}dune(ridge(1500,20,3),'#33403a','#101814')},
kon:t=>{koy(t,TAN,KY1);konak(560,1500,1,t);dune(ridge(1492,8,8),'#b49468','#4e3826')},kog2:t=>{koy(t,AKS,KY2,1);konak(560,1500,1,t,1);dune(ridge(1492,8,8),'#6a4854','#1a1020')},
seh:t=>{sky(AKS);stars(t,.3);evler(12,1240,'#7a6a8c','#4a3e60',1,1.1);evler(33,1360,'#8a6a80','#5a4460',1,1.4);evler(51,1490,'#a08098','#5c4664',1,1.7);dune(ridge(1484,4,8),'#6a5c74','#241c30')},
ahr:t=>{oda(t,{d1:'#4a4048',d2:'#5e5048'});pencere(780,800,170,190,t,()=>{sky(GECE);kar(t,40,.8,1,20)});for(const y of[1130,1250])cz([[-200,y],[430,y]],22,'#4a3020');for(const x of[40,220,400])cz([[x,1060],[x,1400]],24,'#3e2818');const r=rnd(8);for(let i=0;i<150;i++){const x=r()*1240-80,y=1560+r()*330;cz([[x,y],[x+50*(r()-.5),y-18*r()]],5,r()>.5?'#c8a048':'#a88238')}}};
const Sn=(z,...a)=>(t,u)=>{cam(1.02+.06*u,540,1300);ZM[z](t,u);for(const q of a)typeof q=='function'?q(t,u):ki(t,u,...q)};
const vg=(a=.4)=>()=>vign(a),ky=(n=110)=>t=>kar(t,n,.95,1,30),kpl=(x=540,y=1280)=>(t,u)=>kalpler(t,x,y,E(0,.4,u)),nt=(x=540,y=1350)=>t=>notalar(t,x,y,7,280),krt=(a=.35)=>()=>{g.fillStyle=`rgba(6,8,24,${a})`;g.fillRect(-200,-300,1500,2500)};
const atl=(x,y,s=1,c='#7a4a30',f=1,yr=0)=>(t,u)=>at(arasi(x,u),y,arasi(s,u),t,...k2(c),{f,yuru:yr?t*5:0});
const bin=(w,x,y,s,c='#e6ddd2',m='se',e={},yr=1,f=1)=>(t,u)=>{const X=arasi(x,u),S1=arasi(s,u),Y=arasi(y,u);at(X,Y,S1,t,...k2(c),{f,yuru:yr?t*5:0});g.save();g.beginPath();g.rect(-300,-300,1800,Y+300-170*S1);g.clip();ki(t,u,w,X-6*S1*f,S1*.92,m,[{golge0:1,bak:.6*f},...(Array.isArray(e)?e:[e])],Y+48*S1);g.restore()};
const tuf=(x,y,s,r=0,ay=0)=>t=>{g.save();g.translate(x,y);g.rotate(r);g.scale(s,s);yol('#6a3c20',()=>{g.moveTo(-210,-12);g.lineTo(-90,-18);g.lineTo(60,-14);g.lineTo(60,10);g.lineTo(-80,14);g.lineTo(-200,46)});cz([[0,-8],[260,-8]],12,'#3a3c44');cz([[-60,14],[-46,34],[-26,14]],6,'#2a2a30');if(ay)for(const x2 of[-120,-20,70,150]){el(x2,-4,14,10,'#dfe8f0');star5(x2,-6,12,.5+.5*Math.sin(t*4+x2),t*.3)}g.restore()};
const bsk=(x=330,y=1760,b=0)=>t=>besik(x,y,1.25,t,b),knd=(x,y,s=1.1)=>t=>kundak(x,y+4*Math.sin(t*1.5),s,t),kbr=(x,y,s=.95)=>()=>kabir(x,y,s),kgt=(x,y,s=1.2,r=.1)=>t=>kagit(x,y,s,r+.03*Math.sin(t));
const gul=(x,y,s=1,r=0)=>(t,u)=>{g.save();g.translate(arasi(x,u),arasi(y,u));g.rotate(r+.05*Math.sin(t));g.scale(s,s);cz([[0,20],[10,110],[2,190]],10,'#3c6a3a');el(34,100,30,13,'#4a8246',-.5);el(-22,140,28,12,'#4a8246',.5);for(const[a,b,q]of[[-26,0,34],[26,0,34],[0,-24,34],[0,16,34]])el(a,b,q,q*.86,'#a81c30');el(0,-4,30,26,'#d8344a');el(4,-8,15,13,'#f0687a');g.restore()};
const tas=(n=14,y=1800)=>()=>{const r=rnd(n);for(let i=0;i<n;i++){const x=100+r()*880,Y=y+r()*90,s=16+r()*22;el(x,Y,s,s*.68,'#7a7276');el(x-4,Y-5,s*.6,s*.3,'#a09a9c')}};
const tavsan=(x,y,s)=>(t,u)=>{const v=Math.abs(Math.sin(t*7));g.save();g.translate(arasi(x,u),y-60*v);g.scale(s,s);el(0,0,60,34,'#b09478',-.15);el(58,-30,28,24,'#b89c80');el(48,-78,9,34,'#b89c80',-.35);el(66,-78,9,34,'#a8886c',-.1);el(68,-34,4,5,'#120a08');el(-60,-10,15,15,'#f4ece0');cz([[-30,24],[-60,40+10*v]],14,'#a08468');cz([[34,24],[62,40-10*v]],14,'#a08468');g.restore()};
const yatak=(w,ek={})=>(t,u)=>{yol('#e8dcc8',()=>{g.moveTo(60,1610);g.quadraticCurveTo(50,1700,120,1730);g.lineTo(980,1730);g.quadraticCurveTo(1040,1690,1010,1610)});el(300,1590,180,60,'#f6efe2');g.save();g.translate(330,1530);g.rotate(-.75);g.scale(1.3,1.3);yuz({...KR[w],kasket:0,uyku:.6,kas:1,agiz:-.6,hasta:1,ter:1,...ek},t);g.restore();const n=7*Math.sin(t*2),b=new Path2D();b.moveTo(390,1640);b.bezierCurveTo(430,1530-n,580,1530-n,740,1570-n);b.bezierCurveTo(860,1590,930,1650,940,1750);b.lineTo(340,1770);b.quadraticCurveTo(350,1700,390,1640);g.fillStyle='#2f5a68';g.fill(b);g.save();g.clip(b);for(let j=0;j<4;j++)for(let i=0;i<8;i++){const x=380+i*84+(j%2)*42,y=1570+j*58-n*.5;yol((i+j)%2?'#e0a63c':'#b8443a',()=>{g.moveTo(x-22,y);g.lineTo(x,y-20);g.lineTo(x+22,y);g.lineTo(x,y+20)})}g.restore();vign(.4)};
const cuval=(x,y,s=1)=>()=>{g.save();g.translate(x,y);g.scale(s,s);yol(lg(-60,0,60,0,'#c8a878','#8a6a44'),()=>{g.moveTo(-50,-110);g.bezierCurveTo(-100,-50,-90,10,-60,14);g.lineTo(60,14);g.bezierCurveTo(90,10,100,-50,50,-110)});el(0,-112,54,18,'#5a3a24');el(0,-120,42,14,'#7a4c2c');cz([[-54,-96],[54,-96]],7,'#6a4428');g.restore()};
const tel=(y=1400)=>()=>{for(let i=-1;i<8;i++){const x=i*180;cz([[x,y],[x,y-190]],14,'#4a3a34');for(const k of[60,110,160]){cz([[x,y-k],[x+180,y-k+8]],3,'#8a8a92');for(let q=20;q<180;q+=32)cz([[x+q-6,y-k-6],[x+q+6,y-k+10]],3,'#a0a0a8')}}};
const minare=(x,y,h,c='#8a7078')=>{g.fillStyle=lg(x-22,0,x+22,0,c,k2(c)[1]);g.fillRect(x-20,y-h,40,h);g.fillRect(x-32,y-h*.72,64,16);yol('#4a4450',()=>{g.moveTo(x-24,y-h);g.lineTo(x,y-h-84);g.lineTo(x+24,y-h)});el(x,y-h-90,5,8,'#e6bc4c')};
const bitlis=(n)=>(t,u)=>{const r=rnd(3);for(let i=0;i<12;i++){const x=i*96-30,h=50+r()*90;yol(i%2?'#6a5a68':'#7a6872',()=>{g.moveTo(x,1400);g.lineTo(x,1400-h);g.lineTo(x+30,1400-h*.6);g.lineTo(x+54,1400-h*1.1);g.lineTo(x+90,1400-h*.4);g.lineTo(x+90,1400)})}[150,350,560,760,940].slice(0,n).forEach((x,i)=>{g.save();if(n==5&&i==4)g.globalAlpha=E(.4,.7,u);minare(x,1400,300+(i%3)*40);g.restore()});for(let i=0;i<3;i++)duman(230+i*300,1330,t+i,.35)};
const elma=(x,y,s)=>t=>{agac(x,y,s,t,'#5a8a44','#34602e');for(const[a,b]of[[-140,-330],[-60,-420],[40,-470],[120,-380],[90,-310],[-100,-280],[10,-350]])el(x+(a+5*Math.sin(t+a))*s,y+b*s,17*s,17*s,'#d8c040')};
const kumas=()=>()=>{for(let j=0;j<3;j++){g.fillStyle='#4a2e20';g.fillRect(-40,1010+j*150,1200,16);for(let i=0;i<11;i++){const c=['#b8343e','#2f6f74','#e0a63c','#6a4a78','#3e6a5a','#d8763c'][(i*2+j)%6];g.fillStyle=lg(0,930+j*150,0,1010+j*150,c,k2(c)[1]);g.beginPath();g.roundRect(20+i*96,922+j*150,84,88,10);g.fill()}}g.fillStyle='#5a3826';g.fillRect(-200,1560,1500,440);g.fillStyle='#7a5034';g.fillRect(-200,1540,1500,34)};
const sandik=(x,y,s=1)=>()=>{g.save();g.translate(x,y);g.scale(s,s);g.fillStyle=lg(0,-140,0,0,'#8a5230','#5c341e');g.fillRect(-150,-130,300,130);g.fillStyle='#e6b448';for(const a of[-150,-8,134])g.fillRect(a,-130,16,130);['#d84a7a','#3c8a8c','#e6b04a'].forEach((c,i)=>{g.fillStyle=c;g.beginPath();g.roundRect(-120+i*10,-160-i*28,240-i*20,32,10);g.fill()});g.restore()};
const davulcu=(x,y,s,h=9)=>(t,u)=>ki(t,u,'e1',x,s,'mu',{on:om=>davul(om,t),sol:[20,150+14*Math.sin(t*h)],sag:[34,150]},y);
const zemin=(c='#5a4038')=>()=>dune(ridge(1700,14,4),c,k2(c,.4)[1]);
const iz2=(x,y,r=300,c='255,215,130')=>(t,u)=>rad(x,y,r,[[0,`rgba(${c},.6)`],[1,`rgba(${c},0)`]],E(.1,.5,u));
SC.kizilirmak_horu_gelin=(()=>{const K0={HOR:kiz('#c8283c','#8c2440','#f7efe0',{bas:duvak}),GUV:erk('#3c4a6a','#b83a3a','#544a44')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('ira',(t,u)=>kopru(1420,.9),['GUV',540,1.5,'ag',{golge0:1}],vg(.4)))],
[1,bg(Sn('irm',()=>kopru(1400),ky(40)))],
[2,bg(Sn('koy',davulcu(200,1760,1),bin('HOR',[560,700],1720,.95,'#e6ddd2','mu'),t=>bayrak(900,1720,430,t)))],
[3,bg(Sn('aks',bin('HOR',[470,560],1840,1.5,'#e6ddd2','mu')))],
[4,bg(Sn('aks',...[0,1,2,3,4,5,6].map(i=>bin(['e1','e2','e3'][i%3],[120+i*140,200+i*140],1480+(i%2)*70,.42,['#7a4a30','#4a3a34','#b0a090'][i%3],'se')),...[0,1,2,3].map(i=>bin(['e2','e3','e1','bab'][i],[40+i*280,130+i*280],1780+(i%2)*60,.74,['#5a4038','#a8623a','#d0c4b4','#7a4a30'][i],'mu'))))],
[5,bg(Sn('kog',['ana',230,1.1,'mu','R'],['iht',480,1.1,'mu'],['GUV',800,1.25,'mu',{bak:-.8}]))],
[6,bg(Sn('irm',()=>kopru(1420),bin('e1',[150,330],1412,.55,'#7a4a30'),bin('HOR',[380,560],1412,.55),bin('e2',[620,790],1412,.55,'#5a4038')))],
[7,bg(Sn('ira',()=>kopru(1420),bin('e3',[260,330],1412,.55,'#7a4a30'),bin('HOR',[480,540],1412,.55),bin('e2',[700,760],1412,.55,'#5a4038'),(t,u)=>{for(let i=0;i<14;i++){const v=(t*.9+i/14)%1;g.save();g.globalAlpha=1-v;el(80+i*72,1480-110*Math.sin(v*3),10,14,'#f0dce4');g.restore()}},vg(.3)))],
[8,bg(Sn('ira',(t,u)=>{g.translate(8*Math.sin(t*40)*(1-u),0);kopru(1420,E(.1,.8,u))},(t,u)=>{for(let i=0;i<26;i++){const v=(t*.8+i/26)%1,a=i*2.4;g.save();g.globalAlpha=(1-v)*E(.2,.5,u);el(540+Math.cos(a)*(40+260*v),1620-300*v+420*v*v,10,15,'#f0dce4');g.restore()}},krt(.2)))],
[9,bg(Sn('ira',()=>kopru(1420,1),(t,u)=>{g.save();g.translate(mix(420,660,u),1590+8*Math.sin(t*2));g.rotate(.2*Math.sin(t));yol('#c8242e',()=>{g.moveTo(-110,0);g.quadraticCurveTo(-40,-46,40,-14);g.quadraticCurveTo(90,-40,130,4);g.quadraticCurveTo(40,40,-110,0)});g.restore()},vg(.5)))],
[10,bg(Sn('irg',()=>kopru(1420,1),(t,u)=>{g.save();g.globalAlpha=1-u*.8;g.translate(mix(700,900,u),1560);yol('#c8242e',()=>{g.moveTo(-70,0);g.quadraticCurveTo(0,-34,80,0);g.quadraticCurveTo(0,24,-70,0)});g.restore()},vg(.4)))],
[11,bg(Sn('koa',['ana',230,1.15,'ag'],['k1',500,1.05,'uz'],['iht',830,1.15,'uz'],krt(.3)))],
[12,bg(Sn('ira',['GUV',560,1.45,'!ag','R'],['ana',210,1.15,'ag'],vg(.4)))],
[13,bg(Sn('irm',()=>kopru(1400,1),['iht',300,1.2,'!se','R'],['coc',760,.95,'uz']))],
[14,bg(Sn('aks',iz2(540,1300,520),['HOR',540,1.6,'du',{golge0:1,agiz:.2,kas:.4}]))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('ira',()=>kopru(1420,1),['GUV',300,1.3,'ag',{golge0:1}],nt(660,1500)))]]})();
SC.dostun_gulu=(()=>{const K0={PIR:{sakal:'#5a4a3e',sac:'#4a382c',kaftan:k2('#8a7a5c'),ust:k2('#8a7a5c'),kusak:'#8a3a34',kasket:k2('#e8dcc4',.8)},HIZ:erk('#5a6a4a','#8a5a34','#6a5c4e',{biyik:0}),PAS:{biyik:1,kaftan:k2('#7a1c30'),desen:'#c89a3c',ust:k2('#7a1c30'),sirma:1,kusak:'#e0a63c',kasket:k2('#e8e0d0',.8)},ALI:{sakal:'#8a7e74',sac:'#7a6e66',ust:k2('#3c5a68'),kusak:'#c88a34'}};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('aks',tas(12,1820),['PIR',420,1.5,'uz',{golge0:1}],gul(840,1430,1.5,.2)))],
[1,bg(Sn('yay',(t,u)=>ki(t,u,'PIR',540,1.45,'du',{kas:.3,agiz:.2,...sazcal(t)},1960),nt(700,1250)))],
[2,bg(Sn('koy',['HIZ',330,1.2,'mu','R'],['PIR',780,1.3,'mu']))],
[3,bg(Sn('yol',['HIZ',[300,640],1.25,'mu',{},1820]))],
[4,bg(Sn('seh',['e1',170,1,'se'],['e2',920,1,'se'],['PAS',540,1.45,'se',{},1950]))],
[5,bg(Sn('oda',['PIR',290,1.3,'se'],['PAS',800,1.35,'se']))],
[6,bg(Sn('oda',['PIR',290,1.3,'se',{agiz:0}],['PAS',800,1.35,'!kz','L'],vg(.4)))],
[7,bg(Sn('koa',['k1',150,1,'uz'],['e2',360,1,'uz'],['iht',580,1,'uz'],['PAS',860,1.35,'!kz','L']))],
[8,bg(Sn('koa',tas(16,1800),['PIR',540,1.5,'du',{golge0:1,goz:.15,kas:.6,agiz:-.1}],vg(.4)))],
[9,bg(Sn('koa',['e1',160,1.05,'se'],['k2',360,1,'uz'],['ALI',620,1.35,'uz'],['e3',920,1.05,'se']))],
[10,bg(Sn('koa',['ALI',540,1.65,'uz',(t)=>({golge0:1,ter:1,basr:.05*Math.sin(t*3),sol:[40,110],sag:[-10,120]})],vg(.4)))],
[11,bg(Sn('koa',['ALI',250,1.25,'uz','R'],['PIR',860,1.3,'du',{kas:.6}],gul([420,730],[1330,1440],.8,.9)))],
[12,bg(Sn('aks',['PIR',500,1.7,'ag',{golge0:1,basr:.08}],gul(850,1600,1.1,.4),vg(.4)))],
[13,bg(Sn('aks',tas(18,1800),iz2(540,1540,420,'255,120,130'),gul(540,1480,1.7,.1)))],
[14,bg(Sn('gec',(t,u)=>ki(t,u,'ALI',540,1.5,'ag',{otur:1},1860),vg(.4)))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('aks',gul(840,1560,1.2,.2),(t,u)=>ki(t,u,'PIR',400,1.4,'du',{golge0:1,goz:.1,kas:.7,...sazcal(t)},1980),nt(700,1300)))]]})();
SC.remzi=(()=>{const K0={REM:erk('#4a6a8a','#c88a34','',{biyik:0,sac:'#2c1c12'}),YEN:kiz('#7a3a4a','#4a5a3c','#f0e4d0',{sac:'#5a4438'}),SEV:kiz('#d84a7a','#2c6a7a','#fbe4ec')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('irm',['REM',360,1.45,'mu',{golge0:1}],tavsan([700,880],1700,1.1)))],
[1,bg(Sn('kis',ky(70),['coc',540,1.35,'uz']))],
[2,bg(Sn('oda',['YEN',360,1.3,'mu','R'],['coc',740,1.05,'mu']))],
[3,bg(Sn('koy',['coc',[520,820],1.05,'mu',{on:om=>{cz([[-50,om+10],[56,om+150]],9,'#5a3420');g.fillStyle='#8a4a2c';g.fillRect(40,om+140,70,60)}}],['YEN',250,1.25,'mu','R']))],
[4,bg(Sn('oda',['REM',540,1.5,'mu',{otur:1,iy:5,agiz:.3,basr:.05,on:om=>{yol('#f4e8cc',()=>{g.moveTo(-90,om+120);g.quadraticCurveTo(-40,om+96,0,om+120);g.quadraticCurveTo(40,om+96,90,om+120);g.lineTo(90,om+190);g.lineTo(0,om+194);g.lineTo(-90,om+190)});cz([[0,om+120],[0,om+192]],4,'#8a6a4a')}}]))],
[5,bg(Sn('yay',['REM',310,1.25,'mu'],['SEV',790,1.2,'mu',{iy:3}],kpl()))],
[6,bg(Sn('yay',iz2(540,1200,500),['REM',540,1.6,'mu',{golge0:1}]))],
[7,bg(Sn('yol',['REM',[280,620],1.25,'se',{sag:[70,100],yr:1,sol:[50,130],on:om=>{g.save();g.translate(30,om+130);tuf(0,0,.62,-.5)(0);g.restore()}},1830]))],
[8,bg(Sn('irm',tavsan([460,880],1720,1.3),['REM',210,1.2,'mu',{golge0:1}]))],
[9,bg(Sn('irm',tavsan([640,1000],1730,1),['REM',[120,520],1.25,'se',(t)=>({yuru:t*8,egil:.08}),1860]))],
[10,bg(Sn('irm',tuf(560,1760,1.1,.12),(t,u)=>{const k=E(.45,.52,u)*(1-E(.52,.9,u));g.fillStyle=`rgba(255,244,214,${k})`;g.fillRect(-200,-300,1500,2500);for(let i=0;i<5;i++)bird(300+i*110+u*300,1100-u*260-i*30,.6,t,i)}))],
[11,bg(Sn('ira',tuf(560,1800,1,.12),()=>{const k=k2('#6a5c4e');yol(k[0],()=>{g.moveTo(230,1800);g.bezierCurveTo(220,1730,380,1730,370,1800)});yol(k[1],()=>{g.moveTo(360,1800);g.lineTo(420,1806);g.lineTo(360,1814)})},vg(.55)))],
[12,bg(Sn('koa',['SEV',540,1.5,'ag',{golge0:1}],krt(.2),vg(.4)))],
[13,bg(Sn('odg',['YEN',480,1.5,'!ag','O'],vg(.45)))],
[14,bg(Sn('aks',iz2(330,1500,300),(t,u)=>{g.save();g.globalAlpha=.55;ki(t,u,'coc',330,1.1,'mu',{golge0:1},1880);g.restore()},['YEN',690,1.45,'ag',{golge0:1,bak:-.7},1960]))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('ira',['YEN',330,1.35,'ag',{golge0:1}],nt(660,1500)))]]})();
SC.carko=(()=>{const K0={CAR:kiz('#6a4a3c','#4a3a44','#e8dccc',{sac:'#8a807a',orgu:0,sirma:0,kusak:'#7a5a3a'}),CAG:kiz('#7a4a5a','#4a5a4a','#f4e8d8'),OGL:erk('#5a3a2c','#3a5a5c','#4a4a54'),GEL:kiz('#a8284a','#2a4a5a','#f0d8c0')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('koa',['OGL',800,1.25,'!kz','L'],['CAR',330,1.4,'ag',{golge0:1,bak:-.3}],vg(.3)))],
[1,bg(Sn('koy',['CAG',540,1.5,'mu',{golge0:1}]))],
[2,bg(Sn('oda',['CAG',380,1.35,'uz','R'],['coc',730,1,'mu']))],
[3,bg(Sn('koa',davulcu(140,1700,.85),['OGL',430,1.2,'mu'],['GEL',700,1.15,'mu',{bas:duvak}],['CAR',930,1.05,'mu'],kpl(560,1240)))],
[4,bg(Sn('oda',['CAR',270,1.2,'uz'],['GEL',760,1.35,'!kz','L']))],
[5,bg(Sn('oda',['GEL',300,1.25,'!kz'],['OGL',740,1.35,'se'],vg(.35)))],
[6,bg(Sn('kis',ky(80),['CAR',[640,360],1.25,'ag',(t)=>({yuru:t*3,egil:-.05})],vg(.3)))],
[7,bg(Sn('ahr',t=>inek(840,1560,.9,t,'#8a5a3c','#54321f',-1),(t,u)=>ki(t,u,'CAR',360,1.35,'uz',{otur:1},1840),vg(.45)))],
[8,bg(Sn('ahr',(t,u)=>ki(t,u,'CAR',540,1.6,'ag',{otur:1,ac:soyle(t)},1880),vg(.5)))],
[9,bg(Sn('ahr',(t,u)=>mum(540,1640,1-E(.3,.7,u),t),(t,u)=>krt(.45*E(.3,.8,u))(),vg(.6)))],
[10,bg(Sn('kis',kbr(560,1640,1.1),['iht',220,1.05,'uz'],['k1',860,1.05,'ag'],ky(100)))],
[11,bg(Sn('odg',['OGL',420,1.45,'uz',{golge0:1}],(t,u)=>rad(425,1330,240,[[0,'rgba(255,110,50,.7)'],[1,'rgba(255,90,30,0)']],E(.2,.6,u)*(.85+.15*Math.sin(t*8))),vg(.4)))],
[12,bg(Sn('odg',(t,u)=>ki(t,u,'OGL',470,1.5,'uz',{otur:1,uyku:.5,basr:.1+.04*Math.sin(t)},1860),vg(.6)))],
[13,bg(Sn('kis',kbr(330,1640,1.05),kbr(790,1660,1.05),ky(120),vg(.45)))],
[14,bg(Sn('koy',['OGL',330,1.2,'mu',{ust:k2('#3c5a7a')}],['CAR',720,1.25,'mu',{},1860],kpl(530,1260)))],
[15,bg(Sn('aks',['CAR',540,1.6,'uz',{golge0:1}]))],
[()=>S[15][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[15][1]+10.5,bg(Sn('aks',kbr(780,1660),['OGL',330,1.3,'ag',{golge0:1}],nt(620,1400)))]]})();
SC.umus=(()=>{const K0={UMU:kiz('#3c7a5a','#8c2440','#fbeee0'),HAY:erk('#7a3a2c','#e0a63c','#4a4a54'),NUR:erk('#4a4a6a','#6a6a72','#6a5c4e')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('aks',['UMU',340,1.4,'ag',{golge0:1}],['HAY',790,1.4,'uz',{golge0:1}]))],
[1,bg(Sn('koy',['UMU',540,1.5,'mu',{golge0:1}]))],
[2,bg(Sn('yay',['HAY',330,1.25,'mu'],['UMU',770,1.2,'mu'],kpl()))],
[3,bg(Sn('gec',['UMU',[260,760],1.3,'se',(t)=>({yuru:t*7}),1850]))],
[4,bg(Sn('koa',['iht',200,1.1,'!kz'],['ana',420,1.05,'!kz'],['UMU',[700,900],1.2,'ag',{bak:.6}]))],
[5,bg(Sn('kis',ky(70),['UMU',[850,300],1.25,'uz',(t)=>({yuru:t*6}),1850]))],
[6,bg(Sn('odg',['UMU',480,1.5,'ag','O'],vg(.45)))],
[7,bg(Sn('oda',['iht',200,1.1,'se'],['NUR',500,1.25,'mu'],['UMU',850,1.2,'uz',{iy:6}]))],
[8,bg(Sn('koy',(t,u)=>gelinalayi(t,mix(380,600,u),1720,.72)))],
[9,bg(Sn('aks',bin('HAY',[160,470],1830,1.35,'#4a3a34','kz')))],
[10,bg(Sn('aks',bin('HAY',250,1760,1.05,'#4a3a34','uz',{},0),bin('UMU',820,1790,1.15,'#e6ddd2','!ag',{bas:duvak},0,-1)))],
[11,bg(Sn('aks',['UMU',540,1.75,'!ag',{golge0:1,sol:[60,60],sag:[-60,64]}],vg(.35)))],
[12,bg(Sn('aks',bin('HAY',[640,330],1830,1.3,'#4a3a34','ag',{},1,-1),vg(.35)))],
[13,bg(Sn('yol',bin('UMU',540,1830,1.35,'#e6ddd2','ag',{bas:duvak})))],
[14,bg(Sn('aks',t=>uzunyol(t),bin('HAY',[330,180],1640,.55,'#4a3a34','uz',{},1,-1),bin('UMU',[720,880],1560,.5,'#e6ddd2','uz')))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('gec',(t,u)=>ki(t,u,'HAY',480,1.4,'ag',{otur:1,...sazcal(t),ac:soyle(t)},1850),nt(680,1300)))]]})();
SC.ag_bebegim=(()=>{const K0={MUS:erk('#3a5a4a','#a83a3a','#544a44'),GLN:kiz('#a83a6a','#3a4a7a','#fbeee0'),KAY:kiz('#3a2c48','#2e2a3c','#4a4058',{sac:'#8a827c',orgu:0,kusak:'#c89a3c'})};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('odg',bsk(800,1800),['MUS',360,1.4,'ag',{golge0:1}],vg(.3)))],
[1,bg(Sn('kon',['MUS',480,1.35,'mu']))],
[2,bg(Sn('yay',['MUS',320,1.25,'mu'],['GLN',780,1.2,'mu',{iy:3}],kpl()))],
[3,bg(Sn('koa',davulcu(150,1700,.85),['MUS',440,1.25,'mu'],['GLN',730,1.2,'mu',{bas:duvak}],kpl(580,1230)))],
[4,bg(Sn('oda',['GLN',290,1.2,'uz',{iy:5}],['KAY',770,1.4,'!kz','L']))],
[5,bg(Sn('oda',(t,u)=>ki(t,u,'GLN',500,1.5,'mu',{otur:1,iy:6,sol:[14,150],sag:[-10,170],arka:2},1850),knd(490,1600)))],
[6,bg(Sn('kis',ky(80),['KAY',790,1.25,'!kz','L'],['GLN',[430,220],1.2,'ag']))],
[7,bg(Sn('oda',['KAY',180,1.15,'!se'],['k1',400,1,'mu'],['k2',600,1,'mu'],['MUS',870,1.3,'uz',{bak:.7}]))],
[8,bg(Sn('aks',(t,u)=>{g.save();g.globalAlpha=1-u*.8;ki(t,u,'GLN',800,.7,'uz',{},1470);g.restore()},['MUS',380,1.55,'uz',{golge0:1,bak:.8}]))],
[9,bg(Sn('odg',bsk(500,1700),t=>{for(let i=0;i<3;i++){const v=(t*.5+i/3)%1;g.strokeStyle=`rgba(255,220,180,${(1-v)*.5})`;g.lineWidth=5;g.beginPath();g.arc(410,1540,50+130*v,-2.4,-.8);g.stroke()}},vg(.45)))],
[10,bg(Sn('odg',(t,u)=>ki(t,u,'MUS',500,1.5,'uz',{otur:1,iy:6,sol:[14,150],sag:[-10,170],arka:2,basr:.08*Math.sin(t*1.5)},1850),knd(490,1600),vg(.4)))],
[11,bg(Sn('odg',['MUS',540,1.9,'ag',{golge0:1,ac:.15}],vg(.5)))],
[12,bg(Sn('odg',bsk(790,1780),(t,u)=>ki(t,u,'MUS',380,1.4,'ag',{otur:1,ac:soyle(t)},1840),nt(600,1300),vg(.4)))],
[13,bg(Sn('odg',bsk(300,1780),['MUS',720,1.4,'ag',{bak:-.8,golge0:1}],vg(.45)))],
[14,bg(Sn('odg',(t,u)=>ki(t,u,'MUS',540,1.6,'ag',{otur:1,iy:6,sol:[14,150],sag:[-10,170],arka:2},1880),knd(530,1615),vg(.5)))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('odg',bsk(780,1780),(t,u)=>ki(t,u,'MUS',380,1.4,'ag',{otur:1,ac:soyle(t)},1840),nt(600,1300),vg(.4)))]]})();
SC.harmanaca=(()=>{const K0={OGU:erk('#5a6a3c','#b83a3a','#544a44'),ASK:{...ASKER,biyik:1},GEN:kiz('#c8384a','#3a5a7a','#fbeee0'),TEY:kiz('#5a4a6a','#4a4a3a','#d8d0e0',{orgu:0,sirma:0,sac:'#8a827c'})};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('koa',['ana',540,1.65,'ag',{golge0:1}],vg(.4)))],
[1,bg(Sn('koy',['OGU',560,1.35,'mu'],['ana',250,1.15,'mu']))],
[2,bg(Sn('koa',davulcu(140,1720,.9),['OGU',430,1.2,'mu'],['GEN',680,1.15,'mu',{bas:duvak}],['e2',920,1,'mu',(t)=>({sol:[-60,-90+14*Math.sin(t*6)],sag:[60,-90-14*Math.sin(t*6)],yr:1,yl:-1})],kpl(560,1230)))],
[3,bg(Sn('kog',['GEN',270,1.15,'uz'],['ASK',600,1.35,'se'],['ana',900,1.05,'uz']))],
[4,bg(Sn('har',['ana',[260,420],1.2,'uz',{},1840],['ASK',[560,740],1.3,'se',{},1840]))],
[5,bg(Sn('har',(t,u)=>ki(t,u,'ASK',[640,700],[.8,.4],'se',{sirt:1,on:null,ust:k2('#6a764e')},[1680,1480]),['ana',320,1.45,'uz',{golge0:1,yr:1,sag:[90,-40]}]))],
[6,bg(Sn('aks',(t,u)=>{g.save();g.globalAlpha=1-u;ki(t,u,'ASK',[740,780],[.3,.16],'se',{sirt:1,on:null,ust:k2('#6a764e')},[1420,1330]);g.restore()},['ana',360,1.45,'ag',{golge0:1}]))],
[7,bg(Sn('oda',['ana',330,1.3,'se',{bak:.8}],()=>{g.fillStyle='#4a2c1c';g.fillRect(700,1080,270,500);g.strokeStyle='#2c180e';g.lineWidth=10;g.strokeRect(700,1080,270,500);el(930,1340,11,11,'#d8b060')},t=>{for(let i=0;i<3;i++){const v=(t*1.4+i/3)%1;g.strokeStyle=`rgba(255,226,160,${1-v})`;g.lineWidth=6;g.beginPath();g.arc(835,1300,30+90*v,0,PI2);g.stroke()}}))],
[8,bg(Sn('kis',ky(70),['e3',760,1.25,'uz',{yl:-1,sol:[-100,70]}],['ana',310,1.3,'uz'],(t)=>{cz([[560,1330],[590,1410]],4,'#c8ccd4');cz([[620,1330],[590,1410]],4,'#c8ccd4');el(590,1432,28,24,'#c8ccd4');el(590,1432,20,16,'#a0a6b0')}))],
[9,bg(Sn('odg',['ana',480,1.65,'ag',{golge0:1,sol:[60,110],sag:[-60,112]}],()=>{el(487,1420,26,22,'#c8ccd4');el(487,1420,18,14,'#a0a6b0')},vg(.5)))],
[10,bg(Sn('koa',['GEN',540,1.45,'uz',{golge0:1,bak:.8}],vg(.3)))],
[11,bg(Sn('koa',['GEN',[420,760],1.05,'uz',{},1760],['e2',[580,920],1.05,'se',{},1760]))],
[12,bg(Sn('odg',(t,u)=>ki(t,u,'ana',320,1.3,'uz',{otur:1},1820),(t,u)=>ki(t,u,'TEY',740,1.25,'uz',{otur:1},1820),vg(.4)))],
[13,bg(Sn('odg',(t,u)=>ki(t,u,'ana',320,1.35,'!ag',{otur:1},1830),(t,u)=>ki(t,u,'TEY',740,1.3,'!ag',{otur:1},1830),nt(540,1300),vg(.4)))],
[14,bg(Sn('kog',['nin',540,1.25,'!se'],['coc',250,1,'uz'],['kzc',830,1,'uz']))],
[15,bg(Sn('har',['ana',540,1.5,'ag',{golge0:1}],krt(.2),vg(.4)))],
[()=>S[15][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[15][1]+10.5,bg(Sn('aks',(t,u)=>{g.save();g.globalAlpha=.6*(1-u);ki(t,u,'ASK',[760,790],[.4,.2],'se',{sirt:1,on:null,ust:k2('#6a764e')},[1430,1340]);g.restore()},['ana',330,1.4,'ag',{golge0:1}],nt(640,1500)))]]})();
SC.ezo_gelin=(()=>{const K0={EZO:kiz('#b8343e','#3a4a7a','#fbf0dc',{ten:['#f3c6a4','#d79a78']}),KOC:erk('#6a5a3c','#3a6a6c','#e8dcc4',{}),AKR:erk('#4a5a6a','#a83a3a','#e8e0d0')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('aks',['EZO',420,1.5,'uz',{golge0:1}],cuval(850,1800,1.4)))],
[1,bg(Sn('koy',(t,u)=>ki(t,u,'ana',540,1.35,'mu',{iy:6,sol:[14,150],sag:[-10,170],arka:2}),knd(535,1450)))],
[2,bg(Sn('kog',['e2',150,1,'mu'],['k1',350,.98,'!mu'],['iht',930,1,'mu'],['EZO',620,1.4,'mu']))],
[3,bg(Sn('koa',['KOC',840,1.1,'se'],['EZO',[560,280],1.25,'uz']))],
[4,bg(Sn('koy',['AKR',330,1.2,'mu'],['EZO',760,1.2,'uz',{bas:duvak}]))],
[5,bg(Sn('gec',tel(1500),['AKR',[560,860],1.1,'se',{},1800],['EZO',[260,560],1.2,'uz',{},1840]))],
[6,bg(Sn('aks',iz2(540,1560,420),cuval(540,1740,2.6)))],
[7,bg(Sn('gec',tel(1600),()=>{for(const x of[260,760]){cz([[x,1780],[x,1660]],12,'#5a4638');yol('#c8343c',()=>{g.moveTo(x,1570);g.lineTo(x+76,1690);g.lineTo(x-76,1690)});cz([[x,1610],[x,1652]],9,'#fff');el(x,1672,5,5,'#fff')}},vg(.4)))],
[8,bg(Sn('aks',()=>evler(71,1330,'#a08090','#5a3c50',1,.8,480,1040),tel(1560),['EZO',330,1.4,'uz',{golge0:1,bak:.8}]))],
[9,bg(Sn('odg',yatak('EZO',{ter:0})))],
[10,bg(Sn('odg',yatak('EZO',{ter:0,ac:.2,uyku:.4})))],
[11,bg(Sn('odg',(t,u)=>krt(.5*u)(),vg(.6)))],
[12,bg(Sn('aks',()=>evler(71,1310,'#a08090','#5a3c50',1,.7,520,1040),()=>yol('#4a3040',()=>{g.moveTo(-200,1500);g.quadraticCurveTo(300,1400,1300,1960);g.lineTo(1300,2200);g.lineTo(-200,2100)}),kbr(260,1540,1)))],
[13,bg(Sn('koy',kbr(540,1720,1.3),['k1',200,1.05,'uz'],['iht',880,1.05,'se']))],
[14,bg(Sn('koy',iz2(540,1350,560),['EZO',540,1.55,'mu',{golge0:1}]))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('aks',tel(1540),['EZO',330,1.35,'uz',{golge0:1,bak:.8}],nt(700,1350)))]]})();
SC.cemalim=(()=>{const K0={CEM:erk('#2c4a6a','#c88a34','#6a5a4a'),SER:kiz('#a83a4a','#5a2c4a','#fbeee0'),YAS:kiz('#4a4452','#3a3640','#e8e4de',{orgu:0,sirma:0,sac:'#c8c0ba',ten:['#e4b490','#c08a68']}),HAR:erk('#5a5a44','#6a4a3a','#4a4640',{sac:'#5a5048'})};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('aks',bin('CEM',500,1850,1.45,'#d8d8dc','se')))],
[1,bg(Sn('kon',['CEM',470,1.35,'mu']))],
[2,bg(Sn('kog',['iht',190,1.05,'mu'],['CEM',500,1.3,'mu'],['e2',780,1.05,'mu'],['k1',960,.95,'mu']))],
[3,bg(Sn('koa',['CEM',370,1.25,'mu','R'],['SER',730,1.2,'mu',{bas:duvak}],kpl(550,1230)))],
[4,bg(Sn('oda',['CEM',270,1.25,'mu'],['SER',820,1.2,'mu'],['coc',550,.85,'mu']))],
[5,bg(Sn('yol',bin('CEM',[430,560],1830,1.35,'#d8d8dc','du',{agiz:.3})))],
[6,bg(Sn('dag',(t,u)=>{for(const[x,y]of[[180,1560],[860,1540]]){el(x,y,150,100,'#2c2a34');g.save();g.translate(x,y-104);g.scale(.62,.62);el(0,0,70,78,'#0d0a12');yol('#0d0a12',()=>{g.moveTo(-90,-20);g.quadraticCurveTo(0,-140,90,-20)});g.restore();el(x,y+16,150,90,'#3a3844')}tuf(330,1470,.7,.1)(t);tuf(710,1450,-.7,-.1)(t)},vg(.5)))],
[7,bg(Sn('aks',(t,u)=>atl([420,820],1800,1.1,'#d8d8dc',1,1)(t,u),(t,u)=>{for(let i=0;i<6;i++)bird(200+i*120+u*300,1050-u*200-i*26,.6,t,i)},()=>{const k=k2('#6a5a4a');yol(k[0],()=>{g.moveTo(200,1860);g.bezierCurveTo(190,1790,350,1790,340,1860)});yol(k[1],()=>{g.moveTo(330,1860);g.lineTo(390,1866);g.lineTo(330,1874)})},vg(.5)))],
[8,bg(Sn('odg',['SER',500,1.55,'!ag','O'],vg(.45)))],
[9,bg(Sn('har',atl(760,1700,.95,'#7a4a30',-1),()=>el(290,1800,60,22,'#7a5a34'),(t,u)=>krt(.4*u)(),vg(.4)))],
[10,bg(Sn('koy',['HAR',360,1.25,'se'],['SER',760,1.2,'uz']))],
[11,bg(Sn('oda',['SER',420,1.45,'ag','O'],(t)=>{g.fillStyle='#6a4028';g.beginPath();g.roundRect(700,1420,230,150,18);g.fill();el(770,1495,46,46,'#c8a878');for(let i=0;i<4;i++)cz([[738,1475+i*14],[802,1475+i*14]],3,'#6a4028');el(870,1480,20,20,'#e6b448');g.fillStyle='#4a2e20';g.fillRect(660,1570,310,22)},nt(810,1390)))],
[12,bg(Sn('oda',['HAR',330,1.3,'se','R'],['SER',760,1.25,'ag']))],
[13,bg(Sn('oda',(t,u)=>ki(t,u,'YAS',540,1.55,'uz',{otur:1},1870),vg(.35)))],
[14,bg(Sn('aks',(t,u)=>{g.save();g.globalAlpha=.75;bin('CEM',[640,820],1440,.5,'#d8d8dc','du')(t,u);g.restore()},['YAS',330,1.45,'uz',{golge0:1,bak:.8}]))],
[()=>S[14][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[14][1]+10.5,bg(Sn('aks',atl([560,860],1500,.6,'#d8d8dc',1,1),['SER',320,1.4,'ag',{golge0:1}],nt(640,1300)))]]})();
SC.hekimoglu=(()=>{const K0={HEK:erk('#2c2a34','#b83a3a','#1e1c24',{sirma:1}),BEY:{biyik:1,kaftan:k2('#5a2c3c'),ust:k2('#5a2c3c'),sirma:1,kusak:'#c89a3c',kasket:k2('#2a2430')},NAR:kiz('#3c6a8a','#8c2c4a','#fbeee0'),JAN:ASKER};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('dag',['HEK',430,1.5,'se',{golge0:1}],tuf(780,1640,1.05,-.5,1)))],
[1,bg(Sn('kog',['HEK',540,1.4,'mu']))],
[2,bg(Sn('yay',['HEK',230,1.2,'mu'],['NAR',540,1.15,'mu'],(t,u)=>ki(t,u,'BEY',890,1,'kz',{},1700),kpl(390,1280)))],
[3,bg(Sn('kog2',['BEY',800,1.3,'!kz','L'],['HEK',290,1.25,'se']))],
[4,bg(Sn('oda',(t,u)=>{const k=E(.4,.46,u)*(1-E(.46,.8,u));krt(.45)();g.fillStyle=`rgba(255,240,205,${k})`;g.fillRect(-200,-300,1500,2500)},['HEK',290,1.3,'kz',{ac:.4}],['BEY',820,1.35,'kz',{ac:.4}],vg(.5)))],
[5,bg(Sn('dag',['HEK',[260,640],1.3,'se',{sag:[70,100],yr:1,sol:[50,130],on:om=>{g.save();g.translate(30,om+130);tuf(0,0,.62,-.5,1)(0);g.restore()}},1850]))],
[6,bg(Sn('dag',krt(.3),iz2(540,1450,560),tuf(520,1470,1.9,-.18,1)))],
[7,bg(Sn('dag',['JAN',130,1,'se'],['JAN',330,.95,'se'],['JAN',930,1,'se'],bin('HEK',[520,800],1700,.8,'#3a3034','se')))],
[8,bg(Sn('kog',['iht',180,1.05,'!mu'],['k1',360,1,'mu'],['HEK',640,1.35,'se'],['coc',920,.9,'mu']))],
[9,bg(Sn('koa',['HEK',330,1.3,'mu','R'],['ana',780,1.2,'mu','L'],cuval(560,1560,.7)))],
[10,bg(Sn('dag',krt(.35),['HEK',540,1.3,'se',{ter:1}],(t)=>{tuf(150,1720,.9,-.2)(t);tuf(930,1720,-.9,.2)(t)},vg(.5)))],
[11,bg(Sn('koa',['e2',250,1.2,'!se','R'],['iht',560,1.15,'se'],['e3',860,1.2,'!se','L']))],
[12,bg(Sn('dag',nt(540,1200),(t,u)=>ki(t,u,'e3',400,1.35,'mu',{otur:1,...sazcal(t),ac:soyle(t)},1850),['coc',820,1,'mu']))],
[13,bg(Sn('dag',iz2(540,1200,600),['HEK',540,1.6,'du',{golge0:1,kas:.4,agiz:.2}]))],
[()=>S[13][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[13][1]+10.5,bg(Sn('dag',bin('HEK',[300,700],1700,.9,'#3a3034','du'),nt(560,1200)))]]})();
SC.zahidem=(()=>{const K0={ARA:erk('#6a5a44','#8a4a34','#5a4a3c'),ZAH:kiz('#c84a6a','#2c4a7a','#fbf0e4'),AGA:{sakal:'#5a4a40',sac:'#4a3a30',kaftan:k2('#4a3a5a'),ust:k2('#4a3a5a'),sirma:1,kusak:'#c89a3c'},DAM:erk('#3a3a4a','#e0a63c','#2a2a34')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('kon',(t,u)=>ki(t,u,'ZAH',760,1.05,'mu',{},1740),['ARA',330,1.45,'uz',{golge0:1}]))],
[1,bg(Sn('koy',['ARA',540,1.45,'du',{agiz:.3,golge0:1}]))],
[2,bg(Sn('har',['ARA',380,1.3,'se',{ter:1}],['AGA',830,1.2,'se']))],
[3,bg(Sn('kon',['ZAH',540,1.45,'mu',{golge0:1}]))],
[4,bg(Sn('kon',(t,u)=>ki(t,u,'ZAH',[850,760],.9,'mu',{},1700),['ARA',330,1.4,'uz',{golge0:1}],kpl(360,1180)))],
[5,bg(Sn('kon',['ZAH',290,1.25,'mu',{bak:0}],['ARA',800,1.2,'uz',{iy:5}]))],
[6,bg(Sn('gec',['ARA',500,1.45,'uz','O'],(t,u)=>rad(505,1610,230,[[0,'rgba(255,110,110,.6)'],[1,'rgba(255,90,90,0)']],.7+.3*Math.sin(t*3)),vg(.35)))],
[7,bg(Sn('koa',(t,u)=>gelinalayi(t,mix(520,700,u),1460,.36),['ARA',330,1.5,'ag',{golge0:1,bak:.7}]))],
[8,bg(Sn('koa',['ZAH',[600,740],1,'uz',{bas:duvak},1700],['DAM',[770,910],1,'mu',{},1700],['ARA',280,1.35,'uz',{golge0:1}]))],
[9,bg(Sn('gec',(t,u)=>ki(t,u,'ARA',480,1.45,'ag',{otur:1,...sazcal(t),ac:soyle(t)},1850),nt(660,1300)))],
[10,bg(Sn('koa',nt(300,1350),nt(760,1350),['e1',200,1.05,'!mu'],['k2',420,1,'mu'],['iht',650,1.05,'!mu'],['k1',880,1,'mu']))],
[11,bg(Sn('aks',iz2(780,1350,360),(t,u)=>{g.save();g.globalAlpha=.7;ki(t,u,'ZAH',790,1,'uz',{},1650);g.restore()},['ARA',330,1.45,'uz',{golge0:1,bak:.7}]))],
[()=>S[11][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[11][1]+10.5,bg(Sn('aks',(t,u)=>ki(t,u,'ARA',400,1.4,'ag',{golge0:1,...sazcal(t),ac:soyle(t)},1980),nt(680,1300)))]]})();
SC.yuksek_tepeler=(()=>{const K0={ZEY:kiz('#c8384a','#3c6a5a','#fbeee0'),ALB:erk('#5a3a5a','#e0a63c','#3a3a44')};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('odg',['ZEY',540,1.6,'ag',{golge0:1,bas:duvak}],vg(.3)))],
[1,bg(Sn('oda',['k1',170,1,'!mu'],['k2',370,1,'!mu'],['kzc',900,.95,'mu'],['ZEY',650,1.25,'ag',{bas:duvak}],()=>{for(const x of[230,430,850])mum(x,1700,.8,x)}))],
[2,bg(Sn('odg',['ZEY',540,1.9,'ag',{golge0:1}],vg(.45)))],
[3,bg(Sn('yay',['ZEY',540,1.45,'mu',{golge0:1}]))],
[4,bg(Sn('yol',bin('ZEY',[480,560],1800,1.25,'#e6ddd2','uz',{bas:duvak}),['ALB',[850,930],1.05,'se',{},1790]))],
[5,bg(Sn('aks',t=>uzunyol(t),bin('ZEY',[520,560],1560,.4,'#e6ddd2','uz',{bas:duvak})))],
[6,bg(Sn('kis',ky(110),['ZEY',430,1.5,'uz',{golge0:1,bak:-.7}],vg(.3)))],
[7,bg(Sn('oda',['ZEY',300,1.25,'uz',{iy:6}],['ALB',780,1.35,'!kz','L'],vg(.35)))],
[8,bg(Sn('aks',()=>yol('#4a3044',()=>{g.moveTo(-200,1900);g.quadraticCurveTo(300,1700,560,1330);g.quadraticCurveTo(800,1340,1300,1900);g.lineTo(1300,2200);g.lineTo(-200,2200)}),t=>tasev(520,1390,200,150,'#a88478','#664852',1,t,{pen:[.1],kapi:.55}),()=>evler(80,1890,'#7a5c70','#3c2c48',1,.8,60,460)))],
[9,bg(Sn('aks',()=>yol('#4a3044',()=>{g.moveTo(-200,1640);g.quadraticCurveTo(400,1600,1300,2000);g.lineTo(1300,2200);g.lineTo(-200,2200)}),(t,u)=>ki(t,u,'ZEY',330,1.35,'ag',{bak:.8,ac:soyle(t),yr:1,sag:[80,40]},1760),nt(700,1300)))],
[10,bg(Sn('odg',yatak('ZEY')))],
[11,bg(Sn('yol',['ana',[260,480],1.15,'uz',(t)=>({yuru:t*6}),1830],['iht',[560,780],1.2,'uz',(t)=>({yuru:t*6}),1830]))],
[12,bg(Sn('odg',['iht',900,1.05,'ag',{golge0:1},1600],['ana',720,1.05,'ag',{golge0:1},1590],yatak('ZEY',{ac:.25})))],
[13,bg(Sn('oda',iz2(540,1400,520),['ZEY',540,1.6,'ag',{golge0:1,bas:duvak}]))],
[()=>S[13][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[13][1]+10.5,bg(Sn('aks',()=>yol('#4a3044',()=>{g.moveTo(-200,1640);g.quadraticCurveTo(400,1600,1300,2000);g.lineTo(1300,2200);g.lineTo(-200,2200)}),(t,u)=>ki(t,u,'ZEY',330,1.35,'ag',{bak:.8},1760),nt(680,1300)))]]})();
SC.suzan_suzi=(()=>{const K0={SUZ:kiz('#7a3a8a','#2c5a6a','#f4e8f4'),ADI:erk('#4a5a3a','#a83a3a','#4a4a54'),ZNG:{sakal:'#5a4a40',sac:'#4a3a30',kaftan:k2('#3a4a6a'),ust:k2('#3a4a6a'),sirma:1,kusak:'#c89a3c'},HNM:kiz('#6a2c4a','#3a3a5a','#f0e4d4',{sac:'#5a4a44',orgu:0})};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('ira',['SUZ',540,1.55,'uz',{golge0:1}]))],
[1,bg(Sn('oda',['ZNG',320,1.3,'uz'],['HNM',770,1.25,'uz'],bsk(545,1800,1)))],
[2,bg(Sn('aks',()=>yol('#5a3c50',()=>{g.moveTo(-200,1500);g.quadraticCurveTo(540,1240,1300,1500);g.lineTo(1300,2200);g.lineTo(-200,2200)}),()=>cami(560,1400,.4),['ZNG',330,1.15,'se',{goz:.2}],['HNM',740,1.1,'se',{goz:.2}]))],
[3,bg(Sn('oda',['ZNG',250,1.2,'mu'],(t,u)=>ki(t,u,'HNM',660,1.35,'mu',{iy:6,sol:[14,150],sag:[-10,170],arka:2}),knd(655,1450)))],
[4,bg(Sn('seh',['SUZ',540,1.5,'mu',{golge0:1}]))],
[5,bg(Sn('seh',['ADI',310,1.3,'mu'],['SUZ',770,1.25,'mu'],kpl(540,1250)))],
[6,bg(Sn('seh',['ZNG',230,1.25,'!kz'],['HNM',470,1.1,'uz'],['iht',850,1.2,'!kz']))],
[7,bg(Sn('gec',()=>yol('#2c2648',()=>{g.moveTo(-200,1560);g.quadraticCurveTo(540,1420,1300,1560);g.lineTo(1300,2200);g.lineTo(-200,2200)}),['ADI',330,1.25,'mu'],['SUZ',760,1.2,'mu'],kpl(545,1250)))],
[8,bg(Sn('irg',(t,u)=>{for(let i=0;i<70;i++){const x=(i*137+t*500)%1400-150,y=(i*211+t*1500)%2000;cz([[x,y],[x-14,y+50]],3,'rgba(200,215,240,.5)')}const k=Math.max(0,Math.sin(t*5)*Math.sin(t*2.3)-.6)*1.4;g.fillStyle=`rgba(220,228,255,${k})`;g.fillRect(-200,-300,1500,2500)},vg(.4)))],
[9,bg(Sn('irg',()=>{g.fillStyle='#4a4458';g.fillRect(-200,1250,1500,60);for(let i=0;i<10;i++){const x=i*112-10;g.fillStyle='#4a4458';g.fillRect(x-22,1300,40,190);g.beginPath();g.arc(x+52,1390,46,Math.PI,0);g.lineTo(x+110,1290);g.lineTo(x,1290);g.fill()}},(t,u)=>{g.save();g.globalAlpha=1-u*.7;g.translate(mix(420,640,u),1590);yol('#e8d8ec',()=>{g.moveTo(-90,0);g.quadraticCurveTo(0,-40,100,0);g.quadraticCurveTo(0,28,-90,0)});g.restore()},vg(.5)))],
[10,bg(Sn('seh',['k1',200,1.1,'!uz'],['iht',500,1.15,'!se'],['k2',820,1.1,'!uz']))],
[11,bg(Sn('seh',['ZNG',270,1.25,'uz',{iy:6}],['HNM',540,1.15,'ag'],['iht',840,1.2,'uz',{iy:6}],vg(.35)))],
[12,bg(Sn('ira',['ADI',300,1.35,'ag',{golge0:1,bak:.7}],(t,u)=>{for(let i=0;i<7;i++)rad(560+i*70,1500+20*Math.sin(t+i),60,[[0,'rgba(255,214,130,.8)'],[1,'rgba(255,200,110,0)']],.6+.4*Math.sin(t*2+i))}))],
[()=>S[12][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[12][1]+10.5,bg(Sn('ira',(t,u)=>{for(let i=0;i<9;i++)rad(((t*30+i*150)%1300)-100,1500+20*Math.sin(t+i),70,[[0,'rgba(255,214,130,.8)'],[1,'rgba(255,200,110,0)']],.8)},nt(540,1300)))]]})();
SC.misket=(()=>{const K0={HUR:kiz('#c8483c','#3a5a4a','#fbf0dc'),OSM:erk('#7a2c34','#e0a63c','#8a2c30',{sirma:1}),KIR:erk('#3a3a4a','#6a7a8a','#2a2a30',{sirma:1})};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('aks',elma(780,1640,1.4),['HUR',350,1.45,'uz',{golge0:1}]))],
[1,bg(Sn('koa',davulcu(150,1720,.95),...[400,640,880].map((x,i)=>[['e2','k1','e3'][i],x,1.15,'mu',(t)=>({sol:[-60,-90+16*Math.sin(t*6+i)],sag:[60,-90-16*Math.sin(t*6+i)],yr:1,yl:-1,basr:.08*Math.sin(t*6+i)})])))],
[2,bg(Sn('kog',['HUR',540,1.5,'mu',{golge0:1}]))],
[3,bg(Sn('kog',elma(560,1760,1.7)))],
[4,bg(Sn('yay',elma(500,1840,1.5),(t,u)=>ki(t,u,'HUR',430,.85,'mu',{otur:1,golge0:1,bak:.8,yr:1,sag:[60,-60]},1330),(t,u)=>bin('OSM',[960,860],1560,.36,'#7a4a30','mu',{},1,-1)(t,u)))],
[5,bg(Sn('koy',['HUR',290,1.2,'uz'],['KIR',780,1.4,'se']))],
[6,bg(Sn('aks',['OSM',290,1.35,'kz'],['KIR',800,1.35,'kz']))],
[7,bg(Sn('aks',['OSM',290,1.3,'se','R'],['KIR',780,1.3,'mu','L']))],
[8,bg(Sn('yay',['OSM',540,1.5,'mu',{golge0:1}],kpl(540,1150)))],
[9,bg(Sn('yay',elma(400,1840,1.5),(t,u)=>ki(t,u,'HUR',330,.8,'se',{otur:1,golge0:1,bak:.8},1330),bin('KIR',[900,790],1590,.5,'#c8c4c0','se',{},1,-1)))],
[10,bg(Sn('aks',bin('KIR',500,1840,1.4,'#c8c4c0','se')))],
[11,bg(Sn('aks',elma(540,1720,1.6),(t,u)=>{for(let i=0;i<9;i++){const v=cl(u*1.5-i*.05);el(330+i*56,1250+560*v*v,20,20,'#d8c040')}g.save();g.translate(mix(420,480,u),mix(1330,1800,E(0,.8,u)));g.rotate(u*1.5);yol('#fbf0dc',()=>{g.moveTo(-60,0);g.quadraticCurveTo(0,-44,70,0);g.quadraticCurveTo(0,30,-60,0)});g.restore()},(t,u)=>krt(.4*u)(),vg(.45)))],
[12,bg(Sn('gec',['OSM',480,1.55,'!ag',{golge0:1}],vg(.4)))],
[13,bg(Sn('koa',['e2',250,1.15,'se'],['k1',540,1.1,'uz'],['e3',830,1.15,'se'],nt(540,1250)))],
[()=>S[13][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[13][1]+10.5,bg(Sn('aks',elma(800,1700,1.4),['OSM',330,1.35,'ag',{golge0:1}],nt(560,1250)))]]})();
SC.selanik=(()=>{const K0={MEH:erk('#3a4a6a','#a83a3a','#8a2430'),FIT:kiz('#4a8a8a','#8a3a5a','#fbeef4'),RUS:{sakal:'#8a8078',sac:'#7a7068',kaftan:k2('#4a2c3c'),ust:k2('#4a2c3c'),sirma:1,kusak:'#c89a3c',kasket:k2('#8a2430')}};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('gec',kbr(800,1680,1),['MEH',380,1.5,'ag',{golge0:1}],vg(.35)))],
[1,bg(Sn('oda',kumas(),['MEH',360,1.3,'mu',{golge0:1},1760],['RUS',790,1.3,'se',{golge0:1},1770]))],
[2,bg(Sn('seh',['MEH',310,1.3,'mu'],['FIT',770,1.25,'mu'],kpl(540,1250)))],
[3,bg(Sn('oda',['RUS',540,1.3,'mu'],['MEH',220,1.15,'mu'],['FIT',870,1.1,'mu']))],
[4,bg(Sn('seh',davulcu(250,1780,1.2),sandik(720,1800,1.5)))],
[5,bg(Sn('seh',(t,u)=>{g.save();g.globalAlpha=E(.2,.9,u)*.6;for(let i=0;i<16;i++)el(((i*170+t*70)%1500)-200,1250+(i%5)*110,240,70,'#5a6a58');g.restore()},(t,u)=>krt(.4*u)(),vg(.4)))],
[6,bg(Sn('odg',yatak('FIT'),(t,u)=>krt(.5*E(.5,1,u))()))],
[7,bg(Sn('odg',sandik(300,1780,1.4),(t)=>{cz([[620,900],[900,900]],12,'#3e2618');g.save();g.translate(760,900);g.rotate(.02*Math.sin(t));yol(lg(-120,0,120,0,'#f4eee4','#c8bcb0'),()=>{g.moveTo(-40,10);g.lineTo(40,10);g.lineTo(80,60);g.lineTo(50,170);g.lineTo(150,560);g.lineTo(-150,560);g.lineTo(-50,170);g.lineTo(-80,60)});g.fillStyle='#e6b448';g.fillRect(-52,165,104,10);g.restore()},vg(.5)))],
[8,bg(Sn('gec',['e2',850,1.1,'uz'],['iht',650,1.05,'uz'],['MEH',300,1.35,'ag','R'],vg(.3)))],
[9,bg(Sn('gec',()=>{el(700,1800,200,46,'#1c1420');el(880,1760,120,60,'#5a4438')},(t,u)=>{const v=Math.sin(t*2.6);ki(t,u,'MEH',400,1.35,'ag',{egil:.08+.05*v,sol:[70,110+20*v],sag:[60,80+30*v],on:om=>{cz([[-20,om+90+20*v],[150,om+290+20*v]],14,'#7a4c2a');yol('#a0a6b0',()=>{const y=om+280+20*v;g.moveTo(135,y);g.lineTo(175,y-10);g.lineTo(200,y+50);g.lineTo(160,y+60)})}},1830)},vg(.4)))],
[10,bg(Sn('gec',kbr(820,1720,1),(t,u)=>ki(t,u,'MEH',360,1.4,'ag',{otur:1,ac:soyle(t)},1850),nt(560,1300),vg(.35)))],
[11,bg(Sn('kis',davulcu(540,1840,1.45,4),(t)=>{g.fillStyle='rgba(30,40,60,.2)';g.fillRect(-200,-300,1500,2500)},ky(60),vg(.4)))],
[()=>S[11][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[11][1]+10.5,bg(Sn('gec',kbr(800,1700,1),['MEH',340,1.35,'ag',{golge0:1}],nt(560,1300)))]]})();
SC.bitliste_bes_minare=(()=>{const K0={BAB:{sakal:'#a8a098',sac:'#a8a098',ust:k2('#5a4a3c'),kusak:'#6a4a3a'},OGB:erk('#4a5a6a','#8a4a34','#5a5048'),ARS:{biyik:1,sac:'#6a625c',kasket:0,ust:k2('#3a4a5a'),pant:k2('#4a4a54'),kusak:0}};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('aks',bitlis(5),['BAB',540,1.45,'uz',{golge0:1}]))],
[1,bg(Sn('kis',ky(120),['ana',[640,500],1.1,'uz',{},1800],['iht',[840,700],1.15,'uz',{},1830],['coc',[440,300],.9,'uz',{},1840],['k1',[1020,880],1.05,'uz',{},1790]))],
[2,bg(Sn('yol',['BAB',[300,440],1.2,'uz',{},1820],['OGB',[560,700],1.25,'se',{},1830]))],
[3,bg(Sn('dag',['BAB',340,1.25,'uz'],['OGB',760,1.3,'se']))],
[4,bg(Sn('dag',['OGB',[620,900],1.1,'se',{},1790],['BAB',300,1.35,'ag','R']))],
[5,bg(Sn('aks',bitlis(5),['OGB',330,1.3,'!uz','R'],['BAB',820,1.2,'uz']))],
[6,bg(Sn('aks',(t,u)=>ki(t,u,'BAB',540,1.5,'!ag',{otur:1},1860),vg(.4)))],
[7,bg(Sn('oda',()=>{for(let j=0;j<3;j++){g.fillStyle='#4a2e20';g.fillRect(80,960+j*120,400,14);for(let i=0;i<10;i++){g.fillStyle=['#8a2c30','#2f5a68','#c89a3c','#4a6a4a'][(i+j)%4];g.fillRect(90+i*38,875+j*120,30,85)}}},['e2',620,1.4,'!se',{golge0:1,kasket:0}],kgt(900,1400,1.3)))],
[8,bg(Sn('aks',bitlis(4)))],
[9,bg(Sn('aks',bitlis(5),iz2(940,1150,260)))],
[10,bg(Sn('koa',['iht',540,1.35,'!se'],['coc',250,1,'se'],['kzc',840,1,'se']))],
[11,bg(Sn('kis',bitlis(4),ky(120),['ana',430,1.2,'ag'],['coc',680,.95,'uz'],vg(.35)))],
[12,bg(Sn('aks',bitlis(5),(t,u)=>ki(t,u,'BAB',330,1.35,'ag',{golge0:1,bak:.7})))],
[()=>S[12][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[12][1]+10.5,bg(Sn('aks',bitlis(5),['BAB',300,1.2,'uz',{golge0:1,bak:.7}],nt(620,1300)))]]})();
SC.hey_onbesli=(()=>{const K0={HUS:{...ASKER,biyik:0},HED:kiz('#c8485a','#3a5a6a','#fbeee0'),SIV:erk('#5a6a4a','#a83a3a','#6a5a4a',{biyik:0})};const bg=f=>(t,u)=>{Object.assign(KR,K0);f(t,u)};return[
[0,bg(Sn('koa',['HUS',250,1.15,'uz'],['HUS',830,1.15,'uz'],['HUS',540,1.45,'uz',{golge0:1}]))],
[1,bg(Sn('koa',['e2',300,1.2,'mu',(t)=>({sol:[-60,-90+16*Math.sin(t*6)],sag:[60,-90-16*Math.sin(t*6)],yr:1,yl:-1})],['ana',780,1.3,'ag']))],
[2,bg(Sn('dag',t=>{cz([[330,1700],[330,960]],16,'#4a3428');el(330,950,13,13,'#e6bc4c');trbayrak(338,980,430,t)},krt(.15)))],
[3,bg(Sn('kog',['e1',780,1.25,'!se','L'],kgt(560,1500,1.5),['SIV',250,1.2,'uz']))],
[4,bg(Sn('kog',['SIV',220,1.15,'du'],['SIV',540,1.2,'du',{ust:k2('#6a4a5a'),sac:'#5a3a1e'}],['SIV',850,1.15,'du',{ust:k2('#3c5a68')}]))],
[5,bg(Sn('kog',['HUS',540,1.7,'uz',{golge0:1}]))],
[6,bg(Sn('yol',...[0,1,2,3].map(i=>['HUS',[60+i*220,190+i*220],1.12,'se',{},1810+(i%2)*24])))],
[7,bg(Sn('koy',['HUS',330,1.3,'uz','R'],['HED',760,1.25,'ag']))],
[8,bg(Sn('koa',['ana',[180,320],1.2,'ag',{},1830],['nin',[400,520],1.1,'ag',{},1800],['HUS',[740,860],1.1,'uz',{},1790],['HUS',[920,1040],1.05,'uz',{},1760]))],
[9,bg(Sn('kis',ky(130),()=>{for(let i=0;i<4;i++){const x=190+i*235,y=1700+(i%2)*60;cz([[x,y],[x,y-150]],14,'#5a4638');yol('#6a764e',()=>{g.moveTo(x-52,y-130);g.bezierCurveTo(x-60,y-200,x+60,y-200,x+52,y-130)})}},vg(.45)))],
[10,bg(Sn('odg',['HED',500,1.55,'ag','O'],vg(.45)))],
[11,bg(Sn('koa',davulcu(300,1800,1.2),['e3',760,1.2,'mu',(t)=>({sol:[-60,-90+16*Math.sin(t*6)],sag:[60,-90-16*Math.sin(t*6)],yr:1,yl:-1})]))],
[12,bg(Sn('aks',t=>uzunyol(t),(t,u)=>{for(let i=4;i>=0;i--)ki(t,u,'HUS',[430+i*40,470+i*26],[.62-i*.08,.4-i*.05],'se',{sirt:1,on:null,ust:k2('#6a764e')},[1700-i*70,1500-i*55])}))],
[()=>S[12][1]+1.2,(t,u)=>koyodasi(t,u)],
[()=>S[12][1]+10.5,bg(Sn('aks',t=>uzunyol(t),(t,u)=>{for(let i=4;i>=0;i--)ki(t,u,'HUS',[470+i*26,500+i*14],[.42-i*.05,.2-i*.02],'se',{sirt:1,on:null,ust:k2('#6a764e')},[1500-i*55,1330-i*30])},['HED',270,1.3,'ag',{golge0:1,bak:.7}],nt(700,1500)))]]})();
