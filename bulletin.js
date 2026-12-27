// Turns the city's road feed and the federal forecast into plain, speakable lines.
// Used by the website (live.js) and by the radio builder (radio/build.mjs).
globalThis.Bulletin=(()=>{
const localNow=(d=new Date())=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-CA',{timeZone:'America/Toronto',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(d).map(x=>[x.type,x.value]));return `${p.year}-${p.month}-${p.day}T${p.hour}:${p.minute}`};
const clock=t=>{let [h,m]=t.slice(11,16).split(':').map(Number);return `${h%12||12}:${String(m).padStart(2,'0')} ${h<12?'a.m.':'p.m.'}`};
const day=(t,now)=>new Date(t.slice(0,10)+'T12:00:00').toLocaleDateString('en-CA',{month:'long',day:'numeric',...(t.slice(0,4)!==now.slice(0,4)?{year:'numeric'}:{})});
// the city writes for its own map; turn that into plain sentences
const MON='(?:January|February|March|April|May|June|July|August|September|October|November|December)';
const plain=s=>s.replace(/\((MTO|LRT)\)\s*|\[PC\]|\(Ottawa\)\.?/g,'')
 .replace(/\s*\d{4}-\d\d-\d\d \d\d:\d\d to \d{4}-\d\d-\d\d \d\d:\d\d/g,'')
 .replace(new RegExp(`[,.]?\\s*\\b(?:from |until )?(?:${MON} \\d|\\d{1,2}:\\d\\d ?[ap]m)[^.]*\\.?`,'gi'),'.')
 .replace(/\bEB ?[/&] ?WB\b/g,'eastbound and westbound').replace(/\bN\/B\b/g,'northbound').replace(/\bS\/B\b/g,'southbound').replace(/\bE\/B\b/g,'eastbound').replace(/\bW\/B\b/g,'westbound')
 .replace(/BY WARD MARKET sq/i,'ByWard Market Square').replace(/ST-LAURENT, BOUL/g,'St-Laurent Boulevard').replace(/ON \/ OFF/g,'on and off').replace(/Place Hintonburg Place/,'Hintonburg Place')
 .replace(/\bRD\b/g,'Road').replace(/\bST\b/g,'Street').replace(/\bDR\b/g,'Drive').replace(/\bAVE\b/g,'Avenue')
 .replace(/\b[A-ZÉÈ]{3,}\b/g,w=>w[0]+w.slice(1).toLowerCase())
 .replace(/1 Alternating Lane\b/,'One lane alternates').replace(/1 Left Lane\(s\)\. /,'').replace(/reduced to 1 lane/,'down to one lane')
 .replace(/(Highway 417) (Eastbound|Westbound) from (.+?) to (.+?) - (.+?)\./,(m,a,b,c,d,e)=>`${a} ${b.toLowerCase()}, ${c} to ${d}: ${e.toLowerCase()}.`)
 .replace(/^(\S+) - /,'$1: ').replace(/ due to cons?t?ruction/gi,'').replace(/Flagpersons present/,'Flag crews are out')
 .replace(/\s+([.,])/g,'$1').replace(/\.{2,}/g,'.').replace(/\s{2,}/g,' ').trim();
const make=(id,type,msg,pri,start,end,lon,lat)=>({id,type,text:plain(msg),pri,start,end,lon,lat,
 rank:(type==='INCIDENT'?100:0)+({HIGH:30,MEDIUM:15,UNKNOWN:12,LOW:4}[pri]||8)+(/\b(417|416|174)\b/.test(msg)?20:0)+(/\bclosed\b/i.test(msg)?10:0)});

const events=(list,now)=>list.filter(e=>!e.end||e.end>now).map(e=>({...e,soon:!!e.start&&e.start>now})).sort((a,b)=>a.soon-b.soon||b.rank-a.rank);
// rows as the city wrote them, then the same rows in plain words
const rows=j=>j.events.filter(e=>e.status!=='ARCHIVED').map(e=>{let g=[];try{g=JSON.parse(e.geodata.coordinates).flat(3)}catch{}const s=e.schedule||[];return [e.id,e.eventType,e.message||e.headline||'',(e.priority||'').toUpperCase(),s[0]?.startDateTime||'',s[s.length-1]?.endDateTime||'',+g[0]||null,+g[1]||null]});
const readEvents=j=>rows(j).map(a=>make(...a));
const readSky=j=>{const p=j.properties,c=p.currentConditions||{},v=x=>x?.value?.en;
 return {temp:Math.round(v(c.temperature)),sky:(c.condition?.en||'').toLowerCase(),wind:+v(c.wind?.speed)||0,gust:+v(c.wind?.gust)||0,
  warn:(p.warnings||[]).filter(w=>!/ended/i.test(w.type?.en||'')).map(w=>{const s=(w.description?.en||'').toLowerCase();return s[0]?.toUpperCase()+s.slice(1)}).filter(Boolean),
  alerts:(p.warnings||[]).filter(w=>!/ended/i.test(w.type?.en||'')&&w.description?.en).map(w=>{const n=w.description.en.toLowerCase();return {name:n[0].toUpperCase()+n.slice(1),url:/^https:\/\/weather\.gc\.ca\//.test(w.url?.en||'')?w.url.en:'',issued:w.eventIssue?.en||''}}),
  next:(p.forecastGroup?.forecasts||[]).slice(0,3).map(f=>[f.period?.textForecastName?.en||'',f.textSummary?.en||''])}};
const NEWS=[
 ['2027-01-08T00:00','Ottawa gained eighteen thousand five hundred jobs in a year, and still has more people out of work, according to Statistics Canada.'],
 ['2027-01-04T00:00','Health Canada has recalled several toys this month. The Ledger has a list of what to look for.'],
 ['2027-01-15T00:00','The advertised rent for two bedrooms in Ottawa has edged up since the winter, Statistics Canada says, to two thousand three hundred and eighty dollars.'],
 ['2027-01-27T00:00','Council wants to cut the monthly bus pass to ninety-five dollars. The draft budget arrives January 27.'],
 ['2027-01-10T00:00','The O-Train is being tested all the way to Trim. Passengers still get off at Blair.'],
 ['2026-12-29T16:00','Five volunteer seats are open on the Ottawa library board. Applications close Tuesday at four.'],
 ['2027-01-02T00:00','No garbage pickup on New Year\'s Day. Friday collection moves to Saturday.'],
 ['2027-01-10T00:00','The city budget questionnaire closes January 10.'],
 ['2026-12-30T00:00','The Rideau Canal is not open for skating. The National Capital Commission asks everyone to stay off the ice.']];   // each item is dropped after its date

// What a notice is about, in a driver's words: a crash, a closed road, fewer lanes, or night work on a highway.
const KINDS={crash:['Crash','Crashes'],closed:['Road closed','Roads closed'],lanes:['Fewer lanes','Fewer lanes'],night:['Highway work','Highway work']};
const ROAD=/^(?:Highway \d+|\d{3}|[^\s]+(?: (?:Boulevard|Street|Road|Avenue|Drive|Place|Crossing))?(?: and [A-Z][^\s]+)?)/;
// the city drops "Street" and "Avenue"; people do not
const FULL=Object.fromEntries('Innes Road|Byron Avenue|Riverside Drive|Bank Street|Booth Street|Bayswater Avenue|Hazeldean Road|Albert Street|George Street|Lett Street|Longpré Street|Laurier Avenue|Elgin Street|Carling Avenue|Rideau Street|Somerset Street|Gladstone Avenue|Wellington Street|Richmond Road|Merivale Road|Baseline Road|Hunt Club Road|Walkley Road|Montreal Road|Kent Street|Lyon Street|Metcalfe Street|Preston Street|Scott Street|Woodroffe Avenue|Greenbank Road|Fallowfield Road|Strandherd Drive|Prince of Wales Drive|King Edward Avenue|Sussex Drive|Queen Street|Slater Street|Catherine Street|Bronson Avenue|Main Street|Terry Fox Drive|March Road|Eagleson Road|Tenth Line Road|Trim Road|Blair Road|Ogilvie Road|Conroy Road|Heron Road|Smyth Road|Alta Vista Drive|Vanier Parkway|St. Patrick Street|Dalhousie Street|Murray Street|York Street|Colonel By Drive'.split('|').map(x=>[x.replace(/ (Road|Avenue|Drive|Street|Parkway)$/,''),x]));
const read=e=>{
 let t=e.text.replace(/\s*\([^)]*\)/g,'').replace(/\/CR \d+/,'').replace(/\s*\/\s*(?:[A-Z][^\s/.,]*|St\. ?\w+)(?: [A-Z][^\s/.,]*)?/g,'').trim();
 const kind=e.type==='INCIDENT'?'crash':/^Highway \d+/.test(t)?'night':/\bclosed\b/.test(t)&&!/(lane|ramp)[^.]*\bclosed\b/i.test(t)?'closed':'lanes';
 const street=(ROAD.exec(t)||[t])[0].replace(/:$/,'').replace(/^(\d{3})$/,'Highway $1').replace(/^[^\s]+$/,x=>FULL[x]||x),dir=(/\b(north|south|east|west)bound\b/i.exec(t.split(/ between | at /)[0])||[''])[0].toLowerCase();
 let where=kind==='night'?(/bound, (.+?):/.exec(t)||['',''])[1].replace(/\s*\([^)]*\)/g,'').replace(/ to /,' to '):(/\b(between .+? and .+?|at .+?)(?=\.|,| due to| left-turn| in both|$)/.exec(t)||['',''])[1];
 where=where.replace(/ \/ /g,' and ').replace(/\s+/g,' ');
 if(where==='at the intersection')where='at the corner';
 return {kind,label:kind==='crash'&&!/collision/i.test(t)?'Incident':KINDS[kind][0],street,dir,where,offpeak:/off-peak/i.test(t),ramp:/\bramp\b/.test(t)&&kind!=='night',one:/one lane\b/i.test(t),avoid:/avoid area/i.test(t),night:/night/i.test(t)}};
// a closure that ends at midnight ends the day before
const last=(t,now)=>day(t.slice(11,16)==='00:00'?new Date(Date.parse(t.slice(0,10)+'T12:00:00Z')-864e5).toISOString().slice(0,10)+'T12:00':t,now);
// the same thing, as somebody would say it on the radio
const join=a=>a.filter(Boolean).join(' ');
const sayEvent=(e,now)=>{const r=read(e),on=join([r.street,r.dir&&', '+r.dir]).replace(' ,',','),till=e.end?` until ${last(e.end,now)}`:'';
 if(r.kind==='crash')return `${r.label==='Crash'?'There is a crash':'There is an incident'} on ${join([r.street,r.dir&&r.dir+',',r.where])}. ${/lane/i.test(e.text)?'You have fewer lanes to get by.':'Expect delays.'}`;
 if(r.kind==='closed')return `${join([r.street,'is closed',r.where])}${till}.${r.avoid?' Stay away from the area if you can.':''}`;
 if(r.kind==='night')return `Night crews are on ${r.street}, from ${r.where}${e.soon?`, starting ${day(e.start,now)}`:''}.`;
 if(r.ramp)return `The ${r.street.replace('Highway ','')} off-ramp ${r.where} loses its left-turn lane${r.offpeak?' outside rush hour':''}${till}.`;
 return `${on}${on.includes(',')?',':''} is down to fewer lanes ${r.where}${r.offpeak?', outside rush hour':''}${till}.`};
// Each line is [section, text, event id]. The clock is rounded to five minutes and the wording is fixed.
function script({now,events:list,weather:w,live=true}){
 const m=now.slice(0,14)+String(Math.floor(+now.slice(14,16)/5)*5).padStart(2,'0'),h=+now.slice(11,13),o=[];
 const on=list.filter(e=>!e.soon),inc=on.filter(e=>e.type==='INCIDENT'),work=on.filter(e=>e.type!=='INCIDENT'),shut=work.filter(e=>read(e).kind==='closed'),slow=work.filter(e=>read(e).kind==='lanes');
 const count=n=>['no','one','two','three','four','five','six','seven','eight','nine','ten'][n]||n;
 o.push(['roads',`${h<12?'Good morning':h<18?'Good afternoon':'Good evening'}, Ottawa. This is Ledger Radio.`]);
 o.push(['roads',live?`It's ${clock(m).replace(/\.$/,'')}. Here is what is slowing you down.`:`This is a recording from ${clock(now)} on ${day(now,now)}.`]);
 if(!inc.length)o.push(['roads',"No crashes on the city's map right now."]);
 inc.slice(0,6).forEach(e=>o.push(['roads',sayEvent(e,now),e.id]));
 const uniq=l=>l.filter((e,i)=>l.findIndex(x=>read(x).street===read(e).street)===i);
 if(shut.length){const u=uniq(shut);o.push(['roads',`${u.length===1?'One road is':count(u.length)[0].toUpperCase()+String(count(u.length)).slice(1)+' roads are'} closed.`]);u.slice(0,4).forEach(e=>o.push(['roads',sayEvent(e,now),e.id]))}
 if(slow.length){o.push(['roads','And there is road work to get around.']);uniq(slow).slice(0,3).forEach(e=>o.push(['roads',sayEvent(e,now),e.id]))}
 if(w){if(Number.isFinite(w.temp))o.push(['sky',`Now the weather. At the airport it's ${w.temp<0?'minus '+-w.temp:w.temp} degrees${w.sky?(/(cloudy|clear|sunny|overcast)$/.test(w.sky)?' and ':' with ')+w.sky:''}.`]);
  if(w.gust>=40)o.push(['sky',`It's windy, with gusts near ${Math.round(w.gust/10)*10} kilometres an hour.`]);
  if(w.warn.length)o.push(['sky',`Environment Canada has this in effect: ${w.warn.join(', ')}.`]);
  const f=w.next[0];if(f)o.push(['sky',`${f[0]}: ${f[1]}`.replace(/ mm\b/g,' millimetres').replace(/km\/h/g,'kilometres an hour')])}
 const news=NEWS.filter(x=>now<x[0]);if(news.length){o.push(['news','And in the news.']);news.slice(0,4).forEach(x=>o.push(['news',x[1]]))}
 o.push(['news',"That's the city for now. We'll be right here."]);
 return o;
}
return {localNow,clock,day,plain,make,events,rows,readEvents,readSky,script,read,sayEvent,last,KINDS};
})();
