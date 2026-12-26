// Live roads, weather and the spoken bulletin.
{
const $=s=>document.querySelector(s), el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const CITY='https://traffic.ottawa.ca/map/service/', SKY='https://api.weather.gc.ca/collections/citypageweather-realtime/items/on-118?f=json&lang=en';
const state={live:false,now:'',events:[],weather:null,cams:[]};
const B=globalThis.Bulletin,{localNow,clock,make}=B,day=t=>B.day(t,state.now);
const settle=list=>{state.events=B.events(list,state.now)};

async function json(u){const c=new AbortController(),t=setTimeout(()=>c.abort(),9000);try{const r=await fetch(u,{signal:c.signal});if(!r.ok)throw Error(r.status);return await r.json()}finally{clearTimeout(t)}}
async function roads(){
 const j=await json(CITY+'events?accept-language=en');
 state.now=localNow();
 settle(B.readEvents(j));
 if(!state.live)state.weather=state.skyLive?state.weather:null;state.live=true;
}
async function sky(){
 state.weather=B.readSky(await json(SKY));state.skyLive=true;
}
function useSnapshot(){state.now=SNAPSHOT.at;settle(SNAPSHOT.events.map(a=>make(...a)));state.weather=SNAPSHOT.weather}

const script=()=>B.script({now:state.now,events:state.events,weather:state.weather,live:state.live});

/* ---- Ledger Radio ----
   radio/build.mjs voices the bulletin and publishes a playlist with a start time and the length of every line.
   Everyone joins at the same point, as with any radio station. With no fresh playlist we play the last recording. */
const STATION='https://raw.githubusercontent.com/jjackguler/The-Capital-Ledger/radio/', RECORDED='radio/recorded.mp3';
let on=false,turn=0,lines=[],shown=[],cast=null,au=new Audio();
const blobs=new Map(),wait=ms=>new Promise(r=>setTimeout(r,ms));
const clip=async f=>{if(!blobs.has(f))blobs.set(f,fetch(STATION+f).then(r=>{if(!r.ok)throw Error(r.status);return r.blob()}).then(b=>URL.createObjectURL(new Blob([b],{type:'audio/mpeg'}))));try{return await blobs.get(f)}catch(e){blobs.delete(f);throw e}};
async function tune(){try{const p=await json(STATION+'playlist.json?t='+Math.floor(Date.now()/60000));cast=p.lines?.length&&Date.now()-p.started<50*60000?p:null}catch{cast=null}return cast}
const note=t=>document.querySelectorAll('.air-note').forEach(n=>n.textContent=t);
function ui(){document.body.classList.toggle('on-air',on);document.querySelectorAll('.listen').forEach(b=>{b.setAttribute('aria-pressed',on);b.querySelector('span').textContent=on?'Stop':'Listen'});$('.player').hidden=!on}
function mark(i){document.querySelectorAll('#script p').forEach((p,k)=>p.classList.toggle('now',k===i));const l=lines[i];$('.player p').textContent=l?l[1]:'';document.querySelectorAll('[data-e]').forEach(n=>n.classList.toggle('now',!!l?.[2]&&n.dataset.e==l[2]));dispatchEvent(new CustomEvent('ledger:line',{detail:l?{part:l[0],text:l[1],event:l[2]}:null}))}
const play=(src,from)=>new Promise((ok,no)=>{au.src=src;au.onended=ok;au.onerror=()=>no(Error('audio'));au.onloadedmetadata=()=>{if(from>0)au.currentTime=Math.min(from,Math.max(0,au.duration-.05))};au.play().catch(no)});
async function station(id){
 let p=cast; lines=p.lines.map(l=>[l.part,l.text,l.event]);paintScript();
 const total=p.lines.reduce((n,l)=>n+l.secs+.45,0); let at=((Date.now()-p.started)/1000)%total,i=0;
 while(at>p.lines[i].secs+.45&&i<p.lines.length-1){at-=p.lines[i].secs+.45;i++}
 while(on&&id===turn){
  mark(i); clip(p.lines[(i+1)%p.lines.length].file).catch(()=>{});
  try{await play(await clip(p.lines[i].file),at)}catch{if(!on||id!==turn)return;await wait(400)}
  at=0; await wait(450); i++;
  if(i>=p.lines.length){i=0;const q=await tune();if(q){p=q;lines=p.lines.map(l=>[l.part,l.text,l.event]);if(on&&id===turn)paintScript()}}
 }
}
// No radio signal: the listener's own phone or computer reads the bulletin, line by line. Free, and always current.
const TTS=globalThis.speechSynthesis;
const voice=()=>{const v=TTS.getVoices().filter(x=>/^en/i.test(x.lang)),q=[/natural|neural|enhanced|premium/i,/google|siri|samantha/i];for(const l of ['en-CA','en-US','en-GB'])for(const r of [...q,/./]){const f=v.find(x=>x.lang.replace('_','-')===l&&r.test(x.name));if(f)return f}return v[0]};
const say=t=>new Promise((ok,no)=>{const u=new SpeechSynthesisUtterance(t.replace(/\b(417|416|174)\b/g,m=>m[0]+' '+(m.slice(1)==='74'?'seventy-four':m.slice(1)==='17'?'seventeen':'sixteen')));const v=voice();if(v)u.voice=v;u.lang=v?.lang||'en-CA';u.rate=1.02;const dead=setTimeout(()=>{TTS.cancel();no(Error('silent'))},4000);u.onstart=()=>clearTimeout(dead);u.onend=()=>{clearTimeout(dead);ok()};u.onerror=e=>{clearTimeout(dead);no(e)};TTS.speak(u)});
async function device(id){
 if(!TTS)return false;TTS.cancel();if(!TTS.getVoices().length)await Promise.race([new Promise(r=>TTS.addEventListener('voiceschanged',r,{once:true})),wait(700)]);
 lines=script();paintScript();note('Read by your own device’s voice, from the bulletin below.');let i=0,any=false;
 while(on&&id===turn){mark(i);try{await say(lines[i][1]);any=true}catch{if(!on||id!==turn)return true;if(!any){note('');mark(-1);return false}}await wait(260);if(!on||id!==turn)return true;if(++i>=lines.length){i=0;lines=script();paintScript();await wait(1200)}}
 return true}
async function start(){
 on=true;const id=++turn;note('');ui();$('.player p').textContent='Tuning in';
 au.muted=true;au.play().catch(()=>{});au.muted=false;            // lets phones play sound after the wait below
 if(await tune()){if(on&&id===turn)return station(id);return}
 if(!on||id!==turn)return;
 if(await device(id))return; if(!on||id!==turn)return;
 $('.player p').textContent='A recorded bulletin from December 24, 2:20 a.m.';
 try{await play(RECORDED,0);if(id===turn)stop()}catch{if(id===turn){stop();note('Ledger Radio is not on air yet. The bulletin is written out on the traffic page.')}}
}
function stop(){on=false;turn++;note('');au.pause();globalThis.speechSynthesis?.cancel();ui();mark(-1);paint()}
document.addEventListener('click',e=>{const b=e.target.closest('.listen');if(b){e.preventDefault();on?stop():start()}});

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
 dispatchEvent(new CustomEvent('ledger:live',{detail:{live:state.live,now:state.now,events:state.events,weather:state.weather}}));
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
