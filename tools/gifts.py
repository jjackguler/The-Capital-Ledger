# Gifts: twenty-four wrapped boxes, one red. Rent: a river, a key on each bank.
import sys; sys.path.insert(0,'.')
import tiles; from tiles import *
random.seed(11); which,px,sm=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); tiles.PX=px
def gifts():
    stage('#DDE9EE',11.4,.8,look=(0,0,0),tilt=9,rough=.92)
    cream=mat('cream','#FFF4E2',.6); cream2=mat('cream2','#F4DFC0',.7); rib=mat('rib','#0B2A3B',.45); red=mat('red',RED,.45); redd=mat('redd','#C9321B',.5); white=mat('white','#FFF8EC',.5)
    for j in range(5):
        for i in range(5):
            x,y=-3.9+i*1.95+random.uniform(-.07,.07),-3.9+j*1.95+random.uniform(-.07,.07); w,d,h=random.uniform(1.05,1.45),random.uniform(1.05,1.45),random.uniform(.35,.9); hot=(i,j)==(3,3)
            if hot: w,d,h=1.35,1.35,.8
            m,r=(red,white) if hot else (random.choice((cream,cream,cream2)),rib)
            P=[box(w,d,h,(0,0,h/2),m,.02),box(w+.012,.13,h+.012,(0,0,h/2),r,.0),box(.13,d+.012,h+.012,(0,0,h/2),r,.0)]
            for s in (-1,1):
                bpy.ops.mesh.primitive_torus_add(major_radius=.19,minor_radius=.045,location=(s*.2,0,h+.07),major_segments=40,minor_segments=12); o=bpy.context.object; o.scale=(1.15,.72,.8); o.rotation_euler=(0,s*.35,0); bpy.ops.object.shade_smooth(); add(o,r); P.append(o)
            P.append(sph(.085,(0,0,h+.08),r))
            g=join(P,'g'); g.location=(x,y,0); g.rotation_euler=(0,0,random.uniform(-.16,.16)+(.35 if hot else 0))
def rent():
    stage('#F6B81F',8,.8,look=(0,0,0),tilt=9,rough=.92)
    water=mat('water','#14506E',.18); bank=mat('bank','#FFF1DC',.9); red=mat('red',RED,.4); steel=mat('steel','#F4EADB',.35); dark=mat('dark','#0B2A3B',.5)
    # the river: a ribbon of water between two banks, laid as a thin sheet
    me=bpy.data.meshes.new('r'); bm=bmesh.new(); N=80; L=[]
    for k in range(N+1):
        t=-6+12*k/N; c=.55*math.sin(t*.75)+.25*math.sin(t*1.7+1); L.append((bm.verts.new((c-.85,t,.012)),bm.verts.new((c+.85,t,.012))))
    for a,b in zip(L,L[1:]): bm.faces.new((a[0],a[1],b[1],b[0]))
    bm.to_mesh(me); bm.free(); o=bpy.data.objects.new('r',me); bpy.context.collection.objects.link(o); add(o,water)
    def key(x,y,rz,m,s):
        P=[]
        bpy.ops.mesh.primitive_torus_add(major_radius=.42,minor_radius=.11,location=(0,.95,.12),major_segments=64,minor_segments=18); o=bpy.context.object; bpy.ops.object.shade_smooth(); add(o,m); P.append(o)
        P+=[box(.17,1.5,.15,(0,-.2,.12),m,.03),box(.34,.15,.15,(.2,-.80,.12),m,.02),box(.25,.13,.15,(.16,-.50,.12),m,.02),box(.30,.10,.17,(0,.46,.12),m,.02)]
        k=join(P,'k'); k.location=(x,y,0); k.rotation_euler=(0,0,rz); k.scale=(s,s,s)
    key(-2.35,.15,.32,steel,1.25); key(2.45,-.1,-.42,red,1.25)
def cups():
    stage('#27946D',11.6,.8,look=(0,0,0),tilt=9,rough=.92)
    mug=mat('mug','#FFF4E2',.32); mug2=mat('mug2','#F3DDBB',.36); cof=mat('cof','#2A130A',.12); inn=mat('inn','#FFF8EC',.5)
    seats=[(i,j) for j in range(7) for i in range(7)][:47]; empty=set(random.Random(5).sample(seats,10)); n=e=0
    for i,j in seats:
        x,y=-4.5+i*1.5+random.uniform(-.08,.08),4.5-j*1.5+random.uniform(-.08,.08); m=random.choice((mug,mug,mug2)); P=[]
        bpy.ops.mesh.primitive_cylinder_add(radius=.48,depth=.09,location=(0,0,.05),vertices=64); o=bpy.context.object; bpy.ops.object.shade_smooth(); add(o,m); P.append(o)
        me=bpy.data.meshes.new('w'); bm=bmesh.new(); R=[]
        for r,z in ((.47,0),(.50,.62),(.485,.66),(.44,.64),(.42,.08)): R.append([bm.verts.new((r*math.cos(a*math.tau/64),r*math.sin(a*math.tau/64),z)) for a in range(64)])
        for A,B in zip(R,R[1:]):
            for a in range(64): bm.faces.new((A[a],A[(a+1)%64],B[(a+1)%64],B[a]))
        bm.to_mesh(me); bm.free()
        for f in me.polygons: f.use_smooth=True
        o=bpy.data.objects.new('w',me); bpy.context.collection.objects.link(o); add(o,m); P.append(o)
        bpy.ops.mesh.primitive_torus_add(major_radius=.2,minor_radius=.055,location=(.6,0,.36),rotation=(math.pi/2,0,0),major_segments=40,minor_segments=12); o=bpy.context.object; bpy.ops.object.shade_smooth(); add(o,m); P.append(o)
        if (i,j) in empty: e+=1
        else:
            bpy.ops.mesh.primitive_cylinder_add(radius=.436,depth=.02,location=(0,0,.52),vertices=64); o=bpy.context.object; add(o,cof); P.append(o)
        g=join(P,'m'); g.location=(x,y,0); g.rotation_euler=(0,0,random.uniform(-.9,.9)); n+=1
    print('cups',n,'empty',e)
globals()[which](); bpy.context.scene.cycles.samples=sm; render(f'r/n_{which}.png')
