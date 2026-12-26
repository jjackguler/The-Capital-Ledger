// Right now: one short timeline of the city's day. It reads the clock, the sun, the live roads and weather,
// the official notices and the calendar, and it moves by itself. Nothing here is written by hand except the deadlines.
{
const B=globalThis.Bulletin,W=globalThis.Wire,$=s=>document.querySelector(s),box=$('#now');
if(box){
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
// day, time or '', what ends or starts, link
const DUE=[['2026-12-29','16:00','Last call for five volunteer seats on the library board','#help'],['2026-12-31','','Deadline for the Stittsville food warehouse to find its money','#crates'],['2027-01-01','','No garbage pickup. Friday’s goes out Saturday','#city'],['2027-01-04','','Back to school at both English boards','#schools'],['2027-01-10','','Last day to tell the city what to keep','#budget'],['2027-01-27','','The draft city budget comes out','#budget']];
let live=null,notices=[];
const at=d=>new Date(d+'T12:00:00Z'),gap=(a,b)=>Math.round((at(b)-at(a))/864e5),plus=(d,n)=>{const x=at(d);x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
const dayName=(d,t)=>{const n=gap(t,d);return n===0?'Today':n===1?'Tomorrow':n===-1?'Yesterday':n>0&&n<7?DAY[at(d).getUTCDay()]:MON[at(d).getUTCMonth()].slice(0,n<0||n>6?9:9)+' '+at(d).getUTCDate()};
const h24=s=>{const m=/^(\d+)(?::(\d+))? ([ap])\.m\.$/.exec(s||'');return m?String(+m[1]%12+(m[3]==='p'?12:0)).padStart(2,'0')+':'+(m[2]||'00'):''};
// sunrise and sunset for Ottawa, in minutes after midnight UTC (NOAA's short formula, good to about a minute)
function sun(d){const r=Math.PI/180,x=at(d),n=(x-Date.UTC(x.getUTCFullYear(),0,1,12))/864e5,g=2*Math.PI/365*n,lat=45.4215*r,lon=-75.6972;
 const eq=229.18*(.000075+.001868*Math.cos(g)-.032077*Math.sin(g)-.014615*Math.cos(2*g)-.040849*Math.sin(2*g)),de=.006918-.399912*Math.cos(g)+.070257*Math.sin(g)-.006758*Math.cos(2*g)+.000907*Math.sin(2*g)-.002697*Math.cos(3*g)+.00148*Math.sin(3*g);
 const ha=Math.acos(Math.cos(90.833*r)/(Math.cos(lat)*Math.cos(de))-Math.tan(lat)*Math.tan(de))/r;
 return [720-4*(lon+ha)-eq,720-4*(lon-ha)-eq].map(m=>B.localNow(new Date(Date.parse(d+'T00:00:00Z')+m*6e4)))}
const left=(a,b)=>{const m=Math.round((Date.parse(b+':00Z')-Date.parse(a+':00Z'))/6e4);return m<60?m+(m===1?' minute':' minutes'):Math.floor(m/60)+(m<120?' hour':' hours')+(m%60?' '+m%60+' min':'')};
function row(when,text,href,meta,cls=''){const l=el('li',cls),b=el('b','',when),d=el('div'),a=el(href?'a':'span','t',text);if(href)a.href=href;d.append(a);if(meta)d.append(el('small','',meta));l.append(b,d);return l}
function paint(){
 const now=B.localNow().slice(0,16),t=now.slice(0,10),out=[];
 $('#now-clock').textContent=B.clock(now);$('#now-day').textContent=DAY[at(t).getUTCDay()]+', '+MON[at(t).getUTCMonth()]+' '+at(t).getUTCDate();
 // what came in
 for(const n of notices.slice(0,2).reverse())out.push(row(dayName(n.date,t),n.title,n.link,W.from(n.link)));
 // now
 // a saved copy counts as now only on the day it was saved
 const s=live&&(live.live||live.now.slice(0,10)===t)?live:null,sky=s?.weather,inc=s?s.events.filter(e=>e.type==='INCIDENT'&&!e.soon):[],work=s?s.events.filter(e=>e.type!=='INCIDENT'&&!e.soon).length:0,as=s&&!s.live?'As it stood at '+B.clock(s.now):'';
 if(sky&&Number.isFinite(sky.temp))out.push(row('Now',(sky.temp<0?'−'+-sky.temp:sky.temp)+'°'+(sky.sky?' and '+sky.sky:'')+' at the airport','#traffic',as||'Environment Canada','on'));
 if(s)out.push(row(sky?'':'Now',inc.length?inc[0].text:'No collisions on the city’s map','#traffic',(work?work+' work zones. ':'')+(as||'City traffic desk'),'on'));
 // what is coming, in order of time
 const next=[],[up,down]=sun(t),[up2]=sun(plus(t,1));
 if(now<up)next.push([up,B.clock(up),'Sunrise','','In '+left(now,up)]);else if(now<down)next.push([down,B.clock(down),'Sunset','','In '+left(now,down)]);else next.push([up2,'Tomorrow, '+B.clock(up2),'Sunrise','','In '+left(now,up2)]);
 for(const e of (globalThis.Week?.EV||[])){const h=h24(e[2]);if(e[0]!==e[1]||gap(t,e[0])>5||/^(Deadline|Back to school|Last day|The draft)/.test(e[3]))continue;const k=e[0]+'T'+(h||'23:58');if(k>now)next.push([k,(e[0]===t?'':dayName(e[0],t)+(h?', ':''))+(h?e[2]:e[0]===t?'Today':''),e[3],e[7],[e[4],e[5]].filter(Boolean).join('. ')])}
 for(const [d,h,x,u] of DUE){const k=d+'T'+(h||'23:59');if(k>now)next.push([k,dayName(d,t)+(h?', '+B.clock(k):''),x,u,gap(t,d)>1?gap(t,d)+' days left':'',1])}
 next.sort((a,b)=>a[0].localeCompare(b[0]));
 const due=next.filter(n=>n[5]).slice(0,2),rest=next.filter(n=>!n[5]).slice(0,4);
 [...rest,...due].sort((a,b)=>a[0].localeCompare(b[0])).forEach(n=>out.push(row(n[1],n[2],n[3],n[4],n[5]?'due':'')));
 box.replaceChildren(...out);
}
addEventListener('ledger:live',e=>{live=e.detail;paint()});
addEventListener('ledger:wire',e=>{notices=[...e.detail].sort((a,b)=>b.date.localeCompare(a.date));paint()});
paint();setInterval(paint,2e4);
}
}
