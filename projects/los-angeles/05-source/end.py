def build():
 for (i,g,m),(verts,faces) in bank.items():
  o=mk(C[i],(g+'  |  ' if g else '')+m,verts,faces)
  if beauty:o.data.materials.append(material(m))
 bank.clear()
build()
if not beauty:
 bg.inputs[0].default_value=(.44,.51,.59,1);key=sun((.9,-.46,.9),2)
s.cycles.use_denoising=True;s.cycles.max_bounces=2
bpy.context.view_layer.update()
def audit():
 assert len(bpy.data.actions)==0 and all(not o.constraints and o.animation_data==None and not o.parent for o in s.objects)
 start=cam.location.copy();w=cam.rotation_euler.copy();f=cam.data.lens
 cam.rotation_euler.z+=.05;cam.data.lens+=1;bpy.context.view_layer.update();assert cam.location==start
 cam.rotation_euler=w;cam.data.lens=f
 print('FIX',s.frame_start,s.frame_end,r.fps,len(s.objects),len(bpy.data.actions),cam.data.dof.use_dof,cam.data.clip_start,min((y-(1.82*abs(sin(a))+1.02*cos(a))) for x,y,a,m in cars),32.4-max((y+(1.82*abs(sin(a))+1.02*cos(a))) for x,y,a,m in cars))
 for ft in (0,.25,.5,.75,0):
  s.frame_set(1,subframe=ft);bpy.context.view_layer.update()
  print('STATE',ft,round(sum(o.matrix_world.translation.length for o in s.objects),6),cam.data.lens,cam.rotation_euler[:])
 if v=='check':quit()
audit()
for ob in list(s.objects):
 if ob.type=='MESH' and (ob.name.endswith(('chrome','rubber','sill','gold','paint','ocean','indigo','metal','cap','pink','box'))):
  mod=ob.modifiers.new('Edge highlights','BEVEL')
  mod.width=.014 if ob.name.endswith(('sill','cap','pink','box')) else .005
  mod.segments=2;mod.harden_normals=True;mod.angle_limit=.45
  if ob.name.endswith(('rubber','chrome')):
   for q in ob.data.polygons:q.use_smooth=len(q.vertices)==4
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
  if b.min()==1:stats['open']+=(b==1).sum();print('OPEN',o.name) if o.name.split()[-1] not in ['sage','lime','leaf','fern','frond','frond2','green','husk','iron'] else None
  if b.min()==2:
   me.calc_loop_triangles()
   tv=np.empty(3*len(me.loop_triangles),np.int32);me.loop_triangles.foreach_get('vertices',tv)
   pts=np.empty(3*len(me.vertices),np.float32);me.vertices.foreach_get('co',pts)
   A1,A2,A3=pts.reshape(-1,3).astype(np.float64)[tv.reshape(-1,3)].transpose(1,0,2)
   vol=(np.cross(A1,A2)*A3).sum()/6
   if vol<=0:print('INVERT',o.name,vol)
 print('SUMMARY',stats)
 quit()
if v=='checks':
 mat=bpy.data.materials.new('3D check');ns=mat.node_tree.nodes;link=mat.node_tree.links.new
 co=ns.new('ShaderNodeTexCoord').outputs['Object']
 ck=ns.new('ShaderNodeTexChecker');ck.inputs['Scale'].default_value=1;link(co,ck.inputs[0]);link(ck.outputs[0],ns.get('Principled BSDF').inputs[0])
 s.view_layers[0].material_override=mat;r.resolution_percentage=14;corner();render('squares')
 wave=ns.new('ShaderNodeTexWave');wave.wave_type='RINGS';wave.rings_direction='Y';wave.inputs['Scale'].default_value=.45;link(co,wave.inputs[0]);link(wave.outputs[0],ns.get('Principled BSDF').inputs[0])
 view((0,41,3),(0,48,3));render('circles');quit()
if v=='chips':
 r.resolution_percentage=17
 corner();render('finish')
 view((5.7,31,1.03),(6.95,33.3,.43));render('base')
 quit()
if v=='tests':
 r.resolution_percentage=20
 render('trial')
 key.data.energy=1;key.data.color=(1,1,1);key.data.angle=.5;bg.inputs[0].default_value=(.52,.52,.52,1);render('diffuse')
 key.rotation_euler=V((-1,-.25,.22)).to_track_quat('Z','Y').to_euler();key.data.energy=3;key.data.angle=.017;render('rake')
 view((-4,24,1.55),(-3,30,0));r.resolution_percentage=11
 road=materials['road'].node_tree;bs=road.nodes.get('Principled BSDF')
 render('dry');bs.inputs['Roughness'].default_value=.09;bs.inputs['Coat Weight'].default_value=.4;render('wet')
 road.links.new(next(n for n in road.nodes if n.type=='TEX_NOISE').outputs[0],bs.inputs['Roughness']);render('patch')
 quit()
if fine and not sample:
 assert not list(C[0].objects)
 for i in range(3):
  body=[o for o in C[7].objects if o.name.startswith('City car '+str(i))]
  pts=[o.matrix_world@q.co for o in body for q in o.data.vertices]
  print('CAR',i,min(p.z for p in pts),max(p.z for p in pts),32.4-max(p.y for p in pts))
 feet=[o.matrix_world@q.co for o in C[11].objects if o.name.endswith('shoe') for q in o.data.vertices]
 print('SHOES', min(p.z for p in feet)-.16,3.98-max(p.x for p in feet),len(bpy.data.sounds))
 if v=='match':
  view((6,29,1.3),(2,33,.75));r.resolution_percentage=17;render('curb');s.camera=cam;r.resolution_percentage=23
def save(file):
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.color_type='MATERIAL';space.clip_end=1400
 s['Revision']='LA-P01';s['Study']='Pershing Square | 2013 • fixed view | dimensions estimated'
 r.filepath='//LosAngeles.png';bpy.ops.wm.save_as_mainfile(filepath=path(file),compress=True)
if v=='prelight':
 assert s.rigidbody_world is None and all(mod.type=='BEVEL' for o in s.objects for mod in o.modifiers)
 save('v/prelight.blend');quit()
if v=='proof':
 r.resolution_percentage=15
 view((4.1,31.5,1.1),(3.26,33.52,.97));render('walker')
 corner()
 for o in C[3].objects:
  if 'Wing 2' in o.name:mod=o.modifiers.new('wire','WIREFRAME');mod.thickness=.032
 render('wire2');quit()
if v=='shine':
 mat=bpy.data.materials.new('Test');mat.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.21
 s.view_layers[0].material_override=mat
 l=bpy.data.lights.new('Strip','AREA');l.shape='RECTANGLE';l.size=4;l.size_y=.29;l.energy=65
 light=lampcam(10,l,(0,0,0));r.resolution_percentage=12;bg.inputs[0].default_value=(.095,.095,.095,1);key.data.energy=.3
 for i in range(2):
  if i:corner();t=wings[1]+Z*44
  else:view((.69,-1.89,.6),(0,-.77,.32));t=V((0,-.75,.315))
  for j in [-1,1]:
   light.location=t+V((2*j,-1.5,1.4))*(1+2*i);l.energy=65+1100*i;light.rotation_euler=(t-light.location).to_track_quat('-Z','Y').to_euler()
   render('strip'+str(i)+str(j))
 quit()
if v=='opening':
 r.resolution_percentage=11;s.cycles.samples=3
 q=V((.66,48,2.56));view((.66,43,2.4),q);oo=s.camera
 render('solid')
 ob=next(o for o in C[2].objects if o.name.endswith('pink'))
 mod=ob.modifiers.new('wire','WIREFRAME');mod.thickness=.035;render('wire');ob.modifiers.remove(mod)
 oo.data.clip_start=5.95;render('section');oo.data.clip_start=.1
 glass=[o for o in C[3].objects if 'glass' in o.name]
 for o in glass:o.hide_render=True
 render('open')
 mat=bpy.data.materials.new('See through');nodes=mat.node_tree.nodes;mat.node_tree.links.new(nodes.new('ShaderNodeBsdfTransparent').outputs[0],nodes.get('Material Output').inputs[0])
 for o in glass:o.hide_render=False;o.data.materials.append(mat)
 render('trans')
 view((.66,54,2.5),q);render('reverse');quit()
if sample:
 r.resolution_percentage=19;corner();render(v+'corner')
 view(wings[1]-D*19+Z*44,wings[1]+A*2+Z*44,11);render(v+'flat');view((1,-3,4.8),(1.4,0,3));render(v+'leaf')
 view((.52,-2,.44),(0,0,.315));render(v+'hub');s.camera=cam
render(v)
if 'views' in args:
 r.resolution_percentage=20
 view((18,-4,4),(0,62,6));render(v+'side')
 view((-25,240,500),(-25,240,1),685);render(v+'top')
 view((-20,-500,65),(-20,150,65),390);render(v+'front')
 view((850,260,90),(0,260,90),820);render(v+'east')
 view((-1,31,14),(-1,31,0),19);render(v+'street')
 view((-2,20,1.1),(-2,32,1.05),16);render(v+'cars')
