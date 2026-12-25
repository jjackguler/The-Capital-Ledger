import bpy, math, random
from mathutils import Vector
def reset(w,h,samples=64,view='AgX',look='AgX - Medium High Contrast',exposure=0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True
    s.cycles.use_adaptive_sampling=True; s.cycles.max_bounces=6
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.file_format='PNG'
    s.view_settings.view_transform=view
    try: s.view_settings.look=look
    except Exception as e: print(e)
    s.view_settings.exposure=exposure
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True
    return s
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)+(1,)
def world(col,st):
    n=bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value=lin(col); n.inputs[1].default_value=st
def mat(name,col,rough=.6,metal=0,emit=0,grain=0):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=lin(col); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    if emit: b.inputs['Emission Color'].default_value=lin(col); b.inputs['Emission Strength'].default_value=emit
    if grain:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=grain; n.inputs['Detail'].default_value=8
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector'])
        bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.25; bp.inputs['Distance'].default_value=.01
        nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],b.inputs['Normal'])
    return m
def add(o,m):
    o.data.materials.clear(); o.data.materials.append(m); return o
def box(sx,sy,sz,loc,m,bev=.02,rot=(0,0,0),seg=3):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=(sx,sy,sz)
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev:
        md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=seg; bpy.ops.object.modifier_apply(modifier='b')
    bpy.ops.object.shade_auto_smooth() if hasattr(bpy.ops.object,'shade_auto_smooth') and 0 else None
    for p in o.data.polygons: p.use_smooth=False
    return add(o,m)
def cyl(r,h,loc,m,rot=(0,0,0),v=24):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=v); o=bpy.context.object
    bpy.ops.object.shade_smooth_by_angle(angle=.6); return add(o,m)
def sph(r,loc,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=loc,segments=24,ring_count=14); o=bpy.context.object; o.scale=sc
    bpy.ops.object.shade_smooth(); return add(o,m)
def join(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.join(); o=bpy.context.object; o.name=name
    bpy.context.scene.cursor.location=(0,0,0); bpy.ops.object.origin_set(type='ORIGIN_CURSOR'); return o
def inst(o,loc,rz=0,s=1,m=None):
    d=o.data
    if m:
        k=o.name+m.name
        d=bpy.data.meshes.get(k)
        if not d:
            d=o.data.copy(); d.name=k
            for i in range(len(d.materials)): d.materials[i]=m
    n=bpy.data.objects.new('i',d); n.location=loc; n.rotation_euler=(0,0,rz); n.scale=(s,)*3; bpy.context.collection.objects.link(n); return n
def chair(m,dark):
    P=[]
    seat=box(.52,.50,.09,(0,0,.48),m,.04,seg=5); P.append(seat)
    # curved back from slats of a bent sheet
    import bmesh
    me=bpy.data.meshes.new('bk'); bm=bmesh.new(); N=12;K=10; vs=[]
    for i in range(N+1):
        row=[]
        for j in range(K+1):
            u=i/N*2-1; v=j/K
            w=.25*(1-.18*(2*v-1)**4)
            row.append(bm.verts.new((u*w, .25+.05*v-.07*u*u+ .03*math.sin(v*3.1), .60+.55*v)))
        vs.append(row)
    for i in range(N):
        for j in range(K): bm.faces.new((vs[i][j],vs[i+1][j],vs[i+1][j+1],vs[i][j+1]))
    bm.to_mesh(me); bm.free(); b=bpy.data.objects.new('bk',me); bpy.context.collection.objects.link(b)
    bpy.context.view_layer.objects.active=b; b.modifiers.new('s','SOLIDIFY').thickness=.05
    bv=b.modifiers.new('b','BEVEL'); bv.width=.018; bv.segments=3
    for p in me.polygons: p.use_smooth=True
    add(b,m); P.append(b)
    P.append(box(.07,.04,.42,(0,.30,.60),dark,.01))
    for s in (-1,1):
        P.append(box(.05,.28,.035,(s*.31,.02,.70),m,.015)); P.append(box(.03,.05,.24,(s*.31,.06,.58),dark,.008))
    P.append(cyl(.03,.30,(0,0,.30),dark))
    for k in range(5):
        a=k*2*math.pi/5+.3; P.append(box(.30,.045,.035,(math.cos(a)*.16,math.sin(a)*.16,.12),dark,.01,(0,.12,a)))
        P.append(sph(.036,(math.cos(a)*.30,math.sin(a)*.30,.036),dark))
    return join(P,'chair')
def desk(m,scr,dark):
    P=[box(1.5,.75,.045,(0,0,.74),m,.012)]
    for s in (-1,1):
        P+= [box(.05,.66,.04,(s*.68,0,.70),dark,.005),box(.045,.045,.72,(s*.68,-.30,.36),dark,.005),box(.045,.045,.72,(s*.68,.30,.36),dark,.005)]
    P+= [box(.62,.03,.37,(0,-.18,1.06),m,.012,(-.08,0,0)),box(.56,.004,.31,(0,-.163,1.062),scr,0,(-.08,0,0)),box(.05,.04,.2,(0,-.21,.86),dark,.005),box(.24,.16,.012,(0,-.2,.77),dark,.004),
         box(.44,.14,.018,(0,.14,.772),scr,.005),box(.06,.1,.02,(.32,.14,.772),scr,.008),cyl(.04,.09,(-.52,.08,.81),m),box(.21,.29,.02,(.52,-.05,.772),m,.002,(0,0,.15))]
    return join(P,'desk')
def cam(loc,look,lens=50,ortho=None):
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc
    d=Vector(look)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.lens=lens
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    bpy.context.scene.camera=o; return o
def sun(rot,e,ang=.02,col='#ffffff'):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=ang; l.color=lin(col)[:3]; o=bpy.data.objects.new('s',l); o.rotation_euler=rot; bpy.context.collection.objects.link(o); return o
def area(loc,look,size,e,col='#ffffff'):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=lin(col)[:3]; o=bpy.data.objects.new('a',l); o.location=loc
    o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.collection.objects.link(o); return o
def render(p):
    bpy.context.scene.render.filepath=p; bpy.ops.render.render(write_still=True)
