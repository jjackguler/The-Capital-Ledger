# Front page and City page: pictures keep their colour, words stand on white, every story ends in "Read".
NEWS='https://ottawa.ca/en/city-hall/city-news/newsroom/'
def go(k): return f' <a class="go" href="#{k}" aria-hidden="true" tabindex="-1">Read</a>'
def st(k,cls,h,d,pic='',lab=''):
    p=f'<a class="pic" href="#{k}" aria-hidden="true" tabindex="-1">{pic}</a>' if pic else ''
    return f'<article class="st {cls}">{p}<div><h2><a href="#{k}">{h}</a></h2><p>{d}{go(k)}</p></div></article>'
def im(f,alt,w=1400,h=1400): return f'<img src="{f}" width="{w}" height="{h}" alt="{alt}" loading="lazy">'
S=dict(
desks=('Half the offices. Four days a week.','The federal government planned to give up half its office space. Then it called its staff back four days a week.'),
canal=('The canal used to be open by now','In the 1970s, seven winters out of ten had skaters on the ice by December 26. Since 2000, none has.'),
flood=('Everything we kept below the stairs','On Canada Day, 167 millimetres fell on Britannia in five hours. One ward made 2,282 calls for help.'),
history=('Five cities made their case. One letter settled it.','How the town almost nobody voted for became the capital.'),
guide=('At five on Thursday, the museums are free','Four national museums drop their admission for the evening. Eat first.'),
golf=('New holes for the golf course','None of them for golf. About 1,500 homes are planned at Kanata Lakes.'),
crates=('The food is free. Moving it costs $400,000.','One Stittsville warehouse supplies 101 community groups. It has until December 31.'),
shops=('The road closes for nine months. Who helps the shops?','We counted every work zone on the city’s map. Half are scheduled to outlast six months. The one written plan for businesses that we found covers a single district.'),
water=('Nobody bid on the fluoride','The city could not buy more, so it expected to stop adding it this month. The water stays safe to drink.'),
budget=('Tell the city what to keep','Staff aim to find $50 million to $75 million in savings. You have until January 10 to say where not to look.'),
buspass=('A bus pass for $95','Council wants to cut $43.50 off the monthly price. The bill arrives in the same budget.'),
train=('The train to Orléans is running. You can’t get on yet.','Tests go all the way to Trim. Passengers still get off at Blair.'),
coyotes=('Three evenings about coyotes. One is left.','The city takes questions online on January 19.'),
arena=('Wanted: neighbours for the Senators’ new rink','The National Capital Commission is looking for people to build and run the district next door.'),
bigstore=('Is the big store eating the small one?','It looks that way from the parking lot. We checked what the numbers back, and what they don’t.'),
tenders=('Wanted: one two-horse carriage','The federal government is shopping in Ottawa. We read the list, and you can search it.'))
SHORT=dict(shops='We counted every work zone on the city’s map. Half are scheduled to outlast six months.')
def s(k,cls,pic=''): return st(k,cls,S[k][0],SHORT.get(k,S[k][1]) if cls=='txt' or cls.startswith('two') else S[k][1],pic)
# pictures made with Gemini, for stories that had none
MAIL='A mailroom on a grey winter afternoon: a tray of opened letters beside a scanner, an office chair with a cardigan on it, an apple core.'
TILL='A kitchen counter on a winter evening: a paper bag, a wrapped chicken, three tomatoes, an onion, eggs, a mitten and a crumpled till receipt.'
BUS='Inside a city bus on a winter night: a glove and a few coins on an empty blue seat, and a clearing wiped in the fogged window.'
MOVE='An empty apartment on moving day: keys on a worn wooden floor, taped boxes, a rolled rug and wet winter boots.'
LUNCH='A staff lunchroom before dawn in winter: used coffee mugs on a long table, and one alone at the far end by an empty chair.'
DESK='A scratched writing desk by candlelight: four envelopes in a pile and a fifth, closed with red wax, set apart.'
G=dict(robots=im('images/mail.jpg',MAIL,1024,682),groceries=im('images/till.jpg',TILL,819,1024),buspass=im('images/bus.jpg',BUS,1024,682),rent=im('photos/islandpark.jpg','Three apartment towers behind a tall green hedge.',1800,1200)+'<span class="ill">Photograph: P199, CC BY-SA 3.0</span>',jobs=im('photos/slater.jpg','A downtown office building seen from the street, with row after row of identical windows.',1800,1350)+'<span class="ill">Photograph: abdallahh, CC BY 2.0</span>',history=im('images/desk1857.jpg',DESK,1024,682),
water=im('images/tap.jpg','A kitchen tap running into a glass on a wet draining board, on a winter evening.',995,559),train=im('photos/lrv.jpg','A white and red light-rail train rounds a curve under a dark sky.',1500,844)+'<span class="ill">Photograph: Youngjin, CC BY-SA 3.0</span>',
coyotes=im('images/tracks.jpg','A snowy backyard seen through a patio door at first light. A line of paw prints crosses it from the fence to the steps.',995,559),arena=im('images/lot.jpg','A big empty lot in the snow at dusk, with survey stakes, orange ribbon, a hockey stick and a puck.',995,559),
budget=im('images/table.jpg','A kitchen table late in the evening: a blank sheet and a pen, a calculator, opened envelopes, cold tea and coloured pencils.',995,559))
ICE='Seen from above: a skater in red carves the number 30 into canal ice.'
LAWN='Seen from above: the contents of a basement laid out in rows on a green lawn.'
NOW='<section class="rightnow"><div class="clk"><h2>Ottawa, right now</h2><b id="now-clock"></b><p id="now-day"></p></div><ol id="now"></ol></section>'
def front(M,V,traffic,caseband):
    import asked as Q
    return f'''<section class="lede"><p>{S["desks"][1]}{go("desks")}</p></section>
{M.FRONT_WEEK}
<section class="row">{s("flood","wide",V("lawn",1080,1440,LAWN))}</section>
{traffic}
<section class="row">{s("crates","two",im("images/crates.jpg","Seen from above: rows of full food crates, and one red crate that is empty."))}{s("guide","two low",im("images/plate.jpg","Seen from above: a plate laid out as a clock, with a knife and a fork for hands."))}</section>
<section class="row uneven">{s("coyotes","two real",G["coyotes"])}{s("train","two real low",G["train"])}</section>
<section class="row">{s("history","wide flip real",G["history"])}</section>
<section class="lst"><h2>Also today</h2><div>{"".join(s(k,"txt") for k in ("buspass","budget","golf","water","shops","arena"))}</div></section>
{M.INDEX}
{caseband}'''
def city(bar,M,wire,holiday):
    return f'''<main class="view cityv" id="v-city" hidden>
{bar}
<div class="pagehead"><h1>The city</h1><p>Written from public records: city notices, council memos and open data.</p></div>
<section class="row">{s("shops","wide lead",im("tiles/roads.jpg","A traffic cone on a yellow ground, seen from above.",760,760))}</section>
<section class="row uneven">{s("water","two real",G["water"])}{s("budget","two real low",G["budget"])}</section>
<section class="row">{s("buspass","wide flip real",G["buspass"])}</section>
<section class="row uneven rev">{s("train","two real",G["train"])}{s("coyotes","two real low",G["coyotes"])}</section>
<section class="row">{s("arena","wide real",G["arena"])}</section>
<section class="lst"><h2>More from the city</h2><div>{"".join(s(k,"txt") for k in ("robots","rent","canal","flood","golf","crates"))}</div></section>
{M.briefs()}
{wire}
{holiday}
</main>
'''
def business(bar,caseband,figs):
    import asked as Q
    return f'''<main class="view cityv" id="v-business" hidden>
{bar}<div class="pagehead"><h1>Business</h1><p>For the people who unlock the door in the morning.</p></div>
<section class="row">{s("bigstore","wide lead",im("images/lots.jpg","Seen from above: a full car park beside an empty one."))}</section>
<section class="row">{s("jobs","two real",G["jobs"])}{s("shops","two low",im("tiles/roads.jpg","A traffic cone on a yellow ground, seen from above.",760,760))}</section>
<section class="lst"><h2>More for business</h2><div>{"".join(s(k,"txt") for k in ("groceries","tenders","robots"))}</div></section>
{figs}{caseband}</main>'''
def cover(k,bar,img,h1,deck,photo=''): return f'<section class="shead{photo}">{bar}<div class="pic">{img}</div><div class="hd1"><h1>{h1}</h1><p>{deck}</p><p class="dated">Saturday, December 26, 2026</p></div></section>'

# ---- the canal, season by season (NCC, history of the Skateway) ----
OPENED={1970:'0118',1971:'1226',1972:'1218',1973:'1229',1974:'1227',1975:'1220',1976:'1219',1977:'1222',1978:'1220',1979:'1221',1980:'1221',1981:'1218',1982:'0102',1983:'1225',1984:'0104',1985:'1227',1986:'0106',1987:'0104',1988:'1223',1989:'1224',1990:'1227',1991:'1228',1992:'1229',1993:'1230',1994:'0101',1995:'0101',1996:'0112',1997:'1221',1998:'0102',1999:'1231',2000:'1228',2001:'0202',2002:'0103',2003:'0114',2004:'1228',2005:'0107',2006:'0126',2007:'0125',2008:'0101',2009:'0114',2010:'0108',2011:'0114',2012:'0118',2013:'1231',2014:'0110',2015:'0123',2016:'0114',2017:'0105',2018:'1230',2019:'0118',2020:'0128',2021:'0114',2023:'0121',2024:'0111',2025:'1231'}
def day(m): return int(m[2:])-32 if m[:2]=='12' else int(m[2:])-1 if m[:2]=='01' else 30+int(m[2:])   # Jan 1 = 0
def chart():
    W,H,L,T=700,900,62,54; X=lambda d:L+(d+16)/(50)*(W-L-24); Y=lambda y:T+(y-1970)*(H-T-14)/55
    o=''
    for d,n in ((-14,'Dec. 18'),(-6,'Dec. 26'),(0,'Jan. 1'),(14,'Jan. 15'),(31,'Feb. 1')):
        o+=f'<line x1="{X(d):.0f}" y1="{T-12}" x2="{X(d):.0f}" y2="{H}" class="{"now" if d==-6 else "g"}"/><text x="{X(d):.0f}" y="{T-24}" text-anchor="middle"{" class=nowt" if d==-6 else ""}>{n}</text>'
    for y in range(1970,2026,10): o+=f'<text x="0" y="{Y(y)+6:.0f}">{y}s</text>'
    for y in range(1970,2026):
        if y in OPENED:
            d=day(OPENED[y]); o+=f'<circle cx="{X(d):.1f}" cy="{Y(y):.1f}" r="6.5" class="{"in" if d<=-6 else "out"}"><title>{y}–{str(y+1)[2:]}</title></circle>'
        else: o+=f'<text x="{X(-15):.0f}" y="{Y(y)+6:.0f}" class="never">2022–23: never opened</text>'
    return f'<svg class="open" viewBox="0 0 {W} {H}" role="img" aria-label="Opening day of the Rideau Canal Skateway, each winter since 1970. In the 1970s most dots fall before December 26. Since 2000 none do.">{o}</svg>'
WARDS=[('Ward 8, College',2282),('Ward 7, Bay',1512),('Ward 9, Knoxdale-Merivale',684),('Ward 4, Kanata North',427),('Ward 16, River',143),('All other wards',375)]
def canal(bar,srcs):
    assert sum(1 for y,m in OPENED.items() if y<1980 and day(m)<=-6)==7 and not any(day(m)<=-6 for y,m in OPENED.items() if y>=2000)
    return f'''<main class="view tale" id="v-canal" hidden>
{cover("canal",bar,'<img src="images/skateway.webp" width="1998" height="1126" alt="Drawing: an old black skate cuts across the white page. The cut opens into a canal at night, full of skaters in bright hats.">','The canal used to be open by now',S["canal"][1]," lived draw")}
<article class="read"><p>On December 23 the National Capital Commission asked people to stay off the Rideau Canal. The ice is thin, it said, and the water under it is between one and 4.3 metres deep.</p>
<p>There was a time when Ottawa would already have been skating. The commission has published the opening day of nearly every season since 1970. We lined them up.</p>
<h2>Opening day, every winter</h2>{chart()}
<p class="hint">Each dot is one season. Red opened on or before December 26. The drawing shows an imagined canal, not the Rideau.</p>
<p>In the 1970s the middle of the pack opened around December 21. By the 2010s it was January 12. In the winter of 2022–23 the canal never opened at all.</p>
<p>Last winter was a good one: it opened on New Year’s Eve, lasted 56 days and drew more than a million visits. The longest season on record, 90 days, was the second one.</p>
<h2>What they are trying</h2>
<p>The commission works with Carleton University on ways to make ice sooner. Crews use lighter machines that can go out earlier, and pump water up from below to thicken the ice from the top.</p>
<p>It helps to know how slow the last part is. At minus ten, the first five centimetres can form in a few hours. Once there are twenty, the next five can take days.</p></article>
{srcs([('NCC: opening and closing dates since 1970','https://ncc-ccn.gc.ca/places/history-rideau-canal-skateway'),('NCC: stay off the ice, December 23','https://ncc-ccn.gc.ca/news/do-not-go-onto-the-rideau-canal-ice-surface'),('NCC: how the ice is made','https://ncc-ccn.gc.ca/blog/rideau-canal-skateway-creating-worlds-largest-skating-rink'),('NCC: the 56th season ends','https://ncc-ccn.gc.ca/news/rideau-canal-skateway-56th-season-ends-tomorrow')])}
<a class="next" href="#flood">Next: everything we kept below the stairs</a></main>'''
def flood(bar,srcs,rows):
    MEMO='https://ottawa.ca/en/city-hall/open-transparent-and-accountable-government/public-disclosure/memoranda-issued-members-council/memoranda-issued-infrastructure-and-water-services/memo-july-1-extreme-weather-event-july-11-2026'
    assert sum(n for _,n in WARDS)==5423
    return f'''<main class="view tale" id="v-flood" hidden>
{cover("flood",bar,'<img src="images/lawn.jpg" width="1500" height="2000" alt="'+LAWN+'">','Everything we kept below the stairs',S["flood"][1])}
<article class="read"><p>The old rainfall record for July 1 was 58.9 millimetres, set in 1959. This year the airport gauge read 118.4. The city’s own gauge in Britannia read 167.</p>
<p>It did not fall evenly. Out at Trim Road the gauge caught 15 millimetres. Some neighbourhoods got more than ten times what others did.</p>
<h2>Rain on July 1, by station</h2>
{rows('#1B7354',[('Britannia',167),('Colonnade',151),('Nepean',144),('Mooney’s Bay',117),('Trim Road',15)],167,'mm')}
<h2>Who called for help</h2>
<p>By July 10 the city had 5,423 requests about the storm. Four in ten came from a single ward.</p>
{rows('#B3260F',WARDS,2282,'calls')}
<p>Council was told on July 15 of more than 6,000 flooded basements, about 100 people out of their homes and 2,600 tonnes of debris hauled away.</p>
<p>The storm sewers were over capacity, staff wrote. Water ran along the surface, came up through drains and got into the sanitary sewers as well. In places it was worse than a storm expected once in 200 years.</p>
<h2>What we still want to know</h2><p>The city promised a review. We have not found it published. If your basement flooded, <a href="#cases">tell us what help reached you</a> and what it left out.</p></article>
{srcs([('City of Ottawa: memo on the July 1 storm',MEMO),('City of Ottawa: update to council, July 15',NEWS+'council-updated-extreme-weather-response-approves-additional-support-residents'),('Environment Canada: top weather stories of 2026','https://www.canada.ca/en/environment-climate-change/services/top-ten-weather-stories/2026.html')])}
<a class="next" href="#desks">Next: half the offices, four days a week</a></main>'''
CSS='''/* front and city: words on white */
.hero h2{font-size:7.5vw;line-height:1.05;letter-spacing:-.012em;color:var(--cream)}.hero h2 a{text-decoration:none}#v-front>.hero{margin-top:clamp(56px,6vw,92px)}
.hero .lead{top:5vw}.hero{height:auto;aspect-ratio:1440/1210}.hero .lead h1{max-width:9em}
.lede{padding:44px max(20px,3.9vw) 0}.lede p{font-size:clamp(23px,2.5vw,38px);line-height:1.32;max-width:27em}
.go{font:700 .86em/1.2 "Schibsted Grotesk",Arial,sans-serif;color:#B3260F;text-underline-offset:4px;white-space:nowrap;margin-left:.25em}.go:hover{color:var(--ink)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:64px max(32px,3.9vw);padding:clamp(72px,8vw,120px) max(20px,3.9vw) 0}
.st h2{font-size:clamp(31px,3.3vw,50px);line-height:1.08}.st h2 a{text-decoration:none}.st h2 a:hover{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.st p{margin-top:12px;font-size:clamp(19px,1.55vw,23px);line-height:1.45;max-width:30em}
.st .pic{display:block;position:relative;overflow:hidden}.st .pic img,.st .pic video{display:block;width:100%;height:auto;aspect-ratio:1;object-fit:cover}
.st.two>.pic{margin-bottom:22px}.st.low{padding-top:clamp(0px,7vw,110px)}.row>.st.two:has(video) .pic video{aspect-ratio:4/5}
.st.wide{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:28px max(32px,3.9vw);align-items:end}.st.wide h2{font-size:clamp(34px,4.4vw,66px);line-height:1.05}.st.wide p{font-size:clamp(19px,1.7vw,25px)}
.st.wide.flip .pic{order:2}.st.wide.flip{grid-template-columns:minmax(0,1fr) minmax(0,1.45fr)}
.st.lead h2{font-size:clamp(38px,5.2vw,80px)}.st.lead .pic img{aspect-ratio:5/4}
.lst{padding:clamp(72px,8vw,120px) max(20px,3.9vw) 0}.lst>h2{font-size:clamp(34px,4vw,60px);line-height:1.05;margin-bottom:32px}.lst>div{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:44px max(32px,3.9vw)}
.st.txt{border-top:3px solid var(--ink);padding-top:16px}.st.txt h2{font-size:clamp(26px,2.1vw,33px);line-height:1.14}.st.txt p{font-size:19px}
#v-front>.week{padding-top:clamp(72px,8vw,120px);padding-bottom:0}#v-front>.band{margin-top:clamp(72px,8vw,120px)}#v-front>.index{margin-top:clamp(72px,8vw,120px)}#v-front>.caseband{margin-top:clamp(40px,5vw,72px)}
footer{margin-top:clamp(40px,5vw,72px)}
.cityv .briefs{padding-top:clamp(72px,8vw,120px)}.cityv .wire,.cityv .holiday,.cityv .figs,.cityv .caseband{margin-top:clamp(40px,5vw,72px)}
/* story heads */
#v-groceries .shead .pic img{object-position:50% 72%}
.shead.lived .pic{height:auto;margin-left:max(20px,3.9vw);margin-right:max(20px,3.9vw);max-width:1180px}.shead.lived .pic img{height:auto;max-height:84vh}
.st.real .pic img{aspect-ratio:auto}.row.uneven{grid-template-columns:1.45fr 1fr}.row.uneven.rev{grid-template-columns:1fr 1.45fr}
.rightnow{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.9fr);gap:28px max(32px,3.9vw);padding:clamp(56px,6vw,92px) max(20px,3.9vw) 0}
.rightnow h2{font-size:clamp(28px,2.6vw,40px)}.rightnow .clk b{display:block;font:700 clamp(64px,8.4vw,132px)/1 "Source Serif 4",Georgia,serif;letter-spacing:-.012em;font-variant-numeric:lining-nums tabular-nums;margin-top:10px;white-space:nowrap}.rightnow .clk p{font-size:clamp(19px,1.6vw,24px);margin-top:6px}
#now{list-style:none;margin:0;padding:0}#now li{display:grid;grid-template-columns:minmax(118px,.34fr) 1fr;gap:18px;padding:13px 0 13px 20px;border-left:3px solid #D9CFC6;position:relative}
#now li>b{font:700 17px/1.35 "Schibsted Grotesk",Arial,sans-serif}#now .t{font-size:clamp(20px,1.5vw,23px);line-height:1.3;color:inherit;text-decoration-thickness:1px;text-underline-offset:4px;text-decoration-color:#B8ABA0}#now a.t:hover{text-decoration-color:currentColor}#now small{display:block;font:500 16px/1.4 "Schibsted Grotesk",Arial,sans-serif;color:#5A4E46;margin-top:2px}
#now .on{border-left-color:#EC432B;background:#FFF0EA}#now .on>b{color:#B3260F}#now .on:first-of-type::before,#now li:not(.on)+.on::before{content:"";position:absolute;left:-9px;top:20px;width:15px;height:15px;border-radius:50%;background:#EC432B;animation:beat 2.4s ease-out infinite}#now .due>b{color:#1B7354}
@keyframes beat{0%{box-shadow:0 0 0 0 rgba(236,67,43,.5)}70%,100%{box-shadow:0 0 0 14px rgba(236,67,43,0)}}@media(prefers-reduced-motion:reduce){#now .on::before{animation:none!important}}
@media(max-width:900px){.rightnow{grid-template-columns:1fr}.row.uneven,.row.uneven.rev{grid-template-columns:1fr}}@media(max-width:700px){#now li{grid-template-columns:1fr;gap:2px}.rightnow .clk b{font-size:21vw}.shead.lived .pic{margin-left:0;margin-right:0}.shead.lived .pic img{max-height:none}}
.shead .pic{position:relative;margin-top:22px;height:min(76vh,58vw);overflow:hidden}.shead .pic img{width:100%;height:100%;object-fit:cover;object-position:50% 58%}
.shead .hd1{padding:40px max(20px,3.9vw) 0;max-width:1240px}.shead h1{font-size:clamp(42px,6.8vw,104px);line-height:1.03}.shead .hd1 p{margin-top:18px;font-size:clamp(21px,2vw,30px);line-height:1.36;max-width:29em}.shead .hd1 .dated{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.open{display:block;width:100%;height:auto;margin:8px 0 18px}.open text{font:600 17px "Schibsted Grotesk",Arial,sans-serif;fill:#4A403A}.open .g{stroke:#E1D8CF;stroke-width:1.5}.open .rightnow{stroke:#B3260F;stroke-width:2;stroke-dasharray:5 5}.open .nowt{fill:#B3260F}.open .in{fill:#EC432B}.open .out{fill:#0B2A3B}.open .never{fill:#0B2A3B}
.tale .rows>div{grid-template-columns:minmax(150px,.8fr) 1.6fr}
/* colour bands are kept apart by white */
.checks,.eat,.walk,.dig,.almanac,.cal,.allw,.flu,.kid,.finder,.dates,.src,.proof,.steps+.file,.opencases{margin-top:clamp(32px,4vw,60px)}
.area{padding:0 max(20px,3.9vw);margin-bottom:clamp(56px,6vw,88px);background:none!important;color:var(--ink)!important;align-items:start}.area>h2{background:var(--c);color:var(--i);padding:22px 22px 60px}.near .chips{padding-bottom:48px}
@media(min-width:1100px) and (max-width:1340px){.hero .lead{top:60px}}
@media(max-width:1099px){.hero .lead{top:48px}.hero{aspect-ratio:1/1}}
@media(max-width:900px){.row{grid-template-columns:1fr;gap:64px}.st.low{padding-top:0}.st.wide,.st.wide.flip{grid-template-columns:1fr}.st.wide.flip .pic{order:0}.lst>div{grid-template-columns:1fr 1fr}}
@media(max-width:700px){.hero h2{font-size:12vw}.hero{aspect-ratio:auto;height:224vw}.hero .lead{top:40px}.hero .lead h1{font-size:12vw}.lede{padding-top:28px}.lst>div{grid-template-columns:1fr;gap:34px}.shead .pic{height:92vw}.split.green,.split.yellow{padding-bottom:104vw}.area>h2{padding:18px 18px 34px}.tale .rows>div{grid-template-columns:1fr;gap:4px}}
'''
