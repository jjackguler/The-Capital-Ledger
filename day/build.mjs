// The morning figures: Senators scores, the Atlantic standings, the next games, the Bank of Canada's rate and the US dollar.
// Open sources, no key. If a source fails or answers with nonsense, yesterday's copy of that part stays and the run is marked as failed.
import {mkdir,readFile,writeFile} from 'node:fs/promises';
const OUT=process.env.DAY_OUT||'day-out', now=new Date(), errors=[];
const local=(d,o)=>new Intl.DateTimeFormat('en-CA',{timeZone:'America/Toronto',...o}).format(d);
const today=local(now,{year:'numeric',month:'2-digit',day:'2-digit'});
const get=async u=>{let e;for(let i=0;i<3;i++){try{const r=await fetch(u,{signal:AbortSignal.timeout(20000)});if(!r.ok)throw Error(`${u}: ${r.status}`);return await r.json()}catch(x){e=x;await new Promise(r=>setTimeout(r,3000*(i+1)))}}throw e};
const must=(ok,what)=>{if(!ok)throw Error(what)};
await mkdir(OUT,{recursive:true});
const old=await readFile(`${OUT}/day.json`,'utf8').then(JSON.parse).catch(()=>({}));
const part=async(name,fn)=>{try{return {read:now.toISOString(),...await fn()}}catch(e){errors.push(`${name}: ${e.message}`);return old[name]}};

const place=t=>({NYI:'NY Islanders',NYR:'NY Rangers'})[t.abbrev]||t.placeName.default;
const clock=s=>{const p=Object.fromEntries(new Intl.DateTimeFormat('en-US',{timeZone:'America/Toronto',hour:'numeric',minute:'2-digit'}).formatToParts(new Date(s)).map(x=>[x.type,x.value]));return p.hour+(p.minute==='00'?'':':'+p.minute)+(p.dayPeriod==='AM'?' a.m.':' p.m.')};
const nhl=async()=>{
 const [s,c]=await Promise.all(['standings/now','club-schedule-season/OTT/now'].map(x=>get('https://api-web.nhle.com/v1/'+x)));
 const row=t=>({team:t.placeName.default,code:t.teamAbbrev.default,points:t.points,played:t.gamesPlayed,won:t.wins,lost:t.losses,extra:t.otLosses});
 const table=s.standings.filter(t=>t.divisionAbbrev==='A').sort((a,b)=>a.divisionSequence-b.divisionSequence).map(row);
 must(table.length===8&&table.some(t=>t.code==='OTT')&&table.some(t=>t.code==='TOR')&&table.every(t=>t.team&&Number.isInteger(t.points)&&t.played===t.won+t.lost+t.extra),'the standings do not add up');
 const ott=table.find(t=>t.code==='OTT'),ahead=s.standings.filter(t=>t.conferenceAbbrev==='E'&&t.points>ott.points).length;
 const all=c.games.filter(g=>g.gameType!==1).map(g=>{const home=g.homeTeam.abbrev==='OTT',us=home?g.homeTeam:g.awayTeam,them=home?g.awayTeam:g.homeTeam;
  return {date:g.gameDate,team:place(them),code:them.abbrev,home:home&&!g.neutralSite,neutral:!!g.neutralSite,time:g.gameScheduleState==='OK'?clock(g.startTimeUTC):'',state:g.gameState,off:/^(PPD|CNCL|SUSP)$/.test(g.gameScheduleState),us:us.score,them:them.score,end:g.gameOutcome?.lastPeriodType||''}});
 let games=all.filter(g=>/^(OFF|FINAL)$/.test(g.state)).slice(-20).map(({date,team,us,them,end})=>({date,team,us,them,end}));
 must(games.every(g=>Number.isInteger(g.us)&&Number.isInteger(g.them)&&g.us!==g.them),'a finished game has no score');
 if(!games.length)games=old.nhl?.games||[];                       // a new season has not started yet
 const next=all.filter(g=>/^(FUT|PRE)$/.test(g.state)&&!g.off&&g.date>=today).map(({date,team,code,home,neutral,time})=>({date,team,code,home,neutral,time}));
 return {asOf:s.standings[0].date,ahead,table,games,next};
};
const bank=async()=>{
 const url=q=>'https://www.bankofcanada.ca/valet/observations/'+q,from=d=>{const x=new Date(now);x.setUTCDate(x.getUTCDate()-d);return x.toISOString().slice(0,10)};
 const [r,f]=await Promise.all([get(url('V39079/json?start_date=2019-01-01')),get(url('FXUSDCAD/json?start_date='+from(366)))]);
 const list=(j,k)=>j.observations.filter(o=>o[k]?.v).map(o=>[o.d,+o[k].v]).sort((a,b)=>a[0]<b[0]?-1:1);
 const rates=list(r,'V39079'),fx=list(f,'FXUSDCAD');
 must(rates.length>1500&&rates.every(x=>x[1]>=0&&x[1]<10),'the policy rate looks wrong');
 must(fx.length>200&&fx.every(x=>x[1]>.8&&x[1]<2),'the dollar looks wrong');
 const low=fx.reduce((a,b)=>b[1]<a[1]?b:a),high=fx.reduce((a,b)=>b[1]>a[1]?b:a),last=fx.at(-1);
 const keep=new Set([fx[0],low,high,last]);                        // one point a week draws the same line
 return {rate:{changes:rates.filter((x,i)=>!i||x[1]!==rates[i-1][1]),last:rates.at(-1)},
  dollar:{first:fx[0],low,high,last,average:+(fx.reduce((n,x)=>n+x[1],0)/fx.length).toFixed(4),line:fx.filter((x,i)=>i%5===0||keep.has(x))}};
};
const day={built:now.toISOString(),nhl:await part('nhl',nhl),bank:await part('bank',bank)};
if(!day.nhl&&!day.bank)throw Error(errors.join('; '));
await writeFile(`${OUT}/day.json`,JSON.stringify(day));
if(errors.length)await writeFile('day-errors.txt',errors.join('\n'));
const o=day.nhl?.table.find(t=>t.code==='OTT');
console.log(`Senators ${o?.points} points, ${day.nhl?.games.length} games. Rate ${day.bank?.rate.last}. Dollar ${day.bank?.dollar.last}.`,errors.join('; '));
