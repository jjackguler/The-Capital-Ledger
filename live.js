// Live roads, weather and the spoken bulletin.
{
const $=s=>document.querySelector(s), el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const CITY='https://traffic.ottawa.ca/map/service/', SKY='https://api.weather.gc.ca/collections/citypageweather-realtime/items/on-118?f=json&lang=en';
const state={live:false,now:'',events:[],weather:null,cams:[],seen:null,flash:[]};
const localNow=()=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-CA',{timeZone:'America/Toronto',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).map(x=>[x.type,x.value]));return `${p.year}-${p.month}-${p.day}T${p.hour}:${p.minute}`};
const clock=t=>{let [h,m]=t.slice(11,16).split(':').map(Number);return `${h%12||12}:${String(m).padStart(2,'0')} ${h<12?'a.m.':'p.m.'}`};
const day=t=>new Date(t.slice(0,10)+'T12:00:00').toLocaleDateString('en-CA',{month:'long',day:'numeric',...(t.slice(0,4)!==state.now.slice(0,4)?{year:'numeric'}:{})});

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
const settle=list=>{const n=state.now;state.events=list.filter(e=>!e.end||e.end>n).map(e=>({...e,soon:!!e.start&&e.start>n})).sort((a,b)=>a.soon-b.soon||b.rank-a.rank)};

async function json(u){const c=new AbortController(),t=setTimeout(()=>c.abort(),9000);try{const r=await fetch(u,{signal:c.signal});if(!r.ok)throw Error(r.status);return await r.json()}finally{clearTimeout(t)}}
async function roads(){
 const j=await json(CITY+'events?accept-language=en');
 state.now=localNow();
 settle(j.events.filter(e=>e.status!=='ARCHIVED').map(e=>{let g=[];try{g=JSON.parse(e.geodata.coordinates).flat(3)}catch{}const s=e.schedule||[];return make(e.id,e.eventType,e.message||e.headline||'',(e.priority||'').toUpperCase(),s[0]?.startDateTime||'',s[s.length-1]?.endDateTime||'',+g[0]||null,+g[1]||null)}));
 const hot=state.events.filter(e=>e.type==='INCIDENT'&&!e.soon);
 if(state.seen)state.flash.push(...hot.filter(e=>!state.seen.has(e.id)));
 state.seen=new Set(hot.map(e=>e.id)); if(!state.live)state.weather=state.skyLive?state.weather:null;state.live=true;
}
async function sky(){
 const p=(await json(SKY)).properties,c=p.currentConditions||{},v=x=>x?.value?.en;
 state.skyLive=true;state.weather={temp:Math.round(v(c.temperature)),sky:(c.condition?.en||'').toLowerCase(),wind:+v(c.wind?.speed)||0,gust:+v(c.wind?.gust)||0,
  warn:(p.warnings||[]).filter(w=>!/ended/i.test(w.type?.en||'')).map(w=>{const s=(w.description?.en||'').toLowerCase();return s[0]?.toUpperCase()+s.slice(1)}).filter(Boolean),
  next:(p.forecastGroup?.forecasts||[]).slice(0,3).map(f=>[f.period?.textForecastName?.en||'',f.textSummary?.en||''])};
}
function useSnapshot(){state.now=SNAPSHOT.at;settle(SNAPSHOT.events.map(a=>make(...a)));state.weather=SNAPSHOT.weather}

/* ---- the bulletin ---- */
const NEWS=[
 ['2027-01-27T00:00','Council wants to cut the monthly bus pass to ninety-five dollars. The draft budget arrives January 27.'],
 ['2027-01-10T00:00','The O-Train is being tested all the way to Trim. Passengers still get off at Blair.'],
 ['2026-12-25T00:00','No garbage pickup tomorrow, Christmas Day. Friday collection moves to Saturday.'],
 ['2027-01-10T00:00','The Senators say they hope to open their LeBreton Flats arena in 2031 or 2032.']];   // each item is dropped after its date
let round=0;
function script(){
 const h=+state.now.slice(11,13),hi=h<12?'Good morning':h<18?'Good afternoon':'Good evening',on=state.events.filter(e=>!e.soon),inc=on.filter(e=>e.type==='INCIDENT'),work=on.filter(e=>e.type!=='INCIDENT'),w=state.weather,o=[];
 o.push(['roads',round?`It is ${clock(state.now)}. Here are the roads again.`:`${hi}, Ottawa. It is ${clock(state.now)}, and this is Ledger Radio.`]);
 if(!state.live)o.push(['roads','This is a saved bulletin, not a live one.']);
 o.push(['roads',inc.length?`The city is reporting ${inc.length===1?'one incident':inc.length+' incidents'} right now.`:'The city’s traffic map shows no collisions or emergency closures.']);
 inc.slice(0,5).forEach(e=>o.push(['roads',e.text,e.id]));
 if(work.length){o.push(['roads',`There ${work.length===1?'is one work zone':'are '+work.length+' work zones and events'} on the map.${work.length>4?' These matter most.':''}`]);
  work.slice(0,4).forEach(e=>o.push(['roads',e.text+(e.end?` Until ${day(e.end)}.`:''),e.id]))}
 if(w){o.push(['sky',`At the airport it is ${w.temp<0?'minus '+-w.temp:w.temp} degrees${w.sky?' with '+w.sky:''}.${w.gust?` Wind gusts are reaching ${w.gust} kilometres an hour.`:''}`]);
  if(w.warn.length)o.push(['sky',`Environment Canada has this in effect: ${w.warn.join(', ')}.`]);
  const f=w.next[0];if(f)o.push(['sky',`${f[0]}: ${f[1]}`.replace(/ mm\b/g,' millimetres').replace(/km\/h/g,'kilometres an hour')])}
 const fresh=NEWS.filter(x=>state.now<x[0]);for(let i=0;i<Math.min(2,fresh.length);i++)o.push(['news',fresh[(round*2+i)%fresh.length][1]]);
 o.push(['news',state.live?'That is the city for now. The roads come back in a moment.':'That is the end of this bulletin.']);
 return o;
}

/* ---- the voice ---- */
const synth=window.speechSynthesis; let on=false,turn=0,lines=[],ac;
const voice=()=>{const v=synth.getVoices().filter(x=>/^en/i.test(x.lang)),s=x=>(/natural|neural|premium|enhanced|siri/i.test(x.name)?8:0)+(/google/i.test(x.name)?5:0)+(/en.CA/i.test(x.lang)?4:0)+(/samantha|aria|jenny|clara|ava/i.test(x.name)?3:0)-(/espeak|albert|zarvox|bells|novelty/i.test(x.name)?9:0);return v.sort((a,b)=>s(b)-s(a))[0]};
function chime(){try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();ac.resume();[392,523.25,659.25].forEach((f,i)=>{const o=ac.createOscillator(),g=ac.createGain(),t=ac.currentTime+i*.17;o.type='triangle';o.frequency.value=f;g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(.16,t+.02);g.gain.exponentialRampToValueAtTime(.001,t+.9);o.connect(g).connect(ac.destination);o.start(t);o.stop(t+1)})}catch{}}
const note=t=>document.querySelectorAll('.air-note').forEach(n=>n.textContent=t);
function ui(){document.body.classList.toggle('on-air',on);document.querySelectorAll('.listen').forEach(b=>{b.setAttribute('aria-pressed',on);b.querySelector('span').textContent=on?'Stop':'Listen'});$('.player').hidden=!on}
function mark(i){document.querySelectorAll('#script p').forEach((p,k)=>p.classList.toggle('now',k===i));const l=lines[i];$('.player p').textContent=l?l[1]:'';document.querySelectorAll('[data-e]').forEach(n=>n.classList.toggle('now',!!l?.[2]&&n.dataset.e==l[2]))}
function say(i,id){
 if(!on||id!==turn)return;
 if(state.flash.length){const e=state.flash.shift();lines.splice(i,0,['roads','Just in. '+e.text,e.id]);paintScript()}
 if(i>=lines.length){mark(-1);if(!state.live)return stop();round++;return void setTimeout(async()=>{await refresh();if(on&&id===turn){lines=script();paintScript();chime();setTimeout(()=>say(0,id),900)}},6000)}
 mark(i);const u=new SpeechSynthesisUtterance(lines[i][1].replace(/a\.m\./,'A M').replace(/p\.m\./,'P M')),v=voice();
 if(v){u.voice=v;u.lang=v.lang}else u.lang='en-CA';u.rate=1.02;
 let done=false;const next=()=>{if(done)return;done=true;clearTimeout(guard);setTimeout(()=>say(i+1,id),lines[i+1]&&lines[i][0]!==lines[i+1][0]?650:220)};
 const guard=setTimeout(()=>{if(!synth.speaking){done=true;stop();note('This browser has no reading voice. The whole bulletin is written out on the traffic page.')}},5000);
 u.onstart=()=>clearTimeout(guard);u.onend=next;u.onerror=e=>{if(done||!on||id!==turn)return;done=true;clearTimeout(guard);stop();note('The voice could not start here. The whole bulletin is written out on the traffic page.')};
 synth.speak(u);
}
function start(){if(!synth){note('This browser cannot read aloud. The whole bulletin is written out on the traffic page.');return}on=true;turn++;round=0;lines=script();paintScript();note('');ui();chime();const id=turn;synth.cancel();setTimeout(()=>say(0,id),800)}
function stop(){on=false;turn++;synth?.cancel();ui();mark(-1)}
document.addEventListener('click',e=>{const b=e.target.closest('.listen');if(b){e.preventDefault();on?stop():start()}});
addEventListener('pagehide',()=>synth?.cancel()); synth?.getVoices();

/* ---- drawing ---- */
const NS='http://www.w3.org/2000/svg',X=lon=>(lon+75.99)/.6*1200,Y=lat=>(45.545-lat)/.29*820;
const path=(pts,c)=>{const p=document.createElementNS(NS,'path');p.setAttribute('d','M'+pts.map(([a,b])=>`${X(b).toFixed(1)} ${Y(a).toFixed(1)}`).join('L'));p.setAttribute('class',c);return p};
const R={river:[[45.37,-75.99],[45.373,-75.9],[45.372,-75.83],[45.385,-75.795],[45.40,-75.765],[45.411,-75.735],[45.424,-75.716],[45.433,-75.701],[45.45,-75.692],[45.462,-75.665],[45.466,-75.62],[45.478,-75.57],[45.50,-75.525],[45.512,-75.47],[45.53,-75.39]],
 rideau:[[45.255,-75.70],[45.30,-75.695],[45.345,-75.697],[45.368,-75.69],[45.378,-75.672],[45.40,-75.664],[45.417,-75.668],[45.43,-75.675],[45.441,-75.69]],
 h417:[[45.262,-75.99],[45.282,-75.9585],[45.3115,-75.903],[45.3449,-75.8078],[45.349,-75.79],[45.36,-75.768],[45.3695,-75.754],[45.3796,-75.7454],[45.386,-75.737],[45.397,-75.728],[45.4054,-75.702],[45.4118,-75.685],[45.4169,-75.674],[45.4194,-75.6567],[45.4237,-75.6206],[45.4133,-75.612],[45.38,-75.6],[45.33,-75.545],[45.30,-75.48],[45.29,-75.39]],
 h174:[[45.4237,-75.6206],[45.431,-75.608],[45.4514,-75.5836],[45.4786,-75.5189],[45.4967,-75.4795],[45.518,-75.411],[45.523,-75.39]],
 h416:[[45.345,-75.808],[45.3138,-75.7996],[45.255,-75.76]],
 bank:[[45.4218,-75.7019],[45.4073,-75.6908],[45.3772,-75.6668],[45.3537,-75.6474],[45.3309,-75.5997],[45.27,-75.55]],
 hunt:[[45.3138,-75.7996],[45.3221,-75.777],[45.3288,-75.749],[45.3347,-75.724],[45.3346,-75.6931],[45.3501,-75.6549],[45.3537,-75.6474],[45.374,-75.5973]],
 innes:[[45.4066,-75.6275],[45.4133,-75.6121],[45.4193,-75.5956],[45.4445,-75.5328],[45.4557,-75.5048],[45.4609,-75.4878]]};
const NAMES=[['Kanata',45.333,-75.925],['Barrhaven',45.274,-75.745],['Orléans',45.452,-75.53],['Downtown',45.4,-75.655],['Gatineau',45.47,-75.75],['Airport',45.317,-75.667]];
function paintMap(){const s=$('#map');if(!s)return;s.replaceChildren(path(R.river,'river'),path(R.rideau,'creek'),...['bank','hunt','innes'].map(k=>path(R[k],'street')),...['h417','h174','h416'].map(k=>path(R[k],'hwy')),...['h417','h174','h416'].map(k=>path(R[k],'dash')));
 state.cams.forEach(c=>{const d=document.createElementNS(NS,'circle');d.setAttribute('cx',X(c.longitude));d.setAttribute('cy',Y(c.latitude));d.setAttribute('r',2.4);d.setAttribute('class','cam');s.append(d)});
 NAMES.forEach(([n,a,b])=>{const t=document.createElementNS(NS,'text');t.setAttribute('x',X(b));t.setAttribute('y',Y(a));t.textContent=n;s.append(t)});
 state.events.filter(e=>e.lon&&e.lat).reverse().forEach(e=>{const g=document.createElementNS(NS,'circle');g.setAttribute('cx',X(e.lon));g.setAttribute('cy',Y(e.lat));g.setAttribute('r',e.type==='INCIDENT'?17:e.pri==='HIGH'?14:10);g.setAttribute('class','ev'+(e.type==='INCIDENT'?' inc':'')+(e.soon?' soon':''));g.dataset.e=e.id;const t=document.createElementNS(NS,'title');t.textContent=e.text;g.append(t);s.append(g)})}
function paintScript(){const b=$('#script');if(!b)return;const T={roads:'Roads',sky:'Weather',news:'News'};let k;b.replaceChildren();for(const l of lines){if(l[0]!==k){k=l[0];b.append(el('h3','',T[k]))}b.append(el('p','',l[1]))}}
function paint(){
 const act=state.events.filter(e=>!e.soon),inc=act.filter(e=>e.type==='INCIDENT'),w=state.weather,when=state.live?`Live at ${clock(state.now)}`:`Saved ${day(state.now)}, ${clock(state.now)}`;
 document.querySelectorAll('.when').forEach(n=>n.textContent=when);
 document.querySelectorAll('.roads-now').forEach(n=>n.textContent=inc.length?`${inc.length} incident${inc.length>1?'s':''} on the roads`:'No incidents on the roads');
 document.querySelectorAll('.work-now').forEach(n=>n.textContent=(k=>`${k} work zone${k===1?'':'s and events'}`)(act.length-inc.length));
 if(w)document.querySelectorAll('.sky-now').forEach(n=>n.textContent=`${String(w.temp).replace('-','−')}° ${w.sky}`);else document.querySelectorAll('.sky-now').forEach(n=>n.textContent='Weather unavailable');
 const u=$('#events');if(u)u.replaceChildren(...state.events.map(e=>{const l=el('li',e.type==='INCIDENT'?'inc':'');l.dataset.e=e.id;l.append(el('p','',e.text));const d=e.soon?`Starts ${day(e.start)}`:e.end?`Until ${day(e.end)}`:'No end date given';l.append(el('small','',e.type==='INCIDENT'?'Incident. '+d:d));return l}));
 if(!on){lines=script();paintScript()} paintMap();
}
const CAMS=[[118,'417 at Kanata Avenue'],[158,'417 near Pinecrest'],[161,'417 near Carling'],[162,'417, Holland to Parkdale'],[164,'417 near Lees'],[167,'417 at the 174 split'],[85,'174 at Trim'],[64,'Rideau at Sussex']];
function cams(){const b=$('#cams');if(!b||!state.live)return;$('#cam-wrap').hidden=false;if(!b.children.length)CAMS.forEach(([id,n])=>{const f=el('figure'),i=el('img');i.alt='Traffic camera: '+n;i.width=640;i.height=480;i.dataset.id=id;f.append(i,el('figcaption','',n));b.append(f)});
 if(document.hidden||$('#v-traffic').hidden)return;b.querySelectorAll('img').forEach(i=>{const n=new Image();n.onload=()=>i.src=n.src;n.src=`https://traffic.ottawa.ca/camera?id=${i.dataset.id}&t=${Date.now()}`})}
async function refresh(){const [a]=await Promise.allSettled([roads(),sky()]);if(a.status==='rejected'&&!state.live)useSnapshot();paint();cams()}
useSnapshot();paint();
refresh().then(async()=>{if(state.live)try{state.cams=(await json(CITY+'camera')).cameras;paintMap()}catch{}});
setInterval(()=>{if(state.live&&(!document.hidden||on))refresh()},60000);
setInterval(cams,20000);addEventListener('hashchange',()=>setTimeout(cams,50));
}
