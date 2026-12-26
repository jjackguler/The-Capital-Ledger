// The hourly record of the wire. Reads the City of Ottawa's news feed, sorts each notice with the
// same rules the website uses, and keeps title, date, link and desk. The body of a notice is not kept.
// If the feed can't be read or looks wrong, the last record is left as it is.
import {readFile,writeFile,mkdir} from 'node:fs/promises';
await import(new URL('../wire-rules.js',import.meta.url));
const W=globalThis.Wire,OUT=process.env.WIRE_OUT||'wire-out',KEEP=80;
const UA='TheCapitalLedger/1.0 (+https://github.com/jjackguler/The-Capital-Ledger)';
let old=[];try{old=(JSON.parse(await readFile(`${OUT}/wire.json`,'utf8')).items||[]).filter(W.valid)}catch{}
let fresh=[];
try{
 const r=await fetch(W.FEED,{headers:{'user-agent':UA,accept:'application/rss+xml, application/xml;q=0.9'},signal:AbortSignal.timeout(20000)});
 if(!r.ok)throw Error('HTTP '+r.status);
 fresh=W.readFeed(await r.text());
}catch(e){console.log('The feed could not be read: '+e.message+'. Keeping the last record.');process.exit(0)}
if(fresh.length<3){console.log('The feed returned fewer than three notices. Keeping the last record.');process.exit(0)}
// The commission's news page. If it refuses or changes shape we go on without it.
try{
 const r=await fetch(W.NCC,{headers:{'user-agent':UA,accept:'text/html'},signal:AbortSignal.timeout(20000)});
 if(!r.ok)throw Error('HTTP '+r.status);
 const n=W.readNCC(await r.text());console.log(`National Capital Commission: ${n.length} notices.`);fresh.push(...n);
}catch(e){console.log('National Capital Commission: not read ('+e.message+').')}
// Federal departments. Each feed is read on its own, so one that fails does not stop the others.
for(const [desk,url] of W.FEDERAL)try{
 const r=await fetch(url,{headers:{'user-agent':UA,accept:'application/atom+xml, application/xml;q=0.9'},signal:AbortSignal.timeout(20000)});
 if(!r.ok)throw Error('HTTP '+r.status);
 const n=W.readFederal(await r.text(),desk).slice(0,8);console.log(`${new URL(url).searchParams.get('dept')||'Statistics Canada'}: ${n.length} notices.`);fresh.push(...n);
}catch(e){console.log(url.slice(0,60)+': not read ('+e.message+').')}
const now=new Date().toISOString(),seen=new Map(old.map(i=>[i.link,i]));let added=0;
for(const i of fresh){const was=seen.get(i.link);if(!was)added++;seen.set(i.link,{...i,first:was?.first||now})}
const items=[...seen.values()].sort((a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title)).slice(0,KEEP);
await mkdir(OUT,{recursive:true});
await writeFile(`${OUT}/wire.json`,JSON.stringify({built:now,source:[W.FEED,W.NCC,...W.FEDERAL.map(f=>f[1])],items},null,1)+'\n');
console.log(`${fresh.length} notices in the feed, ${added} new, ${items.length} on record.`);
for(const i of fresh)console.log(` ${i.date}  ${(i.desk+'          ').slice(0,10)}${i.urgent?'URGENT ':''}${i.title}`);
