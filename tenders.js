// Find a call: federal calls for the capital region, open to any qualified bidder.
// Copied by hand from CanadaBuys' open tender file on 2026-12-26 (Open Government Licence - Canada).
// Each line: closing date | g goods, s services, c construction | title | buyer | notice number.
// Closing dates in that file are in UTC-05:00 all year (noted in Bid Buddy, where the first version of this search was built).
{
const CALLS=`27-01-04|g|Handheld Raman Spectrometer and Accessories|RCMP|cb-911-90348864
27-01-04|s|Ottawa Airport Operations and Facilities Management|Global Affairs|ws5703372389-doc5965667788
27-01-04|s|Access Control and Intrusion Detection Services|Canada Revenue Agency|cb-435-94227930
27-01-05|g|Engraving System|National Defence|cb-472-80712997
27-01-05|g|Class 5 Medium-Duty Truck with Van Body|Canada Revenue Agency|ws5956935098-doc5992030522
27-01-06|g|Heavy-Duty Tire Changing Machine|National Defence|cb-759-71617052
27-01-06|g|Asset Tracer Locker Management System or equivalent|RCMP|cb-910-51773816
27-01-06|g|Alternative Voting Methods (AVM) – Various Envelopes|Elections Canada|cb-523-34220148
27-01-06|g|FTIR Spectrometer and FT-Raman Spectrometer Module|Canada Border Services Agency|ws5530498558-doc6025136027
27-01-06|g|Briquetting Press|Natural Resources|ws5856773631-doc5990259340
27-01-06|s|Digitization Services (standing offer refresh)|Public Works|ws3991178614-doc5935815036
27-01-07|s|Bearskin Cap Repair Services for the Ceremonial Guard|National Defence|cb-435-42551331
27-01-07|s|Office Relocation and Accommodation Support Services|Nuclear Safety Commission|cb-710-59138729
27-01-07|c|Bridges Rehabilitation, Rockcliffe and Richmond|National Capital Commission|cb-776-64300264
27-01-07|s|Municipal Engineering Services (standing offer)|Public Works|ws5685695547-doc6007280648
27-01-07|s|Intrusion Alarm Monitoring, Repair and Maintenance|Canada Border Services Agency|cb-661-47864322
27-01-08|g|Portable Fibre Optic Coupled Raman Microscope|Parks Canada|ws6030333133-doc6036767545
27-01-08|g|Transport Cases|National Defence|cb-270-24541455
27-01-08|g|Document Verification Tools|Canada Border Services Agency|ws6030377491-doc6046745913
27-01-11|g|16 ft Cutaway Van|Public Works|ws5965754105-doc5981063096
27-01-11|s|Technical Architects|National Defence|cb-812-35413255
27-01-11|s|Cost Analysis of Single and Dual Exit 3–6 Storey Residential Buildings|National Research Council|cb-752-50547150
27-01-12|s|Booklet of Special Ballots|Elections Canada|cb-148-34030184
27-01-12|g|Laboratory Jaw Crusher Unit|Natural Resources|ws5998112936-doc6000370045
27-01-12|c|New Diptera Collections Consolidation Unit, Central Experimental Farm|Agriculture and Agri-Food|cb-387-2651855
27-01-12|s|AVM Envelopes|Elections Canada|cb-782-99791419
27-01-12|s|Data on the presence of Canadian content on streaming platforms|CRTC|cb-819-14781001
27-01-13|g|Power Systems and Enclosures for Geophysical Stations|Natural Resources|ws5935152887-doc6039803179
27-01-14|c|Terminal A Roof Replacement|Public Works|ws5676774866-doc5676802430
27-01-15|g|Two-horse Landau Carriage|RCMP|ws5967400952-doc5967443537
27-01-18|s|Physical Security Compliance Project|Indigenous Services|cb-615-32438176
27-01-18|s|User’s Guide for National Building Code Part 3|National Research Council|cb-757-66645593
27-01-19|c|Permeable Reactive Barrier at 335 River Road|Public Works|ws5762930164-doc5979192369
27-01-19|g|X-Ray Scanning Vehicles|RCMP|ws6027218230-doc6027219005
27-01-20|c|Elevator Modernization at 580 Booth Street|Public Works|ws5940349738-doc5940371210
27-01-21|s|C.D. Howe Building Garage Repairs|Public Works|ws6011025961-doc6011038862
27-01-25|s|Waste Audit Services|Public Works|ws5840867473-doc6036197901
27-01-25|g|Tactical Combat Casualty Care Simulators|National Defence|cb-721-4035566
27-01-25|g|Air Cushion Vehicle|Canadian Coast Guard|ws5979255915-doc6003415999
27-01-28|g|CO2 Nitrogen|Natural Resources|ws6048452266-doc6049089955
27-01-29|s|Electrical Support Services|Canadian Heritage|cb-162-50094669
27-01-29|s|1495 Heron Road, Construction Manager|Build Canada Homes|cb-27-15772048
27-02-01|s|Moving Services to support Workplace Services|Indigenous Services|cb-61-10732656
27-02-09|c|1495 Heron Road, Site Servicing Contractor|Canada Lands Company|cb-378-33439647`.split('\n').map(l=>{const [d,k,t,b,r]=l.split('|');return {d:'20'+d,k,t,b,r}});
const KIND={g:'Goods',s:'Services',c:'Construction'},M=['Jan.','Feb.','March','April','May','June'],$=i=>document.getElementById(i),btns=[...document.querySelectorAll('.fbar button')];
const today=new Date(Date.now()-5*36e5).toISOString().slice(0,10),open=CALLS.filter(c=>c.d>=today);let k='',all=false;
const el=(t,x)=>{const e=document.createElement(t);if(x!=null)e.textContent=x;return e};
function draw(){
 const words=$('f-q').value.toLowerCase().split(/[\s,]+/).filter(Boolean),hit=open.filter(c=>(!k||c.k===k)&&words.every(w=>(c.t+' '+c.b+' '+KIND[c.k]).toLowerCase().includes(w))),show=all?hit:hit.slice(0,8);
 $('f-count').textContent=!open.length?'Every call on this copy has closed.':hit.length?`${hit.length} open ${hit.length===1?'call':'calls'}`:'No call matches. Try one plain word, such as repair or van.';
 $('f-list').replaceChildren(...show.map(c=>{const li=el('li'),b=el('b',M[+c.d.slice(5,7)-1]+' '+(+c.d.slice(8))),n=Math.round((Date.parse(c.d)-Date.parse(today))/864e5),d=el('div'),a=el('a',c.t);b.append(el('small',n===0?'closes today':n===1?'1 day left':n+' days left'));a.href='https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/'+c.r;d.append(a,el('span',c.b+', '+KIND[c.k].toLowerCase()));li.append(b,d);return li}));
 $('f-more').hidden=all||hit.length<=8;$('f-more').textContent=`Show all ${hit.length}`;
}
$('f-q').addEventListener('input',draw);$('f-more').onclick=()=>{all=true;draw()};
btns.forEach(b=>b.onclick=()=>{k=b.dataset.k;all=false;btns.forEach(x=>x.setAttribute('aria-pressed',x===b));draw()});draw();
}
