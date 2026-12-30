import bpy,os,sys
from mathutils import Vector
P=os.path.abspath
s=bpy.context.scene;r=s.render;cam=s.camera;sun=bpy.data.lights['Sun'];ls=bpy.data.objects['Sun'];env=s.world.node_tree.nodes.get('Background')
args=sys.argv[sys.argv.index('--')+1:];v=args[0]
def shot(tag):
 r.filepath=P('cache/'+tag+'.png');bpy.ops.render.render(write_still=True)
exec(open('shade.py').read())
if 'hd' in args:r.resolution_percentage=100
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=P('versions/'+v+'.blend'))
shot(v)
def aim(pos,target,lens):
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.shift_y=0;cam.data.lens=lens
if 'side' in args:
 r.resolution_percentage=30;aim((-7,25,4.8),(-2.9,41,3.6),35);shot(v+'side')
