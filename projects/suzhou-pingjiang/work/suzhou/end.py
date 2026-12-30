white=bpy.data.materials.new('Clay test');white.diffuse_color=(.5,.5,.5,1)
def batch(k,m,a,b):
 if not a:return
 g=bpy.data.meshes.new(m);center=Vector([(min(col)+max(col))/2 for col in zip(*a)])
 g.from_pydata([tuple(Vector(x)-center) for x in a],[],b);g.update()
 ob=put(g,C[k],center);ob.name='%02d / %s'%(k,m);ob['finish']=m;g.materials.append(white)
 if m.startswith(("Rock","Keystone","Sill","Brace","Rail","Cedar","Post","Coping","Beam stone","Endtile","Fillet","Cooler")):
  mod=ob.modifiers.new("Rounded edges","BEVEL");mod.width=.014 if m.startswith("Rock") else .006;mod.segments=2;mod.harden_normals=True
 return ob
for (k,m),(vs,fs) in D.items():batch(k,m,vs,fs)
sun=bpy.data.lights.new('Sun','SUN');sun.energy=2.5;sun.angle=.18;ls=put(sun,C[13],(0,0,20));ls.rotation_euler=Vector((1,.38,-1.2)).to_track_quat('-Z','Y').to_euler()
env.inputs[0].default_value=(.37,.37,.37,1)
s.cycles.samples=3;s.cycles.use_denoising=True;s.cycles.max_bounces=2
r.resolution_percentage=43
if "mat" in args:exec(open("shade.py").read())
if 'hd' in args:r.resolution_percentage=100
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=P('versions/'+v+'.blend'))
shot(v)
def aim(pos,target,lens):
 cam.location=pos;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.shift_y=0;cam.data.lens=lens
if 'side' in args:
 r.resolution_percentage=30;aim((-7,25,4.8),(-2.9,41,3.6),35);shot(v+'side')
if 'orth' in args:
 r.resolution_percentage=16;cam.data.type='ORTHO';cam.data.ortho_scale=41
 for tag,pos in [('T',(-3,38,65)),('F',(-3,1,3)),('S',(-38,38,3))]:
  aim(pos,(-3,38,3),50);shot(v+tag)
if v in ['holes','join','unit']:
 aim((-3,28,3.82),loc(1.8,-.5,4.02),31);r.resolution_percentage=17;shot('solid')
 w=[]
 for o in C[6].objects:
  a=o.modifiers.new('test','WIREFRAME');a.thickness=.024;w.append((o,a))
 shot('wire')
 for o,a in w:o.modifiers.remove(a)
 cam.data.clip_start=4.18;shot('cut');cam.data.clip_start=.1
 gl=[o for o in s.objects if o.get('finish')=='Glass']
 for o in gl:o.hide_render=True
 shot('naked')
 m=bpy.data.materials.new('clear');m.use_nodes=True;t=m.node_tree;t.links.new(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0],t.nodes.get('Material Output').inputs[0])
 for o in gl:o.hide_render=False;o.data.materials[0]=m
 shot('clear');aim(loc(1.9,2.1,4),loc(1.8,-.5,4),22);shot('inside')
if v=='align':
 aim((-6,57,3.8),(-3,37,3.5),28);shot('reverse')
if 'inspect' in args:
 cam.data.type='PERSP'
 r.resolution_percentage=25
 for nm,p in [('glance',(.28,23,4.3)),('angle',(-4,34,3.1)),('front',(-6,27.9,3.8))]:
  aim(p,(1.03,29.8,3.9),35);shot(v+nm)
