// The wire's rules: how an official notice is read, sorted onto a desk and ranked.
// One set of rules for the website (wire.js) and for the hourly record (wire/build.mjs).
// We keep a notice's title, date and link. Its body is read here only to sort it, and is never kept or shown.
globalThis.Wire=(()=>{
const FEED='https://ottawa.ca/en/news.rss';
// Each desk has one picture in tiles/, one ground colour and one name.
const DESKS={
 roads:{name:'Roads and transit',ground:'#FFB21F'},
 weather:{name:'Weather',ground:'#BFDDEC'},
 safety:{name:'Health and safety',ground:'#FFD9CE'},
 cityhall:{name:'City hall',ground:'#FFF1DC'},
 waste:{name:'Garbage and recycling',ground:'#1F8A63'},
 water:{name:'Water and nature',ground:'#0F3A52'},
 community:{name:'Community',ground:'#E2391B'},
 arts:{name:'Arts and events',ground:'#17100E'}};
// Words that put a notice on a desk. Order breaks ties.
const WORDS=[
 ['weather',/\b(weather|storms?|snow|snowfall|freezing|rain|rainfall|heat|extreme cold|cold snap|flood\w*|ice|wind|tornado\w*|thunderstorms?|frostbite|humidex)\b/gi],
 ['roads',/\b(oc transpo|para transpo|transit|bus|buses|o-train|lrt|trains?|roads?|traffic|parking|streets?|bridges?|cycling|bike\w*|sidewalks?|lanes?|construction|detours?|closures?|plow\w*|potholes?|intersections?|highway)\b/gi],
 ['safety',/\b(fires?|firefighters?|paramedics?|police|emergenc\w+|health|vaccin\w+|virus|measles|rabies|scams?|fraud\w*|safety|overdoses?|outbreaks?|smoke|carbon monoxide|drowning|air quality)\b/gi],
 ['waste',/\b(garbage|recycl\w+|green bin|blue box|black box|waste|landfill|leaf|curbside|trash|organics)\b/gi],
 ['water',/\b(water|sewers?|wastewater|stormwater|river|trees?|forests?|environment\w*|climate|beach\w*|catch basins?|wildlife|coyotes?)\b/gi],
 ['community',/\b(community|communities|housing|homeless\w*|shelters?|child care|recreation|pools?|arenas?|rinks?|librar\w+|seniors?|food drive|food bank|generosity|charit\w+|volunteers?|donat\w+|parks?|newcomers?|youth)\b/gi],
 ['arts',/\b(music|ottmusic|festivals?|arts?|artists?|heritage|museums?|concerts?|playlist|theatre|exhibit\w*|winterlude|tulip|canada day|parades?|fireworks|sounds?|films?)\b/gi],
 ['cityhall',/\b(council\w*|committees?|boards?|budget|mayor|by-?election|elections?|tax|taxes|flags?|half-mast|audit\w*|consultations?|survey|by-?laws?|city manager|appoint\w+)\b/gi]];
// Words that mean a notice changes what you can do today, unless it says the trouble is over.
const URGENT=/\b(bans?|closed|closures?|advisor(?:y|ies)|warnings?|boil|evacuat\w+|outages?|cancel\w+|suspend\w+|recall\w*)\b/i;
const count=(re,s)=>(s.match(re)||[]).length;
const desk=(title,body='')=>{
 if(/\bparking ban\b/i.test(title))return 'roads';
 let best='',top=0;
 for(const [d,re] of WORDS){const n=count(re,title);if(n>top){top=n;best=d}}
 if(best)return best;
 // nothing in the title: let the body decide, but only when one desk clearly leads
 const tally=WORDS.map(([d,re])=>[d,count(re,body)]).sort((a,b)=>b[1]-a[1]);
 return tally[0][1]>=3&&tally[0][1]>=2*tally[1][1]?tally[0][0]:'cityhall';
};
const OVER=/\b(lifted|ends|ended|reopen\w*|resum\w+|restored)\b/i;
const urgent=title=>URGENT.test(title)&&!OVER.test(title);
const ENT={amp:'&',lt:'<',gt:'>',quot:'"',apos:"'",nbsp:' '};
const decode=s=>s.replace(/&(#x?[0-9a-f]+|[a-z]+);/gi,(m,k)=>k[0]==='#'?String.fromCodePoint(k[1].toLowerCase()==='x'?parseInt(k.slice(2),16):+k.slice(1)):(ENT[k.toLowerCase()]??m));
const tag=(x,t)=>{const m=x.match(new RegExp(`<${t}(?:\\s[^>]*)?>([\\s\\S]*?)</${t}>`));return m?decode(m[1].replace(/<!\[CDATA\[|\]\]>/g,'')).trim():''};
const isoDay=s=>{const m=/^(\d{4}-\d\d-\d\d)/.exec(s);if(m)return m[1];const d=new Date(s);return isNaN(d)?'':new Intl.DateTimeFormat('en-CA',{timeZone:'America/Toronto',year:'numeric',month:'2-digit',day:'2-digit'}).format(d)};
// The feed as text in, a clean list out. Anything that is not a city page is dropped.
const readFeed=xml=>{
 const out=[];
 for(const m of xml.matchAll(/<item>([\s\S]*?)<\/item>/g)){
  const title=tag(m[1],'title').replace(/\s+/g,' ');let link=tag(m[1],'link');const date=isoDay(tag(m[1],'pubDate'));
  if(link[0]==='/')link='https://ottawa.ca'+link;
  if(!title||!date||!/^https:\/\/ottawa\.ca\/[\w\-./%]+$/.test(link))continue;
  const body=decode(tag(m[1],'description')).replace(/<[^>]+>/g,' ').slice(0,6000);
  out.push({title,link,date,desk:desk(title,body),urgent:urgent(title)});
 }
 return out;
};
// The National Capital Commission has no feed, so the hourly record reads the list on its news page: title, date, link.
const NCC='https://ncc-ccn.gc.ca/news';
const readNCC=html=>{
 const out=[],re=/<a href="(https:\/\/ncc-ccn\.gc\.ca\/news\/[\w-]+)">\s*([^<][^<]*?)\s*<\/a>[\s\S]{0,400}?<span[^>]*>\s*([A-Z][a-z]+day, [A-Z][a-z]+ \d{1,2}, \d{4})\s*<\/span>/g;
 for(const m of html.matchAll(re)){const title=decode(m[2]).replace(/\s+/g,' ').trim(),d=new Date(m[3].replace(/^\w+, /,'')+' 12:00 UTC');
  if(title&&!isNaN(d))out.push({title,link:m[1],date:d.toISOString().slice(0,10),desk:desk(title),urgent:urgent(title)||/^do not\b/i.test(title)})}
 return out;
};
// Federal departments: official feeds, title and date and link only. Announcements of announcements are left out.
const GC=d=>`https://api.io.canada.ca/io-server/gc/news/en/v2?dept=${d}&sort=publishedDate&orderBy=desc&pick=12&format=atom&atomtitle=x`;
const FEDERAL=[['safety',GC('departmentofhealth')],['safety',GC('publichealthagencyofcanada')],['cityhall',GC('departmentofindustry')],['cityhall','https://www150.statcan.gc.ca/n1/rss/dai-quo/0-eng.atom']];
const SKIP=/\bto (announce|make an announcement|highlight|hold)\b|^(joint |ministerial )?(statement|message|readout|media advisory)\b/i;
// Statistics Canada publishes every working day. These are the releases a household feels.
const DATA=/^(Labour Force Survey|Consumer Price Index|Quarterly rent statistics|Job vacancies|Canada's population estimates, |Retail trade)/i;
const PLACES=[['https://ncc-ccn.gc.ca/news/','National Capital Commission'],['https://www.canada.ca/en/health-canada/','Health Canada'],['https://www.canada.ca/en/public-health/','Public Health Agency of Canada'],['https://www.canada.ca/en/innovation-science-economic-development/','Innovation, Science and Economic Development Canada'],['https://www.statcan.gc.ca/daily-quotidien/','Statistics Canada'],['https://ottawa.ca/','City of Ottawa']];
const readFederal=(xml,kind)=>{
 const out=[];
 for(const m of xml.matchAll(/<entry>([\s\S]*?)<\/entry>/g)){
  const title=decode(tag(m[1],'title').replace(/<[^>]+>/g,'')).replace(/\s+/g,' ').trim(),link=decode((m[1].match(/<link[^>]*href="([^"]+)"/)||[])[1]||''),date=isoDay(tag(m[1],'updated')),who=from(link);
  if(!title||!date||!who||SKIP.test(title)||(who==='Statistics Canada'&&!DATA.test(title)))continue;
  out.push({title,link,date,desk:kind,urgent:false});
 }
 return out;
};
const from=link=>(PLACES.find(p=>link.startsWith(p[0]))||[])[1];
const federal=i=>/^https:\/\/www\./.test(i.link);
const valid=i=>i&&typeof i.title==='string'&&/^\d{4}-\d\d-\d\d$/.test(i.date)&&/^https:\/\/[\w\-./%]+$/.test(i.link)&&!!from(i.link)&&DESKS[i.desk];
// What leads: an urgent notice from the last two days, then the newest.
const rank=(items,today)=>{const age=d=>Math.round((Date.parse(today+'T12:00:00Z')-Date.parse(d+'T12:00:00Z'))/864e5);
 return items.filter(valid).map(i=>({...i,age:age(i.date),hot:!!i.urgent&&age(i.date)<=2})).sort((a,b)=>b.hot-a.hot||b.date.localeCompare(a.date))};
return {FEED,NCC,FEDERAL,readFederal,federal,DESKS,desk,urgent,readFeed,readNCC,from,valid,rank};
})();
