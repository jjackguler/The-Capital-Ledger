# Builds archive.js: dated photographs by Edwin Lester Brittain, shown from Wikimedia Commons with their credit.
import json, html, urllib.parse as U
def build(paths,caps,out):
    P={}
    for l in open(paths,encoding='utf8').read().split('\n'):
        if l: i,f,d=l.split('|'); P[i]=(f,*map(int,d.split('x')))
    R=[]
    for l in open(caps,encoding='utf8').read().split('\n'):
        if l: d,i,h,t=l.split('|'); f,w,hh=P[i]; R.append([d,i,f,w,hh,h,t])
    assert len(R)==len(P)==54,(len(R),len(P))
    js=open('archive.src.js',encoding='utf8').read().replace('@@DATA@@',json.dumps(R,ensure_ascii=False).replace('], [','],\n['))
    open(out,'w',encoding='utf8').write(js); return R
