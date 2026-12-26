# Kanata: a green with one red flag and far too many holes. Lionhearts: 101 crates, one red.
import sys; sys.path.insert(0,'.')
import tiles; from tiles import *
random.seed(5); which,q=sys.argv[1],float(sys.argv[2]); tiles.PX=1400
def golf(q):
    stage('#1F8A63',5.2,q,look=(0,0,0),tilt=12,rough=.95)
    dark=mat('dark','#0B1A14',.95); white=mat('white','#FBF7EC',.4); red=mat('red',RED,.5); soil=mat('soil','#D9B88A',.95); soil2=mat('soil2','#B78F5E',.95)
    for i in range(7):
        for j in range(7):
            x,y=-2.1+i*.70,-2.1+j*.70
            if (i,j)==(3,3):
                cyl(.105,.012,(x,y,.006),white,v=48); cyl(.092,.016,(x,y,.007),dark,v=48); rod((x,y,0),(x,y,1.15),.014,white)
                me=bpy.data.meshes.new('fl'); bm=bmesh.new(); vs=[[bm.verts.new((x+.02+k*.055,y+.02*math.sin(k*.9),1.12-h*(.34-k*.024)-k*.012)) for k in range(11)] for h in (0,1)]
                for k in range(10): bm.faces.new((vs[0][k],vs[0][k+1],vs[1][k+1],vs[1][k]))
                bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('fl',me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; o.modifiers.new('s','SOLIDIFY').thickness=.008; add(o,red); continue
            cyl(.10,.012,(x,y,.006),dark,v=40)
            for k in range(26):
                a=random.uniform(0,6.28); r=random.uniform(.12,.20); sph(random.uniform(.012,.032),(x+r*math.cos(a),y+r*math.sin(a),.01),random.choice((soil,soil2)),(1,1,.7))
    sph(.075,(.34,-.30,.075),white)
def crates(q):
    stage('#F6B81F',13.6,q,look=(0,-.1,0),tilt=8,rough=.9)
    wood=mat('wood','#F1E2C4',.75); wood2=mat('wood2','#E2CFA9',.8); ins=mat('ins','#8A6A3E',.9); red=mat('red',RED,.5); red2=mat('red2','#B92A13',.6); G=mat('g','#2F7D4F',.6); O=mat('o','#EC6A2B',.5); Y=mat('y','#F3E3B0',.5); P=mat('p','#7A2B4A',.5)
    def crate(x,y,rz,m,m2):
        P_=[box(.96,.72,.05,(0,0,.03),ins,.0)]
        for sx,sy,w,h in ((0,-.36,1,.05),(0,.36,1,.05),(-.48,0,.05,.72),(.48,0,.05,.72)): P_.append(box(w,h,.40,(sx,sy,.2),m,.012))
        for k in range(3): P_.append(box(1.0,.012,.10,(0,-.39,.07+k*.13),m2,.0))
        o=join(P_,'c'); o.location=(x,y,0); o.rotation_euler=(0,0,rz)
    n=0
    for j in range(9):
        for i in range(12):
            if n>=101: break
            if (i,j) in ((0,0),(11,0),(0,8),(11,8),(5,8),(6,8),(5,0)): continue
            x=-5.72+i*1.04+random.uniform(-.02,.02); y=-5.2+j*1.27+random.uniform(-.03,.03); r=random.uniform(-.05,.05); hot=(i,j)==(7,4); crate(x,y,r,red if hot else wood,red2 if hot else wood2); n+=1
            m=random.choice((G,O,Y,P,G))
            if hot: continue
            for a in range(4):
                for b in range(3): sph(.10,(x-.33+a*.22+random.uniform(-.02,.02),y-.21+b*.21,.30),m,(1,1,.9))
    print('crates',n)
globals()[which](q)
if len(sys.argv)>3: bpy.context.scene.cycles.samples=int(sys.argv[3])
render(f'r/cov_{which}{"" if q>=1 else "_t"}.png')
