# The rest of the paper: near you, what's on, sports, health, schools, business, help, and three stories
import datetime as D
def ext(u,t): return f'<a href="{u}">{t}</a>'
CT='https://www.ctvnews.ca/ottawa/article/'; NEWS='https://ottawa.ca/en/city-hall/city-news/newsroom/'; OTT='https://ottawatourism.ca/en/event-calendar/'
NOTE='Drafted with AI from the sources linked here; no editor has reviewed it.'
NAV=[('city','City'),('near','Near you'),('whatson','What’s on'),('sports','Sports'),('traffic','Traffic'),('health','Health'),('schools','Schools'),('business','Business'),('help','Help'),('guide','Guide'),('history','History'),('cases','Cases')]
BAR='<header class="bar"><a class="name" href="#front">The Capital Ledger</a><nav aria-label="Sections">'+''.join(f'<a href="#{k}">{t}</a>' for k,t in NAV)+'</nav></header>'
VIEWS=dict(near='Near you',whatson='What’s on',sports='Sports',health='Health',schools='Schools',business='Business',help='Help',golf='New holes for the golf course',crates='The food is free',budget='Tell the city what to keep')
# which section a story sits in
SEC=dict(shops='business',tenders='business',bigstore='business',golf='near',crates='help',train='near',coyotes='near',water='health',arena='sports')
FOOT='<nav class="fnav" aria-label="All sections">'+''.join(f'<a href="#{k}">{t}</a>' for k,t in NAV)+'</nav>'

WEEK='<section class="week" data-week><div class="wk-head"><h2>{h}</h2><label class="wk-free"><input type="checkbox"> Free only</label></div><div class="wk-days" role="group" aria-label="Pick a day"></div><div class="wk-day" aria-live="polite"></div><p class="hint wk-src"></p></section>'

BRIEFS=[('That city job may be a trap','Someone has been posing as the City of Ottawa on social media and job sites, advertising work that does not exist. Real openings are listed at ottawa.ca/jobs, and applying never costs money. If you gave them your details, the city says to call the police at 613-236-1222.','protect-yourself-job-posting-scams'),
('Ninety-one empty chairs','The city is looking for residents to fill 91 volunteer seats on 15 boards and committees. The library board needs five people, and its applications close Tuesday, December 29, at 4 p.m. The rest close January 25. You must be 18, live in Ottawa and not work for the city.','make-difference-your-city-join-board-or-committee'),
('Somewhere warm, all night','The Shepherds of Good Hope drop-in at 216 Murray Street now stays open around the clock. The Salvation Army chapel at 171 George Street takes in men waiting for a shelter bed, from 10 p.m. to 6 a.m. Extra overnight services run until March 31.','city-outlines-winter-services-response-people-experiencing-homelessness'),
('One Saturday, almost 70,000 pounds','That is how much food shoppers gave at Ottawa grocery stores on December 12, with $31,800 on top. Five food banks share it. The city says one household in five here has trouble affording food.','ottawas-generosity-shines-42nd-oc-transpo-loblaw-annual-holiday-food-drive'),
('Twenty-seven bus routes get new timetables','OC Transpo rewrote them to match how long the trips really take. The E1 shuttle from Blair comes back January 4: every 15 minutes in the morning, every 17 in the afternoon.','oc-transpo-winter-service-improvements-begin-sunday-december-20'),
('Tom Brown Arena loses its daytime ice','The rink is closed on weekdays from 6 a.m. to 4 p.m. for eight weeks, counting from December 14, while crews brace the steel columns. In May the whole building shuts for about seven months.','tom-brown-arena-rink-daytime-weekday-operations-will-close-eight-weeks')]
def briefs():
    return '<section class="briefs"><h2>In brief</h2><div>'+''.join(f'<article><h3>{h}</h3><p>{p}</p>{ext(NEWS+u,"City notice")}</article>' for h,p,u in BRIEFS)+f'</div><p class="hint">Rewritten by the Ledger from city notices published December 1 to 18. {NOTE}</p></section>'

# ---------- near you ----------
AREAS=[
('kanata','Kanata and Stittsville','#27946D','#130B08',[
 ('<a href="#golf">New holes for the golf course</a>','Test drilling, where about 1,500 homes are planned.'),
 ('<a href="#crates">The food is free. Moving it is not.</a>','A Stittsville warehouse needs $244,000 by December 31.'),
 ('Coyotes, explained online','The city and Coyote Watch Canada take questions on January 19 at 7 p.m. You have to register. '+ext('https://www.kanatanorth.ca/coyote-education-sessions/','Ward 4 office')),
 ('Budget night, date to come','Councillor Cathy Curry’s office plans an online session on the 2027 budget in the new year. '+ext('https://www.kanatanorth.ca/2027-city-of-ottawa-budget/','Ward 4 office')),
 ('A Snow White Christmas','At the Ron Maslin Playhouse from December 27. '+ext('https://kanatatheatre.ca/play/a-snow-white-christmas/','Kanata Theatre'))]),
('west','West end','#F6B81F','#130B08',[
 ('Byron Avenue stays shut until August 31, 2027','Light-rail work has closed it between Compton and Redwood. <a href="#traffic">On the map</a>'),
 ('<a href="#shops">The road closes for nine months. Who helps the shops?</a>','Richmond Road’s owners have been through this before.'),
 ('<a href="#flood">Everything we kept below the stairs</a>','Britannia took 167 millimetres of rain on Canada Day.'),
 ('Bayswater closes for two days','Between Gladstone and Young, December 29 and 30. <a href="#traffic">On the map</a>'),
 ('Tom Brown Arena has no weekday ice before 4 p.m.','Eight weeks, from December 14, while its columns are braced. '+ext(NEWS+BRIEFS[5][2],'City notice')),
 ('Kwanzaa on Byron','Music, dance and food at 1000 Byron Avenue on December 27. '+ext(OTT+'ottawa-kwanzaa-celebration','Ottawa Tourism'))]),
('core','Downtown and the Glebe','#EC432B','#FFF6E9',[
 ('<a href="#guide">At five on Thursday, the museums are free</a>','The next free evening is New Year’s Eve.'),
 ('The Christmas market goes out with fireworks','Lansdowne, December 31, 6 p.m. to 1 a.m. Free. '+ext('https://viaottawa.ca/new-years-eve-ottawa','Via Ottawa')),
 ('Albert Street is down a lane','Between Elgin and Metcalfe, until January 26. <a href="#traffic">On the map</a>'),
 ('<a href="#arena">The Sens say 2031, not 2035</a>','LeBreton Flats, and two different calendars.'),
 ('<a href="#canal">Could a chilled canal save skating?</a>','It takes about 30 centimetres of ice to open.')]),
('east','Orléans and the east','#0B2A3B','#FFF6E9',[
 ('<a href="#train">The train to Orléans is running. You can’t get on yet.</a>','Six items still need work.'),
 ('<a href="#coyotes">Coyotes on camera in Orléans</a>','Two were filmed near a home.'),
 ('The E1 shuttle returns January 4','Every 15 minutes from Blair, 6:30 to 9 a.m. '+ext(NEWS+BRIEFS[4][2],'City notice')),
 ('St. Laurent loses its bus lane at times','Southbound, on and off, until June 4. <a href="#traffic">On the map</a>')]),
('south','South end','#FFD9CE','#130B08',[
 ('Bank Street, two slow stretches','Lanes drop in and out between Leitrim and Blais, and again between Riverside and Collins. Both are listed until December 31. <a href="#traffic">On the map</a>'),
 ('Riverside at Uplands','The northbound right lane is closed, with no end date listed. <a href="#traffic">On the map</a>'),
 ('Homes closer to the 263','The route now runs all the way to Meynell Road. '+ext(NEWS+BRIEFS[4][2],'City notice'))])]
def near(bar):
    chips='<button type="button" data-a="" aria-pressed="true">Everywhere</button>'+''.join(f'<button type="button" data-a="{k}" aria-pressed="false">{n}</button>' for k,n,*_ in AREAS)
    out=''.join(f'<section class="area" data-area="{k}" style="background:{c};color:{i}"><h2>{n}</h2><ul>{"".join(f"<li><h3>{h}</h3><p>{p}</p></li>" for h,p in li)}</ul></section>' for k,n,c,i,li in AREAS)
    return f'''<main class="view near" id="v-near" hidden>
{bar}<div class="pagehead"><h1>Near you</h1><p>Pick your part of the city. We remember it on this device.</p></div>
<div class="chips" id="area-chips" role="group" aria-label="Pick an area">{chips}</div>
{out}
<p class="hint foot">Road closures read from the city’s feed on December 26. {NOTE}</p></main>'''

def golf(bar):
    ev=[('1981','The developer Campeau agrees with the old City of Kanata to keep 40 per cent of the area as open space.'),('2018','ClubLink, which owns the course, announces a plan for about 1,500 homes.'),('2021','A judge sides with the city in February. The appeal court sides with ClubLink in November.'),('2025','The city loses its last appeal in January. In September the Supreme Court declines to hear the case.'),('2026','On January 27 the Ontario Land Tribunal approves the zoning and the subdivision plan. The city has since asked the province to step in.')]
    return f'''<main class="view history" id="v-golf" hidden>
<section class="split green">{bar}<img src="images/golf.jpg" width="1400" height="1400" alt="Seen from above: a green with one hole, a flag and a ball, surrounded by dozens of freshly dug holes ringed with soil.">
<div><h1>New holes for the golf course. None of them for golf.</h1><p>Test drilling was due to start this month at Kanata Lakes, where about 1,500 homes are planned.</p><p class="dated">Saturday, December 26, 2026</p></div></section>
<article class="read">
<p>Minto, one of the builders, told the ward office that a drilling rig would arrive on December 9 and stay for about nine working days. It is there to sample the rock, the soil and the groundwater.</p>
<p>The holes are not limited to one corner. Neighbours were told to expect the rig anywhere on the property, sounding about as loud as an idling truck. No earth is to be moved at this stage.</p>
<h2>Forty-five years of argument</h2>
<ol class="tl">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in ev)}</ol>
<h2>What would go on 70 hectares</h2>
<div class="votes"><div><b>33</b><span>hectares of housing</span><i style="--v:.471"></i></div><div><b>23</b><span>hectares of parks, open space and stormwater ponds</span><i style="--v:.329"></i></div><div><b>14</b><span>hectares of roads</span><i style="--v:.2"></i></div></div>
<h2>What we do not know yet</h2>
<p>We have not confirmed that the drilling ended on schedule, and we have found no date for construction. We have not yet spoken to Minto, ClubLink or the people who live beside the fairways. If you are one of them, <a href="#cases">open a case</a>.</p>
<p class="hint">Sources: {ext('https://www.kanatanorth.ca/kanata-lakes-golf-course-lands-upcoming-borehole-drilling/','Councillor Cathy Curry’s office')}, {ext('https://engage.ottawa.ca/kanata-lakes-golf-course-proposed-redevelopment/news_feed/background-and-legal-context','City of Ottawa, legal background')}, {ext(CT+'ottawa-to-ask-ontario-government-to-stop-kanata-golf-course-development/','CTV News Ottawa')}, {ext('https://www.cbc.ca/1.7637029','CBC Ottawa')}. {NOTE}</p>
</article><a class="next" href="#near">More from your part of the city</a></main>'''

def crates(bar):
    return f'''<main class="view history" id="v-crates" hidden>
<section class="split yellow">{bar}<img src="images/crates.jpg" width="1400" height="1400" alt="Seen from above: one hundred full food crates in rows on a yellow floor, and one red crate with nothing in it.">
<div><h1>The food is free. Moving it costs $400,000.</h1><p>A Stittsville warehouse supplies 101 community groups. It says it will close its Ottawa operation if the money does not come by December 31.</p><p class="dated">Saturday, December 26, 2026</p></div></section>
<article class="read">
<p>Brussels sprouts, peppers, yogurt, onions. Lionhearts said 19 pallets of donated food, more than 12,000 pounds, would reach its Ottawa warehouse this week and go out again on Wednesday.</p>
<p>Nobody pays for the food. Somebody has to pay for the truck, the cooler, the rent and the staff. The charity set out to raise $400,000 for that.</p>
<h2>How far it got</h2>
<div class="votes"><div><b>$156,000</b><span>raised by December 22</span><i style="--v:.39"></i></div><div><b>$244,000</b><span>still missing</span><i style="--v:.61"></i></div></div>
<p>By its own count, Lionhearts gave out $7.7 million in food and goods here in 2025 and has already passed that this year. It says it has met with all three levels of government and has no funding commitment from any of them.</p>
<h2>If it closes</h2>
<p>The donated food would still exist in January. The question is who would sort it, chill it and drive it to the 101 groups, and at what price. We have not found a public plan for that.</p>
<p>The city says one Ottawa household in five has trouble affording food. The city’s new budget directions ask for 10 per cent more for food security, but council does not vote on the budget until February 24.</p>
<h2>What we still need</h2>
<p>These figures come from the charity itself. We have not checked them against its filings, and we have not yet asked the governments for their side.</p>
<p>If your group picks up food there, <a href="#cases">tell us what January looks like</a>.</p>
<p class="hint">Sources: {ext('https://www.lionhearts.ca/ottawafoodcrisis/','Lionhearts, December 22')}, {ext(NEWS+BRIEFS[3][2],'City of Ottawa')}. {NOTE} The Ledger has no tie to the charity and collects no donations.</p>
</article><a class="next" href="#help">Where to get help, and where to give it</a></main>'''

def budget(bar):
    table=[('A cheaper bus pass','$95 a month, down from $138.50, and no more than $10 in fares in a day.'),('Free patios','No more city fees for patios, parklets and café seating. That is about $500,000 a year.'),('More for food','Ten per cent more for food security.'),('A roof with help attached','650 supportive homes over five years.'),('Time to pay','Staff will look at letting more people put off property tax without interest: households hit by hard events, seniors who are downsizing, new and small businesses.'),('Free rides for the young','Transit at no cost for youth in summer, in the evening and on weekends.')]
    dates=[('Jan. 10','The questionnaire closes'),('Jan. 27','The draft budget is public'),('Feb. 21','Last day to ask questions online'),('Feb. 24','Council votes')]
    return f'''<main class="view story" id="v-budget" hidden><div class="field" style="background:#F6B81F;color:#130B08">{bar}<h1>Tell the city what to keep</h1><p>Staff aim to find $50 million to $75 million in savings. You have until January 10 to say where not to look.</p><p class="dated">Saturday, December 26, 2026</p></div>
<ol class="dates">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in dates)}</ol>
<article class="read">
<p>Council gave staff two instructions that pull against each other. Keep the tax increase between 2 and 2.5 per cent. And pay for some new things.</p>
<p>At 2.5 per cent, the average urban home pays about $115 more. A rural one pays about $93. Water, sewer and garbage fees come on top; staff put that total near $197 for the average urban home.</p>
<h2>What council wants to add</h2>
<ul class="adds">{''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a,b in table)}</ul>
<h2>What we have not found</h2>
<p>A list of where the savings would come from. The city’s notice names what to add, not what to drop. That makes this the useful moment to write: before the draft exists, not after.</p>
<p>Name one service you would protect and one you could live without. Add your street and your ward.</p>
<p>{ext('https://ottawa.ca/en/city-hall/budget-finance-and-corporate-planning/budget-2027/we-want-your-input-ottawas-budget','Answer the city’s questionnaire')}, write to {ext('mailto:Budget@ottawa.ca','Budget@ottawa.ca')}, or call 3-1-1.</p>
<p class="hint">Sources: {ext(NEWS+'council-approves-2027-budget-directions','City of Ottawa budget directions')}, December 9; {ext('https://www.kanatanorth.ca/2027-city-of-ottawa-budget/','budget dates, Ward 4 office')}; {ext(CT+'draft-2027-budget-directions-suggest-tax-increase-of-197-for-average-ottawa-home/','CTV News Ottawa')}. {NOTE}</p>
</article><a class="next" href="#buspass">Next: a bus pass for $95</a></main>'''

def whatson(bar):
    allw=[('Winter Wonders','Canada Science and Technology Museum','until January 3','https://ingenium.ca/'),('Magic of Lights','Wesley Clover Parks. Drive-through, 5:30 to 9 p.m., Friday and Saturday to 10','until January 2','https://viaottawa.ca/ottawa-events-december'),('Spotlight on Soccer','Canadian Museum of History','until January 3','https://www.historymuseum.ca/'),('Napoleon, in projections','Canadian Museum of History','until January 10','https://www.historymuseum.ca/'),('Rink of Dreams','City Hall. Free skating, 9 a.m. to 11 p.m., ice permitting','until April 4','https://otttimes.ca/christmas-whats-open/'),('The skating court at Lansdowne','Open, weather permitting. The Great Lawn and the sledding hill are closed','this winter','https://ottawa.ca/')]
    return f'''<main class="view whatson" id="v-whatson" hidden>
{bar}<div class="pagehead"><h1>What’s on</h1><p>Seven days at a time, with the weather, because in Ottawa that decides it.</p></div>
{WEEK.replace('{h}','Pick a day')}
<section class="allw"><h2>Any day this week</h2><ul>{''.join(f'<li><h3>{ext(u,n)}</h3><p>{p}</p><b>{t}</b></li>' for n,p,t,u in allw)}</ul>
<p class="hint">Listings gathered December 26 from {ext('https://ottawatourism.ca/en/event-calendar','Ottawa Tourism')}, {ext('https://viaottawa.ca/ottawa-events-december','Via Ottawa')}, {ext('https://otttimes.ca/christmas-whats-open/','OttTimes')} and the museums. Plans change: check before you leave. We take no money for a listing.</p></section>
</main>'''

ATL=[('Ottawa',51),('Florida',47),('Tampa Bay',45),('Montreal',44),('Buffalo',43),('Boston',39),('Detroit',33),('Toronto',30)]
GAMES={ '12-29':[('s','Senators','Dallas','7 p.m.')],'12-30':[('o','67’s','','')],'12-31':[('s','Senators','Pittsburgh','2 p.m.')],'01-03':[('o','67’s','','')],'01-14':[('s','Senators','Winnipeg','7 p.m.')],'01-15':[('o','67’s','','')],
'01-17':[('c','Charge','Boston','1 p.m.'),('o','67’s','','')],'01-19':[('c','Charge','Minnesota','7 p.m.')],'01-20':[('s','Senators','Toronto','7:30 p.m.')],'01-23':[('s','Senators','Columbus','3:30 p.m.'),('o','67’s','','')],'01-25':[('s','Senators','Carolina','7:30 p.m.')],'01-27':[('c','Charge','New York','7 p.m.')],'01-28':[('s','Senators','Boston','7 p.m.'),('o','67’s','','')],'01-30':[('s','Senators','','')],'01-31':[('o','67’s','','')]}
def sports(bar):
    bars=''.join(f'<li class="{"me" if n=="Ottawa" else "last" if n=="Toronto" else ""}"><span>{n}</span><i style="--v:{p/51:.3f}"></i><b>{p}</b></li>' for n,p in ATL)
    d=D.date(2026,12,28); cells=''
    for k in range(35):
        x=d+D.timedelta(k); g=GAMES.get(x.strftime('%m-%d'),[])
        cells+=f'<li class="{"g" if g else ""}" data-d="{x}"><span class="n">{x.strftime("%b. ") if x.day==1 or k==0 else ""}{x.day}</span><span class="wd">{x.strftime("%A, %B ")}{x.day}</span>'+''.join(f'<p class="{c}"><b>{t}</b>{" v. "+o if o else ""}{"<i>, </i><br>"+h if h else ""}</p>' for c,t,o,h in g)+'</li>'
    return f'''<main class="view sports" id="v-sports" hidden>
<div class="field2">{bar}<div class="sp"><div><h1>First at Christmas. Guess who’s last.</h1><p>The Senators lead the Atlantic Division with 51 points. The Maple Leafs are at the bottom, not just of the division but of the whole Eastern Conference.</p></div>
<ol class="table" aria-label="Atlantic Division, points">{bars}</ol></div></div>
<article class="read"><p>Ottawa has won 23 of its 38 games and lost ten in regulation. Only Carolina and New Jersey have more points in the East.</p>
<p>The last stop before the holiday was Düsseldorf, where the Senators split two games with Chicago: a 5–1 loss on December 18, a 5–2 win two days later.</p>
<p>They are on Long Island on Sunday, then home for Dallas on Tuesday and Pittsburgh on the afternoon of New Year’s Eve. Then they pack. Seven of the first nine games in January are away.</p>
<p>Toronto comes to Kanata on January 20.</p>
<p class="hint">Standings and scores read December 26. {ext('https://www.nhl.com/standings','NHL standings')}, {ext('https://www.nhl.com/senators/','Senators')}. {NOTE}</p></article>
<section class="cal"><h2>Every home game until February</h2><p>Three teams, two arenas. The Senators and the Charge play in Kanata, the 67’s at Lansdowne.</p>
<ul class="key"><li class="s">Senators</li><li class="c">Charge</li><li class="o">67’s</li></ul>
<div class="cal-h" aria-hidden="true"><span>Monday</span><span>Tuesday</span><span>Wednesday</span><span>Thursday</span><span>Friday</span><span>Saturday</span><span>Sunday</span></div><ol class="cal-g">{cells}</ol>
<p class="hint">Where a time or opponent is missing, we have not confirmed it. A 67’s ticket includes the bus ride there and back, says Ottawa Tourism. Sources: {ext('https://www.nhl.com/senators/','Senators')}, {ext('https://www.thepwhl.com/en/teams/ottawa-charge/schedule','PWHL')}, {ext(OTT+'ottawa-67s','Ottawa Tourism')}.</p></section>
<a class="next" href="#arena">The Sens say 2031, not 2035</a></main>'''

NUM=[('911','danger','Someone’s life is at risk, or there is a fire or a crime happening','Police, fire and ambulance.',''),
('811','sick','I feel ill and don’t know where to go','Health811. A nurse can talk it through at any hour, for free, and tell you where to go next.','https://health811.ontario.ca/'),
('988','dark','I’m thinking about suicide, or worried about someone who is','Call or text 988, day or night, anywhere in Canada. If someone is in immediate danger, call 911.','https://988.ca/'),
('211','short','I can’t cover food, rent or heat','A person who knows which local program can help, from food banks to warm places to sleep.','https://211easternontario.ca/'),
('311','city','The plow missed us, the garbage is still here, a pipe froze','The City of Ottawa’s own line.','https://ottawa.ca/en/3-1-1')]
def health(bar):
    return f'''<main class="view health" id="v-health" hidden>
<section class="numbers">{bar}<h1>Which number do you call?</h1><p class="ask">Tap what is happening.</p>
<div class="nq">{''.join(f'<button type="button" data-n="{n}" aria-pressed="{"true" if i==0 else "false"}">{q}</button>' for i,(n,k,q,a,u) in enumerate(NUM))}</div>
<div class="na" aria-live="polite">{''.join(f'<div data-n="{n}"{"" if i==0 else " hidden"}><a class="big" href="tel:{n}">{n}</a><p>{a} {ext(u,"More") if u else ""}</p></div>' for i,(n,k,q,a,u) in enumerate(NUM))}</div>
<p class="poison">Swallowed something it shouldn’t have? Ontario Poison Centre: <a href="tel:18002689017">1-800-268-9017</a></p></section>
<section class="flu"><div><h2>Flu is climbing</h2><p>Thirty people were newly admitted to hospital with flu in the latest week, and 135 since the season began, according to Ottawa Public Health figures reported on December 22.</p><p>CHEO, the children’s hospital, has fewer flu admissions than at this point last year. Since November 2 it has asked for masks in waiting areas and allows two caregivers per child.</p><p class="hint">{ext('https://www.ottawapublichealth.ca/statistics-and-reports/infectious-diseases-and-outbreaks/respiratory-and-enteric-surveillance-dashboard/','Ottawa Public Health dashboard')}, as reported by CTV News Ottawa; {ext('https://www.cheo.on.ca/','CHEO')}. {NOTE}</p></div>
<div class="d135" role="img" aria-label="One hundred and thirty-five dots, one for each person admitted this season. Thirty are red: the latest week.">{'<i></i>'*105}{'<i class="r"></i>'*30}<p>Each dot is one person admitted this season. Red is the latest week.</p></div></section>
<section class="hrow"><article><h2>No family doctor?</h2><p>Ontario keeps a list, called Health Care Connect. You sign up online or by calling 811, and a care connector looks for a doctor or nurse practitioner taking patients near you. Moving, or unhappy where you are? You can stay with your current doctor while you wait.</p>{ext('https://www.ontario.ca/page/health-care-connect-find-family-doctor-or-nurse-practitioner','Sign up with the province')}</article>
<article><h2>Somewhere warm</h2><p>Ottawa keeps extra overnight places open until March 31. Call 211 for the list, or open it here. Hours change, so phone ahead.</p>{ext('https://cneo-nceo.ca/wp-content/uploads/2026_outofthecold_en.pdf','Out of the Cold list, 2026–27')}</article>
<article><h2><a href="#water">The last of the fluoride</a></h2><p>The city ran short and paused. The water is still safe to drink.</p></article></section>
<p class="hint foot">General information, not medical advice.</p></main>'''

def schools(bar):
    dates=[('Jan. 4','Monday','Back to class','Both English boards'),('Jan. 29','Friday','No classes: staff day','Both English boards'),('Mar. 15–19','','March break','Public board'),('Apr. 16','Friday','No classes: staff day','Public board'),('June 4','Friday','No classes: staff day','Public board')]
    kid=[('2022','Year two, in September 2027','Children born in 2022 can already be in kindergarten. If yours is not, you can still register.'),('2023','Year one, in September 2027','The Catholic board is already registering. The public board opens in January; it had not posted the day when we looked on December 26.'),('2024','Year one, in September 2028','You have a year. Registration has usually opened the winter before.')]
    return f'''<main class="view schools" id="v-schools" hidden>
<div class="field3">{bar}<h1>Back on Monday, January 4</h1><p>And the next days you will need someone to watch the kids.</p>
<ol class="sd">{''.join(f'<li><b>{a}</b><span>{c}</span><em>{w}{", " if w else ""}{d}</em></li>' for a,w,c,d in dates)}</ol></div>
<section class="kid"><div><h2>What year was your child born?</h2><div class="kb" role="group" aria-label="Birth year">{''.join(f'<button type="button" data-k="{y}" aria-pressed="{"true" if y=="2023" else "false"}">{y}</button>' for y,_,_ in kid)}</div></div>
<div class="ka" aria-live="polite">{''.join(f'<div data-k="{y}"{"" if y=="2023" else " hidden"}><h3>{a}</h3><p>{b}</p></div>' for y,a,b in kid)}<p class="ks">{ext('https://www.ocdsb.ca/programs-learning/kindergarten/kindergarten-registration','Public board')} {ext('https://www.ocsb.ca/','Catholic board')}</p></div></section>
<section class="hrow"><article><h2>When the yellow bus stops, so does the 600</h2><p>If the school bus authorities cancel for weather, OC Transpo’s 600-series school trips are cancelled too. Regular routes keep running as well as they can.</p>{ext(NEWS+BRIEFS[4][2],'City notice, December 16')}</article>
<article><h2>Who runs the public board?</h2><p>Not the trustees, for now. The province put the Ottawa-Carleton District School Board under a supervisor, Robert Plamondon.</p>{ext('https://www.ocdsb.ca/news-events/news','Board news')}</article>
<article><h2>What are we missing?</h2><p>This page covers the two English boards. The French boards are next. Something wrong at your school? Leave out children’s names.</p><a href="#cases">Open a case</a></article></section>
<p class="hint foot">Dates from the {ext('https://www.ocdsb.ca/news-events/calendar','public')} and {ext('https://www.ocsb.ca/parents/calendar/','Catholic')} boards’ calendars. {NOTE}</p></main>'''

def business(bar):
    B=[('bigstore','b-lead lots','#413832','#FFF6E9','Is the big store eating the small one?','It looks that way from the parking lot. We checked the numbers.','<img src="images/lots.jpg" alt="Seen from above: a full car park beside an empty one." width="1400" height="1400">'),
       ('shops','','#FFB233','#130B08','The road closes for nine months. Who helps the shops?','Half the work zones on the city’s map outlast six months.',''),
       ('tenders','','#EC432B','#FFF6E9','Wanted: one two-horse carriage','The federal government is shopping in Ottawa. Search the list.','')]
    F=[('15%','less property tax','What qualifying small businesses already save against other commercial property. The business federation wants 25.','https://pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=307486','City tax policy report'),
       ('$0','for a patio','Council wants to drop city fees for patios, parklets and café seating. It gets decided with the budget on February 24.',NEWS+'council-approves-2027-budget-directions','City notice'),
       ('1','new rule book','The licensing by-law changes on January 1. One-day licences for food vendors at festivals, one yearly permit for venues that run all-night events, and higher maximum fines.',NEWS+'heads-changes-are-coming-business-licensing-2027','City notice')]
    return f'''<main class="view city" id="v-business" hidden>
{bar}<div class="pagehead"><h1>Business</h1><p>For the people who unlock the door in the morning.</p></div>
<section class="blocks">{''.join(f'<article class="block {k}" style="background:{c};color:{i}">{im}<div><h2><a href="#{v}">{h}</a></h2><p>{d}</p></div></article>' for v,k,c,i,h,d,im in B)}</section>
<section class="figs">{''.join(f'<article><b>{n}</b><h2>{h}</h2><p>{p}</p>{ext(u,s)}</article>' for n,h,p,u,s in F)}</section>
<section class="caseband"><div class="wrap"><h2>You run it. You know what changed.</h2><p>Rent, customers, staff, the road outside. Tell us, and we will ask who is responsible.</p><a href="#cases">Open a case</a></div></section></main>'''

def help_(bar):
    get=[('Food today','Dial 211. Its list of free holiday meals in Ottawa was updated December 23.','https://cneo-nceo.ca/wp-content/uploads/2026_holiday_meal_EN.pdf','Free holiday meals'),
         ('A warm place tonight','216 Murray Street is open around the clock. 211 has the others.','https://cneo-nceo.ca/wp-content/uploads/2026_outofthecold_en.pdf','Out of the Cold list'),
         ('Snow in the driveway','Snow Go matches people over 60, or with a disability, with someone who shovels. You pay them. A subsidy covers up to half, to $250, for single people earning under $51,500 or households under $62,000. This winter’s deadline was November 27, but call your local agency before you give up.','https://ottawa.ca/snowgo','Snow Go'),
         ('A lift to an appointment','Para Transpo carries people who cannot use regular transit. Council wants to lower its fares in 2027.',NEWS+'council-approves-2027-budget-directions','City notice')]
    give=[('An hour','Volunteer Ottawa lists open positions and lets you search them.','https://volunteerottawa.ca/','Find a position'),
          ('A shovel','Do a neighbour’s walk. If someone does yours, you can nominate them as a Snow Angel.','https://ottawa.ca/snowangel','Snow Angels'),
          ('A seat at the table','Ninety-one volunteer seats on city boards. The library board’s five close Tuesday, December 29, at 4 p.m.',NEWS+BRIEFS[1][2],'City notice'),
          ('Food','Five food banks shared what shoppers gave on December 12. They need it in January too.','https://www.ottawafoodbank.ca/','Ottawa Food Bank')]
    side=lambda l:''.join(f'<li><h3>{h}</h3><p>{p}</p>{ext(u,s)}</li>' for h,p,u,s in l)
    return f'''<main class="view helpv" id="v-help" hidden>
<a class="crband" href="#crates"><img src="images/crates.jpg" width="1400" height="1400" alt=""><div><h2>The food is free. Moving it costs $400,000.</h2><p>A warehouse that supplies 101 Ottawa groups has until December 31.</p></div></a>
{bar}
<div class="hands"><section class="get"><h1>Get a hand</h1><ul>{side(get)}</ul></section><section class="give"><h1>Give a hand</h1><ul>{side(give)}</ul></section></div>
<p class="hint foot">Read from the agencies’ own pages on December 26. Hours change, so phone ahead. We take no money for a listing.</p></main>'''

IDX=[('Near you','near',[('golf','New holes for the golf course'),('train','The train to Orléans is running'),('coyotes','Coyotes on camera')]),
('City hall','city',[('budget','Tell the city what to keep'),('buspass','A bus pass for $95'),('flood','Below the stairs')]),
('Business','business',[('bigstore','Is the big store eating the small one?'),('shops','Who helps the shops?'),('tenders','Wanted: one two-horse carriage')]),
('Sports','sports',[('sports','First at Christmas. Guess who’s last.'),('arena','The Sens say 2031, not 2035'),('canal','Could a chilled canal save skating?')]),
('Health','health',[('health','Which number do you call?'),('water','The last of the fluoride'),('health','Flu is climbing')]),
('Schools','schools',[('schools','Back on Monday, January 4'),('schools','Born in 2023? Kindergarten starts now')]),
('Help','help',[('crates','The food is free. Moving it is not.'),('help','Snow, food, and a warm place tonight'),('help','Got an hour? Give it')]),
('Guide and history','guide',[('guide','At five on Thursday, the museums are free'),('guide','Shawarma, by order of council'),('history','One letter settled it')])]
FRONT_WEEK=WEEK.replace('{h}','<a href="#whatson">Seven days in Ottawa</a>')
FRONT_PAIR='''<section class="pair sq"><a class="p-golf" href="#golf"><img src="images/golf.jpg" width="1400" height="1400" alt="Seen from above: a green with one flag and dozens of freshly dug holes." loading="lazy"><div><h2>New holes for the golf course</h2><p>None of them for golf. About 1,500 homes are planned at Kanata Lakes.</p></div></a>
<a class="p-crates" href="#crates"><img src="images/crates.jpg" width="1400" height="1400" alt="Seen from above: rows of full food crates, and one red crate that is empty." loading="lazy"><div><h2>The food is free. Moving it costs $400,000.</h2><p>101 groups count on one warehouse. It has until December 31.</p></div></a></section>'''
INDEX='<section class="index"><h2>The rest of the paper</h2><div>'+''.join(f'<article><h3><a href="#{k}">{n}</a></h3><ul>{"".join(f"<li><a href=#{a}>{t}</a></li>" for a,t in l)}</ul></article>' for n,k,l in IDX)+'</div></section>'
def pages(bar): return '\n'.join(f(bar) for f in (near,golf,crates,budget,whatson,sports,health,schools,business,help_))

CSS='''/* the rest of the paper */
.bar nav{gap:4px 22px;scrollbar-width:none}.bar nav::-webkit-scrollbar{display:none}
.bar nav a{white-space:nowrap}
.fnav{display:flex;flex-wrap:wrap;gap:6px 26px;margin-bottom:52px;font:600 18px/1.4 "Schibsted Grotesk",Arial,sans-serif}.fnav a{text-decoration:none;padding:6px 0}.fnav a:hover{text-decoration:underline;text-underline-offset:5px}
.hint.foot{padding:26px max(20px,3.9vw) 40px;margin:0;max-width:none}
/* week */
.week{background:#fff;padding:64px 0 48px}.wk-head{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px 32px;padding:0 max(20px,3.9vw) 26px}
.week h2{font-size:clamp(38px,5.2vw,80px);line-height:.98;letter-spacing:-.025em}.week h2 a{text-decoration:none}.week h2 a:hover{text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:7px}
.wk-free{font:600 17px/1.3 "Schibsted Grotesk",Arial,sans-serif;display:flex;align-items:center;gap:10px;min-height:44px;cursor:pointer}.wk-free input{width:22px;height:22px;accent-color:var(--red)}
.wk-days{display:grid;grid-template-columns:repeat(7,minmax(0,1fr))}
.wk-days button{border:0;border-radius:0;text-align:left;color:var(--ink);padding:20px 10px 20px max(12px,1.2vw);min-height:15.5vw;cursor:pointer;display:flex;flex-direction:column;font:500 15px/1.32 "Schibsted Grotesk",Arial,sans-serif;position:relative}
.wk-days button:nth-child(1){background:#F6B81F}.wk-days button:nth-child(2){background:#FFD9CE}.wk-days button:nth-child(3){background:#DDE9EE}.wk-days button:nth-child(4){background:#BFD6DF}.wk-days button:nth-child(5){background:#7FC3A4}.wk-days button:nth-child(6){background:#FF8E77}.wk-days button:nth-child(7){background:#FFE4A8}
.wk-days b{font:400 clamp(44px,6.6vw,104px)/.86 Gloock,Georgia,serif;letter-spacing:-.04em;margin:6px 0 auto}.wk-days .d{font-weight:700;font-size:16px}.wk-days .t{font-weight:700;font-size:20px;margin-top:14px}
.wk-days button[aria-pressed=true]{background:var(--ink);color:var(--cream)}.wk-days button:focus-visible{outline:4px solid var(--red);outline-offset:-4px}
.wk-day{background:var(--ink);color:var(--cream);padding:40px max(20px,3.9vw) 48px;display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,2fr);gap:28px 56px}
.wk-day h3{font-size:clamp(30px,3vw,46px);line-height:1.02}.wk-day .sky{margin-top:12px;font-size:19px}
.wk-day ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:26px 40px}
.wk-day li{display:grid;grid-template-rows:auto auto 1fr;gap:4px}.wk-day li small{font:600 15px/1.35 "Schibsted Grotesk",Arial,sans-serif;color:#F6B81F}.wk-day li a{font:400 25px/1.1 Gloock,Georgia,serif;text-decoration-thickness:1px;text-underline-offset:4px}.wk-day li span{font-size:17px;line-height:1.36}
.wk-src{padding:0 max(20px,3.9vw)}
/* index */
.index{background:#7A1F10;color:var(--cream);padding:72px max(20px,3.9vw) 80px}.index>h2{font-size:clamp(38px,5.2vw,80px);line-height:.98;letter-spacing:-.025em;margin-bottom:44px}
.index>div{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:48px 40px}.index h3{font-size:31px;line-height:1.05;margin-bottom:14px}.index h3 a{text-decoration:none;color:#FFC43D}.index ul{list-style:none;margin:0;padding:0;display:grid;gap:12px;font-size:20px;line-height:1.25}.index li a{text-decoration:none}.index a:hover{text-decoration:underline;text-underline-offset:4px}
/* square pair */
.pair.sq a{aspect-ratio:auto;display:flex;flex-direction:column;min-height:62vw}.pair.sq a>div{position:relative;left:auto;top:auto;right:auto;padding:34px max(20px,3.9vw) 0;z-index:1;color:inherit}.pair.sq img{top:auto;height:auto;bottom:0;-webkit-mask-image:linear-gradient(transparent,#000 8%);mask-image:linear-gradient(transparent,#000 8%)}
.pair.sq h2{font-size:clamp(34px,3.7vw,60px);line-height:1;letter-spacing:-.022em}.pair.sq p{margin-top:12px;font-size:clamp(17px,1.4vw,22px);max-width:26em;font-weight:500}
.p-golf,.split.green{background:#358E61;color:var(--ink)}.p-crates,.split.yellow{background:#FFBB2E;color:var(--ink)}
/* briefs */
.briefs{padding:72px max(20px,3.9vw) 64px}.briefs h2{font-size:clamp(38px,5.2vw,80px);line-height:1;letter-spacing:-.025em;margin-bottom:34px}
.briefs>div{columns:3 300px;column-gap:48px}.briefs article{break-inside:avoid;padding-bottom:34px}.briefs h3{font-size:28px;line-height:1.08;margin-bottom:8px}.briefs p{font-size:18px;line-height:1.45}.briefs article a{font:700 15px/1.6 "Schibsted Grotesk",Arial,sans-serif}
/* near you */
.chips{display:flex;flex-wrap:wrap;gap:10px;padding:0 max(20px,3.9vw) 36px}.chips button,.kb button{min-height:50px;padding:0 20px;border:2px solid var(--ink);border-radius:25px;background:none;color:var(--ink);font:600 17px/1 "Schibsted Grotesk",Arial,sans-serif;cursor:pointer}.chips button[aria-pressed=true]{background:var(--ink);color:var(--cream)}
.area{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:28px 56px;padding:56px max(20px,3.9vw) 60px}.area[hidden]{display:none}.area>h2{font-size:clamp(44px,5.4vw,88px);line-height:.93;letter-spacing:-.03em}
.area ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:34px 44px}.area li:first-child{grid-column:1/-1}.area h3{font-size:27px;line-height:1.08}.area li:first-child h3{font-size:clamp(34px,3.6vw,56px);line-height:1}.area h3 a{text-decoration-thickness:1px;text-underline-offset:5px}.area p{margin-top:7px;font-size:19px;line-height:1.4}
/* story parts */
.tl{list-style:none;margin:0 0 20px;padding:0}.tl li{display:grid;grid-template-columns:104px 1fr;gap:18px;padding:14px 0;border-top:1px solid #D9CFC6}.tl b{font:400 34px/1 Gloock,Georgia,serif;color:#B3260F}
.dates{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,1fr);background:var(--ink);color:var(--cream)}.dates li{padding:34px max(20px,2.4vw) 38px}.dates li:first-child{background:var(--red);color:var(--cream);padding-left:max(20px,3.9vw)}.dates b{display:block;font:400 clamp(34px,4.6vw,74px)/1 Gloock,Georgia,serif;letter-spacing:-.025em}.dates span{display:block;margin-top:10px;font:600 17px/1.35 "Schibsted Grotesk",Arial,sans-serif}
.adds{list-style:none;margin:0 0 30px;padding:0;display:grid;gap:18px}.adds b{display:block;font:400 27px/1.1 Gloock,Georgia,serif}
/* what's on */
.whatson .week{padding-top:0}.whatson .week h2{font-size:clamp(28px,2.6vw,40px)}
.allw{background:var(--green);color:var(--ink);padding:64px max(20px,3.9vw) 60px}.allw h2{font-size:clamp(38px,5.2vw,80px);line-height:1;letter-spacing:-.025em}.allw ul{list-style:none;margin:36px 0 26px;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:38px 44px}.allw h3{font-size:30px;line-height:1.06}.allw h3 a{text-decoration-thickness:1px;text-underline-offset:5px}.allw li p{margin:8px 0;font-size:19px;line-height:1.4}.allw li b{font:700 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
/* sports */
.field2{background:#B3260F;color:var(--cream);padding-bottom:64px}.sp{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);gap:40px 64px;padding:56px max(20px,3.9vw) 0;align-items:end}.sp h1{font-size:clamp(50px,7.6vw,124px);line-height:.92;letter-spacing:-.032em}.sp p{margin-top:24px;font-size:clamp(19px,1.7vw,26px);line-height:1.36;max-width:26em;font-weight:500}
.table{list-style:none;margin:0;padding:0;display:grid;gap:7px;font:600 18px/1 "Schibsted Grotesk",Arial,sans-serif}.table li{display:grid;grid-template-columns:96px 1fr 40px;gap:12px;align-items:center;min-height:42px}.table i{height:42px;width:calc(100%*var(--v));background:#D9705C}.table b{font:400 32px/1 Gloock,Georgia,serif;text-align:right}.table .me i{background:var(--cream)}.table .last i{background:#5B8FA8}
.cal{background:var(--ice);padding:64px max(20px,3.9vw) 64px}.cal h2{font-size:clamp(38px,5.2vw,80px);line-height:1;letter-spacing:-.025em}.cal>p{margin-top:14px;max-width:34em}
.key{list-style:none;display:flex;flex-wrap:wrap;gap:10px;margin:22px 0;padding:0;font:700 16px/1 "Schibsted Grotesk",Arial,sans-serif}.key li{padding:10px 14px}
.key .s,.cal-g .s{background:var(--red);color:var(--ink)}.key .c,.cal-g .c{background:#F6B81F;color:var(--ink)}.key .o,.cal-g .o{background:var(--ink);color:var(--cream)}
.cal-h,.cal-g{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}.cal-h{font:600 15px/1 "Schibsted Grotesk",Arial,sans-serif;margin-bottom:10px}.cal-g{list-style:none;margin:0;padding:0}
.cal-g li{background:#F2F7F9;min-height:118px;padding:9px;font:500 15px/1.28 "Schibsted Grotesk",Arial,sans-serif;display:flex;flex-direction:column;gap:6px}.cal-g .n{font:400 25px/1 Gloock,Georgia,serif}.cal-g .wd,.cal-g i{display:none}.cal-g p{padding:8px;margin:0}.cal-g li.past{opacity:.45}
/* health */
.numbers{background:var(--deep);color:var(--cream);padding-bottom:44px}.numbers h1{font-size:clamp(50px,8.2vw,134px);line-height:.93;letter-spacing:-.03em;padding:52px max(20px,3.9vw) 0}.ask{padding:20px max(20px,3.9vw) 14px;font-size:22px}
.numbers{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.1fr);column-gap:56px}.numbers>.bar,.numbers>h1,.numbers>.ask,.numbers>.poison{grid-column:1/-1}
.nq{display:grid;gap:10px;padding-left:max(20px,3.9vw);align-content:start}.nq button{text-align:left;min-height:62px;padding:12px 20px;border:2px solid #4E6F80;border-radius:10px;background:none;color:var(--cream);font:500 19px/1.3 Newsreader,Georgia,serif;cursor:pointer}.nq button[aria-pressed=true]{background:var(--cream);color:var(--deep);border-color:var(--cream)}.nq button:focus-visible,.chips button:focus-visible,.kb button:focus-visible{outline:3px solid var(--red);outline-offset:3px}
.na{padding-right:max(20px,3.9vw)}.na .big{display:block;font:400 clamp(150px,25vw,400px)/.78 Gloock,Georgia,serif;letter-spacing:-.05em;color:#F6B81F;text-decoration:none;font-variant-numeric:lining-nums}.na p{margin-top:34px;font-size:23px;line-height:1.4;max-width:26em}
.poison{padding:36px max(20px,3.9vw) 0;font:600 17px/1.5 "Schibsted Grotesk",Arial,sans-serif}
.flu{display:grid;grid-template-columns:1fr 1fr;gap:40px 64px;padding:64px max(20px,3.9vw);background:var(--blush);align-items:center}.flu h2{font-size:clamp(38px,5.2vw,80px);line-height:1;letter-spacing:-.025em}.flu p{margin-top:16px;max-width:32em}
.d135{display:flex;flex-wrap:wrap;gap:1.1%}.d135 i{width:5.6%;aspect-ratio:1;border-radius:50%;background:var(--deep);margin-bottom:1.1%}.d135 i.r{background:var(--red)}.d135 p{width:100%;font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.hrow{display:grid;grid-template-columns:repeat(3,1fr);gap:40px 48px;padding:64px max(20px,3.9vw) 44px}.hrow h2{font-size:33px;line-height:1.05;margin-bottom:12px}.hrow p{font-size:19px;line-height:1.45;margin-bottom:12px}.hrow article>a{font:700 16px/1.5 "Schibsted Grotesk",Arial,sans-serif}
/* schools */
.field3{background:#F6B81F;padding-bottom:0}.field3 h1{font-size:clamp(50px,9vw,146px);line-height:.93;letter-spacing:-.032em;padding:56px max(20px,3.9vw) 0}.field3>p{padding:22px max(20px,3.9vw) 40px;font-size:clamp(20px,2vw,30px);font-weight:500}
.sd{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr)}.sd li{padding:26px 14px 34px max(16px,1.6vw);background:var(--ink);color:var(--cream)}.sd li:nth-child(even){background:#2B1D16}.sd li:first-child{background:var(--red);color:var(--ink);padding-left:max(20px,3.9vw)}.sd b{display:block;font:400 clamp(32px,3.5vw,58px)/1 Gloock,Georgia,serif;letter-spacing:-.025em}.sd span{display:block;margin:12px 0 6px;font-size:20px;line-height:1.25}.sd em{font:500 15px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.kid{display:grid;grid-template-columns:1fr 1fr;gap:32px 64px;padding:72px max(20px,3.9vw);background:var(--ice)}.kid h2{font-size:clamp(38px,5.2vw,80px);line-height:1;letter-spacing:-.025em}.kb{display:flex;gap:10px;margin-top:28px}.kb button{font-size:24px;min-height:60px;padding:0 26px;border-radius:30px}.kb button[aria-pressed=true]{background:var(--ink);color:var(--cream)}
.ka h3{font-size:clamp(34px,3.8vw,60px);line-height:1;margin-bottom:16px;color:#B3260F}.ka p{font-size:21px;max-width:28em}.ks{display:flex;gap:26px;margin-top:22px;font:700 17px/1.4 "Schibsted Grotesk",Arial,sans-serif}
/* business */
.b-lead.lots>img{width:54%}.figs{display:grid;grid-template-columns:repeat(3,1fr);background:var(--ice)}.figs article{padding:48px max(20px,2.4vw) 52px}.figs article:first-child{padding-left:max(20px,3.9vw)}.figs article:nth-child(2){background:#7FC3A4}.figs article:nth-child(3){background:#FFD9CE}.figs b{font:400 clamp(90px,11vw,176px)/.84 Gloock,Georgia,serif;letter-spacing:-.045em}.figs h2{font-size:32px;line-height:1.05;margin:16px 0 10px}.figs p{font-size:19px;line-height:1.42;max-width:24em;margin-bottom:12px}.figs a{font:700 16px/1.5 "Schibsted Grotesk",Arial,sans-serif}
/* help */
.hands{display:grid;grid-template-columns:1fr 1fr;margin-top:20px}.hands section{padding:54px max(20px,3.9vw) 60px}.get{background:#0B2A3B;color:var(--cream)}.give{background:#27946D;color:var(--ink)}.hands h1{font-size:clamp(54px,8vw,130px);line-height:.88;letter-spacing:-.035em}.hands ul{list-style:none;margin:44px 0 0;padding:0;display:grid;gap:34px}.hands h3{font-size:31px;line-height:1.05;margin-bottom:8px}.hands li p{font-size:19px;line-height:1.45;max-width:30em;margin-bottom:8px}.hands li a{font:700 16px/1.5 "Schibsted Grotesk",Arial,sans-serif}
.helpv{display:flex;flex-direction:column}.helpv .bar{order:-1;padding-bottom:20px}.helpv .hands{margin-top:0}
.crband{position:relative;display:block;background:#FFBB2E;color:var(--ink);text-decoration:none;min-height:26vw;overflow:hidden}.crband img{position:absolute;right:0;top:50%;width:48%;transform:translateY(-50%);-webkit-mask-image:linear-gradient(90deg,transparent,#000 9%);mask-image:linear-gradient(90deg,transparent,#000 9%)}.crband>div{position:relative;width:52%;padding:44px 24px 44px max(20px,3.9vw)}.crband h2{font-size:clamp(38px,5vw,80px);line-height:.96;letter-spacing:-.027em}.crband:hover h2{text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:6px}.crband p{margin-top:16px;font-size:clamp(18px,1.5vw,24px);font-weight:500}
.tbl.t3>div{grid-template-columns:.95fr 1fr 1.3fr 1.1fr}
@media(max-width:1099px){.bar nav{width:100%;overflow-x:auto;gap:18px}.index>div{grid-template-columns:1fr 1fr}.sp,.numbers{grid-template-columns:1fr}.na{padding:34px max(20px,3.9vw) 0}.nq{padding-right:max(20px,3.9vw)}.area{grid-template-columns:1fr}.wk-day{grid-template-columns:1fr}.wk-days button{min-height:190px}.wk-days .s{display:none}.cal-g li{padding:5px;font-size:13px}.cal-g p{padding:5px}.allw ul{grid-template-columns:1fr 1fr}.sd{grid-template-columns:repeat(3,1fr)}.sd li{padding-left:20px!important}}
@media(max-width:700px){
 .tbl.t3>div{grid-template-columns:1fr}
 .bar nav{gap:20px;margin-right:-20px;padding-right:44px;width:calc(100% + 20px);-webkit-mask-image:linear-gradient(90deg,#000 86%,transparent);mask-image:linear-gradient(90deg,#000 86%,transparent)}
 .week{padding:48px 0 40px}.wk-days button{min-height:104px;padding:10px 0 10px 8px;font-size:12px}.wk-days .d{font-size:13px}.wk-days b{font-size:31px;margin:4px 0 auto}.wk-days .t{font-size:15px;margin-top:8px}.wk-day{padding:28px 20px 34px}.wk-day ul{grid-template-columns:1fr;gap:22px}
 .index>div{gap:34px 24px}.index h3{font-size:25px}.index ul{font-size:17px}
 .pair.sq a{min-height:0;padding-bottom:98vw}.p-crates{order:-1}.pair.sq a>div{padding:32px 20px 0}
 .area ul,.allw ul,.flu,.hrow,.kid,.figs,.hands{grid-template-columns:1fr}.area{padding:40px 20px 44px}.area p{font-size:18px}.figs article{padding:36px 20px 38px!important}
 .dates{grid-template-columns:1fr 1fr}.dates li{padding:24px 20px 26px}.sd{grid-template-columns:1fr 1fr}.sd li:first-child{grid-column:1/-1}.sd li{padding:20px}.sd li:first-child b{font-size:64px}
 .tl li{grid-template-columns:76px 1fr;gap:12px}
 .cal-h{display:none}.cal-g{grid-template-columns:1fr;gap:8px}.cal-g li{display:none;min-height:0;padding:14px;font-size:17px}.cal-g li.g{display:flex}.cal-g li.past{display:none}.cal-g .n{display:none}.cal-g .wd{display:block;font:400 23px/1.1 Gloock,Georgia,serif}.cal-g p br{display:none}.cal-g i{display:inline;font-style:normal}.cal-g p{padding:10px 12px}
 .table li{grid-template-columns:86px 1fr 36px;min-height:34px}.table i{height:34px}
 .numbers h1{padding-top:30px}.na .big{font-size:44vw}.na p{margin-top:22px;font-size:20px}
 .crband{padding-bottom:98vw}.crband>div{width:auto;padding:32px 20px 0}.crband img{top:auto;bottom:0;width:100%;transform:none;-webkit-mask-image:linear-gradient(transparent,#000 7%);mask-image:linear-gradient(transparent,#000 7%)}
 .kb button{padding:0 20px}
}
'''
