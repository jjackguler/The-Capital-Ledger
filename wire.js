// The wire: official notices, sorted and pictured by rule (wire-rules.js), never rewritten by a machine.
// Order of sources: the city's feed, then our hourly record of it, then the copy saved in snapshot.js.
{
const W=globalThis.Wire,B=globalThis.Bulletin,$=s=>document.querySelector(s);
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const RECORD='https://raw.githubusercontent.com/jjackguler/The-Capital-Ledger/wire/wire.json';
const ALERTS='https://weather.gc.ca/warnings/report_e.html?onrm104';
// Notices the Ledger has written up itself: the end of the city's address, and where our version is.
const OURS={'do-not-go-onto-the-rideau-canal-ice-surface':'#canal','expect-unexpected-eight-ways-prepare-extreme-winter-weather':'brief',
 'dq261204a-eng.htm':'#jobs','dq261216c-eng.htm':'#rent','dq261214a-eng.htm':'#groceries','government-of-canada-highlights-launch-of-free-ai-literacy-course-for-canadians.html':'#robots'};
const MONTHS=['Jan.','Feb.','March','April','May','June','July','Aug.','Sept.','Oct.','Nov.','Dec.'];
const today=()=>B.localNow().slice(0,10);
const stop=s=>s.replace(/\.\.$/,'.');
const when=i=>i.age===0?'today':i.age===1?'yesterday':MONTHS[+i.date.slice(5,7)-1]+' '+(+i.date.slice(8));
const get=async(u,as)=>{const c=new AbortController(),t=setTimeout(()=>c.abort(),9000);try{const r=await fetch(u,{signal:c.signal,cache:'no-store'});if(!r.ok)throw Error(r.status);return await r[as]()}finally{clearTimeout(t)}};

function card({desk,title,href,meta,ours,urgent,outside}){
 const a=el('article','wcard'+(urgent?' urgent':'')),i=el('img'),d=el('div'),h=el('h4'),l=el('a','',title),m=el('p','wmeta',meta);
 i.src=`tiles/${desk}-s.jpg`;i.alt='';i.width=i.height=176;i.loading='lazy';i.style.background=W.DESKS[desk].ground;
 l.href=href;if(outside)l.rel='noopener';h.append(l);
 d.append(el('p','wdesk',W.DESKS[desk].name+(urgent?', urgent':'')),h,m);
 if(ours){const b=el('button','ours','Read our version');b.type='button';b.onclick=()=>ours[0]==='#'?location.hash=ours:document.getElementById(ours)?.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start'});d.append(b)}
 a.append(i,d);return a;
}

let items=[],origin='saved',stamp='';
function paintCity(){
 dispatchEvent(new CustomEvent('ledger:wire',{detail:W.rank(items,today())}));
 const box=$('#wire-city'),note=$('#wire-note');if(!box)return;
 // the city first: at most three of the eight cards are federal
 let fed=0;const list=W.rank(items,today()).filter(i=>!W.federal(i)||++fed<=3).slice(0,8);
 box.replaceChildren(...list.map(i=>card({desk:i.desk,title:i.title,href:i.link,outside:true,urgent:i.hot,meta:W.from(i.link)+', '+when(i),ours:OURS[i.link.split('/').pop()]})));
 if(note)note.textContent=stop(origin==='live'?`Read from the city’s news feed at ${B.clock(B.localNow())}.`:origin==='record'?`From our own record of the official notices, last read ${stamped(stamp)}.`:`A copy of the official notices saved ${B.day(SNAPSHOT.at,B.localNow())}.`);
}
// a time, with its day when that day is not today
const stamped=iso=>{const t=B.localNow(new Date(iso));return (t.slice(0,10)===today()?'':B.day(t,B.localNow())+' ')+'at '+B.clock(t)};
function paintNow(s){
 const box=$('#wire-now'),head=$('#wire-now-head');if(!box)return;const out=[];
 if(head)head.textContent=s.live?'Right now':stop(`As it stood ${B.day(s.now,B.localNow())} at ${B.clock(s.now)}`);
 for(const a of (s.weather?.alerts||(s.weather?.warn||[]).map(name=>({name}))).slice(0,2))
  out.push(card({desk:'weather',title:a.name,href:a.url||ALERTS,outside:true,meta:stop('Environment Canada'+(a.issued?', issued '+stamped(a.issued):'')+'.')+' We link to its words and do not change them.'}));
 for(const e of s.events.filter(e=>e.type==='INCIDENT'&&!e.soon).slice(0,3))
  out.push(card({desk:'roads',title:e.text,href:'#traffic',meta:'City of Ottawa traffic desk'}));
 if(!out.length)out.push(el('p','wquiet','Nothing urgent from the weather office or the city’s traffic desk.'));
 box.replaceChildren(...out);
}
addEventListener('ledger:live',e=>paintNow(e.detail));

items=(SNAPSHOT.city||[]).map(([date,desk,title,slug])=>({date,desk,title,link:'https://ottawa.ca/en/city-hall/city-news/newsroom/'+slug,urgent:W.urgent(title)})).concat((SNAPSHOT.ncc||[]).map(([date,desk,title,slug,urgent])=>({date,desk,title,link:'https://ncc-ccn.gc.ca/news/'+slug,urgent:!!urgent}))).concat((SNAPSHOT.federal||[]).map(([date,desk,title,link])=>({date,desk,title,link,urgent:false})));
if(SNAPSHOT.wire){items=SNAPSHOT.wire.items.filter(W.valid);stamp=SNAPSHOT.wire.built;origin='record'}
paintCity();
(async()=>{
 try{const got=W.readFeed(await get(W.FEED,'text'));if(got.length>=3){items=[...got,...items.filter(i=>W.from(i.link)!=='City of Ottawa')];origin='live';paintCity()}}catch{}
 try{const j=await get(RECORD+'?t='+Math.floor(Date.now()/6e5),'json');const got=(j.items||[]).filter(W.valid);if(got.length>=3&&Date.parse(j.built)>Date.parse(SNAPSHOT.wire?.built||0)){if(origin==='live'){const n=got.filter(i=>W.from(i.link)!=='City of Ottawa');if(n.length)items=[...items.filter(i=>W.from(i.link)==='City of Ottawa'),...n]}else{items=got;origin='record';stamp=j.built}paintCity()}}catch{}
})();
}
