// Ledger Radio: writes the bulletin from live data, voices each line, publishes a playlist.
// The voice is Kokoro, a free open model that runs on the GitHub machine itself (radio/voice.py). No key, no credits.
// A line that has been voiced before is reused. To use ElevenLabs instead, set RADIO_ENGINE=elevenlabs and:
//   ELEVENLABS_API_KEY  kept as a GitHub secret
//   RADIO_VOICE         voice id (default: the voice chosen for the launch film)
//   RADIO_DAILY_CHARS   most new characters to voice in a day (default 5000)
import {createHash} from 'node:crypto';
import {mkdir,readFile,writeFile,readdir,unlink,stat} from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
import '../bulletin.js';
const B=globalThis.Bulletin, OUT=process.env.RADIO_OUT||'radio-out', KEY=process.env.ELEVENLABS_API_KEY;
const PAID=process.env.RADIO_ENGINE==='elevenlabs';
const VOICE=!PAID?'kokoro-1':process.env.RADIO_VOICE||'rhrTtcf6LsELC9peEFwi', MODEL=!PAID?'af_heart+af_bella':process.env.RADIO_MODEL||'eleven_v4', CAP=+(process.env.RADIO_DAILY_CHARS||5000), RATE=64000;
if(PAID&&!KEY){console.log('No ELEVENLABS_API_KEY yet. Nothing voiced, nothing spent.');process.exit(0)}
const get=async u=>{const r=await fetch(u,{signal:AbortSignal.timeout(20000)});if(!r.ok)throw Error(`${u}: ${r.status}`);return r.json()};
const old=async(f,d)=>{try{return JSON.parse(await readFile(`${OUT}/${f}`,'utf8'))}catch{return d}};
await mkdir(`${OUT}/clips`,{recursive:true});
const now=B.localNow(), today=now.slice(0,10);
// no road data, no bulletin: an old one would mislead drivers
const city=B.rows(await get('https://traffic.ottawa.ca/map/service/events?accept-language=en')), events=B.events(city.map(a=>B.make(...a)),now);
const sky=await get('https://api.weather.gc.ca/collections/citypageweather-realtime/items/on-118?f=json&lang=en').catch(e=>(console.log('Weather skipped:',e.message),null)), weather=sky&&B.readSky(sky);
const forecast=(sky?.properties?.forecastGroup?.forecasts||[]).map(f=>[f.period?.textForecastName?.en||'',f.textSummary?.en||'']);
const spend=await old('spend.json',{}); if(spend.day!==today)Object.assign(spend,{day:today,chars:0});
const have=new Set(await readdir(`${OUT}/clips`)), lines=[], name=t=>createHash('sha1').update(`${VOICE}|${MODEL}|${t}`).digest('hex').slice(0,16)+'.mp3', said=B.script({now,events,weather});
if(!PAID){const todo=said.filter(l=>!have.has(name(l[1]))).map(([part,text])=>({part,text,file:`${OUT}/clips/${name(text)}`}));
 if(todo.length){await writeFile('todo.json',JSON.stringify(todo));console.log(execFileSync('python3',['radio/voice.py','todo.json',process.env.KOKORO_MODEL,process.env.KOKORO_VOICES]).toString());todo.forEach(t=>have.add(t.file.split('/').pop()))}}
for(const [part,text,event] of said){
 const file=name(text);
 if(!have.has(file)){
  const urgent=events.some(e=>e.id===event&&e.type==='INCIDENT');
  if(spend.chars+text.length>CAP*(urgent?1.5:1)){console.log('Daily limit, skipped:',text);continue}
  const r=await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${VOICE}?output_format=mp3_44100_64`,{method:'POST',headers:{'xi-api-key':KEY,'content-type':'application/json'},body:JSON.stringify({text,model_id:MODEL}),signal:AbortSignal.timeout(60000)});
  if(!r.ok){console.log('ElevenLabs answered',r.status,'for:',text);if(r.status===401||r.status===402||r.status===429)break;continue}
  await writeFile(`${OUT}/clips/${file}`,Buffer.from(await r.arrayBuffer())); spend.chars+=text.length; have.add(file);
 }
 lines.push({part,text,event,file:'clips/'+file,secs:+((await stat(`${OUT}/clips/${file}`)).size*8/RATE).toFixed(2)});
}
if(lines.length<4)throw Error('Too few lines to go on air.');
// keep clips used in the last three days
const seen=await old('seen.json',{}), t=Date.now(); lines.forEach(l=>seen[l.file.slice(6)]=t);
for(const f of have)if(t-(seen[f]||0)>3*864e5){await unlink(`${OUT}/clips/${f}`).catch(()=>{});delete seen[f]}
await writeFile(`${OUT}/seen.json`,JSON.stringify(seen)); await writeFile(`${OUT}/spend.json`,JSON.stringify(spend));
await writeFile(`${OUT}/playlist.json`,JSON.stringify({started:t,at:now,lines}));
await writeFile(`${OUT}/snapshot.json`,JSON.stringify({at:now,weather,forecast,events:city}));   // for a browser that cannot reach the city or the weather office
console.log(`On air at ${now}: ${lines.length} lines, ${spend.chars} new characters today.`);
