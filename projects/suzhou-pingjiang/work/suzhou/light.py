import bpy,sys,os
from mathutils import Vector
P=os.path.abspath
args=sys.argv[sys.argv.index('--')+1:];v=args[0]
s=bpy.context.scene;r=s.render;cam=s.camera
sun=bpy.data.lights['Sun'];ls=bpy.data.objects['Sun'];t=s.world.node_tree;env=t.nodes.get('Background')
def shot(tag,p=33):
 r.resolution_percentage=p;r.filepath=P('cache/'+tag+'.png');bpy.ops.render.render(write_still=True)
def light(vec,energy=6):
 ls.rotation_euler=Vector(vec).to_track_quat('-Z','Y').to_euler();sun.energy=energy
sun.color=(1,.76,.43);sun.angle=.069
sky=(.24,.47,.86,1);env.inputs[0].default_value=sky
path=t.nodes.new('ShaderNodeLightPath');path.location=(-710,396)
mix=t.nodes.new('ShaderNodeMixRGB');mix.location=(-330,326);t.links.new(path.outputs[0],mix.inputs[0]);mix.inputs[1].default_value=sky;mix.inputs[2].default_value=(1.27,1.29,1.32,1);t.links.new(mix.outputs[0],env.inputs[0])
silk=bpy.data.materials['Silk'].node_tree.nodes.get('Principled BSDF').inputs['Emission Strength'];silk.default_value=0
s.cycles.samples=6
if v=='layer':
 sun.energy=0;shot('sky',26)
 mix.inputs[1].default_value=(0,0,0,1);light((-1,-.49,-.74),7);shot('key',26)
 mix.inputs[1].default_value=sky;shot('plus',33)
light((-.91,-.94,-.59),6.7)
silk.default_value=.17
l=bpy.data.lights.new('Wick','POINT');l.energy=5;l.color=(1,.192,.038);l.shadow_soft_size=.076
o=bpy.data.objects.new('Lantern glow',l);bpy.data.collections['13  Daylight'].objects.link(o)
o.location=(-.02,32.93,4.57)
if v=='layer':shot('lamps')
def area(name,pos,target,size,energy,color):
 a=bpy.data.lights.new(name,'AREA');a.shape='DISK';a.size=size;a.energy=energy;a.color=color
 o=bpy.data.objects.new(name,a);bpy.data.collections['13  Daylight'].objects.link(o);o.location=pos;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
 return o
area('Canal bounce',(-4.6,30,3.2),(1,31,3.4),8,430,(.36,.65,1))
tree=area('Tree edge',(0,14,8.8),(-4.75,19,6.5),3,1060,(1,.73,.36));tree.data.spread=1.34
area('Sky opening',(-7.16,53,5),(-10,65,4),6,605,(.66,.84,1))
mix.inputs[1].default_value=(.252,.536,1.094,1)
light((-1,-.39,-.54),4.55)
s.cycles.samples=5
bpy.ops.wm.save_as_mainfile(filepath=P('versions/'+v+'.blend'));shot(v,40)
