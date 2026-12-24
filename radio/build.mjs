// Ledger Radio: writes the bulletin from live data, voices each line with ElevenLabs, publishes a playlist.
// A line that has been voiced before is reused, so only new words cost credits.
//   ELEVENLABS_API_KEY  required, kept as a GitHub secret
//   RADIO_VOICE         voice id (default: the voice chosen for the launch film)
//   RADIO_DAILY_CHARS   most new characters to voice in a day (default 5000)
import {createHash} from 'node:crypto';
import {mkdir,readFile,writeFile,readdir,unlink,stat} from 'node:fs/promises';
import '../bulletin.js';
const B=globalThis.Bulletin, OUT=process.env.RADIO_OUT||'radio-out', KEY=process.env.ELEVENLABS_API_KEY;
const VOICE=process.env.RADIO_VOICE||'rhrTtcf6LsELC9peEFwi', MODEL=process.env.RADIO_MODEL||'eleven_v4', CAP=+(process.env.RADIO_DAILY_CHARS||5000), RATE=64000;
if(!KEY){console.log('No ELEVENLABS_API_KEY yet. Nothing voiced, nothing spent.');process.exit(0)}
const get=async u=>{const r=await fetch(u,{signal:AbortSignal.timeout(20000)});if(!r.ok)throw Error(`${u}: ${r.status}`);return r.json()};
const old=async(f,d)=>{try{return JSON.parse(await readFile(`${OUT}/${f}`,'utf8'))}catch{return d}};
await mkdir(`${OUT}/clips`,{recursive:true});
const now=B.localNow(), today=now.slice(0,10);
// no road data, no bulletin: an old one would mislead drivers
const events=B.events(B.readEvents(await get('https://traffic.ottawa.ca/map/service/events?accept-language=en')),now);
const weather=await get('https://api.weather.gc.ca/collections/citypageweather-realtime/items/on-118?f=json&lang=en').then(B.readSky).catch(e=>(console.log('Weather skipped:',e.message),null));
const spend=await old('spend.json',{}); if(spend.day!==today)Object.assign(spend,{day:today,chars:0});
const have=new Set(await readdir(`${OUT}/clips`)), lines=[];
for(const [part,text,event] of B.script({now,events,weather})){
 const file=createHash('sha1').update(`${VOICE}|${MODEL}|${text}`).digest('hex').slice(0,16)+'.mp3';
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
console.log(`On air at ${now}: ${lines.length} lines, ${spend.chars} new characters today.`);
