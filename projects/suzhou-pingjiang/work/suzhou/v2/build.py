import bpy,math,sys,random,os,time
from mathutils import Vector
from math import *
from collections import defaultdict
args=sys.argv[sys.argv.index('--')+1:];v=args[0];P=os.path.abspath
s=bpy.context.scene;c=s.camera;r=s.render;M=bpy.data.materials;O=bpy.data.objects
s.name="SZ-PJ02   |   Pingjiang · late afternoon";s['Version']='SZ-PJ02';s.frame_set(1)
C=sorted(s.collection.children,key=lambda a:a.name)
U=random.uniform;pick=random.choice
V=Vector
def render(name,box=None,p=100,n=16):
 r.resolution_percentage=p;r.use_border=r.use_crop_to_border=box!=None
 if box:
  x,y,w,h=box
  r.border_min_x=(x+.05)/1913;r.border_max_x=(x+w+.05)/1913;r.border_min_y=1-(y+h-.05)/1380;r.border_max_y=1-(y-.05)/1380
 s.cycles.samples=n;r.filepath=P('cache/'+name+'.png');bpy.ops.render.render(write_still=True)
def look(campos,target,lens):
 c.location=campos;c.data.lens=lens;c.data.shift_y=0;c.rotation_euler=(V(target)-V(campos)).to_track_quat('-Z','Y').to_euler()
def save():
 bpy.context.view_layer.update();r.filepath='//Suzhou-v2.png';s.cycles.samples=16;r.resolution_percentage=100;r.use_border=False;r.use_crop_to_border=False
 bpy.ops.wm.save_as_mainfile(filepath=P(v+'.blend'),relative_remap=False,compress=True)
def pix(p):
 return (550+p.x*2138.89/p.y,417+(3.68-p.z)*2138.89/p.y)
def make(k,m,name,vs,fs,ctr,smooth=False):
 g=bpy.data.meshes.new(name);g.from_pydata(vs,[],fs);g.update()
 if smooth:g.polygons.foreach_set('use_smooth',[True]*len(fs))
 o=O.new(name,g);C[k].objects.link(o);o.location=ctr;o['finish']=m;g.materials.append(M[m]);return o
def leaf(vs,fs,p,tip,w,seg=6):
 # petiole to pointed tip, ribs curved around central vein
 d=tip-p;length=max(.076,min(.189,d.length*U(.88,1.17)))
 axis=(d.normalized()+V((.01,0,-.38))).normalized()
 width=min(length*U(.19,.26),max(.015,w.length*1.12))
 side=axis.cross(w).cross(axis).normalized()*width
 up=axis.cross(side).normalized()
 a=len(vs);vs.append(p)
 bend=U(-.19,.14);tw=U(-.45,.45)
 for j in range(1,seg):
  t=j/seg;u=sin(t*pi)**.8*(1.18-.37*t)
  center=p+axis*(t*length)+V((0,0,-.23*t*t*length))+up*(length*bend*sin(pi*t))
  for sg in [-1,0,1]:vs.append(center+(side*sg+up*width*(abs(sg)*.20+sg*tw*t))*u)
 fs.extend([(a,a+1,a+2),(a,a+2,a+3)])
 for i in range(seg-2):
  for j in range(2):
   h=a+1+3*i+j;fs.append((h,h+3,h+4,h+1))
 h=len(vs);vs.append(p+axis*length+V((0,0,-.23*length)));fs.extend([(h-3,h,h-2),(h-2,h,h-1)])
def foliage(sample):
 random.seed(333);num=0
 for o in list(C[9].objects):
  m=o['finish']
  if not m.startswith('Leaf') or o.name.startswith('Far'):continue
  vs=[];fs=[];old=o.data.vertices
  for i in range(0,len(old),5):
   p=old[i].co;tip=old[i+2].co;w=(old[i+1].co-old[i+3].co)/2
   x,y=pix(p+o.location)
   if sample and not(0<x<200 and -15<y<175):continue
   if not sample and (x< -30 or y< -35 or (p+o.location).y>34):
    h=len(vs);vs.extend(old[i+j].co[:] for j in range(5));fs.extend([(h+j,h+(j+1)%4,h+4) for j in range(4)]);continue
   leaf(vs,fs,p,tip,w);num+=1
  if vs:make(9,m,'Canopy / '+m,vs,fs,o.location,True)
  bpy.data.objects.remove(o,do_unlink=True)
 print('QC blades',num,flush=True)
def clay():
 m=M.new('Neutral');m.use_nodes=True;m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.36,.36,.36,1)
 for o in s.objects:
  if o.type=='MESH':o.data.materials[0]=m
 s.world.node_tree.nodes['Mix'].inputs[1].default_value=(.44,.44,.44,1) if s.world.node_tree.nodes.get('Mix') else (1,1,1,1)
def sampleleaf():
 foliage(True)
 for o in list(s.objects):
  if o.type=='MESH' and not o.name.startswith('Canopy'):o.hide_render=True
 m=M.new('Leaf clay');m.use_nodes=True
 m.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.075,.075,.075,1);s.view_settings.exposure=-.6
 for o in C[9].objects:o.data.materials[0]=m
 render('blade',(40,55,235,196),100,4)
 obj=next(x for x in s.objects if x.name.startswith('Canopy'))
 g=obj.data;ctr=g.vertices[0].co+obj.location
 for o in C[9].objects:o.hide_render=o!=obj
 g2=make(9,obj['finish'],'Study',[p.co.copy() for p in list(g.vertices)[:17]],[tuple(p.vertices)for p in list(g.polygons)[:12]],obj.location,True)
 obj.hide_render=True;g2.data.materials[0]=m
 c.data.type='ORTHO';c.data.ortho_scale=.26
 for j,d in enumerate([(0,-1,0),(-.7,.4,.45),(0,0,1)]):
  look(ctr+V(d),ctr+g.vertices[16].co*.0+(g.vertices[16].co-g.vertices[0].co)*.5,50);render('leaf'+str(j),None,12,3)
if v=='blade':sampleleaf()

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
def loc(u,d,z):return (2.09-.271*u+d,28+u,z)
def wall(k,m,a,b,d,e,h,j):
 if min(j-h,b-a,e-d)>.00001:cub(k,m,[loc(u,x,z) for z in (h,j) for u,x in [(a,d),(a,e),(b,e),(b,d)]])

def flush(name):
 for (k,m),(vs,fs) in D.items():
  center=sum((V(p) for p in vs),V((0,0,0)))/len(vs)
  ob=make(k,m,name+' / '+m,[V(p)-center for p in vs],fs,center)
  if k==6:
   mod=ob.modifiers.new('Worn edge','BEVEL');mod.width=.0025;mod.segments=2
 D.clear()
def stone(fn,x,w,z,h,kind='Rock',k=8):
 a=U(.06,.17);d=U(.046,.11)
 half=w*.5-.004;hh=h*.5-.004
 # broken corners; front chamfer, shoulders, bed
 pts=[(-1+a,-1),(-.47,-1),(.26,-1),(1-a,-1),(1,-.64),(1,.12),(1,.81),(1-a,1),(.45,1),(-.26,1),(-1+a,1),(-1,.72),(-1,-.12),(-1,-.79)]
 l=U(-.023,.023);q=U(-.022,.022)
 pts=[(u*half+U(-.011,.011)+t*q,t*hh+U(-.012,.012)+u*l) for u,t in pts];n=len(pts)
 vs=[fn(x+w*.5+u*sc,z+hh+t*st,dp+U(-j,j)) for sc,st,dp,j in [(.918,.845,-d,.014),(1,1,-d+.026,.012),(.98,.96,.054,0)] for u,t in pts]
 fs=[tuple(range(n)),tuple(range(3*n-1,2*n-1,-1))]+[(i+r0,i+n+r0,(i+1)%n+n+r0,(i+1)%n+r0)for r0 in [0,n]for i in range(n)]
 mesh(k,kind+str(random.randrange(7 if kind=='Rock' else 5)),vs,fs)
def runstones(fn,x0,x1,h0,heights,wmin=.28,wmax=.93):
 for height in heights:
  a=x0
  while a<x1-.02:
   b=min(x1,a+U(wmin,wmax));b=x1 if x1-b<.23 else b
   stone(fn,a,b-a,h0,height)
   a=b
  h0+=height
def banks(sample):
 random.seed(79)
 for ob in list(C[8].objects):
  if ob.name.startswith('08 / Rock') or ob.name=='08 / Moss':O.remove(ob,do_unlink=True)
 H=[.18,.16,.213,.238,.147,.217,.194,.149,.208,.21]
 runstones(lambda x,z,d:(R(-x)-.432+d,-x,z),-31.52 if sample else -40,-28,-.026,H)
 runstones(lambda x,z,d:(x,28+d,z),1.61,3.23,-.025,[.21,.19,.226,.181,.267,.218,.193,.18,.26],.46,.94)
 if not sample:
  runstones(lambda x,z,d:(A(-x)+d,-x,z),-28,-17,-.026,[.254,.316,.267,.28],.65,1.27)
  for f,l,h in [(R,40,43.2),(B,43.2,49.7),(B,49.7,64)]:
   runstones(lambda x,z,d:(f(-x)+d,-x,z),-h,-l,-.01,H)
 flush('Weathered courses')
def joinery(i):
 a,b=[(.29,3.34),(3.54,6.69),(6.89,10.83)][i]
 for j in range(6):
  u=a+(b-a)*j/6;w=(b-a)/6
  for z in (3.06,4.913):
   wall(6,'Panel',u+.036,u+w-.036,-.6,-.54,z,z+.111)
   for t in [z+.003,z+.089]:wall(6,'Teak',u+.04,u+w-.04,-.62,-.584,t,t+.012)
  for z in [3.26,3.849,4.46,4.772]:wall(6,'Teak',u,u+w,-.608,-.561,z,z+.015)
 for z in [2.149,2.89]:wall(6,'Upper',a,b,-.636,-.58,z,z+.038)
 for j in range(3):
  u=a+.15+j*(b-a-.3)/2
  wall(6,'Bracket',u-.06,u+.06,-.612,-.46,1.954,2.188)
def skirt(first):
 band(4,'Whitewash',A,26 if first else 17,27.995,-.044,.019,.868,2.005)
 if not first:
  for o in C[4].objects:
   if o.name=='04 / Whitewash':
    for vert in o.data.vertices:
     p=o.matrix_world@vert.co
     if 16<p.y<=28.002 and p.z<2.01 and abs(p.x-A(p.y))<.008:vert.co.x-=.044
  for o in C[8].objects:
   if o.name.startswith('Weathered'):
    for vert in o.data.vertices:
     p=o.matrix_world@vert.co
     if 17<p.y<28.001 and p.z>.78 and abs(p.x-A(p.y))<.13:vert.co.x+=.082
def study(detail=False):
 banks(True);joinery(0);skirt(True)
 if detail:details()
 flush('Joinery')
 save()
 for o in list(s.objects):
  if o.type=='MESH' and o.name.startswith('09 /'):o.hide_render=True
 mat=M.new("Stone sample");mat.use_nodes=True;mat.node_tree.nodes['Principled BSDF'].inputs[0].default_value=(.42,.42,.42,1)
 for o in s.objects:
  if o.type=='MESH':o.data.materials[0]=mat
 render(v,(935,588,520,605),100,5)
 look((-1.07,26.83,2.21),(1.99,28.95,2.2),24);render(v+'side',None,20,4)
 c.data.clip_start=3.16;render(v+'cut',None,18,3)
if v=='fit':study()

def details():
 o=O['12 / Silk'];ctr=o.location.copy()
 print('QC silk',ctr[:],o.dimensions[:])
 for a in o.data.vertices:
  a.co.x*=.855;a.co.y*=.855
 o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
 for j in range(14):
  z=-.212+.424*j/13;rad=.1823*sqrt(1-(z/.267)**2)
  for i in range(24):
   def pp(t):return ctr+V((rad*cos(t),rad*sin(t),z))
   beam(12,'Panel',pp(i*tau/24),pp((i+1)*tau/24),.0036,5)
 for j in range(12):
  t=tau*j/12
  for i in range(12):
   def pp(z):
    rr=.1827*sqrt(1-(z/.267)**2);return ctr+V((rr*cos(t),rr*sin(t),z))
   beam(12,'Bronze',pp(-.204+i*.034),pp(-.204+(i+1)*.034),.0026,5)
 for j in range(8):
  a=ctr+V((.012*cos(j),.012*sin(j),-.248))
  beam(12,'Bronze',a,a+V((U(-.015,.015),U(-.015,.015),-.14)),.003,6)
 for u in [.19,3.44,6.79,10.93]:
  for z in [2.246,2.89,5.213]:
   beam(6,'Bronze',loc(u,-.645,z),loc(u,-.605,z),.025,10)
 # two timber returns around the central recess
 for u in [3.6,6.63]:
  wall(6,'Cedar',u-.07,u+.07,-.564,-.471,3.038,5.173)
 for i in range(7):
  u=3.63+i*.49
  wall(6,'Post',u-.043,u+.043,-.003,.152,2.996,5.102)
 for z in [3.114,3.403,3.993,4.65,4.975]:wall(6,'Rail',3.54,6.69,-.039,.034,z,z+.046)
if v=='unit':study(True)


if v=='gloss':
 mat=M.new('test metal');mat.use_nodes=True;b=mat.node_tree.nodes['Principled BSDF'];b.inputs['Metallic'].default_value=.8;b.inputs['Roughness'].default_value=.24
 for ob in s.objects:
  if ob.type=='MESH':
   ob.data.materials[0]=mat
   if ob.name.startswith('Joinery') and ob.modifiers:print('QC',ob.name,len(ob.data.polygons),len(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons))
  if ob.type=='LIGHT':ob.hide_render=True
 l=bpy.data.lights.new('strip','AREA');l.shape='RECTANGLE';l.size=.33;l.size_y=5;l.energy=24
 ob=O.new('scan',l);s.collection.objects.link(ob)
 look((-2.73,27,2.92),(1.4,29.5,2.9),26)
 s.view_settings.exposure=-1.5
 for j in range(3):
  ob.location=(-2.9,27+2.3*j,3.23);ob.rotation_euler=(V((1.2,30,3))-ob.location).to_track_quat('-Z','Y').to_euler();render('strip'+str(j),None,19,4)


ROIs={'sample':(985,580,384,574),'leaves':(34,26,467,530),'rocks':(912,915,491,335),'wash':(1263,141,452,654),'pool':(269,765,545,512),'wood':(757,464,470,493)}
if v in ROIs and 'only' in args:
 render(v,ROIs[v])


if v=='pair':
 banks(True);joinery(0);joinery(1);details();flush('Joinery')
 o=O['Joinery / Teak'];dg=bpy.context.evaluated_depsgraph_get();m=o.modifiers[0]
 for n in [2,3,2]:
  m.segments=n;dg.update();print("QC test",n,len(o.evaluated_get(dg).data.polygons))
 look((-3.52,27.85,3.8),(1,30.36,3.26),32);render('pair',None,25,4)


def herb(k,m,p,q,w):
 a,b=D[k,m];leaf(a,b,p,q,V((w,0,0)),5)
def tendrils():
 random.seed(252)
 for i,u in enumerate([.9,3.58,6.52,10,11.15]):
  origin=V(loc(u,-.71,3.207))
  for j in range([36,54,25,30,20][i]):
   p=origin.copy();t=U(0,tau);length=U(.41,1.18)*[.65,1.15,.8,.60,.69][i];w=U(.06,.39)*[.89,1.03,.82,.75,.78][i]
   for l in range(1,13):
    a=l/12;w1=min(1,a*3)*w
    q=origin+V((w1*cos(t)-.11*a,w1*sin(t),.069+.103*sin(a*pi*1.8)-length*a*a))+V((U(-.026,.036),U(-.036,.036),0))
    q.x=min(q.x,loc(q.y-28,-.67,0)[0])
    beam(11,'Twig',p,q,.0038,4)
    for j1 in range(3):
     e=p.lerp(q,U(.12,1));herb(11,'Ivy'+str(random.randrange(4)),e,e+V((U(-.102,.025),U(-.107,.107),U(-.092,.081))),.043)
    p=q
 # broken grassy embankment with lower broadleaf layer
 for i in range(468):
  y=U(8,25);p=V((L(y)-.023,y,1.995));t=U(-1.24,1.24);w=U(.36,1.33);h=U(.34,1.14)
  for j in range(1,10):
   a=j/9;q=V((L(y)-.023+cos(t)*w*a,y+sin(t)*w*a,1.995+h*(1.37*a-1.48*a*a)))
   beam(10,'Twig',p,q,.006,5,.003)
   for side in [-1,1]:
    herb(10,'Leaf'+str(pick([0,2,3,5])),q,q+V((U(-.056,.11),side*U(.04,.119),U(-.056,.127))),.032)
   p=q
 flush('Bankside')
 for o in s.objects:
  if o.name.startswith('Bankside / Ivy') or o.name.startswith('Bankside / Leaf'):o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons))
def extra():
 random.seed(68)
 # distant habitation facing the canal behind the arch
 for x in [-14.38,-12.76,-11.14,-9.52]:
  box(5,'Far windows',x,68.392,3.43,.327,.065,1.46)
  box(5,'Sill',x,68.331,2.69,.633,.172,.094)
  box(5,'Upper',x,68.331,3.64,.439,.038,.037)
 for x in [-8.42,-7.82,-7.24,-6.66,-6.12,-5.63]:
  box(5,'Upper',x,68.16,3.42,.084,.18,4.15)
  box(5,'Far windows',x+.235,68.26,3.82,.416,.17,2.55)
 box(5,'Clay',-7.036,68.03,5.457,3.911,1.32,.169)
 box(5,'Whitewash',-7.036,68.339,2.09,3.8,.33,1.61)
 box(5,'Arch',-7.036,68.47,.54,3.76,1.3,1.65)
 for i in range(13):
  x=-8.68+i*.266;box(5,'Rail',x,67.82,2.73,.051,.05,.874)
 box(5,'Far windows',-3.34,62.391,3.46,.746,.09,1.294)
 box(5,'Far windows',-3.34,62.391,6.46,.746,.09,1.294)
 box(5,'Post',-7.08,67.82,3.158,3.688,.092,.093)
 for i in range(3):
  x=-8.226+i*.834
  beam(5,'Bronze',(x,67.65,5.41),(x,67.65,4.6),.013)
  beam(5,'Silk',(x,67.65,4.365),(x,67.65,4.86),.155,16)
 # thin roof tile seams, lintels, shaded rear window shutters
 for k in range(2):
  x,y,w,top= [(-2.65,62.5,6,10.65),(-13,68.5,9,10.8)][k]
  for j in range(2):
   xx=x+(-1 if j==0 else 1)*(w*.5+.17)
   for t in range(11):
    beam(5,'Tiles2',(xx,y-.256+t*.198,top+.009),(x,y-.256+t*.198,top+1.38),.047)
  for z in [2.31,5.3,8.31,10.65]:
   box(5,'Whitewash',x,y-.103,z,w+.39,.326,.109)
 # real eave runners and timber trim
 for i in range(33):
  u=i*11.53/32
  beam(7,'Edge',loc(u,-.89,5.409),loc(u,.53,5.955),.057,8)
 for z in [6.05,8.125]:wall(6,'Teak',.146,7.125,.342,.491,z,z+.048)
 for u in [.055,7.04]:wall(4,'Whitewash',u-.11,u+.165,.224,.67,6.002,8.268)
 # weathered stone threshold at the whitewashed corner
 box(8,'Rock3',2.42,27.939,1.865,1.534,.258,.261)
 # a few courses of irregular voussoir shoulder fill
 for o in C[2].objects:
  if o.name.startswith('02 / Masonry'):
   for p in o.data.vertices:
    p.co.x+=U(-.022,.022);p.co.z+=U(-.034,.034);p.co.y+=U(-.021,.021)
   mod=o.modifiers.new('Chipped shoulder','BEVEL');mod.width=.016;mod.segments=2
 flush('Quayside')
def channel():
 for fn,y0,y1,d in [(A,18,28,-.116),(R,28,40,-.547),(R,40,43,-.097),(B,49.7,61,-.08)]:
  for j in range(int((y1-y0)*15)):
   y=y0+j/15;x=fn(y)+d
   h=U(.022,.149)+.024*sin(4*y)
   beam(8,'Moss',(x,y,-.01),(x+.017,y,h),.046,6,.027)
 flush('Algae')
def refine():
 foliage(False)
 banks(False)
 for i in range(3):joinery(i)
 details();skirt(False);flush('Joinery')
 tendrils();extra();channel()
 random.seed(892)
 # twig fans and wands over the distant bank
 for i in range(56):
  p=V((-1.77,54.2,5.26))
  q=V((U(-4.04,.72),U(51.7,54.4),U(7.17,9.65)))
  for j in range(6):
   end=p.lerp(q,1/(6-j))+V((U(-.137,.137),U(-.186,.186),U(.01,.086)))
   beam(9,'Trunk',p,end,.018-.002*j,5)
   for w in [-1,1]:
    x=end+V((U(.15,.8)*w,U(-.31,.28),U(.1,.77)))
    beam(9,'Twig',end,x,.008,5,.002)
    for n in range(5):
     pt=x.lerp(end,n/6);beam(9,'Twig',pt,pt+V((U(-.21,.19),.02,U(.09,.36))),.004,4,.001)
   p=end
  length=U(1.52,4.77)
  for j in range(32):
   end=p+V((U(-.035,.029),.022,-length/32));beam(9,'Twig',p,end,.005,4)
   for n in range(4):
    pt=p.lerp(end,n/4);herb(9,'Willow'+str(pick([0,1,2])),pt,pt+V((U(-.082,.084),.016,-.129)),.014)
   p=end
 flush('Willow lace')
 for o in C[6].objects:
  if o.name=='06 / Lintel':
   for vert in o.data.vertices:
    p=o.matrix_world@vert.co
    if p.y<28.0:vert.co.y+=.055
 print('QC',[(a,a+(b-a)/6*6-b)for a,b in [(.29,3.34),(3.54,6.69),(6.89,10.83)]])
 save()
 render('expanded',None,34,5)
 look((-3.29,27.6,3.19),(-.08,31.56,2.95),23);render('expandedS',None,23,4)
 look((-7.8,54,2.36),(-7.7,68,3.95),29);render('expandedR',None,21,4)
if v=='geo':refine()


if v=='checker':
 m=M.new('Metric');m.use_nodes=True;t=m.node_tree;n=t.nodes.new;link=t.links.new
 tc=n('ShaderNodeTexCoord');chk=n('ShaderNodeTexChecker');chk.inputs['Scale'].default_value=2.5;link(tc.outputs['Object'],chk.inputs[0]);link(chk.outputs[0],t.nodes['Principled BSDF'].inputs[0])
 for o in s.objects:
  if o.type=='MESH':o.data.materials[0]=m
 print('QC',set(tuple(o.scale)for o in s.objects))
 render('check',None,23,3)
 look((-2,28,1.53),(.42,31.74,2.42),28);render('checkS',None,20,3)


def col(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def create(m):
 global nt,b,geo
 nt=M[m].node_tree;b=nt.nodes.get('Principled BSDF')
 geo=new('NewGeometry',-2250,-870).outputs[0]
def new(t,x,y):
 a=nt.nodes.new('ShaderNode'+t);a.location=(x,y);return a
def setval(sock,value):
 if isinstance(value,str):value=col(value)
 if isinstance(value,(float,int,tuple,list)):sock.default_value=value
 else:nt.links.new(value,sock)
def noise(f,detail=3,stretch=None,y=-820):
 vec=geo
 if stretch:
  n=new('VectorMath',-2020,y);n.operation='MULTIPLY';setval(n.inputs[0],vec);setval(n.inputs[1],stretch);vec=n.outputs[0]
 n=new('TexNoise',-1790,y);setval(n.inputs[0],vec);n.inputs['Scale'].default_value=f;n.inputs['Detail'].default_value=detail;n.inputs['Roughness'].default_value=.664
 return n.outputs[0]
def ramp(val,a,d,h,l,x=-1460,y=-881):
 n=new('ValToRGB',x,y);p,q=n.color_ramp.elements;p.position=a;q.position=d
 p.color=col(h) if isinstance(h,str) else (h,h,h,1);q.color=col(l) if isinstance(l,str) else (l,l,l,1)
 setval(n.inputs[0],val);return n.outputs[0]
def mix(f,a,d,mode='MIX',x=-647,y=-884):
 n=new('MixRGB',x,y);n.blend_type=mode
 for socket,value in zip(n.inputs,[f,a,d]):setval(socket,value)
 return n.outputs[0]
def bump(h,dist,amt,x=-250,y=-590):
 n=new('Bump',x,y);setval(n.inputs['Height'],h);n.inputs['Strength'].default_value=amt;n.inputs['Distance'].default_value=dist;setval(b.inputs['Normal'],n.outputs[0])
def shadetree():
 for p,pal in [('Leaf',['65762f','7d8133','234539','41633a','858835','254e3b']),('Grass',['2a4d2c','798156','a68645','28703e','1b4723']),('Ivy',['144630','196846','26704b','0c4b36']),('Willow',['aca43e','bf9030','a3ab46'])]:
  for i,h in enumerate(pal):
   create(p+str(i));color=col(h)
   a=noise(19,2);dark=tuple(x*.45 for x in color[:3])+(1,);bright=tuple(x*1.24 for x in color[:3])+(1,)
   var=mix(a,dark,bright)
   setval(b.inputs[0],var);setval(b.inputs['Roughness'],.275 if p=='Leaf' else .46)
   tr=next(n for n in nt.nodes if n.type=='BSDF_TRANSLUCENT')
   setval(tr.inputs[0],tuple(x*1.24 for x in color[:3])+(1,))
   setval(next(n for n in nt.nodes if n.type=='MIX_SHADER').inputs[0],.354)
   bump(noise(84,2,None,-1215),.00143,.62)
   setval(b.inputs['Emission Color'],var);setval(b.inputs['Emission Strength'],.048 if p=='Leaf' else .039)
if v=='leafmat':
 shadetree();save();render('leaves',ROIs['leaves']);look((-.92,15.1,6.21),(-4.27,19.17,6.46),58);render('leafS',None,20,5)


def mathnode(a,operation,d,x,y):
 n=new('Math',x,y);n.operation=operation;setval(n.inputs[0],a);setval(n.inputs[1],d);return n.outputs[0]
def height():
 sp=new('SeparateXYZ',-1950,-1740);setval(sp.inputs[0],geo);return sp.outputs[2]
def rng(a,l,h,p,q,x=-1090,y=-1590):
 n=new('MapRange',x,y)
 for i,j in enumerate((a,l,h,p,q)):setval(n.inputs[i],j)
 return n.outputs[0]
def stonefinish():
 o=O['Algae / Moss']
 o.hide_render=True;o.hide_set(True);o.hide_viewport=True
 print('QC Moss prototype disabled',o.hide_render)
 for m in M:
  tag=m.name
  if not tag.startswith(('Rock','Masonry','Keystone','Lip','Parapet','Sill','Arch','Beam stone','Pier cap','Fillet','Brace','Bank','Coping')):continue
  create(tag)
  h=['a69684','837f77','acada6','a2998f','8b6d5b','9d7465','968e84'][int(tag[-1])] if tag[-1].isdigit() else '8d837b' if tag in ['Arch','Bank'] else 'aba497'
  a=noise(4.5,6,(1,1,1.7));n=noise(39,3,None,-1184);pore=noise(92,2,None,-1513)
  low=ramp(a,.29,.622,'352e2a',h);spot=ramp(n,.274,.614,'30281f','fff7ef',-1460,-1186)
  color=mix(.72,low,spot,'MULTIPLY',-977,-913)
  crystal=ramp(pore,.53,.761,.0,.28,-1491,-1487)
  stone=mix(crystal,color,'cdc5b2','MIX',-718,-864)
  line=mathnode(height(),'ADD',mathnode(a,'MULTIPLY',.28,-1114,-1872),-926,-1789)
  damp=rng(line,.214,.66,.90,0,-698,-1630)
  wet=mix(damp,stone,'232f20','MULTIPLY',-362,-921);growth=rng(line,.14,.32,.96,0,-430,-1792)
  algae=ramp(n,.351,.66,'081c0d','546c25',-432,-2098)
  setval(b.inputs[0],mix(growth,wet,algae,'MIX',-165,-953))
  setval(b.inputs['Roughness'],rng(damp,0,1,.84,.33,-440,-1348))
  bump(mix(.61,n,pore,'MIX',-777,-1232),.018,.89)
if v=='rockmat':
 stonefinish();save();render('rocks',ROIs['rocks']);look((.02,26.7,1.7),(1.36,30.2,1.15),40);render('stoneS',None,22,5)


def weather():
 for m in ['Whitewash','Whitewash.001','Whitewash.002','Plaster','Plaster.001','Far','Pier']:
  create(m)
  h=height();broad=noise(1.51,6);medium=noise(8.9,5,None,-1166);small=noise(67,3,None,-1546);run=noise(6,3,(5,5,.35),-1975)
  foundation=ramp(broad,.229,.739,'c4cbca','f1f5f5')
  fleck=ramp(small,.19,.54,'34352e','fffffe',-1478,-1259)
  marks=mix(.52,foundation,fleck,'MULTIPLY',-1084,-982)
  # rain descending from the exterior unit, top return and the two window sills
  mask=None
  for j,(pt,scale) in enumerate([((2.916,27.995,4.53),(5.67,2.78,1.5)),((3.618,27.95,4.57),(7,2.8,1.42)),((1.74,27.992,4.1),(6,3,.57)),((A(25.32),25.32,2.51),(2,5,.87)),((A(26.03),26.03,2.43),(2,6,.85)),((2.99,27.96,3.88),(5,2,3.86)),((2.61,27.9,7.94),(3.8,2,1.1))]):
   yy=1450+j*340
   diff=new('VectorMath',-2050,yy);diff.operation='SUBTRACT';setval(diff.inputs[0],geo);setval(diff.inputs[1],pt)
   sc=new('VectorMath',-1780,yy);sc.operation='MULTIPLY';setval(sc.inputs[0],diff.outputs[0]);setval(sc.inputs[1],scale)
   rad=new('VectorMath',-1550,yy);rad.operation='LENGTH';setval(rad.inputs[0],sc.outputs[0])
   fall=rng(rad.outputs[1],.06,1.27,1,0,-1330,yy)
   mask=fall if mask is None else mathnode(mask,'MAXIMUM',fall,-984,yy)
  mask.node.label="Sheltered runoff"
  heightmap=mathnode(h,'ADD',mathnode(medium,'MULTIPLY',.98,-1181,-1479),-940,-1641)
  ground=rng(heightmap,1.54,2.031,.87,0,-623,-1709)
  salt=ramp(medium,.328,.574,.18,.94,-1297,-1879)
  tide=mathnode(ground,'MULTIPLY',salt,-424,-1708)
  streak=ramp(run,.267,.595,.81,.062,-1351,-2119)
  rr=mathnode(mask,'MULTIPLY',streak,-612,1470)
  wall=mix(rr,marks,'69513b','MULTIPLY',-387,1506)
  wear=mathnode(mask,'MULTIPLY',.191,-763,1894)
  pitting=mathnode(mathnode(medium,'ADD',wear,-614,1902),'ADD',mathnode(small,'MULTIPLY',.37,-421,2115),-307,1878)
  peel=rng(pitting,.919,.962,0,.79,13,1745)
  body=mix(peel,wall,'454541','MIX',254,1574)
  shade=mix(tide,body,'423c32','MULTIPLY',278,1242)
  setval(b.inputs[0],shade);bump(mix(.62,small,medium,'MIX',-1038,-2484),.012,.72)
  setval(b.inputs['Emission Color'],shade);setval(b.inputs['Emission Strength'],.067 if m!='Far' else .143)
if v=='wallmat':
 weather();save();render('wash',ROIs['wash'])
 look((.22,22.425,3.15),(3.46,27.95,3.4),38);render('wallS',None,21,4)


def canal():
 create("Canal")
 f1=noise(1.46,2.1,(.93,2.75,1),-801)
 f2=noise(7.15,1.32,(.42,3.1,1),-1286)
 f3=noise(.48,3,(1.94,1.84,1),-1844)
 shape=mix(.047,f1,f2,'MIX',-980,-682)
 var=rng(f3,.18,.79,.011,.101,-811,-1602)
 ripple=mix(var,shape,f2,'MIX',-625,-780)
 bump(ripple,.00349,.434)
 depth=ramp(f3,.24,.77,'103339','244140',-1070,-1208)
 setval(b.inputs[0],depth);setval(b.inputs['Roughness'],.009)
 setval(b.inputs['Emission Color'],'143b48');setval(b.inputs['Emission Strength'],.51)
 # daylight on the rear glazing, including its reflection
 create('Far windows');setval(b.inputs[0],'274252');setval(b.inputs['Roughness'],.159)
 create('Far')
 setval(b.inputs['Emission Color'],'bfd9f1');setval(b.inputs['Emission Strength'],.359)
if v=='watermat':
 canal();save();render('pool',ROIs['pool'])
 look((-.81,2,3.66),(-3.38,46,3.37),66);render('poolS',None,22,5)


def timber():
 for m in ['Panel','Panel.001','Reed','Teak','Upper','Cedar','Post','Board','Rail','Grille','Lintel','Bracket']:
  create(m);fine=m in ['Reed','Teak','Cedar']
  n=noise(12,4,(3.4,.57,3.6) if m in ['Lintel','Rail','Teak'] else (3.91,3.66,.344))
  wood=ramp(n,.244,.747,'180f0e' if not fine else '32160e','583825' if not fine else 'a56644')
  patch=ramp(noise(5,3,None,-1260),.25,.64,'482a17','ece3c9',-1251,-1260)
  finish=mix(.72,wood,patch,'MULTIPLY')
  setval(b.inputs[0],finish);setval(b.inputs['Roughness'],rng(n,.2,.8,.74,.28))
  setval(b.inputs['Specular IOR Level'],.33)
  bump(n,.0039,.55)
 # Thin silk, falloff around the interior flame
 create('Silk')
 n=noise(126,2)
 setval(b.inputs[0],ramp(n,.24,.76,'440908','8e1608'))
 d=new('VectorMath',-1251,-1091);d.operation='SUBTRACT';setval(d.inputs[0],geo);setval(d.inputs[1],(.32687,33.03,4.57))
 e=new('VectorMath',-985,-1260);e.operation='MULTIPLY';setval(e.inputs[0],d.outputs[0]);setval(e.inputs[1],(5.3,.27,1.35))
 l=new('VectorMath',-735,-1290);l.operation='LENGTH';setval(l.inputs[0],e.outputs[0])
 a=rng(l.outputs[1],.067,.19,1,0,-478,-1138)
 g=rng(l.outputs[1],.07,.58,1,0,-475,-1511)
 setval(b.inputs['Emission Color'],mix(a,mix(g,'4a0605','aa2206','MIX',-134,-1136),'ffac44','MIX',92,-1226))
 setval(b.inputs['Emission Strength'],rng(a,0,1,.287,3.62,91,-1493));setval(b.inputs['Roughness'],.64);bump(n,.001,.4)
 create('Glass.001')
 setval(b.inputs['Roughness'],.071);setval(b.inputs['Transmission Weight'],.79)
 h=height();reach=rng(h,6.2,7.9,0,.64,-1391,-1770)
 setval(b.inputs['Emission Color'],'8bafcd');setval(b.inputs['Emission Strength'],mathnode(reach,'MULTIPLY',noise(3,3,(1,1.4,.21),-1347),-513,-1131))
if v=='timber':
 timber();save();render('wood',ROIs['wood'])
 look((-2.83,29.006,4),(1.03,31.7,3.92),38);render('woodS',None,21,6)


if v=='return':
 for m in ['Teak','Panel']:
  o=O['Joinery / '+m]
  count=0
  for w in o.data.vertices:
   pt=o.matrix_world@w.co
   if 31.53<pt.y<34.7 and pt.z>3:
    w.co.x+=.605;count+=1
  print('QC adjust',m,count)
 save()
 render('midproof',(903,548,193,269),100,6)
 look((-2.83,29.006,4),(1.03,31.7,3.92),38);render('midS',None,18,4)


if v=='mask':
 for tag in ['Whitewash','Whitewash.001','Plaster','Plaster.001','Pier']:
  create(tag);n=next(q for q in nt.nodes if q.label=='Sheltered runoff')
  e=new('Emission',0,0);setval(e.inputs[0],n.outputs[0]);setval(nt.nodes['Material Output'].inputs[0],e.outputs[0])
 render('sources',(1158,195,698,829),66,2)


world=s.world.node_tree;mixsky=world.nodes.get('Background').inputs[0].links[0].from_node
sun=O['Sun']
if v=='neutral':
 render('draft',None,26,4)
 for obj in C[13].objects:obj.hide_render=True
 mixsky.inputs[1].default_value=(.617,.617,.617,1)
 render('soft',None,22,4)
 sun.hide_render=False;sun.rotation_euler=V((.7,-.3,-.343)).to_track_quat('-Z','Y').to_euler();sun.data.angle=.019;sun.data.energy=2.3;sun.data.color=(1,1,1)
 render('hard',None,22,4)
 O['01 / Canal'].hide_render=True
 for o in s.objects:
  if o.get('finish')=='Glass':o.hide_render=True
 render('bare',None,22,3)


def lighting():
 mixsky.inputs[1].default_value=(.254,.557,1.058,1)
 sun.data.angle=.091;sun.data.energy=4.1
 bpy.data.lights['Canal bounce'].energy=365
 bpy.data.lights['Tree edge'].energy=951
 bpy.data.lights['Sky opening'].energy=995
 def area(nm,p,t,col,pow,size):
  a=bpy.data.lights.new(nm,'AREA');a.shape='DISK';a.size=size;a.energy=pow;a.color=col
  ob=O.new(nm,a);C[13].objects.link(ob);ob.location=p;ob.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
 area("East bank skylight",(-2.78,19.61,3.68),(3.22,26.28,3.05),(.23,.57,1),431,7)
 area("Willow rim",(-.43,49.91,9.7),(-2,53.8,7),(1,.814,.53),472,5)
if v=='lighting':
 lighting()
 save()
 create('Silk');soc=b.inputs['Emission Strength'];src=soc.links[0].from_socket;nt.links.remove(soc.links[0]);setval(soc,0)
 for o in C[13].objects:o.hide_render=True
 render('sky',None,19,3)
 sun.hide_render=False;sky=mixsky.inputs[1].default_value[:];mixsky.inputs[1].default_value=(0,0,0,1);render('sun',None,19,3)
 mixsky.inputs[1].default_value=sky;render('day',None,19,3)
 for o in C[13].objects:o.hide_render=False
 setval(soc,src);render('together',None,38,6)


if v=='glass':
 render('reflection',(430,917,254,216))
 render('lightwell',(1014,600,131,187))
 look((3.28,30.7,3.9),(.72,29.875,4.3),28)
 render('inner',(820,576,226,187))
 look((1.15,5,3.9),(-4,39,3.31),47);render('offset',None,15,3)


if v=='lens':
 c.data.dof.use_dof=True;c.data.dof.focus_distance=35;c.data.dof.aperture_fstop=8;render('dof',None,14,2)
if v=='motion':
 r.motion_blur_shutter=.5
 for k in [False,True]:
  r.use_motion_blur=k;render('move'+str(k),None,12,2)


Q=[(231,112),(1159,999),(1332,541),(477,991),(924,553)]
if v=='crops':
 for j,(x,y) in enumerate(Q):render('q%d'%j,(x,y,177,177))


if v=='levels':
 s.cycles.use_denoising=False
 for n in [6,16]:render('raw'+str(n),(924,553,177,177),100,n)
if v=='recover':render('test',(924,553,177,177))

