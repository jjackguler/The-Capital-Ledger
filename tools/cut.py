# cut the four objects out of their white grounds
from PIL import Image, ImageFilter
import numpy as np, json
from scipy import ndimage as nd
D='/tmp/claude-tool-results/a0b021f6-ea94-5da5-ad39-79acd72a7c50/mcp-claude-in-chrome-blob-'; I='/home/claude/the-capital-ledger/images/'
def load(s): return np.asarray(Image.open(D+s+'.png').convert('RGB')).astype(float)[6:-6,12:-12]
def object_(a,hi,holes=400):
    lum=a.min(2); near=lum>=hi; lab,n=nd.label(near); sz=nd.sum(near,lab,range(1,n+1)); edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))
    bg=np.zeros_like(near)
    for k in range(1,n+1):
        if k in edge or sz[k-1]>holes: bg|=lab==k
    al=(~bg).astype(float); al=nd.binary_opening(al>0,iterations=1).astype(float); lab,n=nd.label(al); sz=nd.sum(al,lab,range(1,n+1)); al*= np.isin(lab,[k+1 for k in range(n) if sz[k]>250])
    al=nd.gaussian_filter(nd.binary_erosion(al>0,iterations=1).astype(float),.8); return np.clip(al,0,1)
def save(a,al,name,up=1,q=90):
    ys,xs=np.where(al>.05); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    im=Image.fromarray(np.dstack([a,al*255]).clip(0,255).astype('uint8')[y0:y1,x0:x1],'RGBA')
    if up!=1: im=im.resize((round(im.width*up),round(im.height*up)),Image.LANCZOS)
    im.save(I+name+'.webp',quality=q,method=6); print(name,im.size,(x0+12,y0+6,x1+12,y1+6)); return im
a=load('1798310797718-mxd7qf-975f5a82'); save(a,object_(a,247,1500),'o-tap',1.5)
a=load('1798310814341-tf1v5k-a1cdb6b1'); save(a,object_(a,244,9999),'o-printer',1.3)
a=load('1798310814340-mpl4l9-ce0f4141'); al=object_(a,236,300)
save(a,al,'o-skate',1.3)
a=load('1798310797717-itosgi-9685ce4f'); r=a[...,0]-(a[...,1]+a[...,2])/2; red=np.clip((r-14)/40,0,1); dark=np.clip((150-a.max(2))/60,0,1); al=np.maximum(red,dark); lab,n=nd.label(al>.3); sz=nd.sum(al>.3,lab,range(1,n+1)); keep=np.isin(lab,[k+1 for k in range(n) if sz[k]>10]); al=nd.gaussian_filter(al*nd.binary_dilation(keep,iterations=2),.5)
c=a.copy(); m=al<.6; 
im=save(c,al,'o-wax',1); im=im.transpose(Image.ROTATE_270).resize((im.height*3//2,im.width*3//2),Image.LANCZOS); im.save(I+'o-wax.webp',quality=90,method=6); print('wax',im.size)
A=np.asarray(im)[...,3]>40; H,Wd=A.shape; R=[]
for y0 in range(0,H,24):
    xs=np.where(A[max(0,y0-14):y0+38].any(0))[0]; R.append((round(100*y0/H,1),round(100*(xs.max()+1)/Wd,1) if len(xs) else 0))
json.dump(R,open('wax.json','w'))
c=Image.new('RGB',(1500,1500),'#F6B81F'); x=0
for n,p in (('o-tap',(0,0)),('o-skate',(0,760)),('o-printer',(750,0))): i=Image.open(I+n+'.webp'); i.thumbnail((740,740)); c.paste(i,p,i)
i=Image.open(I+'o-wax.webp'); i.thumbnail((300,900)); c.paste(i,(1100,560),i); c.save('r/cut.png')
