import bpy,os,sys,random,time
from mathutils import Vector,Matrix
from math import *
from collections import defaultdict,Counter
P=os.path.abspath
args=sys.argv[sys.argv.index('--')+1:]
v=args[0];fine='fine' in args;sample='sample' in args
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;s.name='SZ-PJ01   |   Canal and stone arch'
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1;s.unit_settings.length_unit='METERS'
s.frame_start=s.frame_end=1;s.frame_set(1)
def put(data,coll,x):
 o=bpy.data.objects.new(data.name,data);coll.objects.link(o);o.location=x;return o
g=bpy.data.meshes.new('Calibration');g.from_pydata([(-3,0,0),(3,0,0),(0,1,0)],[],[(0,1,2)])
test=put(g,s.collection,(0,0,0));bpy.context.view_layer.update()
print('QC span',test.dimensions.x);assert test.dimensions.x==6
for a in [0,pi/2,pi]:
 test.rotation_euler.z=a;bpy.context.view_layer.update()
 print("QC axes",test.rotation_mode,test.matrix_world.determinant(),g.polygons[0].normal.z)
bpy.data.objects.remove(test,do_unlink=True);bpy.data.meshes.remove(g)
C=[]
for i,n in enumerate(['Camera','Canal and lane','Single arch','Riverside hall','Gable and garden wall','Far houses','Woodwork','Roof tiles','Stonework','Tree canopy','Grasses','Hanging plants','Lantern and fixtures','Daylight','Study only']):
 c=bpy.data.collections.new('%02d  %s'%(i,n));s.collection.children.link(c);C.append(c)
def hide(k,flag):C[k].hide_render=C[k].hide_viewport=flag
hide(14,fine)
cam=put(bpy.data.cameras.new('PJ01'),C[0],(0,0,3.68));cam.rotation_euler=(pi/2,0,0);s.camera=cam
r=s.render;r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=1;r.resolution_x=160;r.resolution_y=85
s.world=bpy.data.worlds.new('Jiangnan afternoon');env=s.world.node_tree.nodes.get('Background')
env.inputs[0].default_value=(.18,.18,.18,1)
def shot(tag):
 r.filepath=P('cache/'+tag+'.png');bpy.ops.render.render(write_still=True)
if v=='groups':
 for k,x in [(14,-.48),(3,.48)]:
  m=bpy.data.meshes.new(str(k));m.from_pydata([(-.4,0,0),(.4,0,0),(0,0,.78)],[],[(0,1,2)]);put(m,C[k],(x,3,3.33))
 for k in [14,3]:hide(k,True);hide(17-k,False);shot(str(k))
r.resolution_x=1913;r.resolution_y=1380;r.resolution_percentage=10;r.fps=24;r.fps_base=1;r.film_transparent=False
s.display_settings.display_device='sRGB';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
r.image_settings.file_format='PNG';r.image_settings.color_depth='8';r.image_settings.color_mode='RGB'
if v=='grey':shot('neutral')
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
L=lambda y:-.49-.207*y
R=lambda y:2.09-.271*(y-28)
A=lambda y:3.18-.286*(y-28)
B=lambda y:-2.029-.017*(y-43.2) if y<=49.7 else -2.1395-.285*(y-49.7)
box(1,'Canal',-10,60,-.3,85,137,.6)
band(1,'Base',L,-3,109,-12,0,-1,1.92)
band(1,'Lane',L,-3,109,-4,-.45,1.92,2)
band(1,'Bank',L,-3,109,-.45,.03,-.4,2)
band(1,'Bank',A,1,28,0,12,-1,1.99)
band(1,'Base',R,28,43.2,0,11,-1,1.96)
for a0,b0 in [(43.2,49.7),(49.7,108)]:band(1,"Bank",B,a0,b0,0,17,-1,1.92)
for a0,b0 in [(43.2,49.7),(49.7,100)]:band(1,'Lane',B,a0,b0,1,9,1.92,2)
xc=-5.29
for y in [20,28,35,43,46,54,69]:
 print('QC station',y,L(y),round((A(y) if y<28 else R(y) if y<=43.2 else B(y))-L(y),2))
print('QC endpoints',xc-6.6,L(46),xc+6.6,B(46))
def road(x):return 3.66-max(0,abs(x)-1.25)*1.66/5.35
def outline(r):
 return [(xc+r*cos(a*pi/128),r*sin(a*pi/128)) for a in range(128,-1,-1)]
def abut():
 points=[(xc-6.6,-.52),(xc-3,-.52)]+outline(3)+[(xc+3,-.52),(xc+6.6,-.52)]+[(xc+x,road(x))for x in [6.6,1.25,-1.25,-6.6]]
 xz(2,'Arch',points,46,49.7)
abut()
for y in [46,49.43]:
 for a,b in [(-6.6,-1.25),(-1.25,1.25),(1.25,6.6)]:
  xz(2,'Coping',[(xc+a,road(a)),(xc+b,road(b)),(xc+b,road(b)+.45),(xc+a,road(a)+.45)],y,y+.27)
def loc(u,d,z):return (2.09-.271*u+d,28+u,z)
def wall(k,m,a,b,d,e,h,j):
 if min(j-h,b-a,e-d)>.00001:cub(k,m,[loc(u,x,z) for z in (h,j) for u,x in [(a,d),(a,e),(b,e),(b,d)]])
def houseRoof(a,b,d,e,h,rise,k=4):
 mid=.5*(d+e)
 for x1,x2,z1,z2 in [(d,mid,h,h+rise),(mid,e,h+rise,h)]:
  cub(k,'Clay',[loc(u,x,z+offset) for offset in [-.126,0] for u,x,z in [(a,x1,z1),(a,x2,z2),(b,x2,z2),(b,x1,z1)]])
 mesh(k,'Whitewash',[loc(u,x,z) for u in [a+.12,b-.12] for x,z in [(d,h-.125),(e,h-.125),(mid,h+rise-.125)]],[(0,1,2),(5,4,3),(0,3,4,1),(1,4,5,2),(2,5,3,0)])
def lean(a,b,d,e,h,rise):
 cub(7,'Clay',[loc(u,x,z+off) for off in [-.13,0] for u,x,z in [(a,d,h),(a,e,h+rise),(b,e,h+rise),(b,d,h)]])
houseRoof(-.04,7.37,-.08,5.12,8.36,1.23)
lean(-.12,11.56,-.87,1.07,5.56,.83)
band(1,'Base',R,28,40,-.43,0,.15,1.96)
if not 'open' in args:
 wall(3,'Whitewash',0,11.8,-.58,4.96,1.96,5.65)
 wall(3,'Whitewash',0,7.23,.47,5,5.26,8.32)
 band(4,'Whitewash',A,10,28,0,3,1.99,5.18)
for x,y,z,w,d in [(-2.65,66,10.65,6,7),(-13,73,10.8,9,9),(-10,92,8,18,8)]:
 box(5,'Far',x,y,z/2-.1,w,d,z+.2)
 xz(5,'Slate',[(x-w/2-.17,z),(x+w/2+.17,z),(x,z+1.35)],y-d/2-.22,y+d/2+.22)
cam.data.clip_end=260;cam.data.clip_start=.1;cam.data.sensor_fit='HORIZONTAL';cam.data.lens=70;cam.data.sensor_width=36;cam.data.shift_y=20/1100


for sign,num in [(-1,13),(1,12)]:
 for i in range(num):
  dx=5.35/num
  box(2,'Step',xc+sign*(1.25+dx*(i+.5)),47.85,3.66-i*1.66/num-.10,dx,3.14,.2)
 for d in [1.78,4.2]:box(2,'Beam stone',xc+sign*d,47.85,road(d)-.19,.42,4.51,.29)
bays=[(.29,3.34),(3.54,6.69),(6.89,10.83)]
for u in [.19,3.44,6.79,10.93]:
 wall(6,'Post',u-.1,u+.1,-.62,-.39,1.87,5.65)
for z in [1.93,2.15,5.24,5.52]:
 wall(6,'Lintel',-.03,11.53,-.64,-.22,z-.079,z+.079)
for u in [.17,2.48,4.79,7.04]:
 wall(6,'Post',u-.085,u+.085,.42,.62,5.43,8.32)
for z in [5.89,8.11]:
 wall(6,'Lintel',0,7.18,.41,.66,z-.105,z+.105)
wall(3,'Plaster',.018,7.19,-.54,5,5.30,5.65)
for u in [.021,6.92]:wall(4,'Whitewash',u,u+.22,-.57,.57,5.42,6.11)
wall(3,'Plaster',.008,11.79,-.55,4.98,1.92,2.04)
for y in [23.35,24.88,26.41,27.94]:band(4,'Pier',A,y-.06,y+.06,-.042,.27,1.97,5.2)
print('QC structure',bays,'13+12 steps, floors 2.04 5.65 8.27')


if 'open' in args:
 for a,b in [(-.014,.28),(10.846,11.8)]:wall(3,'Whitewash',a,b,-.58,4.99,1.94,5.54)
 for a,b in [(.004,.264),(6.95,7.21)]:wall(4,'Whitewash',a,b,.46,5,5.38,8.29)
 wall(3,'Plaster',.1,11,4.72,4.98,2,5.39)
 wall(3,'Plaster',.1,7.15,4.72,4.98,5.6,8.30)
 for i,(a,b) in enumerate(bays):
  d=-.49 if i!=1 else .175
  wall(6,'Panel',a,b,-.54,-.44,2.04,3.02)
  wall(6,'Panel',a,b,-.54,-.44,5.05,5.39)
  wall(6,'Glass',a,b,d,d+.014,3.02,5.05)
  if i==1:
   for j in [a,b]:wall(6,'Panel',j-.05,j+.05,-.5,.205,2.89,5.13)
 wall(6,'Glass',.24,6.98,.51,.521,6.01,8.06)
 for h,j in [(5.62,6.01),(8.06,8.30)]:wall(6,'Panel',.24,7.03,.5,.58,h,j)
 for a,b in [(10,23.6),(23.6,24.68),(24.68,25.18),(25.18,26.15),(26.15,27.25),(27.25,27.81),(27.81,28)]:
  hole=a in [23.6,25.18,27.25]
  top=4.33 if a==27.25 else 5.04
  low=2.95 if a==27.25 else 3.54
  band(4,'Whitewash',A,a,b,0,.22,1.99,low if hole else 5.18)
  if hole:
   band(4,'Whitewash',A,a,b,0,.22,top,5.18)
   band(4,'Glass',A,a,b,.105,.122,low,top)
 band(4,'Plaster',A,10,28,2.28,2.5,1.99,5.18)
 band(4,'Plaster',A,10,28,.05,2.5,5.16,5.23)


f=1100*70/36
def uv(u,v,y):return Vector(((u-550)*y/f,y,3.68+(417-v)*y/f))
def egg(k,m,center,rads,n=12,q=8):
 c=Vector(center);a,b,h=rads
 def pos(i,j):
  t=i*tau/n;p=pi*j/q-pi/2;return c+Vector((cos(t)*a*cos(p),sin(t)*b*cos(p),h*sin(p)))
 mesh(k,m,[pos(i,j) for j in range(1,q) for i in range(n)], [tuple(reversed(range(n))),tuple(range((q-2)*n,(q-1)*n))]+[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)for i in range(n)for j in range(q-2)])
clumps=[(90,65,19,230,225),(60,234,21,180,152),(174,118,22,149,180),(115,7,17,242,80),(207,301,27,110,142),(73,332,30,103,124),(37,569,19,83,100),(64,722,14,149,121),(46,784,11,182,104),(484,272,53,88,118)]
if not fine:
 for x,z,y,w,h in clumps:egg(14,'Foliage limits',uv(x,z,y),(y*w/f,y*w/f,y*h/f))
box(12,'Cooler',3.34,27.82,5.54,.94,.36,.6)
egg(12,'Silk',loc(5.03,-.40,4.57),(.213,.213,.267),24,16)


box(5,'Far windows',-3.43,62.46,9.36,.76,.11,1.32)
from bpy_extras.object_utils import world_to_camera_view
def projected():
 bpy.context.view_layer.update()
 for p,x,y in [((xc,46,3),304,453),((xc-3,46,0),165,590),((xc+3,46,0),443,590),(loc(.19,-.62,2.17),665,522),((R(28),28,0),710,699),(loc(11.56,-.87,5.56),453,315),(loc(7.37,-.08,8.36),559,132),((3.34,27.82,5.54),806,275),((-3.43,62.46,9.36),427,232)]:
  i,j,h=world_to_camera_view(s,cam,Vector(p));print('QC project',x,y,round(i*1100-x,1),round((1-j)*1100*1380/1913-y,1))
projected()


if sample or fine:
 # plinth, facade return, exposed step around the gable
 wall(8,'Sill',-.09,11.74,-.714,.08,1.871,2.012)
 wall(8,'Sill',-.06,11.74,-.57,-.39,1.732,1.873)
 wall(4,'Whitewash',-.036,.18,-.46,.66,5.312,5.999)
 wall(4,'Whitewash',-.031,.184,.57,4.96,5.465,8.272)
 wall(4,'Whitewash',-.055,.225,-.59,-.395,1.998,5.498)
 wall(4,'Plaster',-.091,.255,-.643,-.377,5.283,5.404)
 wall(7,'Edge',-.112,.08,-.884,1.005,5.442,5.502)


def frame(i,detail=False):
 a,b=bays[i];d=-.49 if i!=1 else .175
 if not detail:
  for z in [2.18,2.968,3.06,5.064]:wall(6,'Rail',a-.055,b+.055,-.671,-.43,z-.034,z+.038)
  for u in [a+.27,b-.26]:
   wall(8,'Brace',u-.095,u+.095,-.632,.18,1.54,1.815)
   wall(6,'Bracket',u-.078,u+.078,-.835,-.38,5.26,5.50)
  for j in range(7):
   u=a+j*(b-a)/6;wall(6,'Cedar',u-.031,u+.031,d-.101,d+.02,3,5.13)
  for z in [3.141,4.897]:wall(6,'Cedar',a,b,d-.079,d+.007,z-.041,z+.041)
  for j in range(22):
   u=a+j*(b-a)/22;wall(6,'Board',u,u+(b-a)/22-.008,-.595,-.526,2.149,2.99)
for i in range(3 if fine else 2 if v=='pair' else 1):frame(i)


def grate(i):
 a,b=bays[i];d=-.49 if i!=1 else .175
 for z in [3.28,3.4,3.86,3.962,4.448,4.56,4.77]:
  wall(6,'Teak',a,b,d-.087,d-.045,z-.016,z+.016)
 for j in range(6):
  for t in range(1,6):
   u=a+(j+t/6)*(b-a)/6
   for z,h in ([(3.16,4.88)] if t==3 else [(3.394,3.864),(3.945,4.455),(4.562,4.778)]):wall(6,'Reed',u-.009,u+.009,d-.067,d-.042,z,h)
def roofrows(a,b,d,e,h,rise):
 count=round((b-a)/.163)
 for i in range(count):
  u=a+(i+.5)*(b-a)/count;off=U(-.006,.006)
  beam(7,'Tiles'+str(i%3),loc(u,d-.045,h+off),loc(u,e,h+rise+off),.069,10)
  beam(7,'Endtile',loc(u,d-.071,h-.011),loc(u,d-.014,h+.01),.076,12)
  for j in range(8):
   t=j/8
   beam(7,'Tile lip',loc(u,d+t*(e-d),h+t*rise),loc(u,d+t*(e-d)+.025,h+t*rise+.011),.074,9)
  mesh(7,'Drip',[loc(u+x,d-.048,h+z) for x,z in [(-.071,-.025),(.071,-.025),(0,-.18)]],[(2,1,0)])
def ring(i):
 a=i*pi/27+.001;b=(i+1)*pi/27-.001
 for r0,r1,y,m in [(2.998,3.255,45.922,'Keystone'+str(i%3)),(3.244,3.312,45.856,'Fillet')]:
  xz(2,m,[(xc+r*cos(t),r*sin(t)) for r,t in [(r0,b),(r0,a),(r1,a),(r1,b)]],y,46.042)
def ashlar(a,b,fn=R,delta=-.43,h=.192,rows=10):
 for j in range(rows):
  y=a
  while y<b-.034:
   Y=min(y+U(.31,.95),b)
   if Y>b-.175:Y=b
   band(8,'Rock'+str(random.randrange(7)),fn,y,Y-.008,delta-U(.04,.107),delta+.035,j*h-.033,j*h+h-.041+U(-.007,.006))
   y=Y
for i in range(3 if fine else 2 if v=='pair' else 1):grate(i)
roofrows(-.12,11.56 if fine else 6.8 if v=='pair' else 3.4,-.87,1.07,5.56,.83)
for i in range(27) if fine else range(11,16):ring(i)
ashlar(28,40 if fine else 34.8 if v=='pair' else 31.45)
def leaf(k,m,p,q,w):
 p=Vector(p);q=Vector(q);ax=(q-p).normalized();u=ax.cross(Vector((U(-1,1),U(-1,1),U(-1,1)))).normalized()*w
 c=p.lerp(q,.42);mesh(k,m,[p,c+u,q,c-u,c+ax.cross(u)*.37],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)])
def ivy(u):
 beam(11,'Pot',loc(u,-.71,2.983),loc(u,-.71,3.233),.102,10,.178)
 wall(6,'Rail',u-.185,u+.185,-.91,-.54,2.934,2.994)
 for j in range(23):
  p=Vector(loc(u,-.71,3.206));a=U(-.45,.45);length=U(.26,1.05)
  for t in range(1,17):
   l=t/16;q=Vector(loc(u+a*l,-.726-.243*min(1,4*l)+U(-.037,.037),3.21+.108*sin(pi*l)-l*l*length))
   beam(11,'Twig',p,q,.004,4)
   for _ in range(2):leaf(11,'Ivy'+str(random.randrange(4)),q,q+Vector((U(-.08,.043),U(-.095,.095),U(-.123,.026))),U(.018,.043))
   p=q
ivy(.9)


if fine:
 print('QC module',[(a,(a+b)/2,b,a+(b-a)/6*6-b) for a,b in bays])
 for u in [3.58,6.52,10,11.15]:ivy(u)
 roofrows(-.04,7.37,-.08,2.52,8.36,1.23)
 for j in range(16):
  u=.18+j*6.87/15;wall(6,'Upper',u-.041,u+.041,.349,.538,5.93,8.23)
 for z in [6.14,6.40,7.82,8.04]:wall(6,'Upper',.16,7.09,.368,.532,z-.049,z+.049)
 for u in [0,7.08]:wall(4,'Edge',u-.03,u+.16,.28,.666,5.89,8.28)
 for y0,y1,z,z1 in [(23.6,24.68,3.54,5.04),(25.18,26.15,3.54,5.04),(27.25,27.81,2.95,4.33)]:
  for i in range(11):
   y=y0+i*(y1-y0)/10
   band(6,'Grille',A,y-.012,y+.012,.047,.11,z,z1)
  for i in range(15):
   mid=z+(z1-z)*i/14;band(6,'Grille',A,y0,y1,.031,.096,mid-.012,mid+.012)
 for i in range(44):
  y=21.2+i*.154
  beam(7,'Tiles1',(A(y)-.182,y,5.22),(A(y)+1.51,y,5.62),.071)
  beam(7,'Endtile',(A(y)-.2,y,5.212),(A(y)-.14,y,5.23),.077,12)
 band(4,'Clay',A,21.16,27.93,-.16,.31,5.14,5.219)
 for i in range(15):
  y=25.86+i*.146;beam(7,'Endtile',(A(y)-.21,y,4.522),(A(y)+.043,y,4.641),.076)
 band(4,'Clay',A,25.78,28,-.16,.18,4.44,4.534)
 for j in range(7):
  z=.01+j*.27
  for i in range(3):
   x=1.59+i*.535
   box(8,'Rock'+str(random.randrange(7)),x+.27,27.99,z+.13,.525,.18,.26)
 ashlar(17,28,A,-.005,.315,6);ashlar(40,43.2,R,0,.22,9);ashlar(43.2,49.7,B,0,.21,9);ashlar(49.7,64,B,0,.23,8)
 # canal moss strips
 for fn,y1,y2,offset in [(A,17,28,-.117),(R,28,40,-.54),(R,40,43,-.11),(B,43.2,49.7,-.107),(B,49.7,61,-.11)]:
  for i in range(int((y2-y1)*6)):
   y=y1+i/6;band(8,'Moss',fn,y,y+.174,offset+U(-.008,.02),offset+.09,-.02,U(.046,.144))
 # segmented bridge balustrade and stone courses
 for side in [-1,1]:
  for j in range(12):
   l=j*.287;h=l+.277
   xmin=max(.015,sqrt(max(0,3.26**2-l*l))-.02)
   xmax=min(6.6,1.25+(3.66-h)/.31)
   while xmin<xmax-.08:
    b=min(xmin+U(.57,1.28),xmax);a,c=sorted((side*xmin,side*b))
    box(2,'Masonry'+str(random.randrange(5)),xc+(a+c)/2,46.014,(l+h)/2,c-a-.011,.12+U(0,.033),h-l)
    xmin=b
  for j in range(4):
   x=side*(1.25+1.3375*j);a,b=sorted([x,x+side*1.3375])
   for z,h,m in [(0,.389,'Parapet'),(-.074,.016,'Lip'),(.389,.46,'Lip')]:
    xz(2,m,[(xc+t,road(t)+r) for t,r in [(a+.005,z),(b-.005,z),(b-.005,h),(a+.005,h)]],45.854 if m=='Lip' else 45.89,46.112)
  for x in [1.25,3.91,6.43]:
   box(2,'Pier cap',xc+side*x,46.12,road(x)+.49,.27,.32,.23)
 box(2,'Parapet',xc,46.01,3.854,2.49,.23,.38)
 box(2,'Lip',xc,45.973,3.644,2.52,.268,.077)
 box(2,'Lip',xc,45.973,4.08,2.52,.268,.073)
 # distant side gardens and a second row of homes
 for j in range(18):
  y=50+j*.682
  box(5,'Parapet',B(y)+.144,y,2.31,.18,.17,.82)
 band(5,'Lip',B,49.7,62,.01,.29,2.674,2.794)
 for a,b,y in [(-5.65,.35,62.5),(-17.5,-8.5,68.5),(-19,-1,88)]:
  for z in [3.46,6.46,9.36]:
   if y==88 and z>7:continue
   for i in range(int((b-a)/1.6)):
    x=a+.69+i*1.62
    if abs(x+3.43)>.58:box(5,'Far windows',x,y-.042,z,.806,.123,1.31)
    box(5,'Whitewash',x,y-.112,z,.053,.08,1.32)
    box(5,'Sill',x,y-.102,z-.69,.986,.212,.092)
   box(5,'Sill',(a+b)/2,y-.075,z-1.07,b-a+.22,.28,.152)
 for j in range(4):
  y=62.6+j*1.62
  box(5,'Far windows',-5.68 if j<4 else -8.486,y,3.55,.097,.665,1.22)
 # lantern, bracket, cable, air conditioner
 for z,r0 in [(4.336,.133),(4.781,.119)]:
  beam(12,'Bronze',loc(5.03,-.40,z-.038),loc(5.03,-.40,z+.043),r0,20)
 beam(12,'Bronze',loc(5.03,-.40,4.78),loc(5.03,-.40,5.43),.012)
 wall(12,'Panel',4.1,5.74,-.67,-.61,4.814,5.36)
 beam(12,'Fan',(3.256,27.618,5.541),(3.256,27.68,5.541),.249,36)
 for j in range(16):box(12,'Grid',3.005+.034*j,27.605,5.54,.009,.019,.52)
 for j in range(11):box(12,'Grid',3.266,27.601,5.28+.052*j,.54,.013,.008)
 box(12,'Blue plate',3.683,27.628,5.73,.158,.031,.102)
 for x in [3,3.62]:box(12,'Cable',x,27.83,5.209,.043,.5,.066)
 line=[(3.06,27.8,5.4),(2.76,27.88,5.07),(2.63,27.89,4.7),(2.69,27.89,4.48),(2.92,27.89,4.415),(3.22,27.896,4.706)]
 for a,b in zip(line,line[1:]):beam(12,'Cable',a,b,.019)


def jitter(dx,dy,dz):return Vector((U(-dx,dx),U(-dy,dy),U(-dz,dz)))
def foliage(x,z,y,w,h,groups):
 center=uv(x,z,y);sx=y*w/f;sz=y*h/f
 root=Vector((L(y)-1.34,y+1.25,1.971));fork=root.lerp(center,.44)+Vector((-.66,1.55,0))
 beam(9,'Trunk',root,fork,.115,8,.07)
 nodes=[fork]
 for i in range(groups):
  a=U(0,tau);rad=sqrt(U(0,1));end=center+Vector((sx*cos(a)*rad,U(-.51,.51)*sx,sz*sin(a)*rad))
  start=min(nodes,key=lambda point:(point-end).length_squared)
  node=start.lerp(end,.59)+jitter(.117,.092,.104)
  beam(9,'Trunk',start,node,.025 if i<9 else .009,6,.008)
  beam(9,'Twig',node,end,.011,5,.004)
  nodes.extend([node,end])
  tint=pick([0,1,2,3,4,5])
  for j in range(6):
   b=end+jitter(.24,.254,.231);beam(9,'Twig',end,b,.006,4,.002)
   for e in range(12):
    p=end.lerp(b,U(.2,1))
    q=p+Vector((U(-.119,.124),U(-.13,.13),U(-.176,.085)))
    leaf(9,'Leaf'+str(tint if e%3 else random.randrange(6)),p,q,U(.023,.049))
if fine and v!='street':
 for i,(x,z,y,w,h) in enumerate(clumps[:7]):foliage(x,z,y,w,h,[185,122,97,93,122,83,68][i])
 # grasses at the bank, trailing into the foreground
 for i in range(386):
  y=U(7.8,26);root=Vector((L(y)-U(-.022,.228),y,1.982))
  for j in range(10):
   t=U(-2.03,2.03);height=U(.19,1.04);width=U(.006,.023);reach=U(.24,1.21)
   tip=Vector((cos(t),sin(t),0))*reach;u=Vector((-sin(t),cos(t),U(-.8,.8)))*width
   ps=[]
   for l in range(7):
    a=l/6;ctr=root+tip*(a**1.51)+Vector((0,0,height*(2.55*a-2.39*a*a)))
    ps.extend([ctr-u*(1.02-a),ctr+u*(1.02-a)])
   mesh(10,'Grass'+str(random.randrange(5)),ps,[(l,l+1,l+3,l+2) for l in range(0,12,2)])
 # far willow
 root=Vector((-2.47,53,1.962));fork=Vector((-1.77,54.2,5.26));beam(9,'Trunk',root,fork,.151,8,.1)
 for j in range(115):
  p=uv(U(375,584),U(176,286),U(52,55.5));q=fork.lerp(p,.57)+jitter(.24,.24,.27)
  beam(9,'Trunk',fork,q,.012,5,.007);beam(9,'Twig',q,p,.008,5,.004)
  length=U(1.36,3.98)
  for l in range(29):
   q=p+Vector((U(-.031,.041),U(-.04,.04),-length/29));beam(9,'Twig',p,q,.005,4)
   for i in range(4):
    e=q.lerp(p,i*.22);leaf(9,'Willow'+str(random.randrange(3)),e,e+Vector((U(-.083,.082),U(-.063,.063),U(-.18,-.08))),.018)
   p=q
 # low shrubs along far turn
 for i in range(38):
  y=U(59,69);p=Vector((B(y)+.05,y,1.92));q=p+Vector((U(-.66,.08),.06,U(.05,1.1)));beam(9,'Trunk',p,q,.036)
  for j in range(19):
   a=q+jitter(.31,.29,.19);beam(9,'Twig',q,a,.008,4)
   for t in range(9):
    pt=q.lerp(a,U(.4,1));leaf(9,'Leaf2',pt,pt+jitter(.12,.14,.154),.043)

