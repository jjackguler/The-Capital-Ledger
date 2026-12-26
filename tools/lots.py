# Two car parks: one red car outside a row of small shops, and a full lot outside one big box
import sys; sys.path.insert(0,'.')
import tiles; from tiles import *
random.seed(11); q=float(sys.argv[1]); px=int(1400*q)
s=reset(px,px,int(32+70*q),view='Standard',look='None')
bpy.ops.mesh.primitive_plane_add(size=600); add(bpy.context.object,mat('g','#2B2523',.9))
world('#ffe9dc',.6); sun((R(50),0,R(-128)),3.1,.012,'#fff1de'); S=92; d=S*200/36; t=R(10)
cam((0,-d*math.sin(t),d*math.cos(t)),(0,0,0),lens=200); bpy.context.scene.camera.data.clip_end=2000
cr=mat('cr','#F3E6CF',.4); cr2=mat('cr2','#DCCDB4',.4); rd=mat('rd',RED,.35); gl=mat('gl','#14181c',.15); wh=mat('wh','#E9DFCD',.8); roof=mat('roof','#E8DAC0',.8); dark=mat('dark','#6B625A',.8)
def car(m,k):
    L=4.4 if k==0 else 4.8; P=[box(L,1.85,.62,(0,0,.62),m,.22,seg=5)]
    P+=[box(2.3,1.55,.55,(-.15,0,1.12),gl,.2,seg=4),box(1.45,1.5,.06,(-.2,0,1.40),m,.03)] if k==0 else [box(3.1,1.62,.62,(-.6,0,1.16),gl,.16,seg=4),box(2.5,1.58,.06,(-.65,0,1.48),m,.03)]
    return join(P,'car')
C=[car(cr,0),car(cr,1),car(cr2,0),car(cr2,1)]; red=car(rd,0)
for i,o in enumerate(C+[red]): o.location=(900+i*20,0,0)
W,N=2.95,25; X0=-W*N/2
def row(y,fill):
    for i in range(N+1): box(.14,5.2,.03,(X0+i*W,y,.02),wh,0)
    for i in range(N):
        if fill: inst(random.choice(C),(X0+(i+.5)*W+random.uniform(-.12,.12),y+random.uniform(-.25,.25),0),R(90 if random.random()<.8 else -90)+random.uniform(-.03,.03))
# small shops along the top
for i in range(9):
    x=-37+i*9.25; box(8.7,9,5,(x,38.5,2.5),roof,.08); box(2.2,1.6,1.1,(x+1.5,40,5.5),dark,.05)
    for k in range(6): box(1.45,2.4,.12,(x-3.62+k*1.45,33.3,3.4),rd if k%2 else cr,.02,(R(18),0,0))
row(25,0); row(12.2,0); row(6.9,0)
inst(red,(X0+7.5*W,25,0),R(90))
# the big box and its lot
box(W*N,.16,.03,(0,9.55,.02),wh,0)
for y in (-7,-12.3,-25): row(y,1)
for i in range(7): inst(random.choice(C),(-36+i*11.5+random.uniform(-2,2),-18.6,0),0)
box(79,40,9,(0,-49.5,4.5),roof,.15)
for i in range(6): box(4,3,1.6,(-30+i*12,-41,9.8),dark,.1)
box(22,3,1.2,(0,-29.6,6.6),rd,.1)
render(f'r/lots{"" if q>=1 else "_t"}.png')
