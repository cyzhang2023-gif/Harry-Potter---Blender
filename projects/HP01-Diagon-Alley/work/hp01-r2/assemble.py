import bpy,sys,os,math,random,collections,time
from math import *
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
import numpy as np
args=sys.argv[sys.argv.index('--')+1:];v=args[0]
path=os.path.abspath
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.name="DIAGON ALLEY   /   HP01-R2"
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1;s.unit_settings.length_unit='METERS'
s.frame_start=s.frame_end=1;s.frame_set(1)
r=s.render;V=Vector;pi2=2*pi
def meshob(col,name,vs,fs):
 d=bpy.data.meshes.new(name);o=bpy.data.objects.new(name,d);col.objects.link(o)
 p=np.array(vs);center=(p.min(0)+p.max(0))*.5
 d.from_pydata((p-center).tolist(),[],fs);o.location=center;d.update()
 return o
test=meshob(s.collection,'Gauge',[(0,0,0),(7.3,0,0),(0,4,0)],[(0,1,2)])
bpy.context.view_layer.update()
print('TEST',test.dimensions[:],s.unit_settings.system)
assert abs(test.dimensions.x-7.3)<.0001
for a in (0,pi/2,pi):
 test.rotation_euler.z=a;bpy.context.view_layer.update()
 print('Axis',test.location[:],test.matrix_world.determinant(),test.data.polygons[0].normal[:])
 assert not test.parent and not test.constraints
bpy.data.objects.remove(test,do_unlink=True)
C={}
for i,n in enumerate(['Survey cameras','Street','Gringotts','West row','East row','Arcade','Signs and brass','Market goods','Daylight','Proxy','Street visitors','Arcade details']):
 c=bpy.data.collections.new('%02d   /   %s'%(i,n));s.collection.children.link(c);C[i]=c
def obj(k,d,p):
 o=bpy.data.objects.new(d.name,d);C[k].objects.link(o);o.location=p;return o
def camera(n,pos,yaw,pitch,lens):
 c=obj(0,bpy.data.cameras.new(n),pos);c.rotation_euler=(pi/2+pitch,0,-yaw)
 c.data.lens=lens;c.data.sensor_fit='HORIZONTAL';c.data.sensor_width=36;c.data.clip_start=.08;c.data.clip_end=350
 return c
H=camera('H   /   The approach',(.27,-25,1.56),-.038,.153,23)
M=camera('M   /   Film study',(.7365,-16.2285,1.697),-.08283,.28211,29.0913)
s.camera=H;r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=2
r.resolution_percentage=100;r.resolution_x=164;r.resolution_y=96
s.world=bpy.data.worlds.new('London light')
s.world.node_tree.nodes['Background'].inputs[0].default_value=(.48,.48,.48,1)
def photo(n):
 r.filepath=path('cache/'+n+'.png');bpy.ops.render.render(write_still=True)
if v=='switch':
 for i,x in [(9,-1.51),(2,1.51)]:meshob(C[i],str(i),[(x-1,-20,1.5),(x+1,-20,1.5),(x,-20,3.2)],[(0,1,2)])
 for i in (9,2):
  C[i].hide_render=C[i].hide_viewport=True;C[11-i].hide_render=C[11-i].hide_viewport=False
  photo('switch'+str(i))
 quit()
r.fps=24;r.fps_base=1;r.film_transparent=False;r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=0;s.view_settings.gamma=1;s.display_settings.display_device='sRGB'
if v=='grey':
 s.world.node_tree.nodes['Background'].inputs[0].default_value=(.18,.18,.18,1)
 for c in (H,M):s.camera=c;photo('grey'+c.name[0])
 quit()
bank=collections.defaultdict(lambda:[[],[]])
stage=int(args[1]) if len(args)>1 else 28
fine=stage>=49
rng=random.Random(7139);U=rng.uniform;pick=rng.choice
def geo(k,m,verts,faces):
 a,b=bank[k,m];j=len(a)
 if k==2:verts=[(x-.14510*z,y,z) for x,y,z in verts]
 a.extend(verts);b.extend(tuple(i+j for i in f) for f in faces)
bf=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def quad(k,m,pts,h):
 geo(k,m,[(x,y,z+a) for a in [-h,0] for x,y,z in pts],bf)
def box(k,m,x,y,z,w,d,h,A=0):
 co=cos(A);si=sin(A)
 quad(k,m,[(x+co*u*w-si*t*d,y+si*u*w+co*t*d,z+h*.5) for u,t in [(-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5)]],h)
def rod(k,m,a,b,r,n=8,r2=None):
 a=V(a);b=V(b);ax=(b-a).normalized();i=ax.orthogonal().normalized();j=ax.cross(i)
 geo(k,m,[p+rad*(i*cos(t*tau/n)+j*sin(t*tau/n)) for p,rad in [(a,r),(b,r if r2 is None else r2)] for t in range(n)],[tuple(reversed(range(n))),tuple(range(n,2*n))]+[(l,(l+1)%n,n+(l+1)%n,n+l) for l in range(n)])
def pole(k,m,x,y,z1,z2,r,n=20,r2=None):rod(k,m,(x,y,z1),(x,y,z2),r,n,r2)
def disk(k,m,r,z,h,n=64):
 vs=[(r*sin(a*pi/n-pi*.5),-r*cos(a*pi/n-pi*.5),e) for e in (z-h,z) for a in range(n+1)]
 g=n+1
 geo(k,m,vs,[tuple(reversed(range(g))),tuple(range(g,2*g))]+[(l,(l+1)%g,g+(l+1)%g,g+l) for l in range(g)])
box(1,'Mortar',0,-7,-.175 if fine else -.135,70,62,.27)
for i in range(5):disk(1,'Step',4.38-i*.269,.15*(i+1),.193)
for sign in [-1,1]:
 box(1,'Paving',sign*6.35,-17,.02,7.2,24,.176)
 if not fine:box(1,'Kerb',sign*2.88,-17,.07,.26,24,.10)
print('Levels',[(x,.0 if abs(x)<2.75 else .108) for x in [-4,-2,0,2,4]],'rises',[(4.38-i*.269,round(.15*(i+1),2)) for i in range(5)])

# End elevation and side streets
shops=[]
for sign in (-1,1):
 for i in range(6):
  y=-7-4*i;a=4.452 if i==0 else [4.17,4.24,4.12,4.31,4.19][i-1]
  e=[11.1,10,12.4,10.8,12.8,10.2][(i+(sign==1))%6]
  if sign==1 and i<2:a=[7.51,5.85][i]
  shops.append((sign,i,y,a,e))
  if stage<31:box(9,'Proxy',sign*(a+2.6),y,e/2,5.2,3.98,e)
 for j in range(3):
  box(5,'Bricks',sign*(11+j*4),-2.1,5.65,4,5.7,11.3)
if stage>=29:
 box(5,'Bricks',18.49,6.91,6.32,4.68,15.41,12.7)
 box(5,'Bricks',-9,1,6.1,3.51,5.7,12.25)
 if stage<31:
  box(5,'Brick',-4.68,-6.96,2.33,1.59,3.96,4.64)
# bank back and wings
quad(2,'Portland',[(-3.67,3.26,13.7),(3.67,3.26,13.7),(10,18.6,13.7),(-17,13.6,13.7)],13.79)
if stage<31:box(9,'Proxy',-.95,.13,6.8,7.3,.26,13.6)
disk(2,'Stone',3.04,7.31,1.23)
disk(2,'Edge',3.30,7.591,.28)
disk(2,'Stone',3.24,13.65,1.05)
for z,h,rad in [(.75,5.33,.345),(7.591,5.01,.305)]:
 for x,y in [(-2.73,-.56),(-1.42,-2.30),(1.42,-2.30),(2.73,-.56)]:
  pole(2,'Column',x,y,z,z+h,rad,32,rad*.9)
if os.path.exists('more.py'):exec(open('more.py').read())
exec(open('end.py').read())
