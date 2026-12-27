// The morning figures: Senators scores, standings and next games, the Bank of Canada's rate, the US dollar.
// day/build.mjs reads them every morning and leaves them on the day branch. The copy in day/saved.js ships with the paper.
// Headlines here follow the numbers, so none of them can go on saying "first" after the team has slipped to second.
{
const RECORD='https://raw.githubusercontent.com/jjackguler/The-Capital-Ledger/day/day.json';
const $=s=>document.querySelector(s),B=globalThis.Bulletin,today=B.localNow().slice(0,10);
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e},put=(s,x)=>document.querySelectorAll(s).forEach(n=>n.textContent=x);
const at=d=>new Date(d+'T12:00:00Z'),fmt=(d,o)=>at(d).toLocaleDateString('en-CA',{timeZone:'UTC',...o});
const day=d=>fmt(d,{month:'long',day:'numeric'}),dayY=d=>day(d)+(d.slice(0,4)===today.slice(0,4)?'':', '+d.slice(0,4));
const MON=['Jan','Feb','Mar','Apr','May','June','July','Aug','Sept','Oct','Nov','Dec'],WD=['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
const short=d=>`${MON[at(d).getUTCMonth()]}${/^(May|June|July)$/.test(MON[at(d).getUTCMonth()])?'':'.'} ${at(d).getUTCDate()}`;
const N=['no','one','two','three','four','five','six','seven','eight','nine','ten','eleven','twelve','thirteen','fourteen','fifteen','sixteen','seventeen','eighteen','nineteen','twenty'],num=n=>N[n]??String(n),cap=s=>s[0].toUpperCase()+s.slice(1);
const ORD=['first','second','third','fourth','fifth','sixth','seventh','last'],money=v=>'$'+v.toFixed(2);

function hockey(h){
 if(!['OTT','TOR'].every(c=>h.table?.some(t=>t.code===c))||!h.games||!h.next)throw Error('part of the record is missing');
 const T=h.table,o=T.findIndex(t=>t.code==='OTT'),l=T.findIndex(t=>t.code==='TOR'),O=T[o],L=T[l];
 const lead=`The Senators are ${ORD[o]}. The Leafs are ${ORD[l]}.`;
 put('.op-sports h1',lead);put('a[data-day=lead]',lead);
 put('.op-sports .dk',`Ottawa’s hockey team ${o===0?'leads its division':`is ${ORD[o]} in its division of eight`} with ${O.points} points. Toronto is ${ORD[l]} with ${L.points}.`);
 const G=h.games,ot=g=>g.end==='SO'?' in a shootout':g.end==='OT'?' in overtime':'',res=g=>g.us>g.them?`beat ${g.team} ${g.us}–${g.them}${ot(g)}`:`lost ${g.them}–${g.us} to ${g.team}${ot(g)}`;
 const next=h.next.filter(g=>g.date>=today),where=g=>g.neutral?'on neutral ice':g.home?'in Kanata':'away',p=[];
 p.push(`The Senators have won ${O.won} of their ${O.played} games and lost ${num(O.lost)} in regulation. ${h.ahead?`${cap(num(h.ahead))} ${h.ahead===1?'team has':'teams have'}`:'Nobody has'} more points in the Eastern Conference.`);
 if(G.length>1){const a=G.at(-1),b=G.at(-2);p.push(`In their last game, on ${day(a.date)}, they ${res(a)}. In the one before, on ${day(b.date)}, they ${res(b)}.`)}
 if(next.length){const [a,b]=next;p.push(`${a.date===today?'Today they':`On ${fmt(a.date,{weekday:'long'})}, ${day(a.date)}, they`} play ${a.team}, ${where(a)}${a.time?', at '+a.time.replace(/\.$/,''):''}.${b?` Then comes ${b.team} on ${day(b.date)}, ${where(b)}.`:''}`)}
 if(next.length>4){const ten=next.slice(0,10),t=next.find(g=>g.code==='TOR');p.push(`Of the next ${num(ten.length)} games, ${num(ten.filter(g=>g.home).length)} ${ten.filter(g=>g.home).length===1?'is':'are'} at home.${t?` Toronto is on the list for ${day(t.date)}, ${where(t)}.`:''}`)}
 const cols=$('.op-sports+.cols');if(cols){cols.className=`cols n${p.length} dropc`;cols.replaceChildren(...p.map(x=>{const d=el('div');d.append(el('p','',x));return d}))}
 const s=$('#t-sens');if(!s)return;
 const w=G.filter(g=>g.us>g.them).length,head=`${cap(num(w))} ${w===1?'win':'wins'} in ${num(G.length)} games`;
 if(G.length){s.querySelector('.st>h3').textContent=head;put('[data-j=t-sens] span',head);
  s.querySelector('.st>.dk').textContent=`Every game from ${day(G[0].date)} to ${day(G.at(-1).date)}. Ottawa’s score comes first. Red means Ottawa won.`;
  const r=s.querySelector('.res');r.setAttribute('aria-label',`The Senators’ last ${G.length} games`);
  r.replaceChildren(...G.map((g,i)=>{const x=el('li',g.us>g.them?'w':'l');x.style.setProperty('--i',i);x.append(el('small','',short(g.date)),el('b','',`${g.us}–${g.them}`),el('span','',(g.us>g.them?'Beat ':'Lost to ')+g.team));return x}))}
 const m=Math.max(...T.map(t=>t.points),1);
 s.querySelector('.stand').replaceChildren(...T.map((t,i)=>{const x=el('li',t.code==='OTT'?'me':''),b=el('i');b.style.setProperty('--v',(t.points/m).toFixed(3));x.append(el('em','',i+1),el('span','',t.team),b,el('b','',t.points));return x}));
 s.querySelector('.nx').replaceChildren(...next.slice(0,15).map(g=>{const x=el('li',g.home?'h':'');x.append(el('b','',`${WD[at(g.date).getUTCDay()]}. ${short(g.date)}`),el('span','',(g.home||g.neutral?'':'at ')+g.team),el('em','',g.time));return x}));
 // the month of home games: the Senators' dates come from the league, the other two teams' are typed in
 const till=h.next.at(-1)?.date||'';
 document.querySelectorAll('.cal-g li').forEach(c=>{const d=c.dataset.d;if(d<today||d>till)return;c.querySelector('.s')?.remove();const g=next.find(x=>x.home&&x.date===d);
  if(g){const q=el('p','s');q.append(el('b','','Senators'),` v. ${g.team}`);if(g.time)q.append(el('i','',', '),el('br'),g.time);(c.querySelector('.wd')).after(q)}
  c.classList.toggle('g',!!c.querySelector('p'))});
 put('[data-day=nhl]',dayY(B.localNow(new Date(h.read)).slice(0,10)));
}

const SVG='http://www.w3.org/2000/svg',X=(d,a,b,l,w)=>l+(at(d)-at(a))/(at(b)-at(a))*w;
const tag=(n,o,t)=>{const e=document.createElementNS(SVG,n);for(const k in o)e.setAttribute(k,o[k]);if(t!=null)e.textContent=t;return e};
const pct=v=>String(+v.toFixed(2));
function rate({changes:C,last}){
 const s=$('.rate svg');if(!s)return;const W=1200,H=500,end=new Date(at(last[0]).getTime()+32*864e5).toISOString().slice(0,10),x=d=>X(d,C[0][0],end,50,W-120),y=v=>H-50-v*78,now=last[1];
 let p='';C.forEach(([d,v],i)=>p+=i?`H${x(d).toFixed(1)}V${y(v).toFixed(1)}`:`M50 ${y(v).toFixed(1)}`);const e=x(last[0]);p+=`H${e.toFixed(1)}`;
 const out=[s.querySelector('defs'),tag('path',{class:'fill',d:p+`V${H-50}H50Z`,fill:'url(#coin)'}),tag('path',{class:'ln',d:p})];
 for(let n=+C[0][0].slice(0,4);n<=+last[0].slice(0,4);n++){const k=n===+C[0][0].slice(0,4)?50:x(n+'-01-01');out.push(tag('path',{class:'tick',d:`M${k.toFixed(0)} ${H-50}v8`}));if(W-k>90)out.push(tag('text',{class:'yr',x:(k+4).toFixed(0),y:H-18},n))}
 out.push(tag('text',{class:'nt',x:x('2021-03-15').toFixed(0),y:y(.25)-16,'text-anchor':'middle'},'0.25% in the pandemic'),tag('text',{class:'nt',x:x('2023-12-15').toFixed(0),y:y(5)-16,'text-anchor':'middle'},'5%, the peak, July 2023'));
 out.push(tag('circle',{cx:e.toFixed(0),cy:y(now).toFixed(0),r:8,fill:'#D4351C'}),tag('text',{class:'nowt',x:e.toFixed(0),y:(y(now)-20).toFixed(0),'text-anchor':'middle'},pct(now)+'%'));
 s.replaceChildren(...out);s.setAttribute('aria-label',`The Bank of Canada’s policy rate since 2019: 1.75 per cent, down to 0.25 in 2020, up to 5 in July 2023, and ${pct(now)} per cent on ${dayY(last[0])}.`);
 // the lead story is about the December 2026 decision. After the next change the page says what changed, and the old story steps aside
 const [d,v]=C.at(-1),was=C.at(-2)?.[1];
 if(d>'2026-12-10'&&was!=null){put('.op-money h1',`The Bank’s rate is ${v>was?'up':'down'} to ${pct(v)} per cent`);put('.op-money .dk',`It was ${pct(was)} per cent until the change took effect on ${dayY(d)}. ${v>was?'Borrowing costs more, and savings pay more.':'Borrowing costs less, and savings pay less.'}`);$('.op-money+.cols')?.remove();
  document.querySelectorAll('#t-rate .sl a').forEach(a=>{if(/2026-12-09/.test(a.href)){a.href='https://www.bankofcanada.ca/press/press-releases/';a.textContent='press releases'}})}
}
function dollar(f){
 const t=$('#t-dollar'),s=$('.fx svg');if(!t||!s)return;const W=1100,H=360,L=f.line,a=L[0][0],b=L.at(-1)[0],lo=f.low[1]-.02,hi=f.high[1]+.015,x=d=>X(d,a,b,10,W-130),y=v=>H-40-(v-lo)/(hi-lo)*(H-80);
 const gap=f.last[1]/f.average-1,head=gap>.01?'A US dollar costs more than usual':gap<-.01?'A US dollar costs less than usual':'The US dollar is close to its price for the year';
 t.querySelector('h3').textContent=head;put('[data-j=t-dollar] span',head);
 t.querySelector('.st>p').textContent=`On ${dayY(f.last[0])}, one US dollar cost ${money(f.last[1])}. A year earlier it cost ${money(f.first[1])}. The average over the year is ${money(f.average)}.`;
 const out=[],step=hi-lo>.16?.05:.04;
 for(let v=Math.ceil(lo/step)*step;v<hi-.004;v+=step)out.push(tag('path',{class:'gr',d:`M10 ${y(v).toFixed(0)}H${W-120}`}),tag('text',{class:'gt',x:W-112,y:(y(v)+5).toFixed(0)},money(v)));
 for(let i=0,d=new Date(at(a.slice(0,8)+'01'));i<13;i++,d.setUTCMonth(d.getUTCMonth()+1)){const k=d.toISOString().slice(0,10);if(k>=a&&k<=b&&[0,3,6,9].includes(d.getUTCMonth())&&x(k)<W-210)out.push(tag('text',{class:'yr',x:x(k).toFixed(0),y:H-8},fmt(k,{month:'long'})))}
 out.push(tag('polyline',{class:'ln',points:L.map(([d,v])=>`${x(d).toFixed(1)},${y(v).toFixed(1)}`).join(' ')}),tag('circle',{cx:x(b).toFixed(0),cy:y(f.last[1]).toFixed(0),r:8,fill:'#D4351C'}));
 const mark=(w,[d,v],dy)=>{const k=x(d),n=k<260?'start':k>W-380?'end':'middle';out.push(tag('text',{class:'nt',x:k.toFixed(0),y:(y(v)+dy).toFixed(0),'text-anchor':n},`${w}: ${money(v)}, ${day(d)}`))};
 mark('Cheapest',f.low,30);mark('Dearest',f.high,-12);
 s.replaceChildren(...out);s.setAttribute('aria-label',`What one US dollar cost in Canadian dollars over a year: ${money(f.first[1])} on ${dayY(a)}, ${money(f.last[1])} on ${dayY(b)}.`);
}
let shown={};
function show(j){
 for(const [k,fn] of [['nhl',hockey],['bank',b=>{rate(b.rate);dollar(b.dollar);put('[data-day=bank]',dayY(B.localNow(new Date(b.read)).slice(0,10)))}]]){
  const x=j?.[k];if(!x||Date.parse(x.read)<=Date.parse(shown[k]||0))continue;
  try{fn(x);shown[k]=x.read}catch(e){console.warn('Morning figures, '+k+':',e)}}
}
// a sentence about a coming date leaves the page when the date has passed
document.querySelectorAll('[data-until]').forEach(n=>{if(today>n.dataset.until)n.remove()});
show(globalThis.SAVED_DAY);
fetch(RECORD+'?t='+Math.floor(Date.now()/6e5)).then(r=>r.ok?r.json():Promise.reject()).then(show).catch(()=>{});
}
