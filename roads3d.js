// The traffic page: Ottawa's real roads as a small moving model. Loads three.js and the map only when the page is opened.
{
const stage=document.getElementById('stage'),view=document.getElementById('v-traffic');
if(stage&&view){
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,$=s=>stage.querySelector(s);
const PLACES={all:['Whole city',1,-6,0],down:['Downtown',.2,-2.35,36],kan:['Kanata',-17.6,6.6,64],bar:['Barrhaven',-3.6,13.6,64],orl:['Orléans',14.4,-7.4,64],air:['Airport',2.6,9.2,60]};
let last=null,started=false,api=null;
addEventListener('ledger:live',e=>{last=e.detail;api?.events(last)});
addEventListener('ledger:filter',e=>api?.filter(e.detail));
addEventListener('ledger:line',e=>api?.line(e.detail));
const load=u=>new Promise((ok,no)=>{const s=document.createElement('script');s.src=u;s.onload=ok;s.onerror=no;document.head.append(s)});
async function open(){if(started||view.hidden)return;started=true;
 try{await Promise.all([load('vendor/three.min.js').then(()=>{if(!window.THREE)throw 0}).catch(()=>load('https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js')),load('geo.js')]);api=build();if(last)api.events(last);stage.classList.add('on')}
 catch(e){console.warn('3D map unavailable',e);stage.classList.add('flat')}}
new MutationObserver(open).observe(view,{attributes:true,attributeFilter:['hidden']});open();

function build(){
const T=THREE,YEL='#F6B81F',INK='#130B08',box=$('.gl');
const R=new T.WebGLRenderer({antialias:true,powerPreference:'high-performance'});R.setPixelRatio(Math.min(devicePixelRatio||1,innerWidth<700?1.6:2));R.setClearColor(YEL);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;box.append(R.domElement);
const S=new T.Scene();S.fog=new T.Fog(YEL,300,900);const C=new T.PerspectiveCamera(34,1,.5,2500);
S.add(new T.HemisphereLight('#fff6e0','#c98a10',.72));const sun=new T.DirectionalLight('#fff',.75);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;S.add(sun,sun.target);
const parse=s=>s.split(';').filter(Boolean).map(l=>{let x=0,y=0;return l.split(' ').map((p,i)=>{const [a,b]=p.split(',').map(Number);x=i?x+a:a;y=i?y+b:b;return [x/10,-y/10]})});
const lam=c=>new T.MeshLambertMaterial({color:c});
const ground=new T.Mesh(new T.PlaneGeometry(4000,4000),new T.ShadowMaterial({opacity:.24}));ground.rotation.x=-Math.PI/2;ground.receiveShadow=true;ground.position.y=.05;
const base=new T.Mesh(new T.PlaneGeometry(4000,4000),new T.MeshBasicMaterial({color:YEL}));base.rotation.x=-Math.PI/2;S.add(base,ground);
// water
const wet=new T.MeshBasicMaterial({color:'#CFE4EC',side:T.DoubleSide,depthWrite:false}),bank=new T.LineBasicMaterial({color:'#7FA6B8',transparent:true,opacity:.75});
for(const p of parse(GEO.w)){const s=new T.Shape(p.map(q=>new T.Vector2(q[0],-q[1])));const m=new T.Mesh(new T.ShapeGeometry(s),wet);m.rotation.x=-Math.PI/2;m.position.y=.02;m.renderOrder=1;S.add(m);S.add(new T.Line(new T.BufferGeometry().setFromPoints(p.map(q=>new T.Vector3(q[0],.03,q[1]))),bank))}
// roads: the ribbon is widened in the shader, so it reads from any height
const U={k:{value:1},fa:{value:300},fb:{value:900}},ribbons=[];
function ribbon(lines,w,col,dash,y,order){const P=[],N=[],D=[],I=[];let n=0;for(const p of lines){let d=0;for(let i=0;i<p.length;i++){const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)],q=p[i];let dx=b[0]-a[0],dz=b[1]-a[1];const L=Math.hypot(dx,dz)||1;if(i)d+=Math.hypot(q[0]-p[i-1][0],q[1]-p[i-1][1]);for(const s of [-1,1]){P.push(q[0],y,q[1]);N.push(-dz/L*s,dx/L*s,s);D.push(d)}if(i<p.length-1)I.push(n,n+1,n+2,n+1,n+3,n+2);n+=2}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('nrm',new T.Float32BufferAttribute(N,3));g.setAttribute('d',new T.Float32BufferAttribute(D,1));g.setIndex(I);
 const m=new T.ShaderMaterial({side:T.DoubleSide,depthWrite:false,uniforms:{k:U.k,fa:U.fa,fb:U.fb,w:{value:w},c:{value:new T.Color(col)},fogc:{value:new T.Color(YEL)},dash:{value:dash?1:0}},
 vertexShader:'attribute vec3 nrm;attribute float d;uniform float k,w,fa,fb;varying float s,vd,f;void main(){s=nrm.z;vd=d;vec3 p=position;p.xz+=nrm.xy*w*k;vec4 m=modelViewMatrix*vec4(p,1.);f=clamp((-m.z-fa)/(fb-fa),0.,1.);gl_Position=projectionMatrix*m;}',
 fragmentShader:'uniform vec3 c,fogc;uniform float dash,k;varying float s,vd,f;void main(){vec3 o=c;if(dash>.5){if(abs(s)<.09&&fract(vd/(3.2*k))<.52)o=vec3(1.,.96,.91);}gl_FragColor=vec4(mix(o,fogc,f),1.);}'});
 const M=new T.Mesh(g,m);M.renderOrder=order;M.frustumCulled=false;S.add(M);ribbons.push(M)}
const hw=parse(GEO.m),tr=parse(GEO.t);
ribbon(parse(GEO.s),.16,'#D89A0C',0,.06,2);ribbon([...parse(GEO.c),...parse(GEO.r)],.22,'#CFE4EC',0,.055,1);ribbon(tr,.34,'#7A4E12',0,.07,3);ribbon(hw,.82,'#2B211C',1,.09,4);
// tall buildings
const B=GEO.b.split(' ').map(x=>x.split(',').map(Number)).filter(x=>x.length===6),city=new T.Group(),bm=new T.InstancedMesh(new T.BoxGeometry(1,1,1).translate(0,.5,0),lam('#fff'),B.length),tint=['#FFF6E9','#FFF6E9','#F4EADB','#FFD9CE','#EC432B','#0B2A3B','#FFFFFF'],O=new T.Object3D(),K=new T.Color();
B.forEach(([x,y,w,d,a,h],i)=>{O.position.set(x/10,0,-y/10);O.rotation.set(0,a*Math.PI/180,0);O.scale.set(w/100,h/100,d/100);O.updateMatrix();bm.setMatrixAt(i,O.matrix);bm.setColorAt(i,K.set(tint[(i*7+h)%tint.length]))});bm.castShadow=bm.receiveShadow=true;bm.frustumCulled=false;city.add(bm);
// the hill: a small stand-in for the Peace Tower, so you can find your way
{const st=lam('#8C6F4E'),cu=lam('#5E8C6E'),g=new T.Group(),b=(w,h,d,x,z,m)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,d),m);q.position.set(x,h/2,z);q.castShadow=true;g.add(q)};b(1.4,.24,.4,0,0,st);b(.5,.2,.9,-1.2,.6,st);b(.5,.2,.9,1.2,.6,st);b(.16,.92,.16,0,.2,st);const r=new T.Mesh(new T.ConeGeometry(.15,.34,4),cu);r.position.set(0,1.09,.2);r.rotation.y=Math.PI/4;r.castShadow=true;g.add(r);g.scale.setScalar(1.5);g.position.set(0,0,-27.4);g.rotation.y=.42;city.add(g)}
S.add(city);
// cars
const tracks=hw.map(p=>{const c=[0];for(let i=1;i<p.length;i++)c.push(c[i-1]+Math.hypot(p[i][0]-p[i-1][0],p[i][1]-p[i-1][1]));return {p,c,L:c[c.length-1]}}).filter(t=>t.L>8),all=tracks.reduce((s,t)=>s+t.L,0),NC=innerWidth<700?150:260,cars=[],cm=new T.InstancedMesh(new T.BoxGeometry(1,.55,.5).translate(0,.3,0),lam('#fff'),NC),cc=['#FFF6E9','#FFF6E9','#FFFFFF','#EC432B','#0B2A3B','#FFF6E9','#9DBECB'];
for(let i=0;i<NC;i++){let r=(i+.5)/NC*all,t=tracks[0];for(t of tracks){if(r<t.L)break;r-=t.L}cars.push({t,s:Math.min(r,t.L-.01),dir:i%2?1:-1,v:.75+((i*37)%50)/100,seg:0});cm.setColorAt(i,K.set(cc[i%cc.length]))}
cm.castShadow=true;cm.frustumCulled=false;S.add(cm);
// events
const cone=new T.Group();{const o=lam('#EC5B14'),w=lam('#FFF6E9'),m=(g,k,y)=>{const q=new T.Mesh(g,k);q.position.y=y;q.castShadow=true;cone.add(q)};m(new T.BoxGeometry(.95,.1,.95),o,.05);m(new T.CylinderGeometry(.24,.38,.42,20),o,.31);m(new T.CylinderGeometry(.16,.24,.26,20),w,.65);m(new T.CylinderGeometry(.05,.16,.34,20),o,.95)}
const gate=new T.Group();{const w=lam('#FFF6E9'),d=lam('#D8230F'),k=lam('#130B08'),b=(a,m,x,y,z=0,rz=0)=>{const q=new T.Mesh(new T.BoxGeometry(...a),m);q.position.set(x,y,z);q.rotation.z=rz;q.castShadow=true;gate.add(q)};for(const x of [-.62,.62]){b([.08,1,.08],k,x,.5,.12);b([.08,1,.08],k,x,.5,-.12)}for(const y of [.88,.46]){b([1.7,.27,.1],w,0,y);for(const x of [-.62,-.2,.22,.64])b([.2,.275,.11],d,x,y,.004)}const l=new T.Mesh(new T.SphereGeometry(.13,14,10),new T.MeshBasicMaterial({color:'#FF9A1F'}));l.position.set(.62,1.12,0);gate.add(l)}
const ghost=lam('#FFF6E9'),beam=new T.MeshBasicMaterial({color:'#C81E0B',transparent:true,opacity:.42,depthWrite:false}),red=lam('#D8230F'),ringM=new T.MeshBasicMaterial({color:'#C81E0B',transparent:true,opacity:.8,side:T.DoubleSide,depthWrite:false});
let marks=[],bad=[],only='';const evG=new T.Group();S.add(evG);
const wx=lon=>(lon+75.70)*781,wz=lat=>-(lat-45.40)*1112;
function events(d){evG.clear();marks=(d.events||[]).filter(e=>e.lon&&e.lat).map(e=>{const g=new T.Group();if(e.type==='INCIDENT'){const b=new T.Mesh(new T.CylinderGeometry(.16,.16,9,12),beam);b.position.y=4.5;const s=new T.Mesh(new T.SphereGeometry(.42,20,16),red);s.position.y=.5;s.castShadow=true;const r=new T.Mesh(new T.RingGeometry(.8,1,40),ringM);r.rotation.x=-Math.PI/2;r.position.y=.12;g.add(b,s,r);g.ring=r}else{const kd=globalThis.Bulletin.read(e).kind,c=(kd==='closed'?gate:cone).clone();if(kd==='night')c.traverse(m=>{if(m.material)m.material=ghost});g.add(c)}g.position.set(wx(e.lon),.1,wz(e.lat));g.e=e;g.r=globalThis.Bulletin.read(e);g.visible=!only||g.r.kind===only;evG.add(g);return g});flags();bad=marks.filter(m=>m.e.type==='INCIDENT').map(m=>m.position);snow(/snow|flurr/i.test(d.weather?.sky||''))}
// snow, when the airport reports it
let flakes=null;function snow(on){if(on===!!flakes)return;if(!on){S.remove(flakes);flakes=null;return}const n=900,a=new Float32Array(n*3);for(let i=0;i<n;i++){a[i*3]=Math.random()-.5;a[i*3+1]=Math.random();a[i*3+2]=Math.random()-.5}flakes=new T.Points(new T.BufferGeometry().setAttribute('position',new T.BufferAttribute(a,3)),new T.PointsMaterial({color:'#fff',size:5,sizeAttenuation:false,fog:false}));flakes.frustumCulled=false;S.add(flakes)}
// names
const L=$('.names'),names=[['417',-7,5.7,1],['417',8.4,2.6,1],['416',-7.8,10.2,1],['174',10.4,-6.6,1],['Kanata',-17.6,7.4],['Barrhaven',-3.6,14],['Orléans',13.2,-5.6],['Downtown',1.2,-3.4],['Gatineau',-3.8,-9],['Airport',2.6,9.2],['Stittsville',-19.4,15.2],['Bank Street',4.6,5.2],['Vanier',3.2,-4]].map(([n,x,z,h])=>{const e=document.createElement('span');e.textContent=n;if(h)e.className='hw';L.append(e);return {e,v:new T.Vector3(x*10,.2,z*10),h}});
// crashes and closed roads carry their name on the map
function flags(){for(let i=names.length-1;i>=0;i--)if(names[i].m){names[i].e.remove();names.splice(i,1)}const seen=new Set();for(const m of [...marks].reverse()){if(!/crash|closed/.test(m.r.kind)||seen.has(m.r.street))continue;seen.add(m.r.street);const e=document.createElement('span');e.className='flag '+m.r.kind;e.textContent=(m.r.kind==='crash'?m.r.label+': ':'Closed: ')+m.r.street;L.append(e);names.unshift({e,v:m.position,m})}names.sort((a,b)=>(b.m?.r.kind==='crash')-(a.m?.r.kind==='crash'))}
function filter(k){only=k;marks.forEach(m=>m.visible=!only||m.r.kind===only);pick(null);goal=wide();if(calm)now={...goal}}
const tag=$('.tag');let sel=null;
// camera
const wide=()=>{const a=box.clientWidth/box.clientHeight;return a>1.2?{x:-34,z:-20,d:318,p:.7,y:0}:{x:4,z:-46,d:a>.8?430:640,p:.84,y:0}};
let W=box.clientWidth,H=box.clientHeight,now=calm?{...wide()}:{...wide(),d:900,p:1.45,y:-.5},goal=wide(),hands=0,tour=0;
const go=(x,z,d,p,y=goal.y)=>{goal={x,z,d,p,y};if(calm)now={...goal}};
const setTag=m=>{tag.hidden=!m;tag.replaceChildren();if(!m)return;const b=document.createElement('b'),p=document.createElement('span');b.textContent=m.r.label+(m.e.soon?', coming up':'');b.className=m.r.kind;p.textContent=[m.r.street,m.r.dir,m.r.where].filter(Boolean).join(' ')+(m.e.end?'. Until '+globalThis.Bulletin.last(m.e.end,last.now):'')+'.';tag.append(b,p)};
function pick(m,far){sel=m;document.querySelectorAll('#events [data-e]').forEach(n=>n.classList.toggle('now',!!m&&n.dataset.e==m.e.id));setTag(m);if(m){const D=far||46,y=now.y+.35,n=W<700,a=n?0:D*.13,b=n?D*.24:D*.04;go(m.position.x-Math.cos(y)*a-Math.sin(y)*b,m.position.z+Math.sin(y)*a-Math.cos(y)*b,D,.62,y)}}
function line(l){if(!l){if(!sel)return;pick(null);goal=wide();return}const m=l.event&&marks.find(m=>m.e.id==l.event);if(m)return pick(m);sel=null;setTag(null);if(l.part==='news')go(6,-14,58,.42,goal.y+.5);else goal={...wide(),y:goal.y}}
$('.go').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;pick(null);if(b.dataset.z){goal.d=Math.min(700,Math.max(16,goal.d*(b.dataset.z>0?.62:1.6)));if(calm)now.d=goal.d;return}const p=PLACES[b.dataset.p];if(b.dataset.p==='all')goal=wide();else go(p[1]*10,p[2]*10,p[3],.56);if(calm)now={...goal}});
document.getElementById('events')?.addEventListener('click',e=>{const n=e.target.closest('[data-e]'),m=n&&marks.find(m=>m.e.id==n.dataset.e);if(m){pick(m);stage.scrollIntoView({behavior:calm?'auto':'smooth',block:'start'})}});
let drag=null;const cv=R.domElement;cv.style.touchAction='pan-y';
cv.addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,sx:e.clientX,sy:e.clientY};cv.setPointerCapture(e.pointerId)});
cv.addEventListener('pointermove',e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;drag.x=e.clientX;drag.y=e.clientY;hands=performance.now();if(e.shiftKey||e.pointerType==='touch'){goal.y-=dx*.006}else{const k=goal.d/H*.72,c=Math.cos(now.y),s=Math.sin(now.y);goal.x-=(dx*c+dy*s)*k;goal.z-=(-dx*s+dy*c)*k}if(calm)now={...goal}});
const up=e=>{if(drag&&e.type==='pointerup'&&Math.hypot(e.clientX-drag.sx,e.clientY-drag.sy)<6){const r=cv.getBoundingClientRect();let best=null,bd=34;for(const m of marks){if(!m.visible)continue;const v=m.position.clone().setY(1).project(C),d=Math.hypot((v.x+1)/2*W-(e.clientX-r.left),(1-v.y)/2*H-(e.clientY-r.top));if(d<bd){bd=d;best=m}}if(best)pick(best);else if(sel)pick(null)}drag=null};cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);
const size=()=>{W=box.clientWidth;H=box.clientHeight;if(!W||!H)return;R.setSize(W,H);C.aspect=W/H;C.updateProjectionMatrix()};new ResizeObserver(size).observe(box);size();
const V3=new T.Vector3();let t0=0,seen=true;new IntersectionObserver(e=>{seen=e[0].isIntersecting}).observe(stage);
function frame(t){const dt=Math.min(.05,(t-t0)/1000||.016);t0=t;
 if(!calm){if(!drag&&t-hands>4000&&!sel)goal.y+=(Math.sin(t/11000)*.32-goal.y)*dt*.25;const a=1-Math.exp(-dt*2.1);for(const k in now)now[k]+=(goal[k]-now[k])*a}
 const d=now.d,cp=Math.cos(now.p),k=Math.max(.5,Math.pow(d/60,.78));U.k.value=k;
 C.position.set(now.x+Math.sin(now.y)*d*cp,Math.sin(now.p)*d,now.z+Math.cos(now.y)*d*cp);C.lookAt(now.x,0,now.z);C.near=d*.2;C.far=d*7;C.updateProjectionMatrix();S.fog.near=d*1.15;S.fog.far=d*3.1;U.fa.value=d*1.25;U.fb.value=d*3.1;
 sun.position.set(now.x-d*.45,d*.8,now.z+d*.28);sun.target.position.set(now.x,0,now.z);const q=d*.75,sc=sun.shadow.camera;if(Math.abs(sc.right-q)>q*.04){sc.left=-q;sc.right=q;sc.top=q;sc.bottom=-q;sc.near=1;sc.far=d*3;sc.updateProjectionMatrix()}
 city.scale.y=1.7+Math.min(4.4,d/70);
 const cs=1.02*k*.92,off=.42*k*.82,spd=calm?0:dt*(1.6+d*.035);
 for(let i=0;i<cars.length;i++){const c=cars[i],{p,c:A,L}=c.t;let v=spd*c.v;for(const b of bad){const q=p[c.seg],r=Math.hypot(q[0]-b.x,q[1]-b.z);if(r<16)v*=Math.max(.08,r/16)}c.s=(c.s+v*c.dir+L)%L;let j=c.seg;if(A[j]>c.s||j>=p.length-1)j=0;while(j<p.length-2&&A[j+1]<c.s)j++;c.seg=j;const f=(c.s-A[j])/((A[j+1]-A[j])||1),a=p[j],b=p[j+1],dx=b[0]-a[0],dz=b[1]-a[1],l=Math.hypot(dx,dz)||1;O.position.set(a[0]+dx*f-dz/l*off*c.dir,.1,a[1]+dz*f+dx/l*off*c.dir);O.rotation.set(0,-Math.atan2(dz,dx),0);const e=Math.min(1,Math.min(c.s,L-c.s)/3);O.scale.setScalar(cs*e+.001);O.updateMatrix();cm.setMatrixAt(i,O.matrix)}cm.instanceMatrix.needsUpdate=true;
 for(const m of marks){const on=m===sel,s=(on?2.1:1.35)*k*(m.e.soon?.8:1);m.scale.setScalar(s);m.position.y=.1+(on&&!calm?Math.abs(Math.sin(t/330))*.7*k:0);if(m.ring){const r=calm?1.4:1+(t/1100%1)*2.4;m.ring.scale.set(r,r,1);ringM.opacity=calm?.7:.85*(1-(t/1100%1))}}
 if(flakes){flakes.position.set(now.x,0,now.z);flakes.scale.set(d*1.5,d*.8,d*1.5);if(!calm){const a=flakes.geometry.attributes.position;for(let i=0;i<a.count;i++){let y=a.getY(i)-dt*.05;if(y<0)y+=1;a.setY(i,y);a.setX(i,((a.getX(i)+dt*.012+.5)%1+1)%1-.5)}a.needsUpdate=true}}
 R.render(S,C);
 const kn=$('#kinds'),kr=kn?.getBoundingClientRect(),cr=L.parentNode.getBoundingClientRect(),kb=kr&&kr.width?{r:kr.right-cr.left,t:kr.top-cr.top,b:kr.bottom-cr.top}:null;const used=[];for(const n of names){V3.copy(n.v);if(n.m)V3.y+=1.5*k*1.6;V3.project(C);const x=(V3.x+1)/2*W,y=(1-V3.y)/2*H;let ok=V3.z<1&&x>30&&x<W-30&&y>70&&y<H-90&&!(n.e.textContent==='Bank Street'||n.e.textContent==='Vanier'||n.e.textContent==='Stittsville')||(V3.z<1&&d<150&&x>30&&x<W-30&&y>70&&y<H-90);if(n.m)ok=V3.z<1&&x>50&&x<W-50&&y>40&&y<H-90&&n.m.visible&&n.m!==sel&&!(kb&&x-80<kb.r&&y+24>kb.t&&y-24<kb.b)&&(n.m.r.kind==='crash'||d<(W<700?200:420));const w=n.e.textContent.length*6+18;if(ok)for(const u of used)if(Math.abs(u[0]-x)<w+u[2]&&Math.abs(u[1]-y)<26)ok=false;if(ok)used.push([x,y,w]);n.e.style.opacity=ok?1:0;n.e.style.transform=`translate(${x.toFixed(1)}px,${y.toFixed(1)}px) translate(-50%,-50%)`}
 if(sel){V3.copy(sel.position).setY(1.4*k*2).project(C);tag.style.transform=`translate(${Math.min(W-20,Math.max(20,(V3.x+1)/2*W)).toFixed(1)}px,${Math.max(80,(1-V3.y)/2*H).toFixed(1)}px) translate(-50%,-100%)`}
}
(function loop(t){requestAnimationFrame(loop);if(seen&&!view.hidden&&!document.hidden&&!stage._still)frame(t)})(0);
stage._frame=(t,g)=>{if(g){goal={...goal,...g};now={...goal}}frame(t)};stage._pick=i=>pick(marks[i]);
return {events,line,filter}}
}}
