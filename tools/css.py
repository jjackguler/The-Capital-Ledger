# rebuild style.css: old part + sections.CSS + more.CSS + tail
import sys; sys.path.insert(0,'/home/claude/ledger'); import sections as S, more as M
p='/home/claude/the-capital-ledger/style.css'; t=open(p).read()
a,b=t.split('/* sections: city, history, guide */'); lab=b[b.index('/* every cover is labelled */'):]
open(p,'w').write(a+S.CSS.replace('NAVY','#354956').replace('PLATE','#ffdac1').replace('ASPH','#413832')+M.CSS+lab)
