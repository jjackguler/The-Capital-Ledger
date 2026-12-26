# rebuild style.css: old part + sections.CSS + more.CSS + tail
import sys; sys.path.insert(0,'/home/claude/ledger'); import sections as S, more as M, front as F, asked as Q, page1 as P, re; I=open('/home/claude/ledger/inner.css').read()
p='/home/claude/the-capital-ledger/style.css'; t=open(p).read()
a,b=t.split('/* sections: city, history, guide */'); lab=b[b.index('/* every cover is labelled */'):]
open(p,'w').write(a+S.CSS.replace('NAVY','#354956').replace('PLATE','#ffdac1').replace('ASPH','#413832')+M.CSS+F.CSS+Q.CSS+P.CSS+lab.split('/* the inside pages: one white')[0]+I)

# one headline face: sturdy, open figures, no hairlines
t=open(p).read()
t=re.sub(r'font:400 ([^;}]*?)Gloock,Georgia,serif',r'font:700 \1"Source Serif 4",Georgia,serif',t).replace('Gloock,Georgia,serif','"Source Serif 4",Georgia,serif')
t=t.replace('h1,h2,h3{font-family:"Source Serif 4",Georgia,serif;font-weight:400;','h1,h2,h3{font-family:"Source Serif 4",Georgia,serif;font-weight:700;font-variant-numeric:lining-nums;')
t=re.sub(r'letter-spacing:-\.0(?:1[5-9]|[2-9])\d*em','letter-spacing:-.012em',t)
t=re.sub(r'line-height:(?:\.[789]\d?|1|1\.0[0-4]?)(?=[;}])','line-height:1.05',t)
t=re.sub(r'/\.[789]\d? "Source',r'/1 "Source',t)
open(p,'w').write(t)
