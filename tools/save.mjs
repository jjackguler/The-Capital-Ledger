// Refreshes the copies that ship with the paper, used only where the live sources cannot be reached (a preview, or a reader offline).
// Reads what the jobs left on the day, radio and wire branches: node tools/save.mjs, from the top folder.
import {execFileSync} from 'node:child_process';
import {readdirSync,unlinkSync,writeFileSync} from 'node:fs';
execFileSync('git',['fetch','-q','--depth','1','origin',...['day','radio','wire'].map(b=>`+${b}:refs/remotes/origin/${b}`)]);
const show=(b,f)=>execFileSync('git',['show',`origin/${b}:${f}`],{maxBuffer:1<<26}),json=(b,f)=>JSON.parse(show(b,f));
const day=json('day','day.json'),snap=json('radio','snapshot.json'),cast=json('radio','playlist.json'),wire=json('wire','wire.json');
writeFileSync('day/saved.js','// Saved by tools/save.mjs. See day.js.\nglobalThis.SAVED_DAY='+JSON.stringify(day)+';\n');
writeFileSync('saved.js','// Saved by tools/save.mjs: roads, weather, forecast and official notices, for when the live ones cannot be reached.\nObject.assign(SNAPSHOT,'+JSON.stringify({...snap,wire:{built:wire.built,items:wire.items}})+');\n');
readdirSync('radio/saved').forEach(f=>unlinkSync('radio/saved/'+f));
const lines=cast.lines.map((l,i)=>{const file=`radio/saved/${String(i+1).padStart(2,'0')}.mp3`;writeFileSync(file,show('radio',l.file));return {...l,file}});
writeFileSync('radio/saved.js','// The last bulletin, saved by tools/save.mjs. Played only when the live station cannot be reached.\nglobalThis.SAVED_RADIO='+JSON.stringify({at:cast.at,lines},null,1)+';\n');
console.log('Saved: figures',day.built,'| roads',snap.at,'| radio',cast.at,'| notices',wire.built);
