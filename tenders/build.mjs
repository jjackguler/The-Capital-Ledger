// The federal shopping list for the capital region. Reads CanadaBuys' open tender file (Open Government
// Licence - Canada), keeps notices delivered in Ottawa-Gatineau, and writes a short record.
// Names, e-mails and phone numbers of contacts are in the source file. They are never kept.
import {writeFile,mkdir} from 'node:fs/promises';
const SRC='https://canadabuys.canada.ca/opendata/pub/openTenderNotice-ouvertAvisAppelOffres.csv',OUT=process.env.TENDERS_OUT||'tenders-out';
const UA='TheCapitalLedger/1.0 (+https://github.com/jjackguler/The-Capital-Ledger)';
export function parse(x){const rows=[];let f='',row=[],q=false;for(let i=0;i<x.length;i++){const c=x[i];if(q){if(c==='"'){if(x[i+1]==='"'){f+='"';i++}else q=false}else f+=c}else if(c==='"')q=true;else if(c===','){row.push(f);f=''}else if(c==='\n'){row.push(f.replace(/\r$/,''));rows.push(row);row=[];f=''}else f+=c}if(f||row.length){row.push(f);rows.push(row)}
 const H=rows[0].map(h=>h.replace(/^\ufeff/,''));return rows.slice(1).filter(r=>r.length===H.length).map(r=>Object.fromEntries(H.map((h,i)=>[h,r[i].trim()])))}
const KIND={'*GD':'goods','*SRV':'services','*CNST':'construction','*SRVTGD':'services'};
export function pick(D,today){
 const end=new Date(Date.parse(today)+180*864e5).toISOString().slice(0,10),out=[];
 for(const d of D){
  const closes=d['tenderClosingDate-appelOffresDateCloture'].slice(0,10),title=d['title-titre-eng'].replace(/\s+/g,' ').trim(),region=d['regionsOfDelivery-regionsLivraison-eng'];
  if(!/National Capital Region|Ottawa|Gatineau/i.test(region)||d['tenderStatus-appelOffresStatut-eng']!=='Open')continue;
  if(!/^\d{4}-\d\d-\d\d$/.test(closes)||closes<today||closes>end||!title||/\b(demo )?test \d+$/i.test(title))continue;
  const how=d['procurementMethod-methodeApprovisionnement-eng'],type=d['noticeType-avisType-eng'];
  const who=/advance contract award|non-competitive/i.test(how+type)?'named':/selective/i.test(how)||/against supply arrangement/i.test(type)?'approved':/request for information/i.test(type)?'talk':/open bidding|traditional/i.test(how)?'open':'check';
  const u=d['noticeURL-URLavis-eng'];
  out.push({ref:d['referenceNumber-numeroReference'],title,buyer:d['contractingEntityName-nomEntitContractante-eng'].replace(/\s+/g,' ').replace(/\s*\([^)]*\)$/,''),closes,posted:d['publicationDate-datePublication'].slice(0,10),kind:KIND[d['procurementCategory-categorieApprovisionnement'].split('\n')[0]]||'other',who,url:/^https:\/\/canadabuys\.canada\.ca\//.test(u)?u:''});
 }
 return out.sort((a,b)=>a.closes.localeCompare(b.closes)||a.title.localeCompare(b.title));
}
if(process.argv[1]?.endsWith('tenders/build.mjs')){
 try{
  const r=await fetch(SRC,{headers:{'user-agent':UA},signal:AbortSignal.timeout(60000)});if(!r.ok)throw Error('HTTP '+r.status);
  const D=parse(await r.text()),today=new Intl.DateTimeFormat('en-CA',{timeZone:'America/Toronto',year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date()),items=pick(D,today);
  if(D.length<200||items.length<10)throw Error(`only ${D.length} rows, ${items.length} local`);
  await mkdir(OUT,{recursive:true});await writeFile(`${OUT}/tenders.json`,JSON.stringify({built:new Date().toISOString(),source:SRC,country:D.length,items})+'\n');
  const by=k=>JSON.stringify(items.reduce((m,i)=>(m[i[k]]=(m[i[k]]||0)+1,m),{}));
  console.log(D.length,'open in Canada,',items.length,'here',by('kind'),by('who'),'no link:',items.filter(i=>!i.url).length);
 }catch(e){console.log('Keeping the last record: '+e.message)}
}
