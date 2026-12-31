import bpy,os,sys,random,math,time
from math import *
from collections import defaultdict,Counter
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view
args=sys.argv[sys.argv.index('--')+1:];v=args[0]
fine='fine' in args; beauty='color' in args
rng=random.Random(9021);U=rng.uniform;pick=rng.choice
path=os.path.abspath
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene;r=s.render
s.name='LA-P01   |   SIXTH AND HILL'
s.unit_settings.system='METRIC';s.unit_settings.scale_length=1;s.unit_settings.length_unit='METERS'
s.frame_start=s.frame_end=1;r.fps=24;r.fps_base=1
bpy.context.preferences.filepaths.save_version=0
bpy.ops.mesh.primitive_cube_add(size=1)
t=bpy.context.object;t.dimensions=(1,3.2,1.65);bpy.context.view_layer.update()
print('GAUGE',s.unit_settings.system,s.unit_settings.length_unit,tuple(t.dimensions))
assert abs(t.dimensions.y-3.2)<.00001
bpy.data.objects.remove(t,do_unlink=True)
def mk(c,n,pts,fs,center=None):
 mesh=bpy.data.meshes.new(n);o=bpy.data.objects.new(n,mesh);c.objects.link(o)
 if center is None:center=tuple(.5*(min(g)+max(g)) for g in zip(*pts))
 xx,yy,zz=center;o.location=center
 mesh.from_pydata([(x-xx,y-yy,z-zz) for x,y,z in pts],[],fs);mesh.update()
 assert o.scale[:]==(1,1,1) and not o.constraints and o.parent==None
 return o
if v=='axis':
 bpy.ops.mesh.primitive_cylinder_add(radius=.33,depth=.20,location=(5,8,.33))
 t=bpy.context.object
 for a in [0,pi/2,pi]:
  t.rotation_euler=(Matrix.Rotation(a,4,'Y')@Matrix.Rotation(pi/2,4,'X')).to_euler()
  bpy.context.view_layer.update();print('WHEEL',t.location,t.matrix_world.determinant(),t.matrix_world.to_3x3()@Vector((0,0,1)))
C=[]
for i,name in enumerate(['Study','Street','Pershing Square','Biltmore','Towers','Palm grove','Broadleaf','Traffic','Lights and signals','Camera','Daylight','Pedestrians']):
 c=bpy.data.collections.new('%02d   /   '%i+name);s.collection.children.link(c);C.append(c)
def hide(k,b):C[k].hide_viewport=C[k].hide_render=b
hide(0,fine)
def lampcam(k,d,p):
 o=bpy.data.objects.new(d.name,d);C[k].objects.link(o);o.location=p;return o
cam=lampcam(9,bpy.data.cameras.new('60mm   /   Sixth Street'),(0,0,1.63));s.camera=cam;cam.rotation_euler.x=pi/2
s.world=bpy.data.worlds.new('Afternoon haze');bg=s.world.node_tree.nodes.get('Background')
def render(tag):
 r.filepath=path('test/'+tag+'.png');bpy.ops.render.render(write_still=True)
r.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=2
if v=='swap':
 r.resolution_percentage=100;r.resolution_x=170;r.resolution_y=70
 bg.inputs[0].default_value=(.6,.6,.6,1)
 for k,x in [(0,-1),(3,1)]:mk(C[k],str(k),[(x-.6,6,1),(x+.6,6,1),(x,6,2.2)],[(0,1,2)])
 for k in (0,3):hide(k,True);hide(3-k,False);render('swap'+str(k))
 quit()
r.resolution_x=2400;r.resolution_y=1596;r.resolution_percentage=35
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8';r.film_transparent=False
s.display_settings.display_device='sRGB';s.view_settings.view_transform='Standard';s.view_settings.look='None';s.view_settings.exposure=0;s.view_settings.gamma=1
if v=='card':
 bg.inputs[0].default_value=(.18,.18,.18,1);r.resolution_percentage=6;render(v);quit()
V=Vector;X,Y,Z=map(V,[(1,0,0),(0,1,0),(0,0,1)])
bank=defaultdict(lambda:([],[]));group=''
def put(m,P,F):
 p,f=bank[k,group,m];j=len(p);p.extend(P);f.extend(tuple(j+i for i in t) for t in F)
cube=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def box(m,p,w,d,h,u=X):
 a=u*(w/2);b=Z.cross(u)*(d/2);c=Z*(h/2);p=V(p)
 put(m,[p-a-b-c,p+a-b-c,p+a+b-c,p-a+b-c,p-a-b+c,p+a-b+c,p+a+b+c,p-a+b+c],cube)
def B(m,x,y,z,w,d,h):box(m,(x,y,z+h/2),w,d,h)
def loft(m,L,n=10):
 put(m,[p for l in L for p in l],[tuple(reversed(range(n))),tuple(range(n*(len(L)-1),n*len(L)))]+[(j+i,j+(i+1)%n,j+(i+1)%n+n,j+i+n) for j in range(0,(len(L)-1)*n,n) for i in range(n)])
def rod(m,p,q,r,t=None,n=10):
 p=V(p);q=V(q);a=(q-p).normalized();b=a.orthogonal().normalized();c=a.cross(b)
 D=[b*cos(i*tau/n)+c*sin(i*tau/n) for i in range(n)]
 loft(m,[[p+h*r for h in D],[q+h*(t if t!=None else r) for h in D]],n)
def ball(m,p,a,b,c,n=10):
 loft(m,[[V(p)+V((a*cos(i*tau/n)*cos(t),b*sin(i*tau/n)*cos(t),c*sin(t))) for i in range(n)] for t in [-1.48,-1,-.5,0,.5,1,1.48]],n)
def P(x,y,d):return V(((x-600)*d/2000,d,1.63+(688-y)*d/2000))
k=1
B('road',0,10,-.28,180,44.8,.28)
B('walk',0,36.14,0,180,7.48,.16)
k=2
for i in range(9):
 B('steps',3.75,37.16+.32*i,.16,5.5,.32,(i+1)*.145)
 assert abs(37+.32*i+.32-(37+.32*(i+1)))<1e-6
B('terrace',0,79.94,0,180,80.12,1.465)
for x,w in [(-44.5,91),(48.25,83.5)]:B('bed',x,38.44,.16,w,2.88,1.305)
B('lot',0,360,0,800,480,1.465)
assert abs(37+.32*9-39.88)<1e-5 and abs(.16+9*.145-1.465)<1e-6
print('STAIRS',37,39.88,9,.16,1.465,'slope',.145/.32)
cam.data.lens=60;cam.data.sensor_width=36;cam.data.sensor_fit='HORIZONTAL';cam.data.shift_y=289/1200;cam.data.clip_end=1400
def view(p,t,w=None):
 a=cam.copy();a.data=cam.data.copy();C[9].objects.link(a);a.location=p;a.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();a.data.shift_y=0;a.data.lens=31;s.camera=a
 if w:a.data.type='ORTHO';a.data.ortho_scale=w
def sun(key,power,light=(1,1,1)):
 d=bpy.data.lights.new('West','SUN');d.energy=power;d.color=light;d.angle=.022
 o=lampcam(10,d,(0,0,40));o.rotation_euler=V(key).to_track_quat('Z','Y').to_euler();return o
A=V((.66,.7513,0)).normalized();D=Z.cross(A)
def mass(m,p,u,w,d,h):
 box(m,p+u*w/2+Z.cross(u)*d/2+Z*h/2,w,d,h,u)
def base(x,y):return V((x,y,1.465))
wings=[base(-59,180),base(-31.376,212),base(-7.808,244)]
k=3
for j,p in enumerate(wings):
 group='Wing '+str(j+1)
group='Arcade';mass('shadow',wings[0]+D*26.12-A*5,A,113,11,43)
k=4
H=V((.522,.853,0)).normalized()
towers=[(576,355,H,52,60,144,'ivory'),(716,450,X,40,22,106,'silver'),(714,489,X,24,36,212,'peach'),(886,522,H,35,15,227,'rust'),(1050,410,H,60,15,221,'slate'),(1162,328,H,44,14,107,'bone'),(103,300,H,33,38,138,'bone')]
for i,(x,d,u,a,b,h,m) in enumerate(towers):
 p=base((x-600)*d/2000,d);group='Highrise '+str(i)
 if not fine:mass(m,p,u,a,b,h)
k=2;group='Portal'
B('pink',-3.5,49,1.465,3.05,2,2.9);B('pink',.68,49,3.71,5.31,2,.655)
B('pink',3.58,49,1.465,.49,2,2.9);B('ochre',-6,60,1.465,11,4,2.15)
group=''
def facet(o,u):
 n=u.cross(Z)
 return lambda x,z,y=0:o+u*x+Z*z+n*y
def faces(p,u,a,b):
 d=Z.cross(u);return [(facet(p,u),u,a),(facet(p+d*b,-d),-d,b)]
palms=[(100,292,72,45,.19),(-90,102,86,46,.17),(945,935,381,47,.115),(1058,1046,438,44,.125),(1172,1196,333,53,.12),(960,979,452,54,.118),(1228,1150,506,50,.10),(389,408,587,44,.105),(78,78,500,56,.105)]
poles=[(-3.15,33.1,9.84),(4.98,33.8,9.67)]
trees=[(580,521,61,2.2),(660,530,67,2.4),(809,462,62,2.2),(875,454,79,2.9),(746,556,54,1.7),(244,540,64,2.2),(169,578,65,1.8),(1110,565,88,3.6)]
if not fine:
 k=0
 for p in wings:
  mass('cap',p-A*.8-D*.8+Z*47.6,A,20.6,27.6,.55)
  for f,u,w in faces(p,A,19,26):
   for h in [11.3,24.1,40.1,46.9]:box('floor',f(w/2,h,.14),w,.28,.4,u)
 for x,d,u,a,b,h,m in towers:
  for f,t,w in faces(base((x-600)*d/2000,d),u,a,b):
   for j in range(1,int(h/4)):box('floor',f(w/2,4*j,.05),w,.10,.34,t)
 for a,b,c,d,r0 in palms:
  p=base((a-600)*d/2000,d);q=P(b,c,d);rod('palm',p,q,r0*1.5,r0)
  ball('crown',q,2.1,2,1.4)
 for x,y,z in poles:
  rod('iron',(x,y,.16),(x,y,z),.10,.047)
  for j in [-1,1]:rod('iron',(x,y,z),(x+1.59*j,y,z+.73),.052)
 for x,y,d,h in trees:
  t=P(x,y,d);ball('canopy',t,h,h,h);rod('tree',base(t.x,d),t,.24,.07)
def panel(m,f,x,z,w,h,dep,front,u):box(m,f(x,z,front-dep/2),w,dep,h,u)
k=3
for j,p in enumerate(wings):
 group='Wing '+str(j+1)
 mass('brick',p+Z*47.2,A,19,26,.4)
 mass('brick',p+D*25.62,A,19,.38,47.2)
 mass('brick',p+A*18.62+D*.38,A,.38,25.24,47.2)
 for h in [0]+[11.3+3.2*i for i in range(10)]+[40.4]:
  mass('inner',p+A*.39+D*.39+Z*h,A,18.22,25.22,.16)
 for f,u,w in faces(p,A,19,26):
  def wall(m,x,z,a,b,t=.38,y=0):panel(m,f,x,z,a,b,t,y,u)
  wall('brick',w/2,5.8,w,11.6)
  for i in range(5):
   a=w/5;x=a*(i+.5);ww=1.34 if w==19 else 1.69
   for side in [-1,1]:wall('brick',x+side*(a+ww)/4,25.9,(a-ww)/2,28.6)
   for l in range(9):
    h=11.6+l*(28.6/9)
    wall('brick',x,h+.35,ww,.7)
    wall('glass',x,h+1.77,ww,2.14,.055,-.245)
    wall('brick',x,h+(2.84+28.6/9)/2,ww,28.6/9-2.84)
   for side in [-1,1]:wall('stone',x+side*(a+ww)/4,43.7,(a-ww)/2,7)
   wall('stone',x,41.05,ww,1.7)
   wall('glass',x,43.9,ww,4,.06,-.26)
   for l in range(12):
    xa=ww*(l/12-.5);xb=xa+ww/12
    def zarch(t):return 44.42+sqrt(max(0,(ww/2)**2-t*t))
    put('stone',[f(x+t,z,y) for z0 in [False,True] for t,y in [(xa,0),(xb,0),(xb,-.38),(xa,-.38)] for z in [47.2 if z0 else zarch(t)]],cube)
  wall('inner',w/2,23.6,w-4.4,47.2,.22,-2)
group=''
cars=[(-3.26,30.58,-.22,'ocean'),(-8.85,30.79,-.13,'metal'),(-8.12,27.8,-.16,'indigo')]
def driver(x,y,a):
 u=V((cos(a),sin(a),0));return facet(V((x,y,0)),u),u
if not fine:
 k=0
 for x,y,a,m in cars:
  f,u=driver(x,y,a)
  box('body',f(0,.6),3.64,1.69,.77,u);box('body',f(-.33,1.2),2.5,1.48,.47,u)
  for j in [-1,1]:
   ball('mirror',f(.77,1,j*.912),.107,.106,.06)
   for side in [-1,1]:rod('tyre',f(j*1.15,.315,.68*side),f(j*1.15,.315,.86*side),.315,None,16)
k=11
def ped(m,b,a,r,t=None):rod(m,W+V(b),W+V(a),r,t,10)
W=V((3.26,33.52,.16))
ball('skin',W+Z*1.525,.116,.101,.143);ped('skin',(0,0,1.30),(0,0,1.46),.072)
ped('tee',(0,0,.86),(-.06,0,1.31),.146,.163)
for j in [-1,1]:
 y=.094*j
 ped('shorts',(0,y,.88),(.15*j+.035,y,.52),.108,.09)
 ped('skin',(.15*j+.035,y,.52),(.265*j,y,.103),.084,.042)
 ped('sock',(.23*j,y,.255),(.265*j,y,.09),.057,.048)
 ball('shoe',W+V((.265*j+.046,y,.047)),.15,.062,.04752)
 ped('tee',(-.056,y*2,1.32),(.01,y*2.05,1.129),.078,.067)
 ped('skin',(.01,y*2.05,1.129),(.04-.165*j,y*2,.935),.057,.044)
 ball('skin',W+V((.04-.165*j,y*2,.913)),.05,.048,.075)
ball('hair',W+V((-.029,0,1.61)),.124,.108,.078)
k=8
B('box',4.34,33.04,.16,.72,.59,1.435);B('box',5.93,33.9,.16,.67,.62,1.38)
rod('gold',(6.96,33.3,.16),(6.96,33.3,.64),.10)
ball('gold',(6.96,33.3,.64),.099,.099,.086)
B('iron',4.69,33.57,2.64,.49,.37,1.12)
ball('red',(4.69,33.36,3.6),.112,.056,.112)
bpy.context.view_layer.update()
for a,b,p in [(304,239,wings[1]+47.6*Z),(536,299,wings[2]+47.6*Z),(408,190,V(poles[0])),(895,212,V(poles[1])),(516,573,V((-1.975,48,4.365))),(1018,748,V((6.96,33.3,.726))),(880,570,V((4.69,33.36,3.6)))]:
 x,y,d=world_to_camera_view(s,cam,p);dx=x*1200-a;dy=(1-y)*798-b;print('MARK',a,b,round(dx,2),round(dy,2));assert max(abs(dx),abs(dy))<22
if v=='back':
 view((9,49,4),(1,32,1.6));r.resolution_percentage=17
k=8
for z in [2.76,3.61]:rod('iron',(4.98,33.8,z),(4.69,33.7,z),.045)
if v=='white':r.resolution_percentage=100

sample='sample' in args
def rim(m,p,u,w,d,z,h,q):mass(m,p+z*Z-(u+Z.cross(u))*q,u,w+2*q,d+2*q,h)
if fine:
 k=3
 for j,p in enumerate(wings):
  if sample and j!=1:continue
  group='Wing '+str(j+1)
  for z,h,q,m in [(46.8,.17,.32,'stone'),(46.97,.31,.39,'trim'),(47.28,.24,.68,'trim'),(47.52,.17,.84,'cap'),(47.69,.15,.92,'cap'),(40.2,.34,.26,'stone'),(40.54,.10,.36,'bone'),(11.31,.34,.33,'stone')]:
   rim(m,p,A,19,26,z,h,q)
  for f,u,w in faces(p,A,19,26):
   box('stone',f(.29,25.85,.035),.72,.15,28.6,u)
   box('stone',f(w-.28,25.85,.035),.65,.15,28.6,u)
group=''
def corner():
 t=wings[1]+Z*44.6
 view(t-A*5-D*10+Z*.42,t+A*1.4)
def arch(m,f,x,z,a,b,dep,y):
 for l in range(16):
  i=l*pi/16;j=(l+1)*pi/16
  put(m,[f(x+cos(t)*r,z+sin(t)*r,d) for d in [y-dep,y] for t,r in [(i,a),(i,b),(j,b),(j,a)]],cube)
def details(p,j,extra):
 global group,k
 k=3;group='Wing '+str(j+1)
 for f,u,w in faces(p,A,19,26):
  def strip(m,x,z,a,b,d,y):panel(m,f,x,z,a,b,d,y,u)
  for i in range(5):
   if sample and (i not in ([0,1,4] if "pair" in args else [0 if w==19 else 4])):continue
   x=(i+.5)*w/5;a=.67 if w==19 else .845
   for l in range(10):
    h=12.30+l*28.6/9 if l<9 else 41.90
    b=2.14 if l<9 else 2.52
    if not extra:
     strip('sill',x,h-.075,2*a+.36,.15,.51,.21)
     strip('iron',x,h+b-.56,2*a,.093,.12,-.095)
     for t in [-1,1]:strip('trim',x+t*(a-.04),h+b/2,.083,b,.18,-.06)
     if l==9:
      arch('sill',f,x,h+b,a-.063,a+.13,.34,.12)
      for t in [-1,1]:strip('sill',x+t*(a+.065),h+b/2,.133,b,.21,.122)
    else:
     for t in [-.48,0,.48]:strip('trim',x+t*a,h+b/2,.035,b,.055,-.18)
     for t in [.33,.67]:strip('trim',x,h+b*t,2*a,.035,.052,-.176)
     if l==9:
      for t in range(1,6):rod('iron',f(x,44.42,-.13),f(x+cos(pi*t/6)*a,44.42+sin(pi*t/6)*a,-.13),.028,n=6)
     if l<9 and U(0,1)<.48:strip(pick(['shade','shade2','shade3']),x,h+1.91,a*1.86,.36,.03,-.219)
   if not extra:
    strip('bone',x,24.22,w/5,.18,1.03,1)
    for t in [-.34,.34]:strip('sill',x+t*w/5,23.83,.21,.64,.74,.73)
   else:
    strip('bone',x,25.09,w/5,.1,.135,.965)
    for t in range(13):strip('sill',x+(t-6)*w/65,24.68,.071,.77,.091,.94)
    for t in range(6):strip('cap',x+(t-2.5)*w/30,47.04,.24,.49,.61,.64)
  if extra:
   for l in range(37):
    for x in [.39,w-.39]:strip('sill',x,11.94+l*.775,.75+.35*(l%2),.712,.21,.154)
if fine:
 for j,p in enumerate(wings):
  if not sample or j==1:details(p,j,False)

def leaf(p,q,d,t,m,w):
 a=t*w
 put(m,[p,q-a,q+a,d],[(0,2,1),(1,2,3)])
def frond(p,angle,L,drop,up,n=40):
 u=V((cos(angle),sin(angle),0));t=Z.cross(u);c=U(-.21,.21)
 def at(a):return p+L*(a*u+Z*(up*a-drop*a*a)+t*(c*a*a))
 for j in range(9):rod('rib',at(j/9),at((j+1)/9),L*.011*(1-j/11),L*.011*(1-(j+1)/11),5)
 for i in range(n):
  for h in [-1,1]:
   a=.1+.89*(i+U(0,.9))/n;q=at(a);l=L*U(.16,.27)*sin(a*pi)**.5
   b=at(min(1,a+.095))-q
   mid=q+b*.57+l*(t*h*.54+Z*U(-.42,.18))
   end=q+b*1.4+l*(t*h*U(.59,1)+Z*U(-1.26,-.46))
   leaf(q,mid,end,(u+Z*(up-drop*2*a)).normalized(),pick(['fern','leaf','leaf','frond','frond2']),L*U(.009,.021))
def wheel(f,u,j,side):
 y=side*.75
 def wh(m,c,d,r,n=32):rod(m,f(j,.315,y+c*side),f(j,.315,y+d*side),r,n=n)
 wh('rubber',-.10,.10,.315);wh('chrome',.10,.11,.223);wh('iron',.11,.12,.197);wh('chrome',.12,.14,.078)
 for i in range(7):
  t=tau*i/7
  rod('chrome',f(j,.315,y+.126*side),f(j+.21*cos(t),.315+.21*sin(t),y+.118*side),.031,.039,7)
if fine:
 for j,p in enumerate(wings):
  if not sample or j==1:details(p,j,True)
 if sample:
  k=5;group='Frond';frond(V((0,0,3)),0,2.5,.9,.87)
  k=7;group='Wheel';wheel(*driver(0,0,0),0,1)
k=11;group='Walker'
ball('shorts',W+Z*.878,.145,.173,.11)
ball('skin',W+V((.109,0,1.51)),.032,.029,.039)
for j in [-1,1]:
 ball('shorts',W+V((.15*j+.035,.094*j,.522)),.087,.089,.057)
 ball('skin',W+V((.008,.19*j,1.131)),.062,.059,.055)
 ball('hair',W+V((.079,.072*j,1.559)),.039,.031,.019)
 for h in [.174,.21]:rod('indigo',W+V((.249*j,j*.094,h)),W+V((.245*j,j*.094,h+.016)),.059)
group=''
if fine and not sample:
 k=4
 for i,(x,d,u,a,b,h,m) in enumerate(towers):
  p=base((x-600)*d/2000,d);group='Highrise '+str(i)
  mass('navy' if i in [0,3,4,6] else m,p,u,a,b,h)
  saved=rng.getstate()
  for side,(f,t,w) in enumerate(faces(p,u,a,b)):
   def st(m,x,z,w,h,d=.2,y=.17):panel(m,f,x,z,w,h,d,y,t)
   if i in [1,5]:
    for z in range(6,h,2):st(m,w/2,z,w,.056,.03,.03)
    if i==5 and side==0:
     st('iron',8,h-11,9,14,.25,.3);ball('redstone',f(7,h-11,.29),2.5,2.5,2.5)
    continue
   n=round(w/[3.85,3,1.62,1.65,2.24,2,2.38][i]);pitch=w/n
   step=[4.23,4,3.1,3.08,3.7,4,3.24][i];rail=['ivory','metal','rose','copper','blue','bone','sand'][i]
   if side==0 and i==0:rail='blue'
   if side==0 and i==3:rail='auburn'
   for l in range(1,int(h/step)):
    z=step*l
    if i==6 and z>116:continue
    if z>205:continue
    st(rail,w/2,z,w,1.62 if i==0 and side else .28,.23,.217)
    if i==0 and side:st('bone',w/2,z+1.2,w,.122,.24,.24)
    for j in range(n):
     col=pick((['ice','azure','azure','lake'] if side==0 else ['deep','deep','sea','teal']) if i==0 else [['ice'],[],['lake','lake','ice'],['dust','dust','rose2','terra'],['sky','lake','azure'],[],['ice','sea']][i])
     st(col,(j+.5)*pitch,z+step/2,pitch-.14,step-(1.69 if i==0 and side else .34),.11,.103)
   for j in range(n+1):
    st(rail,j*pitch,h/2,.64 if (i==0 and j%2==0 and side) else .135,h,.37,.325)
    if i in [0,4]:st('silver',j*pitch,h/2,.066,h,.38,.381)
   if i==2:
    for j in range(3):st('sand',w*(j+.5)/3,h/2,1.34,h,.7,.61)
   if i==6:
    for z in range(14,90,11):st('sand',w/2,z,w,1.8,.46,.4)
  rng.setstate(saved)
  if i==1:
   for j in range(6):B('silver',p.x+j*6+2,d+9,107.465,4,5,U(2,6))
   for j in range(3):rod('bone',(p.x+j*6+3,d+6,107.46),(p.x+j*6+2,d+6,130),1.05,.12)
   ball('ocean',(p.x+33,d,97),1.62,.48,2.04)
   for j in range(5):rod('silver',(p.x+31.66,d-.39,96+.49*j),(p.x+34.34,d-.39,96+.49*j),.093)
 rng.seed(1921)
 # palm grove
 k=5
 for idx,(a,b,c,d,r0) in enumerate(palms):
  group='Washingtonia %02d'%idx;rng.seed(187+idx);p=base((a-600)*d/2000,d);q=P(b,c,d);ht=(q-p).length
  def trunk(t):return p.lerp(q,t)+X*sin(t*pi)*(-1.63 if idx<2 else U0)
  U0=U(-.24,.24)
  n=int(ht/.16)
  for i in range(n):
   t=i/n;rad=r0*(1.09-.28*t+.67*exp(-18*t)+.32*t**7)
   rod(pick(['palm','palm','bark','husk']),trunk(t),trunk((i+1)/n),rad,rad*U(1.02,1.18),9)
   if t>.54 or idx<2:
    for j in range(4):
     ang=tau*(j/4+i*.092);u=V((cos(ang),sin(ang),0))
     rod(pick(['husk','bark']),trunk(t)+u*.76*rad,trunk(t)+u*1.29*rad+Z*.157,.076,.019,5)
  scale=1.24 if idx<2 else U(.76,1.08)
  ball('husk',q-Z*.26,.31,.31,.60)
  for j in range(50 if idx<6 else 31):
   layer=j%5
   up=U(.33,.64)+layer*.45
   frond(q+Z*(layer*.15-.27),j*2.4+U(-.21,.21),U(1.72,2.61)*scale*(1-.128*layer),U(1.03,1.69),up,35 if idx<6 else 23)
  for j in range(20):
   z=tau*j/20;t=X*cos(z)+Y*sin(z)
   leaf(q,q+t*.48-Z*.58,q+t*.53-Z*U(.74,1.6),Z.cross(t),'husk',.14)
 # shade trees
 k=6
 def tuft(p,h,count):
  for i in range(count):
   a=U(0,tau);b=U(-1,1);u=X*cos(a)+Y*sin(a);t=u*sqrt(1-b*b)+Z*b
   q=p+t*h*U(.18,1)**.42;d=Z.cross(u);l=U(.082,.218)
   leaf(q,q+(u+Z*b)*l*.6,q+(u+Z*(b-.33))*l,d,pick(['sage','green','green','lime','fern']),l*.39)
 for idx,(x,y,d,h) in enumerate(trees):
  group='Canopy '+str(idx);p=P(x,y,d);root=base(p.x,d);tr=root.lerp(p,.49)
  rod('bark',root,tr,.163,.108)
  for j in range(12):
   a=j*2.4;u=V((cos(a),sin(a),0));tip=p+u*U(.27,.93)*h+Z*U(-.55,.69)*h
   b=tr.lerp(tip,.44)+u*.32;rod('bark',tr,b,.078,.05,6);rod('bark',b,tip,.053,.021,6)
   for l in range(6):
    q=tip+V((U(-.57,.57),U(-.54,.54),U(-.46,.58)))
    rod('bark',tip,q,.016,.004,5)
    ball(pick(['green','fern','sage']),q,.29,.31,.26,6);tuft(q,.56,131)
 group='Hedges'
 for j in range(64):
  x=U(-19,19);q=V((x,U(65,84),U(3.3,4.37)))
  rod('bark',base(q.x,q.y),q,.162);ball('fern',q,1.52,1.51,1.72);tuft(q,1.79,635)
 for j in range(45):
  p=V((U(-13,.32) if j<32 else U(7.3,14),U(37.65,40.24),1.67))
  ball('fern',p,.4,.39,.37);tuft(p,.51,136)
 for i,x in enumerate([-4.5,-3.93,-3.1,-10,8.72,-2.6]):
  q=V((x,39,U(1.92,2.95)))
  rod('palm',base(x,39),q,.19)
  for j in range(19):frond(q,2.4*j,U(.7,1.18),1.21,U(.75,2.16),16)
 group=''
 k=7
 for i,(x,y,a,m) in enumerate(cars):
  f,u=driver(x,y,a);group='City car '+str(i)
  def section(x,w,z,h,b):
   return [f(x,t,w*i) for t,i in [(z,-.85),(z,.85),(z+.066,1),(h-.095,1),(h,.91),(h+.026,.62),(h+.026,-.62),(h,-.91),(h-.095,-1),(z+.066,-1)]]
  # section traces horizontal +x then +z; f lateral points -y, reversed for +x
  def chassis(m,L):loft(m,[section(x,w,z,h,0)[::-1] for x,w,z,h in L])
  chassis(m,[(-1.82,.69,.28,.78),(-1.68,.818,.218,.914),(-1.18,.835,.204,.916),(.67,.839,.201,.858),(1.54,.793,.221,.777),(1.78,.706,.245,.717),(1.82,.65,.318,.65)])
  chassis('wind',[(-1.72,.754,.851,.92),(-1.41,.714,.889,1.292),(-1.19,.701,.9,1.39),(-.74,.689,.894,1.42),(.197,.696,.876,1.39),(.44,.699,.85,1.31),(.966,.781,.81,.912)])
  chassis(m,[(-1.47,.72,1.264,1.36),(-1.19,.74,1.337,1.42),(-.47,.73,1.366,1.448),(.184,.701,1.33,1.42),(.442,.68,1.257,1.351)])
  for side in [-1,1]:
   def pt(dx,z,t=.82):return f(dx,z,side*t)
   for j in [-1.15,1.15]:
    wheel(f,u,j,side)
    for l in range(12):
     def arc(t):return pt(j+.336*cos(t),.309+.336*sin(t),.843)
     rod(m,arc(l*pi/12),arc((l+1)*pi/12),.021,n=5)
   for dx,dz in [(-1.65,-1.34),(-1.08,-.91),(-.38,-.37),(.91,.39)]:
    rod(m if dx!=-.38 else 'iron',pt(dx,.881,.783),pt(dz,1.365,.702),.052,.042,7)
   rod('chrome',pt(-1.6,.91),pt(.82,.875),.014)
   rod('iron',pt(.5,.91),pt(.57,1,.927),.035);ball(m,pt(.57,1,.94),.118,.079,.062)
   for dx in [-1.15,-.21]:
    rod('chrome',pt(dx,.787,.84),pt(dx+.155,.79,.84),.021)
    rod('trim',pt(dx-.07,.863,.839),pt(dx-.09,.473,.839),.005)
   ball('light',pt(1.673,.65,.546),.128,.192,.078)
   ball('ruby',pt(-1.724,.731,.69),.111,.084,.103)
   ball('light',pt(1.761,.384,.53),.051,.086,.042)
  for z in [.39,.591]:
   box('iron',f(1.809,z),.049,.835,.138,u)
   for t in [-.05,0,.05]:box('chrome',f(1.839,z+t),.018,.813,.009,u)
  box('plate',f(1.861,.414),.019,.327,.146,u);ball('chrome',f(1.857,.592),.035,.07,.066)
  for j in [-1.15,1.15]:rod('rubber',f(j,.315,-.74),f(j,.315,.74),.049)
 k=8
 for i,(x,y,z) in enumerate(poles):
  group='Twin arm '+str(i)
  rod('iron',(x,y,.16),(x,y,z+.081),.108,.05,16)
  for t,h,a,b in [(.16,.095,.267,.23),(.255,.069,.185,.178),(.324,.38,.153,.105),(z-.143,.22,.082,.083)]:rod('iron',(x,y,t),(x,y,t+h),a,b,16)
  for j in [-1,1]:
   tip=1.06 if j==1 and i==0 else 1.57
   def at(t):return V((x+j*(.5*t*t+tip*.62*t**3),y,z+(.66 if i==0 and j<0 else .41)*(1-(1-t)**4)+t*.231))
   for l in range(14):rod('iron',at(l/14),at((l+1)/14),.045,.045,9)
   t=at(1);ball('steel',t,.332,.128,.089);ball('light',t-Z*.05,.294,.12,.054);rod('iron',t,t+Z*.153,.029)
  B('iron',x,y,1.405,.218,.25,2.07)
 group='Signal'
 for j in range(3):
  z=3.6-j*.303
  rod('iron',(4.69,33.39,z),(4.69,33.18,z),.146,n=20)
  rod('red' if j==0 else 'off',(4.69,33.179,z),(4.69,33.174,z),.109,n=20)
  for l in range(8):
   def shade(t):return V((4.69+.133*cos(t),33.165,z+.133*sin(t)))
   rod('iron',shade(l*pi/8),shade((l+1)*pi/8),.025)
 B('iron',4.84,33.63,2.025,.32,.32,.081)
 B('iron',4.67,33.55,1.84,.39,.38,.46)
 for x in [4.34,5.93]:
  y=32.741 if x<5 else 33.584
  for l in range(7):B('steel',x,y,.31+l*.032,.388,.014,.014)
  B('steel',x+.18,y,.79,.041,.027,.16)
 for z,r1 in [(.17,.164),(.238,.126),(.608,.133),(.686,.077)]:rod('gold',(6.96,33.3,z),(6.96,33.3,z+.048),r1,n=12)
 rod('gold',(6.79,33.3,.47),(7.124,33.3,.47),.066)
 rod('gold',(6.96,33.3,.51),(6.96,33.134,.51),.071)
 B('iron',4.91,33.335,3.938,.905,.101,.354)
 B('plate',4.91,33.277,3.959,.838,.018,.309)
 B('navy',4.786,33.327,2.588,.644,.06,.217)
 B('iron',4.94,33.53,3.97,.098,.59,.26)
 for x in [-.24,.24]:
  B('iron',4.91+x,33.26,4.005,.174,.019,.207)
 B('iron',4.91,33.26,4.015,.558,.028,.188)
 put('iron',[(5.30,33.246,4.102),(5.13,33.246,4.223),(5.13,33.246,3.981)],[(0,1,2)])
 def sign(txt,x,y,z,h,m):
  o=bpy.data.curves.new(txt,'FONT');o.body=txt;o.align_x='CENTER';o.align_y='CENTER';o.size=h;o.extrude=.003
  ob=lampcam(8,o,(x,y,z));ob.rotation_euler.x=pi/2
  if beauty:labels.append((o,m))
 labels=[]
 sign('ONE WAY',4.85,33.228,4.112,.108,'plate');sign('6th St',4.78,33.286,2.697,.119,'plate')
 for x,y in [(-3.15,33.05),(7.49,33.82)]:
  rod('steel',(x,y,.16),(x,y,2.77),.034);B('plate',x,y-.051,2.15,.289,.045,.57)
  for j in range(4):B('blue',x,y-.079,2.225+j*.074,.22,.02,.021)
 for x,y in [(3.68,41.2),(5.42,44),(11.41,48),(13,47),(.39,53)]:
  rod('iron',(x,y,1.465),(x,y,3.54),.047);ball('light',(x,y,3.6),.182,.182,.172)
  rod('iron',(x,y,3.58),(x,y,3.612),.185)
 k=2;group='Steps'
 for x in [1,6.5]:
  sg=1 if x==6.5 else -1
  for i in range(9):
   z=.16+.145*(i+1);B('sand',x+sg*.181,37.16+i*.32,.16,.361,.32,z+.48-.16)
   B('bone',x+sg*.181,37.16+i*.32,z+.48,.393,.331,.06)
  for i in range(15):
   xx=x+sg*(i+.5)*.52;z=1.47+min(.6,.056*i)
   B('sand',xx,36.81,.16,.52,.38,z-.16)
   B('bone',xx,36.81,z,.54,.422,.057)
   if i%3==1:B('iron',xx,36.61,.679+.082*i,.135,.032,.099)
 for j in range(9):B('bone',3.75,37.023+.32*j,.16+(j+1)*.145-.024,5.5,.059,.028)
 B('sand',4.95,42.5,1.465,5,.81,.54)
 ball('coral',(.081,54,1.57),.49,.49,.51)
 for i in range(-9,10):B('grout',i*1.7,34.7,.16,.012,4.58,.002)
 for i in range(4):B('grout',0,32.76+i*1.23,.16,37,.012,.002)
 B('ivory',0,29.17,0,42,.154,.002)
 for j in range(3):B('ivory',8.2+j*.93,26,0,.47,7,.003)
 group=''
 print('ASSETS',len(bank),sum(len(b) for a,b in bank.values()),sorted(set(m for i,g,m in bank)))
palette=dict(p.split(':') for p in """auburn:6a5160 azure:476d8a bark:533c2d bed:474231 blue:427294 bone:e8d6c0 box:839a91 brick:974635 cap:214245 chrome:bfc8d0 copper:d7a694 coral:e98f6d deep:193141 dust:4b4456 fern:23441b frond:527725 frond2:325221 glass:22424b gold:f4b328 green:406b17 grout:4d5051 hair:453125 husk:775439 ice:7ca1ba indigo:123676 inner:141820 iron:223136 ivory:f8f3e4 lake:477393 leaf:24451b light:eee6cb lime:91aa23 lot:6f6456 metal:b9b5af navy:163146 ocean:09335a ochre:f7c035 off:241817 palm:967258 peach:dd9e86 pink:eab1c6 plate:faf4e5 red:ff1822 redstone:b33825 rib:8b9142 road:414044 rose:e4aa8f rose2:965d55 rubber:101117 ruby:be141b sage:62832a sand:d9b58e sea:183e4b shade:859087 shade2:47555a shade3:bea98b shadow:60362a shoe:d2d1c8 shorts:1b2136 sill:dacbb6 silver:c9d1d0 skin:d68d65 sky:9bc1d9 sock:eae8e1 steel:647277 steps:968775 stone:d9be99 teal:095064 tee:f5ebe7 terra:6b5160 terrace:cdaf90 trim:254344 walk:b0a396 wind:092138""".split())
def rgb(h):
 return tuple(((v/255+.055)/1.055)**2.4 if v>10 else v/3294.6 for v in bytes.fromhex(h))+(1,)
materials={}
def material(m):
 if m in materials:return materials[m]
 mat=materials[m]=bpy.data.materials.new(m.title());ns=mat.node_tree.nodes;link=mat.node_tree.links.new
 bs=ns.get('Principled BSDF');bs.location=(150,230);ns.get('Material Output').location=(480,230)
 def node(t,x,y):
  a=ns.new('ShaderNode'+t);a.location=(x,y);return a
 def val(n,t):bs.inputs[n].default_value=t
 col=rgb(palette[m]);val('Base Color',col);mat.diffuse_color=col
 glass=m in 'wind glass sea sky teal azure lake ice dust deep rose2 terra'.split()
 met=m in 'gold iron trim cap chrome silver steel blue'.split()
 paint=m in ['ocean','metal','indigo','ruby']
 val('Metallic',.84 if m=='chrome' else .54 if met or paint else .31 if glass else 0)
 val('Roughness',.126 if glass else .24 if met or paint else .69)
 if glass:val('IOR',1.49);val('Transmission Weight',.23 if m=='glass' else .04)
 if paint:val('Coat Weight',.65);val('Coat Roughness',.12)
 if m=='skin':val('Subsurface Weight',.071)
 if m=='red':val('Emission Color',rgb('ff142a'));val('Emission Strength',4.7)
 if m in 'sage green fern lime leaf frond frond2'.split():val('Emission Color',col);val('Emission Strength',.042);val('Specular IOR Level',.18)
 if m in 'brick stone sand road walk steps terrace bone sill palm bark husk pink box bed silver'.split() or glass:
  co=node('TexCoord',-1220,70).outputs['Object']
  noise=node('TexNoise',-765,-180)
  link(co,noise.inputs['Vector']);noise.inputs['Scale'].default_value=.25 if glass else 4 if m in ['bark','palm','road'] else .9
  noise.inputs['Detail'].default_value=5
  mix=node('MixRGB',-163,431);mix.inputs[1].default_value=tuple(a*.33 for a in col);mix.inputs[2].default_value=tuple(a*1.45 for a in col)
  link(noise.outputs[0],mix.inputs[0]);link(mix.outputs[0],bs.inputs[0])
  bump=node('Bump',-149,-125);bump.inputs['Strength'].default_value=.32;bump.inputs['Distance'].default_value=.003 if glass else .027
  link(noise.outputs[0],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
  if m in ['brick','stone']:
   rot=node('VectorRotate',-994,547);rot.rotation_type='Z_AXIS';rot.inputs['Angle'].default_value=-atan2(.7513,.66);link(co,rot.inputs[0])
   dot=node('VectorMath',-756,612);dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=(1,-1,0);link(rot.outputs[0],dot.inputs[0])
   sep=node('SeparateXYZ',-770,380);link(co,sep.inputs[0])
   vec=node('CombineXYZ',-548,645);link(dot.outputs[1],vec.inputs[0]);link(sep.outputs['Z'],vec.inputs[1])
   if m=='brick':
    joint=node('TexBrick',-337,795);joint.inputs['Color1'].default_value=rgb('73382c');joint.inputs['Color2'].default_value=rgb('ba6a4e');joint.inputs['Mortar'].default_value=rgb('ba8872')
    for t,a in [('Scale',1),('Brick Width',.41),('Row Height',.178),('Mortar Size',.009),('Mortar Smooth',.05)]:joint.inputs[t].default_value=a
   else:
    rot2=node('VectorRotate',-536,935);rot2.rotation_type='Z_AXIS';rot2.inputs['Angle'].default_value=.7854;link(vec.outputs[0],rot2.inputs[0]);vec=rot2
    joint=node('TexChecker',-312,873);joint.inputs[1].default_value=rgb('e5d4bb');joint.inputs[2].default_value=rgb('c6ad91');joint.inputs['Scale'].default_value=2.14
   link(vec.outputs[0],joint.inputs[0]);mix.blend_type='MULTIPLY';mix.inputs[2].default_value=(.47,.39,.35,1);link(joint.outputs[0],mix.inputs[1])
  if m in ('walk','sand','steps','road','palm','bark','box','silver','bone','pink','terrace'):
   finegrain=node('TexNoise',-769,-543);finegrain.inputs['Scale'].default_value=27 if m=='road' else 13
   link(co,finegrain.inputs[0]);link(finegrain.outputs[0],bump.inputs['Height']);bump.inputs['Distance'].default_value=.009
   stretch=node('VectorMath',-1103,-125);stretch.operation='MULTIPLY';stretch.inputs[1].default_value=(4,4,.63) if m in ('sand','steps','bark','palm','box') else (1,1,1)
   link(co,stretch.inputs[0]);link(stretch.outputs[0],noise.inputs[0])
   mix.inputs[1].default_value=tuple(a*(.77 if m in ('silver','bone','pink') else .48) for a in col);mix.inputs[2].default_value=tuple(a*1.14 for a in col)
   if m=='road' and v in ['wet','patch']:
    val('Roughness',.13);val('Coat Weight',.7)
    if v=='patch':link(noise.outputs[0],bs.inputs['Roughness'])
 return mat
if beauty:
 for o,m in ([] if sample else labels):o.materials.append(material(m))
 bg.inputs[0].default_value=(.17,.28,.42,1)
 key=sun((.3,-.77,.78),4,(1,.82,.61))
if v=='swatch':r.resolution_percentage=18
if v=='match':r.resolution_percentage=23

