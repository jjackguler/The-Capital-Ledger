// Seven days: the forecast and what is on. Also the small pickers on Near you, Health and Schools.
// Events were gathered on December 26, 2026. A day that has passed drops off by itself.
{
const T='https://ottawatourism.ca/en/event-calendar/',V='https://viaottawa.ca/ottawa-events-december',O='https://otttimes.ca/christmas-whats-open/';
// first day, last day, time, title, place, price, free, link
const EV=[
['2026-12-26','2026-12-26','','The Vinyl Cafe Christmas Musical','National Arts Centre','',0,'https://nac-cna.ca/en/event/40379'],
['2026-12-28','2026-12-30','','The Vinyl Cafe Christmas Musical','National Arts Centre','',0,'https://nac-cna.ca/en/event/40379'],
['2026-12-26','2026-12-26','','Oh Canada Eh?','Montgomery Legion, 330 Kent Street','',0,T+'oh-canada-eh-ottawa'],
['2026-12-27','2026-12-27','7 p.m.','Hogmanay concert','St. Andrew’s Presbyterian, 82 Kent Street. Proceeds go to a hot supper program','$25',0,T+'hogmanay-holiday-concert'],
['2026-12-27','2026-12-27','','Ottawa Kwanzaa Celebration','Ukrainian Banquet Hall, 1000 Byron Avenue','',0,T+'ottawa-kwanzaa-celebration'],
['2026-12-27','2026-12-27','','La Bottine Souriante, fifty years on','Théâtre du Casino, Gatineau. Ages 18 and up','',0,T+'la-bottine-souriante-50th-anniversary'],
['2026-12-27','2026-12-27','','Zeds Dead','History Ottawa','from $95.90',0,V],
['2026-12-27','2026-12-29','','A Snow White Christmas','Ron Maslin Playhouse, Kanata','',0,'https://kanatatheatre.ca/play/a-snow-white-christmas/'],
['2026-12-29','2026-12-29','7 p.m.','Senators v. Dallas','Canadian Tire Centre','',0,'#sports'],
['2026-12-29','2026-12-29','','Comedy open mic','The Carleton Tavern, Hintonburg','',0,T+'comedy-at-the-carleton'],
['2027-01-05','2027-01-05','','Comedy open mic','The Carleton Tavern, Hintonburg','',0,T+'comedy-at-the-carleton'],
['2027-01-12','2027-01-12','','Comedy open mic','The Carleton Tavern, Hintonburg','',0,T+'comedy-at-the-carleton'],
['2026-12-29','2026-12-29','','Loud Luxury','History Ottawa','',0,V],
['2026-12-29','2026-12-29','4 p.m.','Deadline: five seats on the library board','Apply online with the city','Free',1,'https://ottawa.ca/en/city-hall/city-news/newsroom/make-difference-your-city-join-board-or-committee'],
['2027-01-25','2027-01-25','4 p.m.','Deadline: the other city boards','Apply online with the city','Free',1,'https://ottawa.ca/en/city-hall/city-news/newsroom/make-difference-your-city-join-board-or-committee'],
['2026-12-30','2026-12-30','','67’s hockey','TD Place, Lansdowne','',0,'#sports'],
['2026-12-31','2026-12-31','2 p.m.','Senators v. Pittsburgh','Canadian Tire Centre','',0,'#sports'],
['2026-12-31','2026-12-31','5 p.m.','Free museums','Four national museums. Hours can differ on New Year’s Eve, so check first','Free',1,'#guide'],
['2026-12-31','2026-12-31','6 p.m.','New Year’s Eve at the Christmas market','Lansdowne. Skating with a DJ, drones at 9, fireworks at midnight','Free',1,'https://viaottawa.ca/new-years-eve-ottawa'],
['2026-12-31','2026-12-31','6 p.m.','Free buses and trains','O-Train Line 1 runs until 2 a.m., then night buses take over downtown','Free',1,'https://ottawa.ca/en/city-hall/city-news/newsroom/holiday-season-schedule-changes-0'],
['2027-01-03','2027-01-03','','67’s hockey','TD Place, Lansdowne','',0,'#sports'],
['2027-01-04','2027-01-04','','Back to school','Both English boards','',0,'#schools'],
['2027-01-10','2027-01-10','','Last day to answer the city’s budget questions','Online, by email or at 3-1-1','Free',1,'#budget'],
['2027-01-14','2027-01-14','7 p.m.','Senators v. Winnipeg','Canadian Tire Centre','',0,'#sports'],
['2027-01-15','2027-01-15','','67’s hockey','TD Place, Lansdowne','',0,'#sports'],
['2027-01-17','2027-01-17','1 p.m.','Charge v. Boston','Canadian Tire Centre','',0,'#sports'],
['2027-01-19','2027-01-19','7 p.m.','Living with coyotes','Online session with the city. Register first','Free',1,'https://www.kanatanorth.ca/coyote-education-sessions/'],
['2027-01-19','2027-01-19','7 p.m.','Charge v. Minnesota','Canadian Tire Centre','',0,'#sports'],
['2027-01-20','2027-01-20','7:30 p.m.','Senators v. Toronto','Canadian Tire Centre','',0,'#sports'],
['2027-01-27','2027-01-27','','The draft city budget comes out','City Hall','Free',1,'#budget'],
// things that run for a while; shown after the day's own events
['2026-12-26','2027-04-04','9 a.m.','Skating at the Rink of Dreams','City Hall, to 11 p.m., ice permitting','Free',1,O],
['2026-12-26','2027-01-02','5:30 p.m.','Magic of Lights','Wesley Clover Parks, by car','',0,V],
['2026-12-26','2027-01-03','','Winter Wonders','Canada Science and Technology Museum','',0,'https://ingenium.ca/']];
const SAVED=[['2026-12-26','Cloudy','High plus 4','Cloudy. Wind southwest 30 km/h gusting to 50. High plus 4.'],['2026-12-27','Sun and cloud','High plus 4','A mix of sun and cloud. High plus 4.'],['2026-12-28','Chance of snow','High plus 3','Cloudy with 40 percent chance of snow. High plus 3.'],['2026-12-29','Snow likely','High plus 1','Cloudy with 60 percent chance of snow. High plus 1.'],['2026-12-30','Sun and cloud','High minus 5','A mix of sun and cloud. High minus 5.'],['2026-12-31','Chance of flurries','High minus 5','A mix of sun and cloud with 40 percent chance of flurries. High minus 5.'],['2027-01-01','Chance of flurries','High minus 5','A mix of sun and cloud with 40 percent chance of flurries. High minus 5.']];
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const DAY=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],MON=['January','February','March','April','May','June','July','August','September','October','November','December'];
const today=Bulletin.localNow().slice(0,10),at=d=>new Date(d+'T12:00:00Z'),plus=(d,n)=>{const x=at(d);x.setUTCDate(x.getUTCDate()+n);return x.toISOString().slice(0,10)};
const days=[...Array(7)].map((_,i)=>plus(today,i)); let sky=Object.fromEntries(SAVED.map(([d,...r])=>[d,r])),live=false,pick=today,free=false;
const deg=s=>{const m=/(plus|minus|zero)\s*(\d+)?/i.exec(s||'');return m?(/zero/i.test(m[1])?'0':(/minus/i.test(m[1])?'−':'')+(m[2]||''))+'°':''};
const word=s=>/thunder/i.test(s)?'Thunderstorms':/freezing/i.test(s)?'Freezing rain':/snow/i.test(s)?(/[1-5]0 percent/.test(s)?'Chance of snow':'Snow likely'):/flurr/i.test(s)?(/[1-5]0 percent/.test(s)?'Chance of flurries':'Flurries'):/rain|shower|drizzle/i.test(s)?(/[1-5]0 percent/.test(s)?'Chance of rain':'Rain'):/mix of sun|partly/i.test(s)?'Sun and cloud':/sunny|clear/i.test(s)?'Sunny':'Cloudy';
const on=d=>EV.filter(e=>e[0]<=d&&d<=e[1]&&(!free||e[6]));
function paint(){document.querySelectorAll('[data-week]').forEach(w=>{
 const D=w.querySelector('.wk-days'),P=w.querySelector('.wk-day');
 if(!D.children.length)days.forEach(d=>{const b=el('button');b.type='button';b.dataset.d=d;b.onclick=()=>{pick=d;paint()};D.append(b)});
 [...D.children].forEach(b=>{const d=b.dataset.d,s=sky[d];b.setAttribute('aria-pressed',d===pick);b.replaceChildren(el('span','d',DAY[at(d).getUTCDay()].slice(0,3)),el('b','',at(d).getUTCDate()),el('span','t',s?deg(s[1]):''),el('span','s',s?s[0]:''));b.setAttribute('aria-label',`${DAY[at(d).getUTCDay()]}, ${MON[at(d).getUTCMonth()]} ${at(d).getUTCDate()}${s?'. '+s[0]+', '+s[1]:''}`)});
 const h=el('div'),s=sky[pick],t=el('h3','',(pick===today?'Today, ':'')+DAY[at(pick).getUTCDay()]+', '+MON[at(pick).getUTCMonth()]+' '+at(pick).getUTCDate());h.append(t);if(s)h.append(el('p','sky',s[2]));
 const u=el('ul'),l=on(pick);l.forEach(e=>{const i=el('li'),a=el('a','',e[3]);a.href=e[7];i.append(el('small','',[e[2],e[5]].filter(Boolean).join(', ')||(e[0]===e[1]?'Time on the event page':'All week')),a,el('span','',e[4]));u.append(i)});
 P.replaceChildren(h,l.length?u:el('p','',free?'Nothing free on our list for this day yet.':'Nothing on our list for this day yet.'));
 w.querySelector('.wk-free input').checked=free;
 w.querySelector('.wk-src').textContent=(live?'Forecast from Environment Canada, read just now.':sky[today]?'Forecast from Environment Canada, saved December 26.':'')+' Listings gathered December 26; check before you go.';
})}
document.querySelectorAll('.wk-free input').forEach(i=>i.onchange=()=>{free=i.checked;paint()});
paint();
fetch('https://api.weather.gc.ca/collections/citypageweather-realtime/items/on-118?f=json&lang=en').then(r=>r.ok?r.json():Promise.reject()).then(j=>{const F=j.properties.forecastGroup.forecasts,n={};
 F.forEach(f=>{const p=f.period?.textForecastName?.en||'',x=f.textSummary?.en||'',i=/^today$/i.test(p)?0:/night/i.test(p)?-1:days.findIndex(d=>DAY[at(d).getUTCDay()]===p);if(i>=0&&!n[days[i]])n[days[i]]=[word(x),(/(High|Temperature)[^.]*/i.exec(x)||[''])[0],x.replace(/ UV index.*$/,'')]});
 if(Object.keys(n).length){sky=n;live=true;paint()}}).catch(()=>{});
document.querySelectorAll('.cal-g li').forEach(l=>l.classList.toggle('past',l.dataset.d<today));

const choose=(btns,panes,key)=>btns.forEach(b=>b.onclick=()=>{btns.forEach(o=>o.setAttribute('aria-pressed',o===b));panes.forEach(p=>p.hidden=p.dataset[key]!==b.dataset[key])});
const all=s=>[...document.querySelectorAll(s)];
choose(all('.nq button'),all('.na>div'),'n');choose(all('.kb button'),all('.ka>div'),'k');
const chips=all('#area-chips button'),areas=all('.area'),set=a=>{chips.forEach(b=>b.setAttribute('aria-pressed',b.dataset.a===a));areas.forEach(s=>s.hidden=!!a&&s.dataset.area!==a)};
chips.forEach(b=>b.onclick=()=>{set(b.dataset.a);try{localStorage.setItem('ledger-area',b.dataset.a)}catch{}});
try{const a=localStorage.getItem('ledger-area');if(a&&chips.some(b=>b.dataset.a===a))set(a)}catch{}
}
