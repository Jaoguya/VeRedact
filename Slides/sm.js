
// ---- vector system model. Phase slides follow "How it works: six phases" (veredact-pq-deck):
// whole figure in a card, the phase's parts in colour, the rest greyed, camera zoomed on the phase. Static.
const SM=(()=>{
 const F='"Noto Serif",Georgia,"Times New Roman",serif', FRAME='#112a5d', BLUE='#2e78bd';
 const IB=__ICONBOXES__; // padded icon crops in 1920x1080 model coords
 const ENT={do:{l:['Data Owner','(DO)'],cx:229,b:[269,299]},au:{l:['Auditor','(AU)'],cx:229,b:[638,672]},
  ar:{l:['Authorized Requestor','(AR)'],cx:228.5,b:[1008,1042]},vps:{l:['Validation and Policy Service','(VPS)'],cx:785,b:[1008,1042]},
  rc:{l:['Redaction Committee','(RC)'],cx:1298,b:[1009,1043]}};
 const SUB={mt:{x:752.5,l:['Merkle Tree','(BIMC)'],b:[535,564],fs:28},ch:{x:1030.5,l:['PQ-CH'],b:[552],fs:32},
  rli:{x:1308.5,l:['SA-RLI'],b:[552],fs:32},rai:{x:1587.5,l:['RAI'],b:[552],fs:32}};
 // per phase: coloured parts + the reference deck's zoom boxes (% of the figure)
 const PH={2:{n:['do','submit','ledger','mt','ch','rli'],z:[[6.2,3.2,30.2,25.5],[38.8,4.6,57.6,25],[38.8,30.4,43,24.1]]},
  3:{n:['ar','rr','vps','vr','rli'],z:[[2.1,70.4,60,27.3],[67.9,30.4,13.9,24.1]]},
  4:{n:['vr','rc','abr'],z:[[45.8,77.8,12.5,5.6],[58.3,70.8,18.8,26.6],[66.9,63.1,10.8,6.9]]},
  5:{n:['ledger','mt','ch','rli'],z:[[38.8,4.6,57.6,25],[38.8,30.4,43,24.1]]},
  6:{n:['au','audit','rai'],z:[[7.3,37,29.2,26],[82.4,30.4,14,24.1]]}};
 const txt=(t,x,y,fs)=>`<text x="${x}" y="${y}" font-size="${fs}" text-anchor="middle" font-weight="700" fill="#000" font-family='${F}'>${t}</text>`;
 const img=(k,x0,y0,x1,y1)=>`<image decoding="sync" href="${IMG['ic_'+k]}" x="${x0}" y="${y0}" width="${x1-x0}" height="${y1-y0}"/>`;
 const ic=k=>img(k,...IB[k]);
 const popImg=(k,x0,y0,x1,y1,sc)=>img(k,x0,y0,x1,y1).replace('<image decoding="sync" ',`<image class="smp" style="--o:${(x0+x1)/2}px ${(y0+y1)/2}px;--s:${sc}" `);
 const chev=(x,y,d)=>`<polyline points="${x-14*d},${y-10.5} ${x},${y} ${x-14*d},${y+10.5}" fill="none" stroke="#000" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`;
 const H=(x0,x1,y,d,lab,ly)=>`<line x1="${x0}" y1="${y}" x2="${x1}" y2="${y}" stroke="#000" stroke-width="5.5"/>`+chev(d>0?x1:x0,y,d)+txt(lab,(x0+x1)/2,y+ly,25);
 const dash=(x,y,w,h)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="34" fill="none" stroke="${FRAME}" stroke-width="5" stroke-dasharray="35 7"/>`;
 const P={};
 for(const k in ENT){const e=ENT[k],b=IB[k];P[k]=`<g class="smp" style="--o:${(b[0]+b[2])/2}px ${(b[1]+b[3])/2}px;--s:1.15">`+ic(k)+txt(e.l[0],e.cx,e.b[0],31)+txt(e.l[1],e.cx,e.b[1]+1,31)+'</g>'}
 P.pbn=`<rect x="728.5" y="32.5" width="1134" height="566" rx="44" fill="none" stroke="${FRAME}" stroke-width="6"/>`+txt('Permissioned Blockchain Network',1298.5,639,34)+txt('(PBN)',1298.5,674,34);
 {let L=dash(752.5,57,1092,255);const B=IB.blk;
  [0,339.5,679].forEach(o=>L+=popImg('blk',B[0]+o,B[1],B[2]+o,B[3],1.12));
  [1051,1391].forEach(x=>L+=`<line x1="${x}" y1="165" x2="${x+132}" y2="165" stroke="${BLUE}" stroke-width="10"/><polyline points="${x+111},146 ${x+136},165 ${x+111},184" fill="none" stroke="${BLUE}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`);
  P.ledger=L+txt('Transaction Ledger',1298.5,286,32)}
 for(const k in SUB){const u=SUB[k];P[k]=dash(u.x,336.5,257,244)+popImg(k,...IB[k],1.1)+u.l.map((t,i)=>txt(t,u.x+128.5,u.b[i],u.fs)).join('')}
 P.submit=H(339,688,185.5,1,'Submit Transaction',-12.5);
 P.audit=H(343,692,537,1,'Audit Query',-16)+H(343,692,559,-1,'Authenticated State',31);
 P.rr=H(343,688,887,1,'Redaction Request',-16);
 P.vr=H(881,1191,887,1,'Validated Request',-16);
 P.abr=`<line x1="1298" y1="754" x2="1298" y2="688" stroke="#000" stroke-width="5.5"/><polyline points="1287.5,702 1298,688 1308.5,702" fill="none" stroke="#000" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>`+txt('Authorized',1399.5,719,25)+txt('Batch Request',1399.5,743,25);
 const ORDER=['pbn','ledger','mt','ch','rli','rai','submit','audit','rr','vr','abr','do','au','ar','vps','rc'];
 const hot=(ph,k)=>!PH[ph]||PH[ph].n.includes(k);
 function cam(ph){const Q=PH[ph];if(!Q)return {s:1,cx:960,cy:540};
  let x0=100,y0=100,x1=0,y1=0;Q.z.forEach(b=>{x0=Math.min(x0,b[0]);y0=Math.min(y0,b[1]);x1=Math.max(x1,b[0]+b[2]);y1=Math.max(y1,b[1]+b[3])});
  const s=Math.max(1,Math.min(92/(x1-x0),92/(y1-y0),1.9)),vw=1920/s,vh=1080/s;
  const vx=Math.max(0,Math.min(1920-vw,(x0+x1)/200*1920-vw/2)),vy=Math.max(0,Math.min(1080-vh,(y0+y1)/200*1080-vh/2));
  return {s,cx:vx+vw/2,cy:vy+vh/2}}
 // packets travelling along the phase's arrows (same paths as the reference deck)
 const PK={submit:[[339,185.5,688,185.5,0]],rr:[[343,887,688,887,0]],vr:[[881,887,1191,887,-.8]],abr:[[1298,754,1298,688,-.6]],
  audit:[[343,537,692,537,0],[692,559,343,559,-.8]]};
 function svg(ph){const Q=PH[ph];let g='',pk='';
  ORDER.forEach(k=>g+=`<g data-k="${k}">${P[k]}</g>`);
  if(false)Q.n.forEach(k=>(PK[k]||[]).forEach(p=>{pk+=`<circle class="pk" r="8" cx="${p[0]}" cy="${p[1]}" fill="#0b0f19" stroke="rgba(11,15,25,.18)" stroke-width="12">`+
   `<animate attributeName="cx" from="${p[0]}" to="${p[2]}" dur="1.6s" begin="${p[4]}s" repeatCount="indefinite"/><animate attributeName="cy" from="${p[1]}" to="${p[3]}" dur="1.6s" begin="${p[4]}s" repeatCount="indefinite"/></circle>`}));
  return `<svg viewBox="0 0 1920 1080" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" style="display:block"><g class="cam"><g class="cam2">${g}${pk}</g></g></svg>`}
 // put a rendered figure into the look of phase `ph` (grey/colour + camera)
 function state(sm,ph){const c=sm.querySelector('.cam');if(!c)return;const v=cam(ph);c.style.transform=`translate(960px,540px) scale(${v.s})`;sm.querySelector('.cam2').style.transform=`translate(${-v.cx}px,${-v.cy}px)`;
  c.querySelectorAll('g[data-k]').forEach(g=>{const h=hot(ph,g.dataset.k);g.classList.toggle('smg',!h);g.classList.toggle('smh',h&&!!PH[ph])})}
 return {svg,state}})();
// keep every icon decoded and painted (a tiny invisible holder), so a phase slide never opens with icons missing
{const kp=document.createElement('div');kp.style.cssText='position:fixed;left:0;top:0;width:3px;height:3px;overflow:hidden;opacity:.01;pointer-events:none;z-index:-1';
 Object.keys(IMG).filter(k=>k.startsWith('ic_')).forEach(k=>{const im=new Image();im.src=IMG[k];im.decoding='sync';im.style.cssText='display:block;width:220px;height:220px';kp.appendChild(im)});
 document.body.appendChild(kp)}
$$('.sm[data-ph]').forEach(el=>{el.innerHTML=SM.svg(+el.dataset.ph);if(el.classList.contains('smv'))SM.state(el,+el.dataset.ph)});
