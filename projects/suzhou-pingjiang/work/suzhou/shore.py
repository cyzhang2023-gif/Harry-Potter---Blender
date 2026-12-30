import bpy,sys,os,random
from mathutils import Vector
from math import *
from collections import defaultdict
P=os.path.abspath
s=bpy.context.scene;r=s.render;c=s.camera
C=sorted(list(s.collection.children),key=lambda x:x.name)
def put(data,coll,x):
 o=bpy.data.objects.new(data.name,data);coll.objects.link(o);o.location=x;return o
D=defaultdict(lambda:[[],[]]);random.seed(64);U=random.uniform;pick=random.choice
def mesh(k,m,vs,fs):
 a,b=D[k,m];n=len(a);a.extend(vs);b.extend([tuple(n+i for i in f) for f in fs])
quad=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def slab(k,m,xy,bot,top):
 mesh(k,m,[(x,y,z(x,y) if callable(z) else z) for z in (bot,top) for x,y in xy],quad)
def box(k,m,x,y,z,w,d,h):
 slab(k,m,[(x-w/2,y-d/2),(x+w/2,y-d/2),(x+w/2,y+d/2),(x-w/2,y+d/2)],z-h/2,z+h/2)
def beam(k,m,a,b,rad,N=8,R=None):
 a,b=Vector(a),Vector(b);w=(b-a).normalized();u=w.orthogonal().normalized();q=w.cross(u)
 mesh(k,m,[p+(cos(t*tau/N)*u+sin(t*tau/N)*q)*r for p,r in [(a,rad),(b,rad if R is None else R)] for t in range(N)],[tuple(reversed(range(N))),tuple(range(N,N*2))]+[(i,(i+1)%N,N+(i+1)%N,N+i)for i in range(N)])
def cub(k,m,vs):
 mesh(k,m,vs,quad)
def xz(k,m,pts,y1,y2):
 n=len(pts);mesh(k,m,[(x,y,z) for y in [y1,y2] for x,z in pts],[tuple(range(n)),tuple(reversed(range(n,2*n)))]+[(i,i+n,(i+1)%n+n,(i+1)%n)for i in range(n)])
def band(k,m,fn,y0,y1,start,end,a,b):
 slab(k,m,[(fn(y0)+start,y0),(fn(y0)+end,y0),(fn(y1)+end,y1),(fn(y1)+start,y1)],a,b)
def leaf(k,m,p,q,w):
 p=Vector(p);q=Vector(q);ax=(q-p).normalized();u=ax.cross(Vector((U(-1,1),U(-1,1),U(-1,1)))).normalized()*w
 c=p.lerp(q,.42);mesh(k,m,[p,c+u,q,c-u,c+ax.cross(u)*.37],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
def jitter(dx,dy,dz):return Vector((U(-dx,dx),U(-dy,dy),U(-dz,dz)))
random.seed(481)
for j in range(4):
 x=-17.49
 while x<-8.6:
  b=min(x+U(.45,1.12),-8.501)
  box(8,'Rock'+str(random.randrange(7)),(b+x)/2,68.012,.115+j*.26,b-x-.01,.99,.251)
  x=b
for i in range(168):
 root=Vector((U(-16.9,-8.65),U(67.69,68.33),1.008));tip=root+Vector((U(-.26,.28),U(-.56,-.14),U(.17,1.19)))
 beam(9,'Trunk',root,tip,.031,6,.011)
 for j in range(12):
  q=tip+jitter(.33,.31,.268);beam(9,'Twig',tip,q,.009,4,.003)
  for h in range(9):
   a=tip.lerp(q,U(.25,1));leaf(9,'Leaf'+str(pick([0,2,2,3,5])),a,a+jitter(.134,.103,.19),.047)
for k,(m,data) in enumerate(D.items()):
 g=bpy.data.meshes.new('Far bank / '+m[1]);center=Vector((-12.5,68,1));g.from_pydata([Vector(x)-center for x in data[0]],[],data[1]);g.update()
 ob=put(g,C[m[0]],center);ob['finish']=m[1];g.materials.append(bpy.data.materials[m[1]])
print('extension',[(k,len(v[1])) for k,v in D.items()])
r.resolution_percentage=38
bpy.ops.wm.save_as_mainfile(filepath=P('versions/shore.blend'))
for nm in ['shore','shoreback']:
 r.filepath=P('cache/'+nm+'.png');bpy.ops.render.render(write_still=True)
 r.resolution_percentage=22;c.location=(-8.9,55,2.13);c.rotation_euler=(Vector((-12,68,1.59))-c.location).to_track_quat('-Z','Y').to_euler();c.data.lens=36
