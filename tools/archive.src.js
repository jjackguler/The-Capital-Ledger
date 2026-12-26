// A photograph for the day. Edwin Lester Brittain of Ottawa wrote the date on his pictures; the Canadian Museum of History
// put them on Wikimedia Commons under CC BY-SA 4.0. They are shown from there, whole and unretouched, with their credit.
{
const D=@@DATA@@;
const B=globalThis.Bulletin,M=['January','February','March','April','May','June','July','August','September','October','November','December'];
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
const link=(h,x)=>{const a=el('a','',x);a.href=h;return a};
const L=D.map(([date,id,f,w,h,head,text])=>{const n=`${f}%28PR2004-${id}%29.jpg`,file=n.split('/').pop();return{date,md:date.slice(5),y:date.slice(0,4),day:M[+date.slice(5,7)-1]+' '+ +date.slice(8),w,h,head,text,id,
 src:'https://upload.wikimedia.org/wikipedia/commons/'+n,page:'https://commons.wikimedia.org/wiki/File:'+file,title:decodeURIComponent(f.split('/').pop()).replace(/_/g,' ').trim().replace(/,$/,'')}}).sort((a,b)=>a.md.localeCompare(b.md)||a.y-b.y);
const by=id=>L.find(p=>p.id===id);
function photo(p,eager){const f=el('div','ph'),i=el('img');i.width=p.w;i.height=p.h;i.alt='Archive photograph: '+p.title+'.';i.loading=eager?'eager':'lazy';i.decoding='async';i.referrerPolicy='no-referrer';f.style.aspectRatio=p.w+'/'+p.h;
 i.onerror=()=>{f.classList.add('gone');const d=el('p');d.append('The photograph could not be loaded here. ',link(p.page,'See it at Wikimedia Commons'),'.');f.replaceChildren(d)};i.src=p.src;f.append(i);return f}
function credit(p){const c=el('p','cr');c.append('Photograph: Edwin Lester Brittain, Canadian Museum of History, ',link(p.page,'PR2004-'+p.id),'. ',link('https://creativecommons.org/licenses/by-sa/4.0/','CC BY-SA 4.0'),'.');return c}
const md=B.localNow().slice(5,10);let at=L.findIndex(p=>p.md===md);const exact=at>=0;
if(!exact){at=L.findLastIndex(p=>p.md<md);if(at<0)at=L.length-1}
const home=at,big=document.getElementById('day');
function show(i,move){at=(i+L.length)%L.length;const p=L[at];
 const t=el('div','dt');t.append(el('p','wh',at===home?(exact?'On this day':'The closest page to today'):p.md<md?'Earlier in the calendar':'Later in the calendar'),el('p','dd',p.day),el('p','yy',p.y),el('h2','',p.head),el('p','tx',p.text));
 const n=el('div','nv');for(const [k,x] of [[-1,'Earlier day'],[1,'Later day']]){const b=el('button','',x);b.type='button';b.onclick=()=>show(at+k,1);n.append(b)}
 if(at!==home){const b=el('button','','Back to today');b.type='button';b.onclick=()=>show(home,1);n.append(b)}
 t.append(n);const f=el('figure');f.append(photo(p,true),credit(p));big.replaceChildren(f,t);big.dataset.o=p.w>p.h?'l':'p';if(move)big.classList.add('turn'),setTimeout(()=>big.classList.remove('turn'),30);
 strip()}
function strip(){const s=document.getElementById('days');if(!s)return;s.replaceChildren(...[1,2,3,4,5].map(k=>{const p=L[(at+k)%L.length],b=el('button');b.type='button';b.onclick=()=>{show(at+k,1);big.scrollIntoView({block:'start'})};b.append(photo(p),el('b','',p.day+', '+p.y),el('span','',p.head));return b}))}
let done=false;const go=()=>{if(done)return;done=true;if(big)show(home);
 document.querySelectorAll('[data-ph]').forEach(e=>{const p=by(e.dataset.ph);if(!p)return;const f=el('figure');const c=el('figcaption');c.append(el('b','',e.dataset.t||p.day+', '+p.y),el('span','',p.text));f.append(photo(p),c,credit(p));e.replaceChildren(f)})};
const v=document.getElementById('v-history');if(v){if(!v.hidden)go();new MutationObserver(()=>v.hidden||go()).observe(v,{attributes:true,attributeFilter:['hidden']})}
const f=document.getElementById('today-ph');if(f){const p=L[home],a=el('div','dt');a.append(el('p','wh',exact?'On this day in '+p.y:p.day+', '+p.y),el('h2','',p.head),el('p','tx',p.text),credit(p));const g=el('figure');g.append(photo(p));f.replaceChildren(g,a)}
}
