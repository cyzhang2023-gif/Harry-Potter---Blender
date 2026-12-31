import bpy,os,sys,math,random
from mathutils import Vector as V
from math import *
from collections import defaultdict
from bpy_extras.object_utils import world_to_camera_view
args=sys.argv[sys.argv.index('--')+1:];v=args[0]
rng=random.Random(731);U=rng.uniform;pick=rng.choice
s=bpy.context.scene;r=s.render;cam=s.camera;cy=s.cycles;path=os.path.abspath
C={int(c.name[:2]):c for c in bpy.data.collections if c.name[:2].isdigit()}
X,Y,Z=map(V,[(1,0,0),(0,1,0),(0,0,1)])
exec(open('shape.py').read())
bpy.context.preferences.filepaths.save_version=0
assert cy.device=='CPU' and not r.use_border
def save(name):
 r.filepath='//LosAngeles-v2.png';bpy.ops.wm.save_as_mainfile(filepath=path(name+'.blend'),compress=True)
def render(tag):
 r.filepath=path(tag+'.png');bpy.ops.render.render(write_still=True)
def crop(x,y,w,h,tag):
 r.resolution_percentage=100;r.use_border=r.use_crop_to_border=True;r.border_min_x=x/2400;r.border_max_x=(x+w)/2400;r.border_min_y=1-(y+h)/1596;r.border_max_y=1-y/1596
 render(tag);r.use_border=r.use_crop_to_border=False
def check():
 print('PROJECT',s['Revision'],s.unit_settings.system,s.unit_settings.scale_length,[(i,len(c.objects)) for i,c in C.items()],cam.location,cam.data.lens,cam.data.shift_y,r.resolution_x,r.resolution_y,s.view_settings.view_transform,s.view_settings.gamma)
 print('ACTIONS',len(bpy.data.actions),len(bpy.data.sounds),len(bpy.utils.blend_paths(absolute=True)),sum(1 for o in s.objects if o.constraints or o.parent or o.scale[:]!= (1,1,1)))
 for o in C[2].objects:print(o.name,tuple(round(t,3) for t in o.dimensions))
if v=='inspect':check();quit()
s['Revision']='LA-P02'
def clear(k,prefix=''):
 for o in list(C[k].objects):
  if o.name.startswith(prefix):bpy.data.objects.remove(o,do_unlink=True)
def flush():
 for (ix,g,m),(ps,fs) in list(bank.items()):
  name=g+' / '+m;me=bpy.data.meshes.new(name);ob=bpy.data.objects.new(name,me);C[ix].objects.link(ob)
  mid=V([.5*(min(t)+max(t)) for t in zip(*ps)])
  ob.location=mid;me.from_pydata([a-mid for a in ps],[],fs);me.update()
  mat=bpy.data.materials.get(m) or bpy.data.materials.get(m.title())
  if mat:me.materials.append(mat)
  ob['finish']=m
  if m in 'lagoon silvercar indigo glazing trainer complexion fibre cotton trunks tyrewall wheel lens hair hair cut haircut sole'.split():
   for poly in me.polygons:poly.use_smooth=len(poly.vertices)<=4
  if m in ['phone','plate','gasket','shades','void']:
   mod=ob.modifiers.new('Soft edges','BEVEL');mod.width=.003;mod.segments=2;mod.angle_limit=.7
  if ix==4:ob.visible_shadow=False
 bank.clear();bpy.context.view_layer.update()
def view(p,t,w=None):
 a=cam.copy();a.data=cam.data.copy();C[9].objects.link(a);a.location=p;a.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();a.data.shift_y=0;a.data.lens=38;s.camera=a
 if w:a.data.type='ORTHO';a.data.ortho_scale=w
def gray():
 for ob in C[10].objects:
  if ob.type=="MESH":ob.hide_render=True
 s.world.node_tree.nodes.get("Background").inputs[1].default_value=1.32
 C[0].hide_render=False;C[0].hide_viewport=False
 flush()
 neutral=bpy.data.materials.new('Chalk');s.view_layers[0].material_override=neutral
 cy.samples=2;r.resolution_percentage=65 if v=="proof" else 23;render(v)
 r.resolution_percentage=13
 for p,t,w,name in [((9,23,3),(0,35,1),None,'side'),((0,34,80),(0,34,0),25,'top'),((0,19,1),(0,34,1),16,'road'),((-20,252,700),(-20,252,0),735,'plan')]:
  if v!='corrected' or name=='side':view(p,t,w);render(v+name)
 quit()
for ix in [5,6,7,11]:clear(ix)
k=4
extra=[(-76,416,29,18,149,'Annex'),(108,529,24,22,210,'Sunset'),(83,477,16,16,193,'West'),(40,429,23,20,64,'Lobby')]
for x,y,w,d,h,group in extra:
 B('navy',x,y+d/2,1.465,w,d,h)
if v.startswith('bulk'):gray()
palms[0]=(93,298,70,45,.202);palms[1]=(-83,86,94,46,.17)
trees[:]=[(575,537,61,1.91),(663,540,63,1.76),(808,455,63,2.1),(878,476,74,2.36),(755,550,54,1.18),(233,548,63,2.1),(169,579,65,1.81),(1110,565,88,3.6),(1011,539,69,2.4),(299,555,71,1.56),(468,553,78,1.65),(78,530,56,1.88)]
for x,y,w,d,h,group in extra:
 for j in range(7,int(h/3.64)):
  B('steel',x,y-.06,1.465+3.64*j,w,.14,.153)
 for j in range(round(w/2)):
  B('steel',x-w/2+2*j,y-.111,1.465,.077,.227,h)
def base(x,y):return V((x,y,1.465))
def proxytrees():
 global k
 k=0
 for a,b,c,d,rad in palms:
  p=base((a-600)*d/2000,d);q=P(b,c,d);rod('palm',p,q,rad);ball('fern',q,2,2,1.7)
 for x,y,d,h in trees:
  q=P(x,y,d);rod('bark',base(q.x,d),q,.132);ball('fern',q,h,h,h)
if v=='grove':proxytrees();gray()
cars=[(-3.29,30.55,-.55,'lagoon'),(-8.19,30.42,-.57,'silvercar'),(-8.45,26.84,-.57,'indigo')]
W=V((3.238,33.52,.16))
if v in ('proxy','proof'):
 k=0;proxytrees()
 for x,y,a,m in cars:
  f,u=driver(x,y,a);box('body',f(0,.561),3.79,1.69,.72,u);box('cab',f(-.37,1.15),2.33,1.5,.58,u)
  for j in [-1,1]:
   ball('mirror',f(.46,1,j*.93),.136,.094,.067)
   for t in [-1.095,1.095]:rod('tyre',f(t,.31,j*.68),f(t,.31,j*.88),.31,n=24)
 box('top',W+Z*1.07,.27,.361,.62);ball('head',W+Z*1.534,.113,.104,.142)
 for j in [-1,1]:
  p=W+Y*(j*.103);q=p+X*(j*.169)+Z*.496
  rod('legs',p+Z*.861,q,.099);rod('legs',q,p+X*(j*.27)+Z*.117,.068)
  ball('shoe',p+X*(j*.27+.073)+Z*.059,.15,.07,.059)
  rod('arm',p+Y*(j*.087)+Z*1.335,p+Y*(j*.087)+Z*.89+X*.17,.069)
 for c in [0,5,7,11]:C[c].hide_render=False
 gray()
wings=[base(-59,180),base(-31.376,212),base(-7.808,244)]
for a,b,p in [(304,239,wings[1]+47.6*Z),(536,299,wings[2]+47.6*Z),(408,190,V(poles[0])),(895,212,V(poles[1])),(516,573,V((-1.975,48,4.365))),(1018,748,V((6.96,33.3,.726))),(880,570,V((4.69,33.36,3.6)))]:
 x,y,d=world_to_camera_view(s,cam,p);dx=x*1200-a;dy=(1-y)*798-b;print('MARK',a,b,round(dx,2),round(dy,2));assert max(abs(dx),abs(dy))<22
if v=='marks':
 for t in [0,.25,.5,.75]:
  s.frame_set(1,subframe=t);print('POSE',cam.rotation_euler[:],cam.location[:],len(bpy.data.actions))
 print('GAPS',[(32.4-y-1.895*abs(sin(a))-.845*cos(a)) for x,y,a,m in cars],3.98-W.x-.5)
 quit()
level=int(args[1]);full=level>=49
def pipe(m,ps,rs,n=10):
 L=[];last=None
 for i,p in enumerate(ps):
  axis=(ps[min(i+1,len(ps)-1)]-ps[max(i-1,0)]).normalized()
  b=axis.orthogonal().normalized() if last is None else (last-axis*last.dot(axis)).normalized();c=axis.cross(b);last=b
  L.append([p+rs[i]*(b*cos(tau*j/n)+c*sin(tau*j/n)) for j in range(n)])
 loft(m,L,n)
def oval(m,p,rows,n=24,wave=0):
 loft(m,[[p+V((x+a*cos(j*tau/n)*(1+wave*sin(7*j*tau/n+z*5)),y+b*sin(j*tau/n)*(1+wave*sin(7*j*tau/n+z*5)),z)) for j in range(n)] for z,x,y,a,b in rows],n)
def car(idx):
 global group,k
 k=7;group='Hatch %d'%idx
 x,y,rot,paint=cars[idx];orig,u=driver(x,y,rot)
 def f(t,z,h=0):
  t=t-copysign((.438 if idx==0 else .172)*max(0,abs(t)-1.465),t)
  return orig(t,z,h*(.956 if idx==0 else 1))
 def ss(a):return (max(0,min(1,a)))**.5
 def width(x):return .84-.12*(abs(x)/1.92)**9
 def top(x):return .928-.052*x-.064*(x/1.85)**8
 def contour(x):
  a=width(x);h=top(x);b=.211+.063*(abs(x)/1.92)**6
  z=max(b,.31+.354*ss(1-((abs(x)-1.092)/.356)**2)) if abs(abs(x)-1.092)<.356 else b
  side=[(.045,.194),(.53,.175),(.594,.212),(.61,z+.005),(.966,z+.005),(1,z+.034),(1.01,.72*h+.28*z),(1.02,.88*h+.12*z),(.993,h-.029),(.924,h),(.60,h+.033),(.11,h+.046)]
  return [f(x,p,t*a*j) for j in [-1,1] for t,p in (side if j==-1 else side[::-1])]
 xs=sorted(set([-1.898,-1.877,1.88,1.898]+[i*1.86/42 for i in range(-42,43)]+[i*(1.092+.356*cos(j*pi/23)) for j in range(24) for i in [-1,1]]))
 loft(paint,[contour(t) for t in xs],24)
 # roof and windows
 rows=[(-1.776,.745,1.032),(-1.722,.764,1.155),(-1.492,.722,1.333),(-1.368,.713,1.394),(-1.178,.704,1.423),(-.58,.691,1.437),(-.201,.688,1.423),(.006,.69,1.393),(.132,.692,1.338),(.479,.707,1.123),(.851,.761,.93),(.905,.774,.911)]
 def canopy(x,w,z):
  b=min(z-.024,top(x)-.022)
  pts=[(0,b-.01),(.74,b-.038),(.786,b+.002),(.784-(z-b)*.129,b+(z-b)*.54),(w,z-.058),(w-.051,z-.015),(w*.75,z+.009),(w*.32,z+.028)]
  return [f(x,b-.017)]+[f(x,h,t*j) for j in [-1,1] for t,h in (pts[1:] if j<0 else pts[:0:-1])]
 loft('glazing',[canopy(*t) for t in rows],15)
 for j in [-1,1]:
  for ax in [-1.092,1.092]:
   rod('tyrewall',f(ax,.31,.625*j),f(ax,.31,.853*j),.310405,n=48)
 if level>=45:coachwork(f,u,paint,rows,width,top)
def human():
 global k,group
 group='Hill Street';k=11
 oval('cotton',W,[(z,x,0,a,b) for z,x,a,b in [(.788,.003,.162,.196),(.826,0,.156,.188),(.931,.003,.139,.169),(1.02,0,.136,.156),(1.118,-.004,.139,.172),(1.208,-.009,.147,.19),(1.267,-.022,.138,.196),(1.323,-.027,.103,.192),(1.36,-.02,.074,.132)]],32,.057)
 oval('complexion',W,[(z,x,0,a,b) for z,x,a,b in [(1.312,0,.066,.085),(1.414,.003,.054,.066),(1.445,.062,.061,.058),(1.487,.037,.099,.085),(1.56,.016,.105,.09),(1.616,.005,.077,.081),(1.64,.002,.03,.04)]])
 oval('haircut',W,[(z,x,0,a,b) for z,x,a,b in [(1.519,-.037,.057,.083),(1.567,.006,.119,.098),(1.625,.005,.119,.099),(1.664,-.016,.082,.074),(1.675,-.016,.03,.032)]],24,.058)
 for j in [-1,1]:
  def pp(x,y,z):return W+V((x,y*j,z))
  hip=pp(0,.094,.83);knee=pp(.046+.157*j,.104,.52);ankle=pp(j*.275,.104,.101)
  pipe('complexion',[hip,hip.lerp(knee,.83),knee,knee.lerp(ankle,.19),knee.lerp(ankle,.4),knee.lerp(ankle,.7),ankle],[.082,.077,.061,.061,.064,.043,.041],16)
  pipe('trunks',[hip+Z*.038,hip.lerp(knee,.29),hip.lerp(knee,.79),hip.lerp(knee,.968)],[.118,.128,.108,.105],20)
  sh=pp(-.065,.173,1.268);el=pp(-.017 if j==-1 else .036,.194,1.095);wr=pp(.118 if j==-1 else .158,.19,.96 if j==-1 else 1.057)
  pipe('complexion',[sh+Z*.055,sh+Z*.017,sh,sh.lerp(el,.43),el,el.lerp(wr,.24),el.lerp(wr,.79),wr],[.025,.062,.074,.066,.044,.049,.03,.026],18)
  ball('complexion',wr+V((.046,0,-.026 if j<0 else .018)),.056,.032,.039,14)
  if level>=45:costume(j,pp,wr,el,ankle)
  else:ball('sole',ankle+X*.058-Z*.044,.145,.059,.058)
def plant_a(idx):
 global k,group
 k=5;group='Palm %02d'%idx;rng.seed(700+idx)
 a,b,c,d,rad=palms[idx];root=base((a-600)*d/2000,d);tip=P(b,c,d)
 def tr(t):return root.lerp(tip,t)+X*sin(pi*t)*(-1.65 if idx<2 else .114)
 pipe('fibres',[tr(i/36) for i in range(37)],[rad*(1.07-i*.005+.39*exp(-i*.4)) for i in range(37)],13)
 if level<45:ball('leaf',tip,2.12,2.08,1.68)
 else:palmcrown(idx,tip,tr,rad)
def shade_tree(i):
 global k,group
 k=6;group='Fig %02d'%i;rng.seed(322+i)
 x,y,d,h=trees[i];q=P(x,y,d);p=base(q.x,d)
 joint=p.lerp(q,.52)+X*.051
 pipe('wood',[p,p.lerp(joint,.45)-X*.126,joint,q],[.135,.098,.083,.021])
 if level<45:ball('leaf',q,h,h,h)
 else:branches(joint,q,h)
def assemble():
 for i in range(3 if full else 1):car(i)
 human()
 for i in range(len(palms) if full else 1):plant_a(i)
 for i in range(len(trees) if full else 1):shade_tree(i)
 if full:infill()
def inspect():
 flush();s.view_layers[0].material_override=bpy.data.materials.new("Cloudy")
 for o in C[10].objects:
  if o.type=='MESH':o.hide_render=True
 key=next(o for o in C[10].objects if o.type=='LIGHT');key.data.energy=1.63
 cy.samples=3;r.resolution_percentage=18
 view((-1.56,23.69,1.14),(-3.24,30.54,.771));render(v+'car') if level!=47 else None
 if level==47:
  mat=s.view_layers[0].material_override
  mat.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.16
  lamp=bpy.data.lights.new('Strip','AREA');lamp.shape='RECTANGLE';lamp.size=5;lamp.size_y=.46;lamp.energy=48
  ob=bpy.data.objects.new('QA',lamp);C[10].objects.link(ob)
  r.resolution_percentage=12
  for n in [-1,1]:
   ob.location=(-3.2+n*3,27.4,3.9);ob.rotation_euler=(V((-3.2,30.55,.94))-ob.location).to_track_quat('-Z','Y').to_euler()
   render(v+str(n))
  quit()
 view((3.595,30.14,1.11),(3.24,33.52,.985));render(v+'man')
 view((-6,34,14),P(292,78,45));render(v+'tree')
if level==44:assemble();inspect();quit()
def coachwork(f,u,m,rows,width,top):
 # paint strip above windows, hood and pillars
 for j in [-1,1]:
  def pt(x,y,z):return f(x,z,y*j)
  for ax in [-1.092,1.092]:
   def wh(c,d,t,r):rod(c,pt(ax,d,.31),pt(ax,t,.31),r,n=36)
   wh('wheel',.845,.866,.236);wh('brake',.866,.87,.212);wh('wheel',.87,.879,.206)
   for i in range(5):
    a=i*tau/5;rod('void',pt(ax+.148*cos(a),.877,.31+.148*sin(a)),pt(ax+.148*cos(a),.885,.31+.148*sin(a)),.063,n=20)
    rod('chrome',pt(ax+.052*cos(a),.879,.31+.052*sin(a)),pt(ax+.052*cos(a),.886,.31+.052*sin(a)),.011)
   wh('chrome',.882,.888,.035)
   pipe(m,[pt(ax+.352*cos(a*pi/26),width(ax+.352*cos(a*pi/26))*.994,.31+.352*sin(a*pi/26)) for a in range(27)],[.017]*27,8)
  pipe(m,[pt(x,w+.014,h-.043) for x,w,h in rows],[.054,.045,.046,.038,.033,.032,.033,.036,.042,.043,.051,.042],10)
  pipe('gasket',[pt(x,.79,top(x)+.004) for x,w,h in rows],[.018]*len(rows))
  for x,t in [(-1.51,-1.36),(-.47,-.446)]:
   pipe('gasket',[pt(x,.79,top(x)),pt(t,.749,1.354)],[.067 if x<-1 else .044,.046])
  ball(m,pt(.52,.933,1.041),.129,.089,.059,16)
  rod('gasket',pt(.575,.783,.934),pt(.51,.921,1.032),.025)
  for x in [-1.252,-.357]:
   rod(m,pt(x,.857,.834),pt(x+.157,.86,.834),.021)
  for x in [-.474,.692]:
   pipe('gasket',[pt(x,.836,.24),pt(x,.85,.699),pt(x,.855,.856)],[.004]*3,6)
  ball('ruby',pt(-1.834,.633,.751),.116,.115,.102,16)
  # sculpted wraparound lights
  pipe('lens',[pt(1.621,.79,.731),pt(1.825,.688,.643),pt(1.915,.566,.629),pt(1.925,.413,.613)],[.018,.094,.089,.048],12)
  for l in [.52,.656]:
   rod('chrome',pt(1.913,l,.637),pt(1.957,l,.637),.057,n=20)
   ball('bulb',pt(1.956,l,.637),.021,.039,.039,14)
  box('void',pt(1.902,.548,.367),.071,.245,.136,u)
  rod('lens',pt(1.905,.557,.363),pt(1.949,.557,.363),.056,n=20)
 for z,w,h in [(.6,.872,.123),(.36,.78,.172)]:
  box('void',f(1.906,z),.047,w,h,u)
  for b in [-.38,0,.38]:box('gasket',f(1.936,z+h*b),.021,w,.012,u)
 box('plate',f(1.957,.416),.031,.291,.137,u)
 rod('chrome',f(1.929,.629),f(1.967,.629),.073,n=20)
 rod('void',f(1.966,.629),f(1.972,.629),.053,n=20)
 for j in [-1,1]:rod('chrome',f(1.974,.593,0),f(1.974,.669,.037*j),.008)
 for z in [.243,.503]:box(m,f(1.894,z),.108,1.39,.046,u)
def costume(j,pp,wr,el,ankle):
 if j==-1:
  rod('watch',el.lerp(wr,.78),el.lerp(wr,.96),.038)
  ball('watch',el.lerp(wr,.85)-Y*.036,.024,.013,.024)
 else:
  box('phone',wr+V((.054,-.017,.046)),.138,.067,.018)
 for l in range(4):ball('complexion',wr+V((.068,l*.012-.019,-.033 if j<0 else .028)),.034,.009,.012)
 if j==-1:ball('complexion',pp(.128,.001,1.515),.021,.015,.021)
 ball('complexion',pp(.001,.082,1.507),.019,.013,.03)
 ball('shades',pp(.104,.059,1.547),.032,.042,.026)
 rod('shades',pp(.106,.071,1.555),pp(.002,.088,1.565),.008)
 # socks 
 a=pp(.046+.157*j,.104,.52)
 for start,end,m in [(0,.447,'sock'),(.19,.218,'indigo'),(.27,.3,'indigo'),(.35,.38,'indigo')]:
  pipe(m,[ankle.lerp(a,t) for t in (start,end)],[(.043+.023*t+(.002 if m=='indigo' else 0)) for t in (start,end)])
 def sh(x,z,y=.0):return pp(.275*j+x,.104+y,z+(.31*(x+.043) if j==1 else 0))
 for t,m in [(0,'sole'),(.027,'trainer')]:
  L=[]
  for x,w,h in [(-.065,.038,.068),(-.043,.057,.103),(.008,.058,.107),(.079,.06,.066),(.152,.06,.043),(.188,.032,.037),(.195,.009,.028)]:
   low=.00003+(.01 if x<-.043 else 0)+(.01 if x>.15 else 0)+t
   L.append([sh(x,low+(.014 if not t else h*.5)*(1+sin(i*tau/12)),j*w*cos(i*tau/12)) for i in range(12)])
  loft(m,L,12)
 for i in range(4):rod('sock',sh(.049+.019*i,.119-.009*i,-.035),sh(.057+.019*i,.117-.009*i,.035),.004,n=5)
 pipe('sock',[pp(-.125,.15,1.245),pp(-.087,.132,1.318),pp(-.033,.102,1.36),pp(.025,.099,1.336),pp(.081,.129,1.274)],[.019]*5)
 for i in range(20):
  a=U(.0,tau);p=pp(.005+.092*cos(a),.072*sin(a),1.602)
  rod('haircut',p,p+V((-.033,U(-.012,.012),U(.027,.065))),.019,.002,6)
def palmcrown(idx,q,tr,rad):
 for i in range(95 if idx<2 else 62):
  t=i/(95 if idx<2 else 62)
  rod(pick(['husk','palm','fibres']),tr(t),tr(min(t+.009,1)),rad*.97,rad*1.12,12)
  for j in range(5 if idx<2 else 1):
   a=i*.467+j*tau/5;d=X*cos(a)+Y*sin(a)
   rod(pick(['bark','wood','husk']),tr(t)+d*rad*.73,tr(t)+d*rad*1.27+Z*.142,rad*.44,rad*.154,5)
 ball('wood',q-Z*.18,.339,.36,.74)
 if idx>=2:
  for i in range(41):
   l=i%5;scale=1 if idx<7 else .61
   frond(q+Z*(l*.13-.25),i*2.397+U(-.15,.15),scale*U(1.68,2.54)*(1-.111*l),U(1.05,1.55),U(.14,.64)+l*.489,38)
  return
 for j in range(14):
  frond(q+Z*U(-.24,.68),j*2.399,U(1.15,2.24),U(1.04,1.37),U(.68,1.86),33)
 for i in range(49):
  t=i/48;a=i*2.4+U(-.19,.19);u=X*cos(a)+Y*sin(a);b=Z.cross(u)
  elev=1.452-2.21*t+U(-.37,.37)
  p=q+Z*(.31-.72*t);d=cos(elev)*u+sin(elev)*Z;h=U(.67,1.20);root=p+d*h
  pipe('stalk',[p,p.lerp(root,.54)+Z*.115,root],[.031,.022,.014],6)
  scale=U(.78,1.23);down=U(.18,.76);tilt=U(-.81,.81);b=(b+tilt*Z).normalized();m=pick(['fan','fan','deepgreen','spruce','leaf'])
  for j in range(34):
   ang=1.24*(j/16.5-1);length=scale*U(.86,1.22)
   def seg(t,tr):
    a=ang+tr*.035;vec=d*cos(a)+b*sin(a)
    return root+scale*t*vec+Z*scale*(.074*tr*tr*t-down*t*t)
   end=seg(.83,0)+(u*.039-Z*length)*U(.16,.56)
   put(m,[root,seg(.54,-1),seg(.54,0),seg(.54,1),seg(.82,-.59),seg(.82,.59),end],[(0,1,2),(0,2,3),(1,4,2),(2,5,3),(4,5,2),(4,6,5)])
def branches(p,q,h):
 for i in range(14):
  a=i*2.399;d=X*cos(a)+Y*sin(a);tip=q+d*U(.34,1.03)*h+Z*U(-.61,.77)*h
  b=p.lerp(tip,.492)+.27*d
  pipe('wood',[p,b,tip],[.069,.044,.019],7)
  for j in range(9):
   t=tip+V((U(-.61,.61),U(-.56,.56),U(-.49,.53)))
   rod('wood',tip,t,.018,.003,5)
   sprig(t,.525,115)
def sprig(t,size,n):
 for i in range(n):
  a=U(0,tau);u=X*cos(a)+Y*sin(a);b=U(-.92,.99);d=u*sqrt(1-b*b)+Z*b
  p=t+d*size*U(.06,1)**.49;l=U(.091,.193)
  leaf(p,p+l*(u*.52+Z*U(-.32,.47)),p+l*(u+Z*(b-.33)),Z.cross(u),pick(['grass','green','olive','fern','sage','green']),l*U(.21,.39))
if level==45 and v.startswith("fan"):
 plant_a(0);flush();view((-6,34,14),P(292,78,45));r.resolution_percentage=16;cy.samples=3;s.view_layers[0].material_override=bpy.data.materials.new('Pearl');render(v);quit()
if level in [45,46,47,48]:
 assemble();inspect();quit()
def infill():
 global k,group
 k=6;group='Green belt';rng.seed(1712)
 # layered branches fill the planter
 for l in range(103):
  x=U(-19,20);y=U(61,89);z=U(2.56,4.69)
  p=V((x,y,z));pipe('wood',[base(x+.51*sin(l),y),V((x+.33*cos(l),y,2.27)),p],[.073,.052,.025],6)
  for j in range(6):
   t=p+V((U(-.79,.79),U(-.67,.67),U(-.64,.85)))
   rod('wood',p,t,.019,.009,5);sprig(t,.793,92)
 group='Planters'
 for i in range(88):
  p=V((U(-13,.39) if i<61 else U(7.02,13),U(37.4,40.4),1.68))
  sprig(p,.483,189)
 for i,x in enumerate([-6.25,-5.17,-4.48,-3.91,-3.46,-2.83,-2.21,-10.4,8.3,8.85]):
  q=V((x,39.62,U(1.92,2.93)));rod('palm',base(x,39.62),q,.116)
  for j in range(21):frond(q,j*2.4,U(.71,1.21),1.29,U(.66,2.01),19)
 group='Border foliage'
 for j in range(138):
  x=U(-17,18);y=U(53,61);q=V((x,y,1.74))
  for i in range(4):
   t=q+V((U(-.37,.37),U(-.49,.49),U(-.01,1.07)))
   sprig(t,.613,121)
   rod('wood',base(x,y),t,.027,.01,5)
 k=2;group='Rear planter'
 B('sand',1.56,48.82,1.465,3.52,.548,.477)
 ball('coral',(.11,47.92,1.991),.39,.39,.398,16)
 for j in [-1,1]:
  rod('bone',(1.01 if j<0 else 6.49,36.521,.925),(-1.99 if j<0 else 9.49,36.521,1.81),.036,n=10)
 # sloped front retaining walls 
 k=2;group='Sandstone'
 for o in list(C[k].objects):
  if o.name in ('Steps  |  sand','Steps  |  bone','Steps  |  iron'):bpy.data.objects.remove(o,do_unlink=True)
 clear(2,'bed')
 for sg,x in [(-1,1),(1,6.5)]:
  for a,b,h1,h2 in [(0,3,.906,1.803),(3,4,1.803,1.843),(4,9,1.843,1.879)]:
   # cap
   corners=[(x+sg*i,yy,z) for yy in [36.55,37.02] for i,z in [(a,h1),(b,h2)]]
   if sg<0:corners=[corners[i] for i in [1,0,3,2]]
   corners=[corners[i] for i in [0,1,3,2]]
   put('sand',[V((t,y,.16)) for t,y,z in corners]+[V((t,y,z)) for t,y,z in corners],cube)
   put('bone',[V((t,y,z)) for t,y,z in corners]+[V((t,y,z+.057)) for t,y,z in corners],cube)
  for l in range(9):
   z=.16+(l+1)*.145;B('sand',x+sg*.198,37.16+l*.32,.16,.396,.32,z+.35-.16)
   B('bone',3.75,37.006+.32*l,z-.026,5.5,.046,.027) if sg==1 else None
   for j in range(19):
    xx=x+sg*(.56+j*.53);y=37.16+l*.32;topz=min(1.465,.66+.16*j+.143*l)
    B('bed',xx,y,.16,.53,.32,topz-.16)
  for i in range(6):
   xx=x+sg*(.69+1.12*i);z=.77+min(.6,i*.297)
   B('iron',xx,36.536,z,.116,.031,.092)
   B('bone',xx,36.51,z+.085,.162,.052,.037)
  B('sand',x+sg*1.4,41.2,1.465,2.8,.46,.365)
 # street details
 k=8;group='Street details'
 B('plate',4.923,33.493,4.273,.435,.053,.508)
 for z in [4.199,4.284,4.384]:rod('steel',(4.92,33.48,z),(4.98,33.8,z),.033)
 for i in range(26):
  def rr(t):return V((4.921+.166*cos(t),33.455,4.536+.166*sin(t)))
  rod('ruby',rr(tau*i/26),rr(tau*(i+1)/26),.018,n=6)
 rod('ruby',rr(.73),rr(.73+pi),.021)
 rod('iron',(4.927,33.46,4.423),(4.927,33.46,4.642),.023)
 for j,x in enumerate([2.912,4.1]):
  rod('steel',(x,35.99,.16),(x,35.99,2.946),.024)
  B('violet' if j else 'plate',x,35.94,2.083,.338,.052,.645)
  for i in range(4):B('plate' if j else 'blue',x,35.902,2.19+.083*i,.268,.009,.021)
 # partial signal entering top left
 x,y,z=P(54,55,19)
 rod('iron',(x-1.24,y,z),(x,y,z),.071)
 box('iron',(x,y,z),.404,.382,1.795)
 for i in [-1,0,1]:rod('void',(x,y,z+i*.515),(x+.323,y+.016,z+i*.515),.143,n=12)
 # shadowed gaskets and thin window lines
 k=4;group='Glazing beads'
 H=V((.522,.853,0)).normalized()
 for side,(f,t,w) in enumerate(faces(base(-4.26,355),H,52,60)):
  for j in range(15,34):
   box('ivory' if side else 'steel',f(w*.5,4.23*j-1.11,.269),w,.12,.091,t)
  for j in range(1,round(w/1.92)):
   box('aluminium',f(j*1.92,99,.298),.061,.082,86,t)
 k=3;group='Hotel mullions'
 A=V((.66,.7513,0)).normalized()
 for p in wings:
  for f,t,w in faces(p,A,19,26):
   for i in range(5):
    x=(i+.5)*w/5
    for l in range(9):
     h=12.30+l*28.6/9
     if U(0,1)<.47:box(pick(['screen','tint','screen2']),f(x,h+1.018,-.235),1.215 if w==19 else 1.557, .012,1.96,t)
def audit():
 print('SHAPES',sum(len(o.data.vertices) for o in s.objects if o.type=='MESH'),sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'))
 for i in range(3):
  vs=[o.matrix_world@p.co for o in C[7].objects if o.name.startswith('Hatch '+str(i)) for p in o.data.vertices]
  print('CAR',i,min(p.z for p in vs),32.4-max(p.y for p in vs),max(p.z for p in vs),min(600+2000*p.x/p.y for p in vs),max(600+2000*p.x/p.y for p in vs))
 vs=[o.matrix_world@q.co for o in C[11].objects for q in o.data.vertices];print('WALK',min(p.z for p in vs),max(p.z for p in vs),3.98-max(p.x for p in vs))
if level==49:
 assemble();flush();audit()
 save('geometry')
 for i in [0,1,2,3,4,5,6,7,8,11]:
  for ob in C[i].objects:ob.visible_shadow=True
 gray();quit()
