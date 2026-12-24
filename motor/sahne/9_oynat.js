const VS=SC[EP.sahne],V=VS.map(v=>v[1]),C=VS.map((v,i)=>i?(typeof v[0]=='function'?v[0]():s0(v[0])-.45):0).concat([D+1]);
function wrap(s,sz,mx){g.font=F(sz);const w=s.split(' ');for(let n=1;n<6;n++){if(g.measureText(s).width/n>mx)continue;let best=null;const rec=(i,ls)=>{if(ls.length==n-1||i>=w.length){const l=w.slice(i).join(' '),a=l?ls.concat(l):ls,m=Math.max(...a.map(z=>g.measureText(z).width));if(m<=mx&&(!best||m<best[0]))best=[m,a];return}for(let j=i+1;j<w.length;j++)rec(j,ls.concat(w.slice(i,j).join(' ')))};rec(0,[]);if(best)return best[1]}return[s]}
const ap=s=>s.replace(/'/g,'’');let CAP,KN,BT;const BIT=EP.bitis;
function scene(i,t){g.save();V[i](t,cl((t-C[i])/(Math.min(D,C[i+1])-C[i])));g.restore()}
function draw(t){g=main;if(!CAP){CAP=EP.cap.map(([s])=>wrap(ap(s),64,900));KN=wrap(ap(EP.kanca),104,900);BT=wrap(ap(BIT[0]),100,920)}
 let i=0;while(t>=C[i+1])i++;const x=.35;scene(i,t);const bl=(j,a)=>{g=octx;scene(j,t);g=main;g.globalAlpha=a;g.drawImage(off,0,0);g.globalAlpha=1};if(i<V.length-1&&t>C[i+1]-x)bl(i+1,(t-(C[i+1]-x))/(2*x));else if(i>0&&t<C[i]+x)bl(i-1,.5-(t-C[i])/(2*x));
 let q=g.createLinearGradient(0,180,0,680);q.addColorStop(0,'rgba(3,4,14,.62)');q.addColorStop(.65,'rgba(3,4,14,.44)');q.addColorStop(1,'rgba(3,4,14,0)');g.fillStyle=q;g.fillRect(0,180,W,500);g.fillStyle='rgba(3,4,14,.62)';g.fillRect(0,0,W,180);
 const e=E(D-2.4,D-1.8,t);if(e>0){g.fillStyle=`rgba(3,3,10,${e})`;g.fillRect(0,0,W,H);EP.turku?(g.globalAlpha=e,saz(420,1150,1,-.35,t),g.globalAlpha=1):nur(540,1150,34,t,e);BT.forEach((l,j)=>txt(l,540,800-(BT.length-1-j)*108,F(100),'#ffe2a0',e));txt(BIT[1]||'',540,890,F(56),'#fff',e);txt(EP.kaynak||'',540,1430,F(40),'#c9c9d6',e)}
 const ti=1-E(s0(1)-.6,s0(1)-.15,t);if(ti>0){KN.forEach((l,j)=>txt(l,540,370+j*112,F(104),'#ffe2a0',ti));txt(EP.ust,540,370+KN.length*112-22,F(54),'#fff',ti)}
 for(let k=1;k<S.length;k++){const a=S[k][0]-.15,b=k<S.length-1?Math.min(S[k][1]+.75,S[k+1][0]-.2):EP.turku?S[k][1]+1:D-2.4,al=E(a,a+.25,t)*(1-E(b-.2,b,t));if(al>0){CAP[k].forEach((l,j)=>txt(l,540,350+j*76,F(64),'#fff',al));if(EP.cap[k][1])txt(EP.cap[k][1],540,350+CAP[k].length*76-8,F(40),'#ffd890',al)}}
 if(EP.turku)EP.alt&&txt(ap(EP.alt),540,650+(KN.length-2)*112,F(46),'#ffd890',ti);const fo=1-E(0,.3,t);if(fo>0){g.fillStyle=`rgba(0,0,0,${fo*.7})`;g.fillRect(0,0,W,H)}}
</script>
