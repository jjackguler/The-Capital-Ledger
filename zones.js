// "How long each one lasts": drawn from the city's road feed, or the saved copy when the feed can't be reached.
{
const B=globalThis.Bulletin,box=document.getElementById('zones'),cap=document.getElementById('zones-when'),sum=document.getElementById('zones-sum');
const DAY=864e5,d=s=>new Date(s.slice(0,10)+'T12:00:00');
const name=t=>t.split(/\. |, (?=until|from)/)[0].replace(/ (closed( off-peak)?|down to one lane( with alternating traffic)?|reduced to 1 lane|(periodic |intermittent |off-peak )?(bus )?lane (reductions?|closure)( in (both|each|all) directions?)?( at the intersection)?|left-turn lane to \w+|right lane)/gi,'').replace(/:/,'').replace(/\s{2,}/g,' ').replace(/[ .,]+$/,'');
function draw(list,now,live){
 const city=list.filter(e=>e.type==='CONSTRUCTION'&&!/^Highway \d+ (east|west)bound/i.test(e.text)),dated=city.filter(e=>e.start&&e.end);
 const rows=dated.map(e=>({e,len:Math.max(1,Math.round((d(e.end)-d(e.start))/DAY)),done:Math.min(1,Math.max(0,(d(now)-d(e.start))/(d(e.end)-d(e.start))))})).sort((a,b)=>b.len-a.len),max=rows[0]?.len||1;
 box.replaceChildren(...rows.map(r=>{const z=document.createElement('div'),b=document.createElement('b'),t=document.createElement('span'),i=document.createElement('i'),s=document.createElement('small');
  b.textContent=name(r.e.text);t.style.width=(r.len/max*100).toFixed(1)+'%';i.style.width=(r.done*100).toFixed(0)+'%';t.append(i);
  const end=r.e.end.slice(11,16)==='00:00'?new Date(d(r.e.end)-DAY).toISOString().slice(0,10)+'T12:00':r.e.end;s.textContent=`${r.len} days, to ${B.day(end,now)}`;z.append(b,t,s);return z}));
 const long=rows.filter(r=>r.len>180).length;
 sum.textContent=`${city.length} city work zones are listed. ${long} are scheduled to last longer than six months. ${city.length-dated.length} have no end date.`;
 cap.textContent=(live?'Live from the city at ':'Saved copy from ')+B.clock(now)+', '+B.day(now,now)+'. Provincial highway work is left out.';
}
draw(B.events(SNAPSHOT.events.map(a=>B.make(...a)),SNAPSHOT.at),SNAPSHOT.at,false);
fetch('https://traffic.ottawa.ca/map/service/events?accept-language=en').then(r=>r.json()).then(j=>{const now=B.localNow();draw(B.events(B.readEvents(j),now),now,true)}).catch(()=>{});
}
