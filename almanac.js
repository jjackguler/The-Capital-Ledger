// The almanac: dated events from Ottawa's past, each with its source. The page opens on today's
// date if we have one on file (a 1 at the end of a line makes it lead its day), and on the next one coming if we don't. Add an event by adding a line.
{
const B=globalThis.Bulletin,$=id=>document.getElementById(id);
const HSO='https://www.historicalsocietyottawa.ca/',MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December'];
const E=[
['1791-12-26','The river becomes a border','The Constitutional Act took effect and split the old colony of Quebec in two. The south bank, where Ottawa stands, fell in Upper Canada.','Wikipedia: History of Ottawa','https://en.wikipedia.org/wiki/History_of_Ottawa'],
['1826-09-26','Bytown begins','Lord Dalhousie met Colonel John By at Sleigh Bay, below today’s Parliament Hill, and settled where the Rideau Canal would start.','Historical Society of Ottawa',HSO+'hso-news/tag/Bytown'],
['1850-01-01','Bytown is a town, officially','It had tried before. An 1847 incorporation was struck down by the Crown.','Wikipedia: Bytown','https://en.wikipedia.org/wiki/Bytown'],
['1854-12-25','The first train leaves, probably','An advertisement promised a 6 a.m. departure for Prescott on Christmas Day. Years later the railway’s president insisted it was December 29.','Historical Society of Ottawa',HSO+'publications/ottawa-stories/significant-technological-changes-in-the-city/the-arrival-of-the-iron-horse-87'],
['1855-01-01','Bytown becomes Ottawa','The town turned into a city on New Year’s Day and took a new name with it.','The Canadian Encyclopedia','https://www.thecanadianencyclopedia.ca/en/article/ottawa-ont',1],
['1855-12-31','The streets switch to gas','Gaslight replaced the old street lamps. Someone still had to climb a ladder and light each one, every night.','Library and Archives Canada','https://www.bac-lac.gc.ca/eng/discover/directories-collection/Pages/directories-collection-cityscapes-ottawa.aspx'],
['1857-12-31','The Queen picks Ottawa','The colonial secretary, Henry Labouchere, put her answer in a letter dated the last day of the year.','Historical Society of Ottawa',HSO+'publications/ottawa-stories/momentous-events-in-the-city-s-life/queen-victoria-chooses-ottawa',1],
['1859-12-20','Ground breaks on the Hill','Work began on the Parliament Buildings, months after the assembly finally accepted the Queen’s choice.','Public Services and Procurement Canada','https://www.canada.ca/en/public-services-procurement/services/infrastructure-buildings/parliamentary-precinct/history.html'],
['1916-02-03','Parliament burns','Seven people died. Members moved into the building that now holds the Canadian Museum of Nature.','Public Services and Procurement Canada','https://www.canada.ca/en/public-services-procurement/services/infrastructure-buildings/parliamentary-precinct/history.html'],
['1970-12-27','A parliament of teenagers, for the last time','The Ontario Older Boys’ Parliament opened its final session in the old Union Station. Roland Michener, the real governor general, played the lieutenant-governor.','Today in Ottawa’s History','https://todayinottawashistory.wordpress.com/'],
['1998-01-04','The ice storm starts','Over five days, 69.6 millimetres of freezing rain fell on Ottawa. The region declared an emergency on January 8, and some people waited more than three weeks for power.','City of Ottawa Archives','https://documents.ottawa.ca/sites/default/files/The%201998%20Ice%20Storm_A%20Terrible%20Beauty_Accessible_PDF.pdf'],
['2001-01-01','One city out of many','Kanata, Nepean, Gloucester, Vanier and their neighbours became part of a single Ottawa.','The Canadian Encyclopedia','https://www.thecanadianencyclopedia.ca/en/article/ottawa-ont'],
['2024-04-03','Council votes on lunch','Councillors gave Ottawa the title of Shawarma Capital of Canada, and wrote “objectively delicious” into the public record.','City council minutes','https://pub-ottawa.escribemeetings.com/Meeting.aspx?Id=f3abc02b-9f54-4127-a5f2-84db8252dbfe&Agenda=PostMinutes&lang=English'],
['2026-07-01','Rain on Canada Day','The airport gauge read 118 millimetres, twice the old record for the date. Thousands of basements flooded.','Our story: below the stairs','#flood']];
const say=d=>MONTHS[+d.slice(5,7)-1]+' '+(+d.slice(8));
const today=B.localNow().slice(0,10),md=today.slice(5);
const same=E.filter(e=>e[0].slice(5)===md).sort((a,b)=>(b[5]||0)-(a[5]||0)),ahead=E.slice().sort((a,b)=>((a[0].slice(5)<md)-(b[0].slice(5)<md))||a[0].slice(5).localeCompare(b[0].slice(5))||b[0].localeCompare(a[0]));
const first=same[0]||ahead[0];
const buttons=E.map(e=>{const b=document.createElement('button');b.type='button';b.textContent=e[0].slice(0,4);b.setAttribute('aria-label',e[0].slice(0,4)+': '+e[1]);b.onclick=()=>pick(e);$('al-years').append(b);return b});
function pick(e){
 buttons.forEach((b,i)=>b.setAttribute('aria-pressed',E[i]===e));
 $('al-when').textContent=e[0].slice(5)===md?'On this day in '+e[0].slice(0,4):e===first?'Next in the almanac, from '+e[0].slice(0,4):e[0].slice(0,4);
 $('al-date').textContent=say(e[0]);$('al-title').textContent=e[1];$('al-text').textContent=e[2];
 $('al-src').textContent=e[3];$('al-src').href=e[4];
}
pick(first);
if(same[0]&&$('door-when'))$('door-when').textContent='On this day in '+same[0][0].slice(0,4)+': “'+same[0][1]+'”'
}
