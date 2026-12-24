// Cases: in this prototype a case is saved on the reader's own device only.
{
const KEY='ledger-cases',$=i=>document.getElementById(i),form=$('case-form'),list=$('my-cases'),note=$('case-note'),wrap=$('my-wrap');
const read=()=>{try{return JSON.parse(localStorage.getItem(KEY))||[]}catch{return []}};
let mine=read();
const keep=()=>{try{localStorage.setItem(KEY,JSON.stringify(mine));return true}catch{return false}};
function draw(){
 wrap.hidden=!mine.length;
 list.replaceChildren(...mine.map((c,i)=>{
  const li=document.createElement('li'),h=document.createElement('h3'),p=document.createElement('p'),s=document.createElement('small'),b=document.createElement('button');
  h.textContent=c.where?`${c.topic}, ${c.where}`:c.topic; p.textContent=c.what; s.textContent=`Written ${c.day}. Not sent to anyone yet.`;
  b.type='button'; b.textContent='Remove'; b.addEventListener('click',()=>{mine.splice(i,1);keep();draw()});
  li.append(h,p,s,b); return li;
 }));
}
form.addEventListener('submit',e=>{
 e.preventDefault();
 const what=$('case-what').value.trim();
 if(what.length<20){note.textContent='Tell us a little more, a sentence or two, so we know what to check.';$('case-what').focus();return}
 mine.unshift({topic:$('case-topic').value,where:$('case-where').value.trim(),what,day:new Date().toLocaleDateString('en-CA',{month:'long',day:'numeric'})});
 const ok=keep(); form.reset(); draw();
 note.textContent=ok?'Saved on this device. This sample site cannot send it to a newsroom yet.':'Kept for now, but this browser would not save it. It will be gone when you close the page.';
});
draw();
}
