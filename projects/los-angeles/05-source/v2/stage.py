import bpy,os,sys,math,random
from mathutils import Vector as V
from math import *
from collections import defaultdict,Counter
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
def audit():
 print('SHAPES',sum(len(o.data.vertices) for o in s.objects if o.type=='MESH'),sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'))
 for i in range(3):
  vs=[o.matrix_world@p.co for o in C[7].objects if o.name.startswith('Hatch '+str(i)) for p in o.data.vertices]
  print('CAR',i,min(p.z for p in vs),32.4-max(p.y for p in vs),max(p.z for p in vs),min(600+2000*p.x/p.y for p in vs),max(600+2000*p.x/p.y for p in vs))
 vs=[o.matrix_world@q.co for o in C[11].objects for q in o.data.vertices];print('WALK',min(p.z for p in vs),max(p.z for p in vs),3.98-max(p.x for p in vs))
if v=='diag':
 import numpy as np
 stats=Counter()
 for o in s.objects:
  if o.type!='MESH':continue
  me=o.data
  stats['mesh']+=1;stats['vertex']+=len(me.vertices);stats['faces']+=len(me.polygons)
  if me.validate(verbose=False):print('INVALID',o.name)
  a=np.empty(len(me.polygons),dtype=np.float32);me.polygons.foreach_get('area',a)
  if a.min()<1e-11:print('SMALL',o.name,a.min())
  l=np.empty(len(me.loops),dtype=np.int32);me.loops.foreach_get('edge_index',l);b=np.bincount(l,minlength=len(me.edges))
  assert b.max()==2 or b.max()==1
  if b.min()==0:print('LOOSE',o.name)
  if b.min()==1:stats['open']+=(b==1).sum();print('OPEN',o.name) if o.name.split()[-1] not in ['sage','lime','leaf','fern','frond','frond2','green','husk','iron','olive','deepgreen','grass','spruce','fan'] else None
  if b.min()==2:
   me.calc_loop_triangles()
   tv=np.empty(3*len(me.loop_triangles),np.int32);me.loop_triangles.foreach_get('vertices',tv)
   pts=np.empty(3*len(me.vertices),np.float32);me.vertices.foreach_get('co',pts)
   A1,A2,A3=pts.reshape(-1,3).astype(np.float64)[tv.reshape(-1,3)].transpose(1,0,2)
   vol=(np.cross(A1,A2)*A3).sum()/6
   if vol<=0:print('INVERT',o.name,vol)
 print('SUMMARY',stats)
 quit()
if v=='coords':
 mat=bpy.data.materials.new('Inspect coordinates');ns=mat.node_tree.nodes;lnk=mat.node_tree.links.new
 coord=ns.new('ShaderNodeTexCoord');cc=ns.new('ShaderNodeTexChecker');cc.inputs['Scale'].default_value=4
 lnk(coord.outputs['Object'],cc.inputs[0]);lnk(cc.outputs[0],ns.get('Principled BSDF').inputs[0])
 s.view_layers[0].material_override=mat;cy.samples=2
 crop(465,1333,619,263,'tiles')
 wav=ns.new('ShaderNodeTexWave');wav.wave_type='RINGS';wav.rings_direction='Y'
 lnk(coord.outputs['Object'],wav.inputs[0]);lnk(wav.outputs[0],ns.get('Principled BSDF').inputs[0])
 crop(1510,1340,275,255,'rings')
 quit()
def rgb(h):return tuple((i/255)**2.2 for i in bytes.fromhex(h))+(1,)
spec=dict(t.split(':') for t in """lagoon:041831 silvercar:919999 indigo:0b2759 glazing:060d16 gasket:070e15 void:020406 lens:495f76 bulb:ffe4bd tyrewall:090c0e wheel:768382 brake:151615 trainer:355c68 sole:b2bdaf complexion:bf7858 haircut:443526 cotton:f1efff trunks:0a0c22 watch:151611 phone:13171b shades:100c0c fibres:60412a stalk:5a6433 fan:104331 deepgreen:0c3022 spruce:0e3c28 grass:7f9426 olive:425f08 wood:50321f screen:679197 screen2:cdb692 tint:385256 aluminium:afc4c5 violet:683996""".split())
cache={}
def make(name,h,rough=.56,metal=0,em=0):
 if name in cache:return cache[name]
 mat=cache[name]=bpy.data.materials.new('LA II • '+name);bs=mat.node_tree.nodes.get('Principled BSDF');col=rgb(h)
 bs.location=(0,0);mat.node_tree.nodes.get('Material Output').location=(364,0)
 mat.diffuse_color=col
 for n,t in [('Base Color',col),('Metallic',metal),('Roughness',rough),('Emission Color',col),('Emission Strength',em)]:bs.inputs[n].default_value=t
 return mat
def replace(o,m):
 o.data.materials.clear();o.data.materials.append(m)
def paint(name,h):
 mat=make(name,h);bs=mat.node_tree.nodes.get('Principled BSDF');t=bs.inputs
 if name in ['lagoon','silvercar','indigo','glazing','lens','wheel','bulb','shades','aluminium']:
  t['Metallic'].default_value=.72;t['Roughness'].default_value=.157 if name!='wheel' else .32
  t['Coat Weight'].default_value=.82;t['Coat Roughness'].default_value=.071
 if name in ['void','gasket','tyrewall','trunks','haircut']:t['Specular IOR Level'].default_value=.125
 if name=='complexion':t['Subsurface Weight'].default_value=.071;t['Emission Strength'].default_value=.043
 if name in ['cotton','sock','trainer']:t['Sheen Weight'].default_value=.21;t['Emission Strength'].default_value=.093
 if name in ['fan','deepgreen','spruce','grass','olive']:t['Specular IOR Level'].default_value=.22;t['Emission Strength'].default_value=.035
 if name in ['screen','tint','screen2','aluminium','wheel']:t['Emission Strength'].default_value=.089
 if name=='bulb':t['Emission Strength'].default_value=.59
 if name=='lens':t['Emission Strength'].default_value=.36
 if name=='glazing':t['Transmission Weight'].default_value=.064
 return mat
for name,h in spec.items():paint(name,h)
for o in list(s.objects):
 if o.get('finish') in spec:replace(o,cache[o['finish']])
def reflect(mat,lo,hi,density,warp,lum,mode='tower'):
 ns=mat.node_tree.nodes;link=mat.node_tree.links.new;bs=ns.get('Principled BSDF')
 def node(t,x,y):
  n=ns.new('ShaderNode'+t);n.location=(x,y);return n
 def op(kind,a,b,x,y):
  t=node('Math',x,y);t.operation=kind
  for ip,inp in enumerate([a,b]):
   if type(inp) in [int,float]:t.inputs[ip].default_value=inp
   else:link(inp,t.inputs[ip])
  return t.outputs[0]
 co=node('TexCoord',-1970,0)
 sep=node('SeparateXYZ',-1650,458);link(co.outputs['Reflection'],sep.inputs[0])
 mult=node('VectorMath',-1734,-15);mult.operation='MULTIPLY';mult.inputs[1].default_value=(1.38,1.41,.56);link(co.outputs['Object'],mult.inputs[0])
 noise=node('TexNoise',-1520,43);link(mult.outputs[0],noise.inputs[0]);noise.inputs['Scale'].default_value=.462 if mode=='tower' else 2.6;noise.inputs['Detail'].default_value=3.2
 h=op('MULTIPLY',noise.outputs[0],warp,-1200,13)
 base=op('MULTIPLY',sep.outputs['X'],density,-1407,489)
 a=op('ADD',base,h,-1010,293);cosine=op('SINE',a,0,-834,293)
 if mode=='tower':
  val=op('MULTIPLY_ADD' if False else 'MULTIPLY',cosine,.43,-663,315)
  val=op('ADD',val,noise.outputs[0],-481,315)
 else:
  nm=node('NewGeometry',-1963,845)
  dot=node('VectorMath',-1642,898);dot.operation='DOT_PRODUCT';dot.inputs[1].default_value=(.87,-.51,.296);link(nm.outputs['Normal'],dot.inputs[0])
  # slanted windshield gets blue sky, side windows see the shaded block
  val=op('ADD',dot.outputs[1],op('MULTIPLY',cosine,.057,-1000,650),-759,740)
 ramp=node('ValToRGB',-316,430);link(val,ramp.inputs[0]);cr=ramp.color_ramp
 cr.elements[0].position=.28 if mode=='tower' else .383;cr.elements[0].color=rgb(lo)
 cr.elements[1].position=.694 if mode=='tower' else .98;cr.elements[1].color=rgb(hi)
 if mode!='tower':
  cr.elements.new(.708).color=rgb('164e76' if mode=='glass' else '042142')
  cr.elements.new(.945).color=rgb('83b4cd' if mode=='glass' else '347cb1')
 link(ramp.outputs[0],bs.inputs['Emission Color']);bs.inputs['Emission Strength'].default_value=lum
 bump=node('Bump',-381,-128);bump.inputs['Strength'].default_value=.18;bump.inputs['Distance'].default_value=.013 if mode=='tower' else .0008;link(noise.outputs[0],bump.inputs['Height']);link(bump.outputs[0],bs.inputs['Normal'])
reflect(cache['glazing'],'061320','537796',18,2,.84,'glass')
reflect(cache['lagoon'],'020617','123752',28,1.28,.34,'blue')
for o in C[4].objects:
 mn=o.name.split('|')[-1].strip()
 if o.name.startswith('Highrise') and mn in ['deep','teal','sea','ice','azure','lake','sky','terra','rose2','dust']:
  id=int(o.name.split()[1])
  if id==0 and mn in ['deep','teal','sea']:params=('04171f','285355',385,4.2,.59)
  elif id==0:params=('10304b','6499bc',272,1.05,.52)
  elif id==4:params=('011d32','a7d4ee',48,1.77,.855)
  elif id==3:params=('162841','b88477',180,2.3,.49)
  elif id==2:params=('284359','92aec0',135,.9,.74)
  else:params=('051126','405464',142,1.7,.35)
  key='Offices '+str(id)+' '+mn
  if key not in cache:
   mat=make(key,params[0],.134,.519)
   reflect(mat,*params)
  replace(o,cache[key])
 if o.name.startswith('Sunset') and o.get('finish')=='navy':replace(o,make('Morning mirror','a2c9df',.12,.58,.533))
 if o.name.startswith('West') and o.get('finish')=='navy':replace(o,make('Granite','915d4a',.35,.24,.124))
 if o.name.startswith('Lobby') and o.get('finish')=='navy':replace(o,make('Park gate','5a7290',.4,.25,.048))
for o in C[3].objects:
 if o.name.endswith('glass'):
  if 'Hotel windows' not in cache:reflect(make('Hotel windows','122323',.23,.41),'0a1d26','739990',239,2.31,.18)
  replace(o,cache['Hotel windows'])
for o in s.objects:
 if o.type=='MESH' and not o.data.materials:print('No mat',o.name)
if v=='materials':
 r.resolution_percentage=35;cy.samples=4;render(v);quit()
for o in C[4].objects:
 if o.name.startswith('West') and o.get('finish')=='navy':
  z=make('Copper glazing','3e3743',.26,.39)
  reflect(z,'112238','b48869',231,3.8,.24);replace(o,z)
 if o.name.startswith('Annex') and o.get('finish')=='navy':replace(o,make('Portico','37232a',.64,.1))
 if o.name.startswith('Highrise 0') and o.name.endswith('blue'):
  replace(o,make('Flashing','1e4b64',.28,.51))
 if o.name.startswith('Highrise 5') and o.name.endswith('bone'):replace(o,make('Limestone','b9aa96',.74))
for m,em in [('cotton',.196),('trainer',.131),('complexion',.085),('screen',.212),('screen2',.225),('wheel',.014),('fan',.044),('spruce',.054)]:
 cache[m].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=em
for o in C[5].objects:
 if o.name.startswith(('Palm 00','Palm 01')) and o.get('finish') in ['fibres','husk','wood','palm']:replace(o,make('Dark fibre','35241e',.81))
if v=='look':
 r.resolution_percentage=35;cy.samples=4;render(v);quit()
def grain(m,h1,h2,sz,stretch):
 mat=make(m,h1,.74);nt=mat.node_tree;ns=nt.nodes;link=nt.links.new
 bs=ns.get('Principled BSDF');co=ns.new('ShaderNodeTexCoord');co.location=(-1170,10)
 mult=ns.new('ShaderNodeVectorMath');mult.operation='MULTIPLY';mult.inputs[1].default_value=stretch;mult.location=(-942,10);link(co.outputs['Object'],mult.inputs[0])
 no=ns.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=sz;no.inputs['Detail'].default_value=5.5;no.location=(-693,10);link(mult.outputs[0],no.inputs[0])
 mix=ns.new('ShaderNodeValToRGB');mix.location=(-362,287);cr=mix.color_ramp;cr.elements[0].position=.26;cr.elements[0].color=rgb(h1);cr.elements[1].position=.716;cr.elements[1].color=rgb(h2);link(no.outputs[0],mix.inputs[0]);link(mix.outputs[0],bs.inputs[0])
 bu=ns.new('ShaderNodeBump');bu.location=(-240,-108);bu.inputs['Distance'].default_value=.016;bu.inputs['Strength'].default_value=.426;link(no.outputs[0],bu.inputs['Height']);link(bu.outputs[0],bs.inputs['Normal'])
 return mat
tr=grain('Rings','413a31','bdbba6',10,(.61,.61,2.27))
coarse=grain('Old bark','100c09','4a3833',8,(1,1,1.5))
for o in C[5].objects:
 if o.get('finish') in ['fibres','palm','husk','wood']:replace(o,coarse if o.name.startswith(('Palm 00','Palm 01')) else tr)
for o in C[7].objects:
 if o.get('finish')=='tyrewall':replace(o,grain('Tread','090a0c','191c20',27,(1,1,1)))
if v=='texture':
 cy.samples=3;crop(1749,856,415,419,'rind');crop(569,1440,302,156,'tire');quit()
key=next(o for o in C[10].objects if o.type=='LIGHT')
for m in bpy.data.materials:
 if hasattr(m.cycles,'emission_sampling') and m.name!='Red':m.cycles.emission_sampling='NONE'
cy.use_light_tree=False
if v=='neutral':
 save('surface')
 cy.samples=2;r.resolution_percentage=15;render('actual')
 key.data.color=(1,1,1);key.data.energy=1.21;key.data.angle=.378
 nt=s.world.node_tree;bg=nt.nodes.get('Background');nt.links.remove(bg.inputs[0].links[0]);bg.inputs[0].default_value=(.48,.48,.48,1);render('soft')
 key.data.angle=.017;key.data.energy=3;key.rotation_euler=V((1,-.238,.21)).to_track_quat('Z','Y').to_euler();render('hard');quit()
