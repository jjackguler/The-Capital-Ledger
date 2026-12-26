# City, History and Guide pages, and the doors to them on the front page
OT='https://ottawatourism.ca/en/media/resources/media-library'
def ext(u,t): return f'<a href="{u}">{t}</a>'

def city(bar,stories,wire,holiday):
    # stories: (id, colour, ink, headline, deck)
    big=dict(shops='b-lead')
    out=''
    for k,c,ink,h,d in stories:
        pic={'shops':'<img src="tiles/roads.jpg" alt="A traffic cone on a yellow ground, seen from above." width="760" height="760">'}.get(k,'')
        out+=f'<article class="block {big.get(k,"")}" style="background:{c};color:{ink}">{pic}<div><h2><a href="#{k}">{h}</a></h2><p>{d}</p></div></article>'
    return f'''<main class="view city" id="v-city" hidden>
{bar}
<div class="pagehead"><h1>The city</h1><p>Twelve stories, December 24 to 26. Then the briefs, and the notices as they land at city hall.</p></div>
<section class="blocks" aria-label="Stories">{out}</section>
{__import__('more').briefs()}
{wire}
{holiday}
</main>
'''

def history(bar):
    dig=[('City of Ottawa Archives','https://ottawa.ca/en/arts-heritage-and-events/city-ottawa-archives/collections-and-research','Photographs, council records and maps. The archives treat photographs taken before 1949 as public domain.'),
         ('Historical Society of Ottawa','https://www.historicalsocietyottawa.ca/','Articles on the city’s past, many by James Powell, who also writes the blog Today in Ottawa’s History.'),
         ('Library and Archives Canada','https://library-archives.canada.ca/eng','The national collection, including William Topley’s photographs of the young capital.')]
    return f'''<main class="view history" id="v-history" hidden>
<section class="split navy">{bar}<img src="images/letters.jpg" width="1400" height="1400" alt="Seen from above: five cream envelopes on a navy ground. Only the middle one carries a red wax seal.">
<div><h1>Five cities made their case. One letter settled it.</h1><p>The Queen’s answer came in a letter dated December 31, 1857. She had picked the town almost nobody voted for.</p></div></section>
<article class="read">
<p>Canada’s politicians could not agree on where to put themselves. Kingston had been the capital, then Montreal, until a mob burned the Parliament there. After that the government shuttled between Toronto and Quebec City.</p>
<p>In 1857 they gave up and asked Queen Victoria. The governor general, Sir Edmund Head, invited five mayors to send in their arguments.</p>
<p>Ottawa was a lumber town that had carried the name for only a couple of years. It had never done well when the question came to a vote.</p>
<h2>How Ottawa kept losing</h2>
<div class="votes"><div><b>1842</b><span>6 votes for Bytown, 57 against</span><i style="--v:.095"></i></div><div><b>1857</b><span>11 supporters in a house of 130</span><i style="--v:.085"></i></div><div><b>1859</b><span>Confirmed at last, by a margin of five</span></div></div>
<p class="hint">Bars show Ottawa’s share of the vote in 1842 and of the whole house in 1857.</p>
<p>The Queen’s choice went out over the signature of Henry Labouchere, the colonial secretary. It did not end the argument. In 1858 the assembly asked her to think again, and a government fell over it. The final vote came the next year.</p>
<p class="hint">Written by the Ledger from the {ext('https://www.historicalsocietyottawa.ca/publications/ottawa-stories/momentous-events-in-the-city-s-life/queen-victoria-chooses-ottawa','Historical Society of Ottawa')} and {ext('https://www.canada.ca/en/news/archive/2007/04/canada-post-stamps-ottawa-150th-anniversary-nation-capital.html','the Government of Canada')}. Drafted with AI; no editor has reviewed it.</p>
</article>
<section class="almanac"><div class="day" aria-live="polite"><p class="al-when" id="al-when"></p><p class="al-date" id="al-date"></p><h2 id="al-title"></h2><p id="al-text"></p><p class="al-src"><a id="al-src"></a></p></div>
<div class="years"><h2>Pick a year</h2><div id="al-years"></div></div></section>
<section class="dig"><h2>Dig for yourself</h2><div>{''.join(f'<article><h3>{ext(u,n)}</h3><p>{d}</p></article>' for n,u,d in dig)}</div></section>
</main>
'''

MUS=[('National Gallery of Canada','5 to 8 p.m.','Closed Mondays, and January 18 to 22. New Year’s Day: noon to 5.','https://www.gallery.ca/visit/hours-and-admission'),
('Canadian Museum of Nature','5 to 8 p.m.','Free ticket needed. Open until 8 on New Year’s Eve. Closed New Year’s Day, and January 18 to 27.','https://nature.ca/en/visit-us/plan-your-visit/admission-fees/'),
('Canadian Museum of History','5 to 7 p.m.','Timed ticket needed. Under 25 always free. Closed January 11 to 15.','https://www.historymuseum.ca/visit/hours-and-admission'),
('Canadian War Museum','5 to 7 p.m.','Under 25 always free. Closed January 18 to 22.','https://www.warmuseum.ca/visit/hours-and-admission')]
def guide(bar):
    rows=''.join(f'<div><b>{ext(u,n)}</b><span class="t">{t}</span><span>{d}</span></div>' for n,t,d,u in MUS)
    return f'''<main class="view guide" id="v-guide" hidden>
<section class="split blush">{bar}<img src="images/plate.jpg" width="1400" height="1400" alt="Seen from above: a white plate laid out as a clock. Twelve tomatoes mark the hours; a knife points to twelve and a fork to five.">
<div><h1>At five on Thursday, the museums are free.</h1><p>Four national museums drop their admission for the evening. Eat first.</p></div></section>
<section class="free"><h2>Free on Thursday evening</h2><div class="mus">{rows}</div>
<p class="hint">Hours read on December 26 from the museums’ own pages. Free entry covers permanent galleries. The next free evening is New Year’s Eve, so check before you go. The Museum of History is across the river in Gatineau.</p></section>
<section class="eat"><article class="shaw"><h2>Shawarma, by order of council</h2><p>On April 3, 2024, city council gave Ottawa the title of Shawarma Capital of Canada. The motion counted nearly 200 shops. It also put on the public record that the dish is “objectively delicious.”</p><p class="hint">{ext('https://pub-ottawa.escribemeetings.com/Meeting.aspx?Id=f3abc02b-9f54-4127-a5f2-84db8252dbfe&Agenda=PostMinutes&lang=English','City council minutes, motion 2024 33-10')}</p></article>
<article class="tail"><h2>BeaverTails used to be elephant ears</h2><p>The fried dough found a home on the frozen canal, at Dow’s Lake, in 1981. Before that it was sold as the Elephant Ear. The name was changed to sound more Canadian.</p><p class="hint">{ext('https://ncc-ccn.gc.ca/places/history-rideau-canal-skateway','National Capital Commission')}</p></article>
<p class="rule">We name dishes, not restaurants. That changes when someone from the Ledger has eaten there and paid the bill.</p></section>
<section class="walk"><h2>Places with a past</h2><div>
<article><b>1832</b><h3>The Rideau Canal</h3><p>Built for a war that never came. It runs 202 kilometres to Kingston, and most of its lock gates are still cranked open by hand.</p>{ext('https://whc.unesco.org/en/list/1221','UNESCO')}</article>
<article><b>1859</b><h3>Parliament Hill</h3><p>Workers broke ground on December 20, 1859. Fire took the first Centre Block in 1916 and killed seven people.</p>{ext('https://www.canada.ca/en/public-services-procurement/services/infrastructure-buildings/parliamentary-precinct/history.html','Public Services and Procurement Canada')}</article>
<article><b>1916</b><h3>The museum that was Parliament</h3><p>After the fire, Parliament moved into what is now the Canadian Museum of Nature. You can walk through it on a free Thursday.</p>{ext('https://www.canada.ca/en/public-services-procurement/services/infrastructure-buildings/parliamentary-precinct/history.html','Public Services and Procurement Canada')}</article>
<article><b>1826</b><h3>Bytown, beside the locks</h3><p>The Bytown Museum sits in the old Commissariat, next to the canal’s first locks. It tells the story of the town before it was Ottawa.</p>{ext('https://www.historicalsocietyottawa.ca/about-hso/our-history/subscribe-to-blog','Historical Society of Ottawa')}</article>
</div></section>
</main>
'''

DOORS='''<section class="doors" aria-label="Sections">
<a class="d-hist" href="#history"><img src="images/letters.jpg" width="1400" height="1400" alt="" loading="lazy"><div><h2>Five cities made their case. One letter settled it.</h2><p id="door-when">History</p></div></a>
<a class="d-guide" href="#guide"><img src="images/plate.jpg" width="1400" height="1400" alt="" loading="lazy"><div><h2>At five on Thursday, the museums are free</h2><p>Guide</p></div></a>
<div class="d-city"><h2><a href="#city">The city</a></h2><ul><li><a href="#bigstore">Is the big store eating the small one?</a></li><li><a href="#tenders">Wanted: one two-horse carriage</a></li><li><a href="#shops">The road closes for nine months. Who helps the shops?</a></li><li><a href="#buspass">A bus pass for $95</a></li><li><a href="#train">The train to Orléans is running. You can’t get on yet.</a></li><li><a href="#water">The last of the fluoride</a></li></ul><a class="all" href="#city">All stories and city notices</a></div>
</section>
'''
CSS='''/* sections: city, history, guide */
.bar nav a[aria-current]{text-decoration:underline;text-decoration-thickness:3px;text-underline-offset:7px}
.doors{display:grid;grid-template-columns:1fr 1fr 1fr}
.doors>*{position:relative;min-height:46vw;display:flex;flex-direction:column;overflow:hidden;text-decoration:none;container-type:inline-size}
.doors>a>div{padding:28px 28px 0;position:relative;z-index:1}
.doors h2{font-size:clamp(28px,2.9vw,46px);line-height:1.02;letter-spacing:-.02em}
.doors>a p{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif;margin-top:12px}
.doors>a img{position:absolute;left:0;bottom:0;width:100%;-webkit-mask-image:linear-gradient(transparent,#000 7%);mask-image:linear-gradient(transparent,#000 7%)}
.doors>a:hover h2{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.d-hist{background:NAVY;color:var(--cream)}.d-guide{background:PLATE;color:var(--ink)}
.d-city{background:var(--cream);padding:28px}
.d-city h2 a{text-decoration:none}
.d-city ul{list-style:none;margin:26px 0;padding:0;display:grid;gap:22px}
.d-city li{font-size:clamp(20px,1.75vw,27px);line-height:1.18}.d-city li a{text-decoration:none}.d-city li a:hover{text-decoration:underline;text-underline-offset:4px}
.d-city .all{margin-top:auto;font:700 17px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.pagehead{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:12px 48px;padding:34px max(20px,3.9vw) 34px}
.pagehead h1{font-size:clamp(68px,12vw,190px);line-height:.86;letter-spacing:-.035em}
.pagehead p{max-width:22em;font-size:clamp(18px,1.5vw,23px);line-height:1.35}
.blocks{display:grid;grid-template-columns:repeat(6,minmax(0,1fr))}
.block{grid-column:span 2;position:relative;padding:28px max(20px,2vw) 34px;min-height:25vw;display:flex;overflow:hidden}
.block>div{position:relative;z-index:1;display:flex;flex-direction:column;justify-content:space-between;gap:28px;flex:1}
.block h2{font-size:clamp(30px,3.1vw,50px);line-height:1;letter-spacing:-.02em}.block h2 a{text-decoration:none}.block h2 a::after{content:"";position:absolute;inset:0}
.block:hover h2 a{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:5px}
.block p{font-size:clamp(17px,1.4vw,22px);line-height:1.34;max-width:25em}
.b-lead{grid-column:span 4;grid-row:span 2;padding-left:max(20px,3.9vw)}.b-lead h2{font-size:clamp(44px,6.1vw,100px);line-height:.94;letter-spacing:-.028em;max-width:11.5em}
.b-lead p{font-size:clamp(18px,1.6vw,26px)}
.b-lead>img{position:absolute;right:0;bottom:0;width:50%;-webkit-mask-image:linear-gradient(115deg,transparent 12%,#000 34%);mask-image:linear-gradient(115deg,transparent 12%,#000 34%)}
.b-lead p{max-width:15em}
.b-half{grid-column:span 3}
.split{position:relative;overflow:hidden;min-height:56vw}
.split>img{position:absolute;right:0;top:5vw;width:51vw;-webkit-mask-image:linear-gradient(90deg,transparent,#000 5%);mask-image:linear-gradient(90deg,transparent,#000 5%)}
.split>div{position:relative;z-index:1;width:49vw;padding:6.5vw 0 48px max(20px,3.9vw)}
.split h1{font-size:6.2vw;line-height:.95;letter-spacing:-.028em}
.split p{margin-top:2vw;max-width:24em;font-size:clamp(18px,1.7vw,28px);line-height:1.34;font-weight:500}
.navy{background:NAVY;color:var(--cream)}.blush{background:PLATE;color:var(--ink)}
.votes{display:grid;gap:18px;margin:0 0 14px}.votes>div{display:grid;grid-template-columns:auto 1fr;gap:4px 16px;align-items:baseline;font:600 16px/1.3 "Schibsted Grotesk",Arial,sans-serif}
.votes b{font:400 34px/1 Gloock,Georgia,serif}.votes i{grid-column:1/-1;display:block;height:26px;background:linear-gradient(90deg,var(--red) calc(100%*var(--v)),#F3E4D8 0)}
.votes i.won{background:repeating-linear-gradient(120deg,var(--red) 0 9px,#F27A62 9px 18px) 0/calc(100%*var(--v)) 100% no-repeat,#F3E4D8}
.read .hint{margin:0 0 30px}
.almanac{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,1fr);background:var(--red);color:var(--cream)}
.almanac .day{padding:64px max(20px,3.9vw) 68px;min-height:560px}
.al-when{font:700 18px/1.3 "Schibsted Grotesk",Arial,sans-serif;color:var(--ink)}
.al-date{font:400 clamp(54px,8vw,128px)/.92 Gloock,Georgia,serif;letter-spacing:-.03em;margin:10px 0 28px}
.day h2{font-size:clamp(30px,3.2vw,50px);line-height:1.03;margin-bottom:14px}#al-text{max-width:28em;font-size:clamp(19px,1.6vw,25px);line-height:1.4;font-weight:500}
.al-src{margin-top:20px;font:700 16px/1.4 "Schibsted Grotesk",Arial,sans-serif;color:var(--ink)}
.years{background:var(--ink);padding:64px max(20px,3.9vw) 68px 48px}.years h2{font:700 18px/1.3 "Schibsted Grotesk",Arial,sans-serif;margin-bottom:22px}
#al-years{display:flex;flex-wrap:wrap;gap:2px 26px}
#al-years button{border:0;background:none;color:var(--cream);padding:4px 0;font:400 clamp(38px,4vw,62px)/1.06 Gloock,Georgia,serif;letter-spacing:-.02em;cursor:pointer;opacity:.62}
#al-years button:hover{opacity:1}#al-years button[aria-pressed=true]{color:#FF7A63;opacity:1}
.dig,.free,.walk{padding:76px max(20px,3.9vw) 84px}.dig>div,.walk>div{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:44px;margin-top:36px}
.dig h2,.free h2,.walk h2{font-size:clamp(34px,4.4vw,66px);line-height:1;letter-spacing:-.02em}.dig h3,.walk h3{font-size:29px;line-height:1.08;margin-bottom:10px}
.mus{margin:36px 0 10px;font-size:20px;line-height:1.38}
.mus>div{display:grid;grid-template-columns:1.25fr .7fr 1.5fr;gap:8px 32px;align-items:baseline;padding:18px 0;border-top:2px solid var(--ink)}
.mus b{font:400 clamp(25px,2.2vw,34px)/1.08 Gloock,Georgia,serif}.mus b a{text-decoration-thickness:1px;text-underline-offset:5px}.mus .t{font:700 20px/1.3 "Schibsted Grotesk",Arial,sans-serif;color:#B3260F}
.eat{display:grid;grid-template-columns:1fr 1fr}.eat article{padding:56px max(20px,3.9vw) 60px;min-height:36vw;display:flex;flex-direction:column}
.eat h2{font-size:clamp(42px,5.6vw,90px);line-height:.95;letter-spacing:-.027em}.eat article p{margin-top:22px;max-width:27em;font-size:clamp(18px,1.55vw,24px);line-height:1.38}.eat article .hint{margin-top:auto;padding-top:22px;font-size:15px}
.shaw{background:var(--green);color:var(--ink)}.tail{background:#F6B81F;color:var(--ink)}
.eat .rule{grid-column:1/-1;background:var(--ink);color:var(--cream);padding:26px max(20px,3.9vw);font-size:clamp(20px,1.8vw,27px)}
.walk{background:var(--ice)}.walk article b{display:block;font:400 clamp(66px,6.6vw,104px)/.9 Gloock,Georgia,serif;letter-spacing:-.03em;color:#B3260F;margin-bottom:14px}.walk article>a{display:inline-block;margin-top:12px;font:700 15px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.story .field .dated{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif;padding-top:16px}
@media(max-width:1099px){.doors{grid-template-columns:1fr 1fr}.doors>a{min-height:78vw}.doors>.d-city{grid-column:1/-1;min-height:0}.d-city .all{margin-top:0}.block{min-height:30vw}}
@media(max-width:700px){
 .doors{grid-template-columns:1fr}.doors>a{min-height:0;padding-bottom:98vw}.doors>a>div{padding:28px 20px 0}.doors h2{font-size:34px}.d-city{padding:32px 20px 36px}
 .bar nav{gap:18px}
 .blocks{grid-template-columns:1fr}.block,.b-lead,.b-half{grid-column:auto;grid-row:auto;min-height:0;padding:28px 20px 30px}.block h2{font-size:32px}.block>div{gap:16px}
 .b-lead{padding-bottom:90vw}.b-lead h2{font-size:46px}.b-lead>img{width:92%;-webkit-mask-image:linear-gradient(transparent,#000 30%);mask-image:linear-gradient(transparent,#000 30%)}
 .split{padding-bottom:92vw}.split>img{top:auto;bottom:0;width:100%;-webkit-mask-image:linear-gradient(transparent,#000 6%);mask-image:linear-gradient(transparent,#000 6%)}
 .split>div{width:auto;padding:30px 20px 0}.split h1{font-size:12.4vw}.split p{margin-top:14px}
 .almanac{grid-template-columns:1fr}.almanac .day{min-height:430px;padding-top:48px}.years{padding:44px 20px 52px}
 .mus>div{grid-template-columns:1fr;gap:4px}.eat{grid-template-columns:1fr}.eat article{min-height:0}.dig,.free,.walk{padding-top:52px;padding-bottom:56px}
}
'''

N='https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/'
BUY=[('1','two-horse landau carriage','RCMP','Jan. 15','ws5967400952-doc5967443537'),('','bearskin caps, repaired','National Defence','Jan. 7','cb-435-42551331'),('1','agricultural tractor','Food Inspection Agency','Jan. 10','cb-535-44056767'),('1','air cushion vehicle','Coast Guard','Jan. 25','ws5979255915-doc6003415999'),('1','briquetting press','Natural Resources','Jan. 6','ws5856773631-doc5990259340'),('','spokesperson coaching','Nuclear Safety Commission','Jan. 18','cb-117-58515846'),('14','calls for office furniture','nine departments and agencies','various','')]
def tenders(bar):
    li=''.join(f'<li><span>{q}</span><b>{("<a href=" + chr(34) + N + r + chr(34) + ">" + t + "</a>") if r else t}</b><em>{w}</em><i>{d}</i></li>' for q,t,w,d,r in BUY)
    return f'''<main class="view story" id="v-tenders" hidden><div class="field tfield" style="background:#EC432B;color:#FFF6E9">{bar}<div class="tgrid"><div><h1>Wanted: one two-horse carriage</h1><p>The federal government is shopping in Ottawa. We read the list.</p><p class="dated">Saturday, December 26, 2026</p></div>
<div class="receipt"><h2>The shopping list</h2><p>Federal, capital region</p><ol>{li}</ol><p class="total"><b>137</b> open calls</p><p>Dates are closing dates. Read December 26, 2026.</p></div></div></div>
<article class="read">
<p>The RCMP needs a landau carriage, the kind drawn by two horses, delivered to Ottawa. National Defence wants someone to repair the Ceremonial Guard’s bearskin caps. Both jobs are open to bidders.</p>
<p>They sit in a public file that Ottawa publishes every day. On Saturday it held 137 open calls, closing within six months, that name the capital region as a place of delivery.</p>
<h2>And then there are the desks</h2>
<p>Fourteen of the 137 are for office furniture: chairs, work surfaces, phone booths. Environment Canada alone has five calls out for it. Public servants were <a href="#desks">called back four days a week</a> to offices the government had been planning to give up.</p>
<h2>Who is allowed to bid</h2>
<div class="votes"><div><b>62</b><span>open to any qualified bidder</span><i style="--v:.453"></i></div><div><b>67</b><span>only for suppliers already on an approved list</span><i style="--v:.489"></i></div><div><b>8</b><span>questions to industry, or a supplier already named</span><i style="--v:.058"></i></div></div>
<p class="hint">Our count, from the bidding method and notice type on each call.</p>
<p>So for a small company, the first job is often not the bid. It is getting on the list. The government opens those lists to new suppliers through calls of their own, and some are open now.</p>
<p>City of Ottawa contracts are not in this file. The city posts its own through MERX.</p>
<p class="hint">Counted by the Ledger from the CanadaBuys open tender file of December 26. Contains information licensed under the Open Government Licence – Canada. Calls change daily; check the notice itself before you act. Drafted with AI; no editor has reviewed it.</p>
</article>
@@FINDER@@</main>
'''.replace('@@FINDER@@',FINDER)
CSS+='''/* tenders */

.story .field .tgrid h1{padding:0;font-size:clamp(48px,7.4vw,118px)}.story .field .tgrid>div>p{padding:18px 0 0;font-size:clamp(20px,2vw,30px);line-height:1.34;font-weight:500}.story .field .tgrid .dated{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}.story .field .tgrid{padding:clamp(40px,5vw,80px) max(20px,3.9vw) 0}.story .field .tgrid .receipt p{padding:0;font:500 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.tgrid{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:48px;align-items:start}
.receipt{background:#FFFDF8;color:var(--ink);padding:30px 26px 44px;font:500 16px/1.4 "Schibsted Grotesk",Arial,sans-serif;clip-path:polygon(0 0,100% 0,100% calc(100% - 14px),95% 100%,90% calc(100% - 14px),85% 100%,80% calc(100% - 14px),75% 100%,70% calc(100% - 14px),65% 100%,60% calc(100% - 14px),55% 100%,50% calc(100% - 14px),45% 100%,40% calc(100% - 14px),35% 100%,30% calc(100% - 14px),25% 100%,20% calc(100% - 14px),15% 100%,10% calc(100% - 14px),5% 100%,0 calc(100% - 14px))}
.receipt h2{font-size:30px;line-height:1.05;text-align:center}.receipt p,.story .field .receipt p{padding:0;margin:4px 0 0;font:inherit;text-align:center;max-width:none}
.receipt ol{list-style:none;margin:20px 0;padding:0;border-top:2px dashed var(--ink);border-bottom:2px dashed var(--ink)}
.receipt li{display:grid;grid-template-columns:30px 1fr auto;gap:0 8px;padding:10px 0}.receipt li b{font-weight:700;font-size:18px}.receipt li em{grid-column:2;font-style:normal;color:#5A5450}.receipt li i{grid-column:3;grid-row:1;font-style:normal}
.receipt .total b{font:400 54px/1 Gloock,Georgia,serif}
@media(max-width:900px){.tgrid{grid-template-columns:1fr;gap:28px}}
'''

def big(bar):
    def chk(v,c,h,t): return f'<div class="chk {c}"><b>{v}</b><div><h2>{h}</h2><p>{t}</p></div></div>'
    return f'''<main class="view history" id="v-bigstore" hidden>
<section class="split asphalt">{bar}<img src="images/lots.jpg" width="1400" height="1400" alt="Seen from above: a car park packed solid outside one big store, and an empty one with a single red car outside a row of nine small shops.">
<div><h1>Is the big store eating the small one?</h1><p>It looks that way from the parking lot. We checked what the numbers back, and what they don’t.</p><p class="dated">Saturday, December 26, 2026</p></div></section>
<section class="checks">
{chk('Yes','y','Costco is getting busier','Sales at Costco’s Canadian stores grew 4.8 per cent this fall over a year earlier, with gas prices and currency taken out. That covers the 12 weeks to November 22. '+ext('https://investor.costco.com/news/news-details/2026/Costco-Wholesale-Corporation-Reports-First-Quarter-Fiscal-Year-2027-Operating-Results/','Costco’s own results'))}
{chk('Barely','p','More businesses are closing than opening','In January 5 per cent of Canadian businesses closed and 4.9 per cent opened. The count of active ones slipped by 1,584. That is the whole country and every kind of business, not Ottawa’s shops. '+ext('https://www150.statcan.gc.ca/n1/daily-quotidien/260429/dq260429e-eng.htm','Statistics Canada'))}
{chk('Partly','p','Downtown is full of empty shops','There were fewer of them last year, not more. The share standing empty fell from 9.1 per cent in 2024 to 7.6 in 2025. '+ext('https://pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=297742','City of Ottawa'))}
{chk('Not shown','n','One is causing the other','Nothing we found proves it. Costco’s figures are for all of Canada, not Ottawa, and we found no public count that separates independent shops from chains.')}
</section>
<article class="read">
<h2>What the city does about it</h2>
<p>Ottawa charges qualifying small businesses 15 per cent less property tax than other commercial property. Any change to that is council’s decision.</p>
<p class="hint">{ext('https://pub-ottawa.escribemeetings.com/filestream.ashx?DocumentId=307486','City tax policy report, 2026')}.</p>
<h2>What we still need</h2>
<p>We have not yet spoken to a shop owner, a landlord or Costco. If you run a shop in Ottawa, tell us what changed this year: rent, customers, staff, or the road outside.</p>
<p><a href="#cases">Open a case</a></p>
<p class="hint">Drafted with AI from the sources linked above; no editor has reviewed it. We read the Statistics Canada, Costco and vacancy figures in excerpts, not in the full reports, and will check them there before this runs.</p>
</article></main>
'''
CSS+='''/* the checked story */
.asphalt{background:ASPH;color:var(--cream)}.split .dated{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.checks{display:grid}.chk{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.6fr);gap:20px 48px;padding:44px max(20px,3.9vw);align-items:start}
.chk>b{font:400 clamp(58px,8.4vw,136px)/.86 Gloock,Georgia,serif;letter-spacing:-.03em}.chk h2{font-size:clamp(29px,3vw,48px);line-height:1.03;letter-spacing:-.018em;margin-bottom:12px}.chk p{max-width:34em;font-size:clamp(18px,1.5vw,23px);line-height:1.42}
.chk.y{background:var(--green)}.chk+.chk{margin-top:14px}.chk.p{background:#F6B81F}.chk.n{background:var(--ice)}
@media(max-width:700px){.split.asphalt{padding-bottom:104vw}.chk{grid-template-columns:1fr;padding:32px 20px}}
/* find a call */
.finder{background:var(--ice);padding:64px max(20px,3.9vw) 76px}.finder h2{font-size:clamp(34px,4.4vw,66px);line-height:1;letter-spacing:-.02em}.finder>p{max-width:36em;margin:14px 0 24px}
.fbar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:10px}.fbar input{flex:1 1 280px;min-height:52px;padding:0 16px;border:2px solid var(--deep);border-radius:8px;background:#fff;color:var(--ink);font:400 19px/1.3 Newsreader,Georgia,serif}
.fbar button,.fmore{min-height:52px;padding:0 20px;border:2px solid var(--deep);border-radius:26px;background:none;color:var(--deep);font:600 16px/1 "Schibsted Grotesk",Arial,sans-serif;cursor:pointer}.fbar button[aria-pressed=true]{background:var(--deep);color:var(--cream)}
.fbar input:focus-visible{outline:3px solid var(--red);outline-offset:2px}#f-count{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
#f-list{list-style:none;margin:14px 0 22px;padding:0}#f-list li{display:grid;grid-template-columns:118px minmax(0,1fr);gap:4px 24px;padding:16px 0;border-top:1px solid #8FA9B4}#f-list b{font:400 25px/1.1 Gloock,Georgia,serif}#f-list b small{display:block;font:500 14px/1.4 "Schibsted Grotesk",Arial,sans-serif}#f-list a{font-size:20px;line-height:1.28;overflow-wrap:anywhere}#f-list span{display:block;font:500 15px/1.4 "Schibsted Grotesk",Arial,sans-serif;color:#44545C;margin-top:4px}
@media(max-width:480px){#f-list li{grid-template-columns:82px minmax(0,1fr);gap:4px 14px}}
'''
FINDER='''<section class="finder"><h2>Find one you could bid on</h2><p>This list holds 44 of the 62 calls that do not require a place on an approved list. We copied it from the federal file on December 26 and shortened some titles. Closed calls drop off by themselves.</p>
<div class="fbar"><input id="f-q" type="search" placeholder="roof, envelopes, security" aria-label="Search the calls"><button type="button" data-k="" aria-pressed="true">All</button><button type="button" data-k="g" aria-pressed="false">Goods</button><button type="button" data-k="s" aria-pressed="false">Services</button><button type="button" data-k="c" aria-pressed="false">Construction</button></div>
<p id="f-count" aria-live="polite"></p><ul id="f-list"></ul><button type="button" class="fmore" id="f-more">Show all</button></section>
'''
