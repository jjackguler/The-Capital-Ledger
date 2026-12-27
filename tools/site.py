import sys; sys.argv=['x']
P=dict(l=[(1.8,0),(.2,9.1),(0,13.6),(.7,22.7),(2.5,31.7),(6.4,40.8),(9.9,45.3),(7.6,49.8),(7.6,58),(27.7,62.5),(27.9,70),(12,72.5),(10.9,82),(29,86.1),(28.4,100)],
r=[(66,0),(68,13.6),(68.5,30),(99.8,31.7),(99.7,37),(95.6,41),(95.6,47),(89.3,54.4),(89.1,58.9),(75.2,63.4),(88.3,69),(90.6,74),(90.6,81.5),(84.5,86),(84,100)])
def sh(s):   # everything in vw: chair at left 26, top 32, width 47.9; text block starts at 62.5+4.44
    CW=47.9; CH=CW*905/606; base=3.9 if s=='l' else 52.1; off=62.5+4.44-32; w=44
    pts=[(26+x/100*CW-base,y/100*CH-off) for x,y in P[s]]; o=[]
    for a,b in zip(pts,pts[1:]):
        if a[1]<0<=b[1]: t=-a[1]/(b[1]-a[1]); o.append((a[0]+t*(b[0]-a[0]),0))
        if b[1]>=0:o.append(b)
    h=CH-off; e=w if s=='l' else 0
    return f'<div class="shape" aria-hidden="true" style="float:{"right" if s=="l" else "left"};height:{h:.2f}vw;shape-outside:polygon({e}vw 0,'+','.join(f'{min(w,max(0,x)):.2f}vw {y:.2f}vw' for x,y in o)+f',{e}vw {h:.2f}vw)"></div>'
exec(open('/home/claude/ledger/build.py').read().split("P1=[")[1].join(['P1=[','']).split('para=lambda')[0])
P1=['In 2024 the federal government set out to shrink. Its budget committed the procurement department to cut the office space it manages by half over ten years.',
'The plan rested on a guess about how people would work. Staff would come in two or three days a week, and by default nobody would have a desk of their own.',
'Then the rule changed. Executives have been due in the office five days a week since May 4. Everyone else who can work from home has been due four days since July 6.',
'So the department that was giving up floors now has to find some. It told a Commons committee in March that it would use empty space better, renew leases, and take on more where that was not enough.']
P2=['Not every team could move at once. National Defence said it would phase in the four days as space allowed, because it did not have the room.',
'The target is moving too. The 50 per cent cut will be adjusted, the department says, and planning is under way. It expects the change to make the promised savings harder to reach.',
'It still looks after 5.8 million square metres of offices. That is about a quarter of all the floor space the government occupies.',
'We have not found a public list of the buildings short of desks. If yours is one of them, tell us.']
GOV='https://www.canada.ca/en/'
src=[('Government of Canada: on-site presence in the public service',GOV+'government/publicservice/on-site-presence-public-service.html'),('Procurement department: briefing for the Commons committee, March 12, 2026',GOV+'public-services-procurement/corporate/transparency/briefing-materials/standing-committee-government-operations-estimates/2026-03-12.html'),('National Defence: update on the four days',GOV+'department-national-defence/maple-leaf/defence/2026/05/dm-message-update-increased-on-site-presence.html')]
ps=lambda a:''.join(f'<p>{x}</p>\n' for x in a)
import sys as _s; _s.path.insert(0,'/home/claude/ledger'); import more as M, front as F, asked as Q
M.NAV[:]=[('city','City'),('politics','Politics'),('money','Money'),('traffic','Traffic'),('sports','Sports'),('health','Health'),('schools','Schools'),('business','Business'),('near','Near you'),('whatson','What’s on'),('guide','Guide'),('history','History'),('help','Help'),('cases','Cases')]
M.nav()
import inner as N
bar=M.BAR
def srcs(l): return '<section class="src"><div class="wrap"><div><h2>Check it yourself</h2><p>This sample was drafted with AI from the reports listed here. No editor has reviewed it yet. In the live paper, a named editor signs every story.</p></div><ul>'+''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in l)+'</ul></div></section>'
rows=lambda c,l,m,u:'<div class="rows">'+''.join(f'<div>{a}<span><i style="--v:{v/m:.3f};--c:{c}"></i>{v:,} {u}</span></div>' for a,v in l)+'</div>'
def fact(t,d,s,u): return f'<button type="button" aria-expanded="false" aria-controls="answer" data-d="{d}" data-s="{s}" data-u="{u}">{t}</button>'

LISTEN='<button type="button" class="listen" aria-pressed="false"><i aria-hidden="true"></i><span>Listen</span></button>'
ST=[
('buspass','#EC432B','cream','A bus pass for $95','Council wants to cut $43.50 off the monthly price. The bill arrives in the same budget.',
 ['An adult monthly pass on OC Transpo costs $138.50. On December 9, council told staff to build the 2027 budget around a price of $95.',
  'Other fares would move too. The most you could pay in a day would drop from $12.25 to $10. Transfers would last longer, Para Transpo would cost less, and youth would ride free in summer, in the evening and on weekends.',
  'The same vote keeps the property tax increase between 2 and 2.5 per cent and asks staff to look for $50 million to $75 million in savings. The city’s notice does not say how much money the cheaper pass gives up.',
  'None of it is final. The draft budget is due on January 27 and the vote on February 24. The city’s budget questionnaire is open until January 10.'],
 [('City of Ottawa: 2027 budget directions','https://ottawa.ca/en/city-hall/city-news/newsroom/council-approves-2027-budget-directions'),('OC Transpo: current fares','https://www.octranspo.com/en/fares/'),('City of Ottawa: the budget questionnaire','https://ottawa.ca/en/city-hall/budget-finance-and-corporate-planning/budget-2027/we-want-your-input-ottawas-budget')]),
('train','#0B2A3B','cream','The train to Orléans is running. You can’t get on yet.','Tests go all the way to Trim. Passengers still get off at Blair.',
 ['Since November 22, some trains on Line 1 have carried on past Blair, through Orléans, to Trim. The signs on board say Trim as well. You still have to get off at Blair.',
  'The city calls it full-line testing. It tries out the trains, the timetable and the staffing on the whole route at once. It stopped for the week of November 29 so crews could upgrade the track.',
  'Early in November, OC Transpo named three things standing in the way of the next stage: new software to control the trains, enough trains ready each day, and a power substation.',
  'More stages follow the testing, and we found no opening date in the city’s notices. Until then the E1 shuttle runs between Blair and downtown. It comes back from its holiday break on January 4.'],
 [('City of Ottawa: full-line testing','https://ottawa.ca/en/city-hall/city-news/newsroom/o-train-east-extension-full-line-testing-starts-november-22'),('OC Transpo: progress report, November 4','https://www.octranspo.com/en/news/article/o-train-east-extension-update-progress-towards-pre-trial-running'),('City of Ottawa: winter service and the E1','https://ottawa.ca/en/city-hall/city-news/newsroom/oc-transpo-winter-service-improvements-begin-sunday-december-20')]),
('coyotes','#27946D','ink','Three evenings about coyotes. One is left.','The city and Coyote Watch Canada take questions online on January 19.',
 ['Coyotes turn up all over Ottawa, the city says. This month it set out to explain them, with an evening in Orléans on December 15 and one in Kanata on December 16.',
  'The third is online: Tuesday, January 19, from 7 to 9 p.m. You have to register to get the link. All ages are welcome.',
  'Expect how coyotes behave around houses, what keeps them away, and what to do when you meet one. City staff share the talk with Coyote Watch Canada and then take questions.'],
 [('City of Ottawa: the three sessions','https://ottawa.ca/en/city-hall/city-news/newsroom/learn-how-residents-and-pets-can-coexist-coyotes-ottawa'),('Kanata North ward office: how to register','https://www.kanatanorth.ca/coyote-education-sessions/')]),
('water','#DDE9EE','ink','Nobody bid on the fluoride','The city could not buy more, so it expected to stop adding it this month. The water stays safe to drink.',
 ['Ottawa’s contract for fluoride ran out. The city went looking for a new supplier and asked for bids. None came.',
  'In a memo to council on December 7, staff expected the last of the supply to be gone around December 16 at the Lemieux Island plant and December 24 at Britannia. We have not confirmed that it happened on those days.',
  'The shortage reaches across North America, suppliers told the city. Those that still have the chemical have promised it to others.',
  'Nothing else about the water changes. It is still disinfected, tested and safe. Fluoride is there to slow tooth decay, and staff do not expect a short gap to show in anyone’s teeth right away.',
  'There is a clock, though. Provincial rules on notice kick in after 90 days with too little fluoride. That falls around March 16 for one plant and March 24 for the other. Staff want to buy from several suppliers at once instead of one.'],
 [('City of Ottawa: memo to council, December 7','https://ottawa.ca/en/city-hall/open-transparent-and-accountable-government/public-disclosure/memoranda-issued-members-council/memoranda-issued-infrastructure-and-water-services/memo-drinking-water-fluoridation-hydrofluorosilicic-acid-supply-shortage-december-7-2026')]),
('arena','#EC432B','cream','Wanted: neighbours for the Senators’ new rink','The National Capital Commission is looking for people to build and run the district next door.',
 ['There will be a 16,000-seat arena at LeBreton Flats, home to the Senators. The land beside it still needs a plan, and someone to carry it out.',
  'The commission calls that land the Aqueduct District. It wants restaurants, shops, cultural groups and builders to put up their hands. It costs nothing, binds no one, and nobody has to name a price yet.',
  'The deadline was December 16. It is now January 19 at 4 p.m.',
  'The whole neighbourhood is planned for more than 11,000 people. In July the commission gave Hydro Ottawa the sole right to heat and cool it, in a deal that runs 99 years.',
  'What the commission’s page does not give is an opening day for the arena.'],
 [('NCC: the Aqueduct District','https://ncc-ccn.gc.ca/projects/aqueduct-district'),('NCC: the call for interest, October 30','https://ncc-ccn.gc.ca/news/shape-the-future-of-an-important-development-project-in-the-heart-of-canadas-capital'),('NCC: the 99-year energy deal','https://ncc-ccn.gc.ca/news/the-national-capital-commission-partners-with-hydro-ottawa-on-landmark-99-year-sustainable-energy-initiative-for-lebreton-flats')]),
]
ST.append(Q.GROC)
for k,_,_,h,d,ps_,sr in ST: N.ST[k]=(h,d,ps_,sr)
TRAFFIC=N.traffic(LISTEN)
INK={'ink':'#130B08','cream':'#FFF6E9'}
PAGES=''
for i,(k,c,t,h,d,ps_,sr) in enumerate(ST):
    n=ST[(i+1)%len(ST)]
    if k in ('groceries','water'):
        import page1 as P1_
        PAGES+=getattr(P1_,k)(bar,srcs,(h,d),ps_,sr,f'<a class="next" href="#{n[0]}">Next: {n[3]}</a>'); continue
    if k in F.G:
        PAGES+=f'<main class="view tale" id="v-{k}" hidden>{F.cover(k,bar,F.G[k].replace(' loading="lazy"',''),h,d,' lived')}<article class="read">{ps(ps_)}</article>{srcs(sr)}<a class="next" href="#{n[0]}">Next: {n[3]}</a></main>\n'; continue
    PAGES+=f'<main class="view story" id="v-{k}" hidden><div class="field" style="background:{c};color:{INK[t]}">{bar}<h1>{h}</h1><p>{d}</p><p class="dated">Saturday, December 26, 2026</p></div><article class="read">{ps(ps_)}</article>{srcs(sr)}<a class="next" href="#{n[0]}">Next: {n[3]}</a></main>\n'
VIEWS=''.join(f",{k}:{h!r}" for k,_,_,h,_,_,_ in ST)
rowsH=[('Garbage and recycling','Regular pickup','Regular pickup','No pickup. It happens Saturday'),('Buses and O-Train','Holiday service','Free after 6 p.m. Line 1 runs to 2 a.m., then night buses','Holiday service'),('City-run museums','Closed','Not on the city’s closed list','Closed'),('ServiceOttawa counters','Closed','Not on the city’s closed list','Closed'),('3-1-1','Urgent matters only','Not on the city’s list of changes','Urgent matters only'),('Free parking','None','City Hall and Dalhousie garage, from 4 p.m.','Until 7 a.m.')]
HD=('Monday, December 28','Thursday, New Year’s Eve','Friday, New Year’s Day')
HOLIDAY='<section class="holiday"><div class="wrap"><h2>Open, closed, and when the garbage goes</h2><div class="tbl t3"><div class="hd"><span></span>'+''.join(f'<b>{x}</b>' for x in HD)+'</div>'+''.join(f'<div><b>{r[0]}</b>'+''.join(f'<span data-l="{h.split(", ")[1]}">{x}</span>' for h,x in zip(HD,r[1:]))+'</div>' for r in rowsH)+'</div><p>Christmas trees go out on your regular collection day, bare and out of the bag. Kids 10 and under always ride free. Source: <a href="https://ottawa.ca/en/city-hall/city-news/newsroom/holiday-season-schedule-changes-0">City of Ottawa</a>.</p></div></section>'
TRAFFIC_BAND=f'<section class="band"><img src="images/road.jpg" width="2000" height="1250" alt="Seen from above: a jammed highway of cream cars with one red one, and an overpass, on a yellow ground"><div><h2><a href="#traffic">Ottawa’s roads, out loud</a></h2><p>Traffic, weather and headlines, read to you while you drive.</p>{LISTEN}<p class="air-note" role="status"></p></div></section>'
TRAFFIC_OLD=f'''<main class="view traffic" id="v-traffic" hidden>
{bar}<div class="band big"><img src="images/road.jpg" width="2000" height="1250" alt=""><div><h1>Ottawa’s roads, out loud</h1><p><b class="when"></b><br><span class="sky-now"></span>. <span class="roads-now"></span>. <span class="work-now"></span>.</p>{LISTEN}<p class="air-note" role="status"></p></div></div>
<section class="onair"><div><h2>The bulletin</h2><p class="hint">Written from the city’s road feed and the federal forecast, and read by a computer voice.</p><div id="script"></div></div>
<div><h2>The map</h2><svg id="map" viewBox="0 0 1200 820" role="img" aria-label="Simplified map of Ottawa’s highways with work zones and incidents marked"></svg><p class="hint">Black is under way. Hollow is coming up. Red is an incident.</p></div></section>
<section class="cams" id="cam-wrap" hidden><h2>Look for yourself</h2><div id="cams"></div></section>
<section class="list"><h2>Every closure and work zone</h2><ul id="events"></ul>
<p class="hint">Contains information licensed under the <a href="https://traffic.ottawa.ca/en/opendata">Open Government Licence, City of Ottawa</a>. Weather: Environment and Climate Change Canada. Do not handle your phone while driving.</p></section>
</main>'''

CASEBAND='<section class="caseband"><div class="wrap"><h2>Something broken in your corner of Ottawa?</h2><p>A pothole that outlived three winters. A bus that never comes. A bill nobody can explain.</p><a href="#cases">Open a case</a></div></section>'
OPEN=[('Byron Avenue is closed until August 31, 2027','The city lists it as closed for light-rail work between Compton and Richardson, and tells drivers to avoid the area.','Live nearby? Tell us what the detour does to your day.','#traffic','See the closure'),
('More than 6,000 flooded basements','The city counted them for council in July and promised a review of the storm.','Did help reach you? What did it cover, and what did it leave out?','#flood','Read the story'),
('Which federal offices are short of desks?','Staff are due in four days a week. We have found no public list of the buildings without room.','Work in one of them? Tell us which, and what you were told.','#desks','Read the story')]
STEPS=[('You tell us','One problem, in your own words. A street name helps.'),('We check the records','City data, council minutes, 311 numbers, the budget. Is it only you, or the whole ward?'),('We ask who is responsible','In writing, by name. Their answer is printed in full, and so is their silence.'),('The case stays open','Until it is fixed, or someone explains why it will not be.')]
CASES=f'''<main class="view story cases" id="v-cases" hidden>
<div class="field" style="background:#0B2A3B;color:#FFF6E9">{bar}<h1>Tell us what’s broken</h1><p>Send us the problem. We check the records, ask who is responsible, and keep the case open until there is an answer.</p></div>
<section class="steps"><h2>How a case works</h2><ol>{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a,b in STEPS)}</ol></section>
<section class="file"><div><h2>Open a case</h2>
<form id="case-form" novalidate>
<label for="case-topic">What is it about?</label><select id="case-topic"><option>Roads and traffic</option><option>Buses and trains</option><option>Housing and rent</option><option>Health care</option><option>City services</option><option>Work and pay</option><option>Something else</option></select>
<label for="case-where">Where? A street or neighbourhood</label><input id="case-where" type="text" autocomplete="off">
<label for="case-what">What happened?</label><textarea id="case-what" rows="6"></textarea>
<button type="submit" class="send">Save my case</button>
<p id="case-note" role="status"></p>
</form></div>
<div class="fine"><h3>Before you write</h3><p>This is a sample site. Your case is saved on this device only and reaches no newsroom yet.</p><p>Leave out health card numbers, passwords and other people’s private details.</p><p>The rule for the live paper: nothing runs with your name unless you say yes.</p></div></section>
<section class="mine" id="my-wrap" hidden><h2>Your cases on this device</h2><ul id="my-cases"></ul></section>
<section class="opencases"><h2>Cases we have opened ourselves</h2><p class="hint">Started by the Ledger from public records. No reader has filed these.</p><div>{"".join(f'<article><h3>{a}</h3><p>{b}</p><p><b>What we are asking:</b> {c}</p><a href="{u}">{l}</a></article>' for a,b,c,u,l in OPEN)}</div></section>
</main>'''

SHOPSRC=[('City of Ottawa: live road events','https://traffic.ottawa.ca/en/opendata'),('City of Ottawa: Business and Tenant Support Strategy','https://pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=297751'),('Ottawa Coalition of BIAs: what businesses are asking for','https://ocobia.org/municipal-election-hub/'),('Ontario: Municipal Act, section 106','https://www.ontario.ca/laws/statute/01m25')]
SHOPS=f'''<main class="view story" id="v-shops" hidden><div class="field" style="background:#FFBA2C;color:#130B08">{bar}<h1>The road closes for nine months. Who helps the shops?</h1><p>We counted every work zone on the city’s map. Half are scheduled to outlast six months. The one written plan for businesses that we found covers a single district.</p></div>
<article class="read">
<p>Start with the count. At noon on December 26, the city’s own road feed listed 19 construction zones, not counting provincial highway work.</p>
<p>Nine of those listings were scheduled to last longer than six months. Four had no end date at all.</p>
<h2>How long each one lasts</h2>
<p class="meta" id="zones-sum"></p>
<div class="zones" id="zones"></div>
<p class="meta" id="zones-when"></p><p class="meta">Red is time already served. Pale is still to come.</p>
<p>The longest is Byron Avenue in the west end. Three stretches closed in the second week of December for light-rail work and are listed as shut until the end of next August.</p>
<p>Richmond Road, with its shops, runs beside it. We have not yet spoken to the people who own them.</p>
<h2>What the city has on paper</h2>
<p>There is a plan. A Business and Tenant Support Strategy went to council on March 11. It promises each directly affected business a tailored transition plan, with help before, during and after construction.</p>
<p>It was written for the ByWard Market, where the city is rebuilding its own buildings and a plaza. Money for businesses is offered only “where feasible and authorized.”</p>
<p>That caution has a reason. Ontario’s Municipal Act generally stops a city from handing money to a private business. The city’s business districts want the help written into construction contracts instead: signs, guaranteed access for people on foot, and a support fund during major work.</p>
<h2>What we do not know yet</h2>
<p>We have not found a similar plan for Richmond Road or for any other street on the list. We do not know how many shops beside these work zones have closed. We have asked no one at city hall yet; that is the next step.</p>
<p>If your business sits behind a closed road, <a href="#cases">open a case</a>. Tell us what you were promised and what arrived.</p>
</article>{srcs(SHOPSRC)}<a class="next" href="#buspass">Next: a bus pass for $95</a></main>'''
html=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The Capital Ledger</title>
<meta name="claude:search" content="Working sample of a local newspaper website for Ottawa, with a live traffic map, road cameras and a spoken traffic, weather and news bulletin like a traffic radio station. Full-screen 3D illustrated covers lead to local stories, and marked facts open to show their source.">
<meta name="description" content="Ottawa, seen from above. A design sample for a local newspaper.">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:opsz,wght@8..60,700&family=Newsreader:opsz,wght@6..72,400..700&family=Schibsted+Grotesk:wght@400..800&display=swap">
<link rel="stylesheet" href="style.css">
</head>
<body>

<main class="view" id="v-front">
@@PAGE1@@
<section class="hero">
<img src="images/desks.jpg" width="1500" height="2000" alt="Seen from above: ninety cream desks in rows on a red floor, and ten black chairs drifting with no desk">
<div class="lead"><h2><a href="#desks">Half the offices.<br>Four days<br>a week.</a></h2></div>
</section>
@@FRONT@@
</main>

<main class="view s-desks" id="v-desks" hidden>
<div class="top">{bar}<h1>Please take<span><span>a </span><span>seat</span></span></h1>
<p class="deck">The federal government planned to give up half its office space. Then it called its staff back four days a week.</p>
<p class="meta">Sample story<br>December 26, 2026<br>Two-minute read, three public sources</p>
<img class="chair" src="images/chair.png" width="606" height="905" alt="A black office chair seen from behind, with no desk"></div>
<div class="text"><div class="col l">{sh('l')}{ps(P1)}</div><div class="col r">{sh('r')}{ps(P2)}</div></div>
<section class="proof"><div class="wrap"><h2>Tap a marked fact to see where it comes from</h2>
<div class="say">Federal staff are due on site {fact('four days a week','In force since July 6, 2026.','the Government of Canada',src[0][1])}. The office plan was written for {fact('two to three','The average the Office Portfolio Reduction Plan assumed.','the procurement department',src[1][1])}. That plan was to cut the space {fact('by half','Fifty per cent over ten years, from Budget 2024. The department now says the target will be adjusted.','the procurement department',src[1][1])}.</div><p id="answer" aria-live="polite">Nothing picked yet. Each marked fact opens its source here.</p></div></section>
{srcs(src)}
<a class="next" href="#canal">Next: the canal used to be open by now</a>
</main>

@@CANAL@@

@@CITY@@@@HISTORY@@@@GUIDE@@{TRAFFIC}
{CASES}
{SHOPS}
{PAGES}
<div class="player" role="region" aria-label="Ledger Radio" hidden><b>Ledger Radio</b><p></p>{LISTEN}</div>
<footer>{M.FOOT}<div class="wrap"><b>The Capital Ledger</b><p>Design sample. The stories were drafted with AI from public reports and no editor has reviewed them. The photographs are real. They were shared under free licences, and each carries its photographer’s name.</p><div class="aip"><h2 id="ai-pictures">How we use AI pictures</h2><p>We use AI pictures where another paper would buy a stock photo: a tap, a bus seat, a snowplow. Each one says so underneath. We never use AI to make a picture of a real person, or to show a real event as if we had been there. There are no AI pictures on our Health and Help pages, or with our stories about rent and unemployment. Anyone you see in a drawing is invented. Scenes that count something, such as rows of mugs or crates, are built in 3D software.</p></div>@@PHOTOS@@</div></footer>

<script src="bulletin.js"></script>
<script src="snapshot.js"></script>
<script src="saved.js"></script>
<script src="radio/saved.js"></script>
<script src="cases.js"></script>
<script src="zones.js"></script>
<script src="almanac.js"></script>
<script src="archive.js"></script>
<script src="tenders.js"></script>
<script src="week.js"></script>
<script type="module" src="hot.js"></script>
<script src="wire-rules.js"></script>
<script src="day/saved.js"></script>
<script src="day.js"></script>
<script src="now.js"></script>
<script src="wire.js"></script>
<script src="roads3d.js"></script>
<script src="live.js"></script>
<script>
{{
const views={{front:'The Capital Ledger',desks:'Half the offices, four days a week',canal:'The canal used to be open by now',flood:'Below the stairs',city:'The city',history:'History',guide:'Guide',traffic:'Live traffic',cases:'Open a case',shops:'Who helps the shops?',tenders:'Wanted: one two-horse carriage',bigstore:'Is the big store eating the small one?'{VIEWS}{''.join(f',{k}:{v!r}' for k,v in {**M.VIEWS,'politics':'Politics','money':'Money',**Q.VIEWS}.items())}}};
const show=first=>{{
  const at=location.hash.slice(1), id=at==='today'?'city':at, v=Object.hasOwn(views,id)?id:'front';
  for(const k in views)document.getElementById('v-'+k).hidden=k!==v;
  const sec={__import__('json').dumps([k for k,_ in M.NAV])}.includes(v)?v:v==='front'?'':({__import__('json').dumps(M.SEC)})[v]||'city';
  document.querySelectorAll('.bar nav a').forEach(a=>a.getAttribute('href')==='#'+sec?a.setAttribute('aria-current',v===sec?'page':'true'):a.removeAttribute('aria-current'));
  document.querySelectorAll('.view:not([hidden]) .bar nav').forEach(n=>{{const a=n.querySelector('[aria-current]');n.scrollLeft=a?Math.max(0,a.offsetLeft-n.offsetLeft-90):0}});
  document.title=v==='front'?views.front:views[v]+' | The Capital Ledger';
  if(first!==true)scrollTo(0,0);
}};
addEventListener('hashchange',show); show(true);
const answer=document.getElementById('answer'), facts=document.querySelectorAll('.say button');
for(const b of facts)b.addEventListener('click',()=>{{
  for(const o of facts)o.setAttribute('aria-expanded',o===b);
  const a=document.createElement('a'); a.href=b.dataset.u; a.textContent='Read it at '+b.dataset.s;
  answer.replaceChildren(b.dataset.d+' ',a);
}});
}}
</script>
</body>
</html>
'''

import re as _re
def V(name,w,h,label):
    a=f'aria-label="{label}"' if label else 'aria-hidden="true"'
    return f'<video class="cover" autoplay muted loop playsinline preload="metadata" poster="video/{name}.jpg" width="{w}" height="{h}" {a}><source src="video/{name}.mp4" type="video/mp4"></video>'
def covers(h):
    h,n1=_re.subn(r'(<section class="hero">.*?)<img src="images/desks.jpg"[^>]*alt="([^"]*)">',lambda m:m.group(1)+V('desks',1440,1920,m.group(2)),h,count=1,flags=_re.S)
    h,n4=_re.subn(r'<img src="images/road.jpg"[^>]*alt="([^"]*)">',lambda m:V('road',1920,1200,m.group(1)),h)
    assert (n1,n4)==(1,0),(n1,n4)
    watch='<section class="watch"><div><h2>Ottawa, seen from above</h2><p>Our first film. Thirty-two seconds of animation, with the words on screen.</p></div><video controls playsinline preload="none" poster="video/film.jpg" width="720" height="1280" aria-label="Film: four views of Ottawa from above, ending on the name of the paper"><source src="video/film.mp4" type="video/mp4"></video></section>\n'
    SRC='<section class="wire"><div class="wrap"><div class="lead" id="brief"><figure><img src="tiles/weather.jpg" alt="A red umbrella left open on the ground, seen from above." width="760" height="760"></figure><h2>First the rain, then the ice</h2><p>On Christmas Eve, Environment Canada called for the rain to stop and the temperature to fall to minus 2 overnight. Three days earlier the city had told residents to expect more freezing rain and more freeze-and-thaw swings this winter. Its advice, in our words:</p><ul><li><b>Find your catch basin.</b> If it is safe, clear the snow and ice off the storm drain on your street so the next thaw has somewhere to go.</li><li><b>Test the sump pump.</b> Qualified owners can get city money toward a pump or a backwater valve through the Residential Protective Plumbing program.</li><li><b>Mind the pipes.</b> Keep rooms with water pipes above 8°C. If you suspect a frozen service pipe, call 3-1-1.</li><li><b>Knock next door.</b> Check on a neighbour who has trouble getting around on ice.</li></ul><p class="hint">Written by the Ledger from <a href="https://ottawa.ca/en/city-hall/city-news/newsroom/expect-unexpected-eight-ways-prepare-extreme-winter-weather">the city’s December 21 notice</a> and the federal forecast as read at 7:12 p.m., December 24. Sample; no editor has reviewed it.</p></div><div class="feed"><h3>Straight from the source</h3><p class="wnote">Official notices as they land, sorted onto a desk and given that desk’s picture by rule. The titles are the source’s own words; nobody here has rewritten them. <span id="wire-note"></span></p><h4 class="wsub" id="wire-now-head">Right now</h4><div class="wgrid now" id="wire-now"></div><h4 class="wsub">From city hall and the National Capital Commission</h4><div class="wgrid" id="wire-city"></div></div></div></section>\n'
    import sections as S, front as F
    import page1 as P1_
    for a,b in (('@@PAGE1@@',P1_.page(M,F.NOW)),('@@FRONT@@',F.front(M,V,_re.sub(r'<img src="images/road.jpg"[^>]*alt="([^"]*)">',lambda m:V('road',1920,1200,m.group(1)),TRAFFIC_BAND),CASEBAND)),('@@CANAL@@',F.canal(bar,srcs)+F.flood(bar,srcs,rows)),('@@CITY@@',N.city(bar,M,SRC,HOLIDAY)),('@@HISTORY@@',N.history(bar)),('@@GUIDE@@',N.guide(bar)+S.tenders(bar)+S.big(bar)+''.join(f(bar) for f in (M.golf,M.crates,M.budget))+N.pages(bar)+N.business(bar,'','')+Q.pages(bar,srcs))):
        assert h.count(a)==1,a; h=h.replace(a,b)
    js="""<script>
{
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,vids=[...document.querySelectorAll('video.cover')];
const set=v=>{(!calm&&v._in&&!v.closest('.view').hidden)?v.play().catch(()=>{}):v.pause()};
if(calm)vids.forEach(v=>v.removeAttribute('autoplay'));
const io=new IntersectionObserver(es=>es.forEach(e=>{e.target._in=e.isIntersecting;set(e.target)}),{rootMargin:'200px'});
vids.forEach(v=>io.observe(v));addEventListener('hashchange',()=>setTimeout(()=>vids.forEach(set),60));
}"""+N.J+"""
</script>
</body>"""
    return h.replace('</body>',js,1)
html=covers(html)
html=html.replace('@@PHOTOS@@','<details class="pcs"><summary>Photo credits</summary><ul>'+''.join(f'<li>{N.by(k)}</li>' for k in dict.fromkeys(N.USED+['lrv']))+'<li>Album photographs: Edwin Lester Brittain, Canadian Museum of History, CC BY-SA 4.0, credited one by one on the <a href="#history">History page</a>.</li></ul><p>Resized for the page, otherwise unchanged.</p></details>')
_i=html.index('<section class="index">'); html=html[:_i]+'<section class="tdy-w"><div class="tdy" id="today-ph"></div></section>\n'+html[_i:]
import archive; archive.build('archive-paths.txt','archive-captions.txt','/home/claude/the-capital-ledger/archive.js')
# every cover says what it is, on the picture itself
ILL='<span class="ill">Illustration: The Capital Ledger</span>'; AI_P='<span class="ill">Illustration: The Capital Ledger, made with AI</span>'; AI_D='<span class="ill">Illustration: The Capital Ledger, made with AI</span>'
html,nv=_re.subn(r'(<video class="cover".*?</video>)',lambda m:m.group(1)+ILL,html,flags=_re.S)
html,ni=_re.subn(r'(<img (?:class="chair" )?src="(?:images/|tiles/)[^"]+"[^>]*>)',lambda m:m.group(1)+(AI_D if _re.search(r'skateway|/d-',m.group(1)) else AI_P if _re.search(r'/(moving|lunchroom|desk1857|till|mail|bus|tap|platform|tracks|lot|table)\.jpg|/o-',m.group(1)) else ILL),html)
print('labels:',nv,'videos,',ni,'pictures')
open('/home/claude/the-capital-ledger/index.html','w').write(html)
