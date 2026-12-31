import bpy,sys,os,math
from mathutils import Vector as V
args=sys.argv[sys.argv.index('--')+1:];v=args[0]
path=os.path.abspath;s=bpy.context.scene;r=s.render;cam=s.camera
exec(open('save.py').read())
def render(t):
 r.filepath=path('test/'+t+'.png');bpy.ops.render.render(write_still=True)
key=next(o for o in s.objects if o.type=='LIGHT')
key.rotation_euler=V((-.7,-.61,.73)).to_track_quat('Z','Y').to_euler()
key.data.angle=.015;key.data.color=(1,.842,.689)
def mask(n,x1,x2,y,h1,h2):
 mesh=bpy.data.meshes.new(n);obj=bpy.data.objects.new(n,mesh);key.users_collection[0].objects.link(obj)
 mesh.from_pydata([(x1,y,-1),(x2,y,-1),(x2,y,h2),(x1,y,h1)],[],[(0,1,2,3)])
 obj.display_type='WIRE';obj.visible_camera=False;obj.visible_glossy=False;obj.visible_diffuse=False;obj.visible_transmission=False
mask('Out of frame • south block',-86,5,10,39.2,37.4)
mask('Out of frame • west block',-235,-59,137,170,170)
mask('Out of frame • near row',-43,-31,20,49,59)
nt=s.world.node_tree;bg=nt.nodes.get('Background')
ray=nt.nodes.new('ShaderNodeLightPath');ray.location=(-885,130)
mix=nt.nodes.new('ShaderNodeMixRGB');mix.location=(-375,165)
add=nt.nodes.new('ShaderNodeMath');add.location=(-595,145)
nt.links.new(ray.outputs[0],add.inputs[0]);nt.links.new(ray.outputs['Is Glossy Ray'],add.inputs[1]);nt.links.new(add.outputs[0],mix.inputs[0])
nt.links.new(mix.outputs[0],bg.inputs[0])
def world(scale):
 mix.inputs[1].default_value=(.055*scale,.136*scale,.217*scale,1)
 mix.inputs[2].default_value=(.535*scale,.68*scale,.88*scale,1)
red=bpy.data.materials['Red'].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength']
world(1);key.data.energy=3.57
for mat in bpy.data.materials:
 if mat.name.lower() in ['azure','ice','lake','sky','rose2','terra','dust','glass','deep','sea','teal','wind','navy','blue','auburn','stone','brick']:
  bs=mat.node_tree.nodes.get('Principled BSDF')
  m=mat.name.lower()
  bs.inputs['Emission Color'].default_value=(.057,.155,.269,1) if m not in ['stone','brick'] else (.033,.085,.126,1)
  bs.inputs['Emission Strength'].default_value=.111 if m in ('glass','brick','stone') else .143 if m in ['deep','sea','teal','wind'] else .258
 if mat.name.lower() in ['leaf','fern','frond','frond2','green','sage','lime']:
  mat.node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'].default_value=.018
for o in s.objects:
 if o.name.startswith("Highrise 6"):o.visible_shadow=False
r.resolution_percentage=22
if v=='layer':
 red.default_value=0;key.data.energy=0;render('ambient')
 key.data.energy=3.57;world(0);render('key')
 world(1);render('day')
 red.default_value=4.7
for mat in bpy.data.materials:
 if not mat.node_tree:continue
 nodes=mat.node_tree.nodes;lnk=mat.node_tree.links.new;out=nodes.get('Material Output')
 if not out or not out.inputs[0].is_linked:continue
 src=out.inputs[0].links[0].from_socket
 def n(t,x,y):
  o=nodes.new('ShaderNode'+t);o.location=(x,y);return o
 dist=n('CameraData',60,930)
 ramp=n('MapRange',280,930);ramp.inputs[1].default_value=155;ramp.inputs[2].default_value=550;ramp.inputs[4].default_value=.115
 lnk(dist.outputs['View Distance'],ramp.inputs[0])
 haze=n('Emission',528,700);haze.inputs[0].default_value=(.49,.686,.973,1)
 mx=n('MixShader',777,391);lnk(ramp.outputs[0],mx.inputs[0]);lnk(src,mx.inputs[1]);lnk(haze.outputs[0],mx.inputs[2])
 out.location=(1040,405);lnk(mx.outputs[0],out.inputs[0])
def crop(x0,y0,x1,y1,tag):
 r.resolution_percentage=100;r.use_border=True;r.use_crop_to_border=True
 r.border_min_x=x0/2400;r.border_max_x=x1/2400;r.border_min_y=1-y1/1596;r.border_max_y=1-y0/1596
 render(tag);r.use_border=False;r.use_crop_to_border=False
if v=='contact':
 s.cycles.samples=6
 crop(489,1360,1050,1596,'wheels')
 crop(1500,1030,2080,1596,'feet')
 quit()
if v=='assembly':
 r.use_motion_blur=False
 save('v/assembly.blend');quit()
render(v)
