# Questions put to public numbers: jobs, rent, recalls, AI in government. Each names its source in the sentence.
import front as F
SC='https://www150.statcan.gc.ca/n1/daily-quotidien/'; RC='https://recalls-rappels.canada.ca/en/alert-recall/'
CUPS='Seen from above: forty-seven coffee mugs on a green table. Thirty-seven are full and ten are empty.'
KEYS='Seen from above: a pale key and a red key on a yellow ground, with a blue river between them.'
GIFTS='Seen from above: twenty-five wrapped boxes in rows. One of them is red.'
F.S.update(
jobs=('Ottawa added 18,500 jobs. So why are more people out of work?','Because even more people came looking. Statistics Canada’s table shows both sides of the race.'),
rent=('Is rent in Ottawa coming down?','It was. Since the winter, the price on the listings has crept back up. Across the river, two bedrooms are advertised for $650 less.'),
recalls=('Is one of these under your tree?','Health Canada posted or updated 31 product warnings in the first 24 days of December. Eight were filed under toys and games. Here is what to look for.'),
robots=('What does the government ask AI to do?','We read all 412 entries in the federal register. It sums up letters to a minister, matches faces at tax time and helps draft the government’s own statistics bulletin.'),
groceries=('Are groceries getting cheaper?','Chicken is. Most of the cart is not, but its price is rising more slowly.'))
VIEWS=dict(jobs='Why are more people out of work?',rent='Is rent in Ottawa coming down?',recalls='Is one of these under your tree?',robots='What does the government ask AI to do?')
im=lambda f,a:f'<img src="images/{f}.jpg" width="1400" height="1400" alt="{a}">'
IM=dict(jobs=F.im('images/cups.jpg',CUPS),rent=F.im('images/keys.jpg',KEYS),recalls=F.im('images/gifts.jpg',GIFTS))
def rows(c,l,m,f): return '<div class="rows">'+''.join(f'<div>{a}<span><i style="--v:{v/m:.3f};--c:{"#B3260F" if a.startswith(("Ottawa","Fall")) else c}"></i>{f(v)}</span></div>' for a,v in l)+'</div>'
def jobs(bar,srcs):
    assert (37+10)*500==23500 and round(684.1-18.5,1)==665.6
    return f'''<main class="view tale" id="v-jobs" hidden>
{F.cover('jobs',bar,F.G['jobs'],*F.S['jobs'],' lived')}
<article class="read"><p>The explanation sits in a table Statistics Canada released on December 4. On the Ontario side of the Ottawa–Gatineau area, about 684,100 people were working in November, or 18,500 more than a year earlier. But the labour force grew by 23,600. About 57,200 people were out of work and looking, up by 5,000.</p>
<p>The result is an unemployment rate of 7.7 per cent, according to the agency. It was 7.3 per cent a month before and a year before.</p>
</article>
<figure class="count"><div class="pic"><img src="images/cups.jpg" width="1120" height="1120" alt="{CUPS}" loading="lazy"></div><figcaption><h2>Count the mugs</h2><p>Together they are the people Ottawa’s workforce gained in a year, 500 to a mug. The 37 full ones match the jobs the area added. The ten empty ones match the rise in people looking for work and not finding it.</p></figcaption></figure>
<article class="read"><h2>Isn’t it getting better?</h2>
<p>Across Canada, yes. The national rate fell to 6.4 per cent in November. The agency gives an unhappy reason for part of the drop: fewer people were searching. In Ontario the rate hardly moved, at 7.2 per cent.</p>
<h2>Out of work, by city</h2>
{rows('#1B7354',[('Hamilton',8.3),('Ottawa, Ontario side',7.7),('Toronto',7.4),('Montréal',6.9),('Calgary',6.9),('Gatineau, Quebec side',6.4),('Québec City',3.7)],8.3,lambda v:f'{v}%')}
<p class="hint">Share of the labour force without a job and looking, average of the three months to November 2026. Source: Statistics Canada.</p>
<h2>Is it the public service?</h2>
<p>We can’t say so from these numbers. Canada has 125,000 fewer public-sector employees than in May, Statistics Canada reports, and most of the decline is in public administration and education. The release does not say how many of those jobs were in Ottawa.</p>
<h2>How sure are they?</h2>
<p>Not completely, and the agency says so. The figures come from a survey. Its standard error on Ottawa’s rate is 0.4 points, the same size as the rise, so some of that rise may be noise. City figures are also three-month averages, and the national one is a single month. They should not be laid side by side as if they were the same thing.</p>
<p>The next release will tell us more. If you are looking for work here, <a href="#cases">tell us how the search is going</a>.</p></article>
{srcs([('Statistics Canada: Labour Force Survey, November 2026',SC+'261204/dq261204a-eng.htm'),('Statistics Canada: the table for metropolitan areas',SC+'261204/t007a-eng.htm')])}
<a class="next" href="#rent">Next: is rent in Ottawa coming down?</a></main>'''
def rent(bar,srcs):
    assert 2380-1730==650 and 650*12==7800
    d=lambda v:f'${v:,}'
    return f'''<main class="view tale" id="v-rent" hidden>
{F.cover('rent',bar,F.G['rent'],*F.S['rent'],' lived')}
<article class="read"><p>Early in 2025, a two-bedroom apartment in Ottawa was advertised for $2,490 a month on average. A year later it was $2,350, a drop of 5.6 per cent, according to Statistics Canada.</p>
<p>Then it turned. The spring figure was $2,360. The latest, for July to September, is $2,380.</p>
<h2>What the listings ask in Ottawa</h2>
{rows('#0B2A3B',[('Winter 2025',2490),('Winter 2026',2350),('Spring 2026',2360),('Summer 2026',2380)],2490,d)}
<p class="hint">Average advertised rent for a two-bedroom apartment, by quarter. We have left out the quarters we could not read. Source: Statistics Canada.</p>
<p>Thirty dollars in two quarters is small, and it may be nothing. The agency does not adjust for quality, so a season with more new buildings on the market can lift the average by itself.</p>
<h2>And across the river?</h2>
<p>In Gatineau, the same agency puts the advertised price of two bedrooms at $1,730. The gap is $650 a month, or $7,800 a year. Before you call a mover, remember that the province changes too, and with it your taxes, your health card and your lease.</p>
{rows('#0B2A3B',[('Vancouver',3050),('Toronto',2680),('Victoria',2630),('Ottawa',2380),('All large cities',2130),('Gatineau',1730)],3050,d)}
<p class="hint">Average advertised rent for a two-bedroom apartment, summer 2026. Source: Statistics Canada.</p>
<h2>Why doesn’t my rent feel lower?</h2>
<p>Because these are prices for people who are moving. Tenants who stay put are measured separately. Across the country their average rent for two bedrooms was $1,710, up 5.6 per cent in a year, while the advertised price fell 4.1 per cent.</p>
<p>What do Ottawa tenants pay today, on average? We looked. The space for that number is blank in the agency’s latest chart. It was held back in the spring as well.</p></article>
{srcs([('Statistics Canada: rents, third quarter of 2026',SC+'261216/dq261216c-eng.htm'),('Statistics Canada: rents, second quarter of 2026',SC+'260909/dq260909c-eng.htm'),('Statistics Canada: rents, first quarter of 2026',SC+'260609/dq260609c-eng.htm'),('Statistics Canada: rents, 2019 to early 2025',SC+'250625/dq250625b-eng.htm')])}
<a class="next" href="#groceries">Next: are groceries getting cheaper?</a></main>'''
G=[('Funkee and Stretchee sand-filled animals','The ORB Factory','Five toys. Check the lot number: 2472391A, 2152491A or 3102491A.','Asbestos above trace amounts. The federal environment department ordered the recall.','Stop using it. Return it to the ORB Factory for a refund by April 30, 2027.','orb-factory-toys-recalled-due-asbestos-contamination'),
('Baby rattle and teether set','Sold by Shein','Seven pastel toys. The number sk25070936134444119 is on the label.','Small parts a baby can choke on.','Throw it out so nobody can use it, and ask Shein for a refund: 888-971-5568.','baby-rattle-and-teether-toy-set-recalled-due-choking-hazard'),
('Sloth stuffed animal','Ding Da, sold by Panda Mart','Brown fur, cream face, pink tag. UPC 1 911820 042547.','The hard eyes and nose come off. A small child can choke on them.','Take it away from children. Return it to Panda Mart for a refund: 416-757-5557.','ding-da-sloth-stuffed-animal-toy-recalled-due-choking-hazard'),
('Wooden maze box with carrots','Beitawanze, sold by Panda Mart','Orange carrots, a blue wand. Item BTE-042, UPC 6 920251 000427.','Small parts and sharp edges.','Take it away from children. Throw it out or return it to Panda Mart for a refund.','beitawanze-maze-box-recalled-due-choking-and-laceration-hazards'),
('Pink toy xylophone','Baby Toys, sold by Panda Mart','Eight metal bars, eight piano keys. Item X2914005, UPC 1 911829 140053.','Small parts and sharp edges.','Take it away from children. Throw it out or return it to Panda Mart for a refund.','baby-toys-xylophone-recalled-due-choking-and-laceration-hazards'),
('Fidget bracelet or necklace with magnets','Magnicore Laboratories','Original, gold-plated, or a custom necklace.','The magnets can come loose. Swallowing more than one can tear the bowel.','Stop wearing it and ask the maker for a refund.','magnicore-laboratories-llc-fidget-bracelet-recalled-due-ingestion-hazard'),
('Youth snowmobile helmet','509, also sold for Polaris','“Tactical 2.0” on the back and on the side of the visor, in youth sizes.','A chemical hazard, the notice says.','Stop using it and throw it out so nobody else can wear it.','509-youth-tactical-20-helmets-and-509-polaris-youth-tactical-20-helmets-recalled-due'),
('Blender cups','NutriBullet 600 and 900 series','Run a finger around the rim. Look for a dent or a notch.','A damaged cup can burst off the blade. Five people in Canada have been hurt.','Don’t use a damaged cup. Send a photo to the company for a free new one: 1-866-204-6110.','nutribullet-600-and-900-series-personal-blending-cups-recalled-due-burn-and-laceration')]
def recalls(bar,srcs):
    li=''.join(f'<li><h3>{n}</h3><p class="by">{b}</p><dl><dt>Look for</dt><dd>{l}</dd><dt>The danger</dt><dd>{d}</dd><dt>What to do</dt><dd>{w}</dd></dl><a href="{RC+u}">Read the recall</a></li>' for n,b,l,d,w,u in G)
    return f'''<main class="view tale" id="v-recalls" hidden>
{F.cover('recalls',bar,im('gifts',GIFTS),*F.S['recalls'])}
<article class="read"><p>Most of these are rare. Panda Mart told Health Canada it sold 198 of the xylophones and 235 of the sloths, in all of Canada. But a recalled toy is not a problem on average. It is a problem in one living room.</p>
<p>So here is a short list, taken from the department’s notices. We chose the ones most likely to have been wrapped, and one that is probably already on your counter.</p></article>
<ol class="rec">{li}</ol>
<article class="read"><h2>Has anyone been hurt?</h2><p>Not by the rattle set, the sloth, the maze box, the xylophone or the magnets, according to the reports the companies had received in Canada when each notice went up. The blender cups are the exception.</p>
<h2>Can I give it away?</h2><p>No. Passing on a recalled product is against the law in Canada, the department reminds people, and that includes doing it for free. Leave it out of the donation box.</p>
<h2>What is not here</h2><p>This is our selection, not the whole list. Food and medicine have recalls of their own. <a href="https://recalls-rappels.canada.ca/en">Search the full list by name</a>. If something has hurt you, each notice links to a form that tells Health Canada.</p></article>
{srcs([('Health Canada: recalls and safety alerts','https://recalls-rappels.canada.ca/en')]+[(n,RC+u) for n,_,_,_,_,u in G])}
<a class="next" href="#health">Next: which number do you call?</a></main>'''
AI=[('Already at work',160,'#EC432B'),('Being built or tested',182,'#FFBA2C'),('Retired',28,'#7FA6B8'),('Does not say',42,'#F4EADB')]
def robots(bar,srcs):
    assert sum(n for _,n,_ in AI)==412
    REG='https://open.canada.ca/data/en/dataset/fcbc0200-79ba-4fa4-94a6-00e32facea6b'
    return f'''<main class="view tale" id="v-robots" hidden>
<section class="reg">{bar}<h1>{F.S['robots'][0]}</h1><p>{F.S['robots'][1]}</p><p class="dated">Saturday, December 26, 2026</p>
<div class="sq412" role="img" aria-label="412 squares, one for each entry in the register: 160 at work, 182 being built or tested, 28 retired, 42 that do not say.">{''.join(f'<i style="--c:{c}"></i>'*n for _,n,c in AI)}</div>
<ul>{''.join(f'<li><i style="--c:{c}"></i><b>{n}</b> {t}</li>' for t,n,c in AI)}</ul></section>
<article class="read"><p>If you write to the minister of industry, a machine may read you first. The department uses AI to summarize the letters in both languages and to route them, according to the register. The entry expects up to 5,500 emails a year and a saving of 24 working days. People still check the result, it says.</p>
<p>The register is the government’s own list of its AI, kept by the Treasury Board. We used the version dated April 2026.</p>
<h2>What else does it do?</h2>
<ul class="does"><li><b>It checks that you are you.</b> The Canada Revenue Agency compares your face with your ID on your phone, so you can skip a code that took up to ten days to arrive by mail.</li>
<li><b>It reads handwriting.</b> Veterans Affairs uses it to pull details from service health records when someone claims a disability benefit. The library used it to index about 10 million names in the 1931 census.</li>
<li><b>It listens.</b> The RCMP turns recordings into transcripts, which staff then correct.</li>
<li><b>It writes.</b> Statistics Canada lists a tool that helps draft The Daily, the bulletin that carries the job, rent and grocery numbers in today’s paper. The entry does not say which articles it has worked on.</li></ul>
<h2>Is it talking to me?</h2>
<p>Mostly it is talking to public servants. Of the 160 systems at work, 136 list government employees as their main users. Twenty-two list the public, alone or alongside staff.</p>
<h2>Does it use my information?</h2>
<p>Thirty-seven of the 160 do, by the register’s own count. Another 35 leave that question blank. The Treasury Board calls this an early version, put together from older documents, and says not every entry is complete. A better one is promised.</p>
<h2>Now they would like you to learn it</h2>
<p>On December 14 the government opened a free course called AI for All: Essentials for Canadians. It has six chapters, in English and French, and covers privacy and false information as well as how to use the tools. The national strategy it belongs to cites a study in which 24 per cent of Canadians said they had ever had any AI training. It wants 60 per cent of businesses using AI by 2034.</p>
<p>We should answer the question too. This story was drafted with AI from the register, and no editor has reviewed it yet.</p></article>
{srcs([('Treasury Board: the federal AI register',REG),('Government of Canada: the national strategy, AI for All','https://ised-isde.canada.ca/site/ised/en/canadas-national-artificial-intelligence-strategy-ai-all'),('The free course','https://canadians.ailiteracyforall.ca/')])}
<a class="next" href="#jobs">Next: why are more people out of work?</a></main>'''
GROC=('groceries','#0B2A3B','cream',*F.S['groceries'],
 ['Fresh or frozen chicken cost 1.2 per cent less in November than a year before, according to Statistics Canada. Pork was down 0.6 per cent. That is the good news.',
  'Beef was up 5.1 per cent, though its climb has slowed for five months in a row. Tomatoes jumped 20.3 per cent. The agency blames poor growing weather in the countries that sell them to us.',
  'Put it all in one cart and the bill was 1.5 per cent higher than last November. In October the rise was 2 per cent. Slower is not the same as cheaper: the price still went up, just by less.',
  'That is why the number on the news and the number on your receipt can disagree. Since November 2020, the agency says, grocery prices have risen by 33 per cent. A slow year does not give that back.',
  'Gasoline did fall. It cost 13.6 per cent less in November than in October, and still 11.1 per cent more than a year earlier.',
  'These are figures for all of Canada. We have not found a separate grocery number for Ottawa. Kept your receipts? <a href="#cases">Send us two from the same store</a>, a year apart.'],
 [('Statistics Canada: Consumer Price Index, November 2026',SC+'261214/dq261214a-eng.htm')])
def pages(bar,srcs): return '\n'.join(f(bar,srcs) for f in (jobs,rent,recalls,robots))
CSS='''/* questions put to public numbers */
.count{margin:0;padding:clamp(20px,3vw,48px) max(20px,3.9vw) 0;display:grid;grid-template-columns:1.2fr 1fr;gap:28px max(32px,3.9vw);align-items:end;max-width:1240px}.count .pic{position:relative}.count img{display:block;width:100%;height:auto}.count h2{font-size:clamp(30px,3vw,46px)}.count p{margin-top:12px;font-size:clamp(19px,1.6vw,23px);line-height:1.45}@media(max-width:700px){.count{grid-template-columns:1fr}}
.rec{list-style:none;margin:0;padding:clamp(28px,3vw,48px) max(20px,3.9vw) 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:48px max(28px,2.6vw)}
.rec li{border-top:3px solid #B3260F;padding-top:14px;display:flex;flex-direction:column}.rec h3{font-size:27px;line-height:1.14}.rec .by{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif;margin-top:6px;color:#4A403A}
.rec dl{margin:14px 0 14px;font-size:18px;line-height:1.4}.rec dt{font:700 16px/1.3 "Schibsted Grotesk",Arial,sans-serif;margin-top:10px}.rec dd{margin:2px 0 0;overflow-wrap:anywhere}.rec a{margin-top:auto;font:700 17px/1.3 "Schibsted Grotesk",Arial,sans-serif;color:#B3260F;text-underline-offset:4px}
.reg{background:#0B2A3B;color:#FFF6E9;padding-bottom:clamp(40px,5vw,72px)}.reg h1{padding:clamp(40px,5vw,76px) max(20px,3.9vw) 0;font-size:clamp(42px,6.8vw,104px);line-height:1.03;max-width:12em}.reg>p{padding:20px max(20px,3.9vw) 0;font-size:clamp(20px,2vw,30px);line-height:1.36;max-width:32em}.reg>.dated{font:600 16px/1.4 "Schibsted Grotesk",Arial,sans-serif}
.sq412{display:grid;grid-template-columns:repeat(46,1fr);gap:clamp(2px,.35vw,6px);padding:clamp(32px,4vw,60px) max(20px,3.9vw) 0}.sq412 i{aspect-ratio:1;background:var(--c)}
.reg ul{list-style:none;margin:0;padding:26px max(20px,3.9vw) 0;display:flex;flex-wrap:wrap;gap:12px 36px;font:600 18px/1.3 "Schibsted Grotesk",Arial,sans-serif}.reg ul i{display:inline-block;width:16px;height:16px;background:var(--c);margin-right:10px;vertical-align:-1px}
.does{list-style:none;padding:0;margin:0 0 1.2em}.does li{margin:0 0 .8em}
@media(max-width:1100px){.rec{grid-template-columns:1fr 1fr}}@media(max-width:700px){.rec{grid-template-columns:1fr;gap:36px}.sq412{grid-template-columns:repeat(21,1fr);gap:3px}.reg ul{display:grid}}
'''
