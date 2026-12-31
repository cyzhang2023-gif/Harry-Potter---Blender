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
if v=='contactcheck':
 check();audit()
 for t in [0,.25,.5,.75,0]:
  s.frame_set(1,subframe=t);bpy.context.view_layer.update();print('STATE',t,sum(o.matrix_world.translation.length for o in s.objects))
 print('MOVES',set(m.type for o in s.objects for m in o.modifiers),s.rigidbody_world,s.frame_start,s.frame_end)
 quit()
key=next(o for o in C[10].objects if o.type=='LIGHT')
def area(name,p,t,size,power,col):
 d=bpy.data.lights.new(name,'AREA');d.size=size;d.energy=power;d.color=col;d.shape='DISK'
 o=bpy.data.objects.new(name,d);C[10].objects.link(o);o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler();return o
if 'final' not in args:
 if v=='light':
  cy.samples=2;r.resolution_percentage=16;bg=s.world.node_tree.nodes.get('Background');bg.inputs[1].default_value=0;render('direct');bg.inputs[1].default_value=1
 area('Clearing • foliage',(-3.5,55.2,11),(.04,61,6),4,1340,(1,.921,.524))
 area('Edge • high leaves',(4.83,57.6,13.42),(6.6,63,8.4),3.4,970,(1,.956,.662))
 area('Bounce • facade',(-.145,28.21,5.5),(-3.21,30.51,.82),2.58,28,(.37,.662,1))
 area('Bounce • pavement',(3,30.8,3.29),(3.27,33.5,1.15),2.145,12,(.619,.78,1))
 if v=='light':
  render('fill');r.resolution_percentage=25;cy.samples=3;render('light');quit()
if v=='shine':
 save('lit')
 cy.samples=5
 crop(471,1356,1280,240,'crossing')
 quit()
if v=='aerial':
 check();print('BLUR',cam.data.dof.use_dof,r.use_motion_blur,len(s.objects),len(bpy.data.materials))
 cy.samples=2;r.resolution_percentage=16;render('litcheck')
 for m in bpy.data.materials:
  if not m.node_tree:continue
  for node in m.node_tree.nodes:
   if node.type=='MAP_RANGE':node.inputs[4].default_value=0
 render('noair');quit()
