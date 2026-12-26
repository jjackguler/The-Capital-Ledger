# Two section covers in the house language: history (five letters, one sealed) and guide (a plate that tells the time)
import sys; sys.path.insert(0,'.')
import tiles
from tiles import *
random.seed(4)
def big(q): tiles.PX=1400
def history(q):
    stage('#0F3A52',3.3,q,look=(.0,-.05,0),tilt=10,rough=.8)
    paper=mat('paper','#F7EEDC',.75); flap=mat('flap','#EFE3CB',.75); red=mat('red',RED,.32); edge=mat('edge','#D9C9AB',.8)
    def env(x,y,rz,sealed):
        W,H,T=.98,.66,.022; P=[box(W,H,T,(0,0,T/2),paper,.004)]
        def tri(pts,z,m,n):
            me=bpy.data.meshes.new(n); bm=bmesh.new(); bm.faces.new([bm.verts.new((a,b,z+dz)) for a,b,dz in pts]); bm.normal_update(); bm.to_mesh(me); bm.free()
            o=bpy.data.objects.new(n,me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o
            md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.007; md.offset=1; return add(o,m)
        P.append(tri([(-W/2,-H/2,0),(W/2,-H/2,0),(0,.02,.008)],T+.001,flap,'low'))
        P.append(tri([(-W/2,H/2,.004),(0,-.07,.022),(W/2,H/2,.004)],T+.006,paper,'top'))
        if sealed:
            P.append(cyl(.088,.03,(0,-.05,T+.036),red,v=48)); P.append(tor(.074,.016,(0,-.05,T+.05),red)); 
            for k in range(11):
                a=k*2*math.pi/11+random.uniform(-.15,.15); P.append(sph(.026,(.088*math.cos(a),-.05+.088*math.sin(a),T+.03),red,(1.2,1.2,.55)))
        o=join(P,'env'); o.location=(x,y,0); o.rotation_euler=(0,0,R(rz))
    for x,y,rz,s in ((-.80,.94,7,0),(.62,1.02,-9,0),(-.88,-.92,-12,0),(.74,-.98,10,0),(.02,.02,-4,1)): env(x,y,rz,s)
def guide(q):
    stage(BLUSH,2.7,q,look=(.05,-.03,0),tilt=10)
    por=mat('por','#FBF7EE',.18); red=mat('red',RED,.2); leaf=mat('leaf','#2F7D4F',.5); steel=mat('steel','#17100E',.35); rim=mat('rim',RED,.25)
    # plate, turned on a lathe
    prof=[(0,.03),(.62,.03),(.70,.036),(.80,.075),(1.04,.115),(1.06,.112),(1.05,.10),(.80,.05),(.64,0),(0,0)]
    me=bpy.data.meshes.new('plate'); bm=bmesh.new(); N=160; rings=[[bm.verts.new((r*math.cos(2*math.pi*i/N),r*math.sin(2*math.pi*i/N),z)) for i in range(N)] if r else [bm.verts.new((0,0,z))] for r,z in prof]
    for a,b in zip(rings,rings[1:]):
        for i in range(N):
            j=(i+1)%N
            if len(a)==1: bm.faces.new((a[0],b[i],b[j]))
            elif len(b)==1: bm.faces.new((a[j],a[i],b[0]))
            else: bm.faces.new((a[i],b[i],b[j],a[j]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('plate',me); bpy.context.collection.objects.link(o)
    bpy.context.view_layer.objects.active=o; o.select_set(True); bpy.ops.object.shade_smooth_by_angle(angle=.7); add(o,por)
    tor(1.045,.006,(0,0,.117),rim,seg=160,mseg=8)
    for h in range(12):   # twelve tomatoes for the hours
        a=R(90-30*h); x,y=.90*math.cos(a),.90*math.sin(a); s=.066 if h%3 else .084
        sph(s,(x,y,.095+s*.9),red,(1,1,.92)); t=random.uniform(0,6)
        for k in range(5): 
            b=t+k*2*math.pi/5; rod((x,y,.095+s*1.80),(x+s*.62*math.cos(b),y+s*.62*math.sin(b),.095+s*1.62),.0085,leaf,8)
        rod((x,y,.095+s*1.8),(x+.012,y+.01,.095+s*2.25),.008,leaf,8)
    z=.06
    def arm(parts,deg): o=join(parts,'arm'); o.rotation_euler=(0,0,R(-deg)); o.location=(0,0,0)
    # knife: the minute hand, on twelve. fork: the hour hand, on five
    K=[box(.042,.34,.02,(0,-.12,z),steel,.009,seg=4)]
    m2=bpy.data.meshes.new('blade'); bm=bmesh.new(); pts=[(-.021,.03),(.021,.03),(.034,.12),(.036,.46),(.02,.60),(-.005,.655),(-.021,.62)]
    bm.faces.new([bm.verts.new((x,y,z)) for x,y in pts]); bm.to_mesh(m2); bm.free(); b=bpy.data.objects.new('blade',m2); bpy.context.collection.objects.link(b); bpy.context.view_layer.objects.active=b
    b.modifiers.new('s','SOLIDIFY').thickness=.012; add(b,steel); K.append(b); arm(K,0)
    z=.088; F=[box(.034,.40,.016,(0,.02,z),steel,.007,seg=4),box(.115,.075,.016,(0,.25,z),steel,.007,seg=4)]
    for x in (-.048,-.016,.016,.048): F.append(box(.016,.19,.013,(x,.36,z),steel,.005,seg=3))
    arm(F,150)
    cyl(.034,.05,(0,0,.09),rim,v=40)
if __name__=='__main__':
    q=float(sys.argv[2]); big(q)
    for n in sys.argv[1].split(','):
        globals()[n](q); render(f'r/sec_{n}{"" if q>=1 else "_t"}.png')
