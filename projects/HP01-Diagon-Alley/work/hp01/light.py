from math import sin,cos
nt=s.world.node_tree
bg=nt.nodes['Background'];bg.location=(245,205);nt.nodes['World Output'].location=(530,225)
coord=node('TexCoord',-1327,460)
sep=node('SeparateXYZ',-1055,350);link(coord.outputs['Normal'],sep.inputs[0])
height=node('Math',-833,454);height.operation='MULTIPLY';height.inputs[1].default_value=-1;link(sep.outputs['Z'],height.inputs[0])
sk=ramp(height.outputs[0],(2.28,2.51,2.91,1),(.36,.67,1.25,1),-540,395,.172,.615)
cloud=noise(5.2,-932,-182,coord.outputs['Normal']);cc=ramp(cloud,.0,.68,-570,12,.405,.718)
mix=node('MixRGB',-128,261);link(cc,mix.inputs[0]);link(sk,mix.inputs[1]);mix.inputs[2].default_value=(2.73,2.67,2.51,1);link(mix.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=.89
sun.data.energy=5.8;sun.data.angle=.088;sun.data.color=(1,.829,.61);sun.rotation_euler=V((-.264,1,-.811)).to_track_quat('-Z','Y').to_euler()
def light(name,loc,color,power,size,target=None):
 data=bpy.data.lights.new(name,'AREA' if target else 'POINT');data.energy=power;data.color=color
 ob=bpy.data.objects.new(name,data);sun.users_collection[0].objects.link(ob);ob.location=loc
 if target:
  data.shape='DISK';data.size=size;ob.rotation_euler=(V(target)-V(loc)).to_track_quat('-Z','Y').to_euler()
 else:data.shadow_soft_size=size
if 'sky' in args:sun.data.energy=0
if 'key' in args:bg.inputs[1].default_value=.003
if 'sky' in args or 'key' in args or 'sun' in args:
 for m in mats.values():
  ip=m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
  for l in list(ip.links):m.node_tree.links.remove(l)
  ip.default_value=0
else:
 light('Window bounce',(-.67,-23.5,4.38),(1,.832,.705),680,5.4,(2.4,-18,3.31))
 light('High sky return',(.1,-14,10.2),(.714,.846,1),1050,6,(.3,-4,4))
 for sg in [-1,1]:
  for i in range(5):
   a=[4.73,4.17,4.24,4.12,4.31][i] if sg<0 else [6.86,5.49,4.24,4.12,4.31][i]
   y=-7-4*i-sg*(-.65 if sg<0 else 1.86)
   light('Gaslight %d %d'%(sg,i),(sg*(a-1.02),y,(2.434 if i%2 else 2.62)-.33),(1,.426,.126),27,.214)
 light('Bank lantern',(2.911,-.842,5.09),(1,.615,.215),36,.238)
 light('Atrium',(0,-1.56,4.88),(1,.612,.298),62,1.7,(-.45,.14,3))
if 'proof' not in args and 'prod' not in args:s.cycles.samples=4
if 'slant' in args:
 sun.rotation_euler=V((-.427,1,-1.016)).to_track_quat('-Z','Y').to_euler()
 sun.data.energy=5.15;sun.data.angle=.067;sun.data.color=(1,.887,.748)
 bg.inputs[1].default_value=.658
 sk.node.color_ramp.elements[0].color=(2.03,2.46,3.15,1)
 sk.node.color_ramp.elements[1].color=(.158,.34,.869,1)
 for ob in s.objects:
  if ob.name=='Window bounce':ob.data.energy=172
  if ob.name=='High sky return':ob.data.energy=476
  if ob.name.startswith('Gaslight'):ob.data.energy=42
  if ob.name=='Atrium':ob.data.energy=32
 for name,m in mats.items():
  if name.startswith(('Setts','Flag','Oak','Letter','Gold','Bronze','Glass','Bottle')):
   factor=.56 if name.startswith(('Setts','Flag','Oak','Letter')) else .78
   val=next(n for n in m.node_tree.nodes if n.location.x==-582)
   for e in val.color_ramp.elements:e.color=tuple(u*factor for u in e.color[:3])+(1,)
   if name=='Bottle':m.node_tree.nodes['Mix Shader'].inputs[0].default_value=.882
   if name.startswith('Setts'):
    b=next(n for n in m.node_tree.nodes if n.type=='BUMP');b.inputs['Distance'].default_value=.012
    for e in next(n for n in m.node_tree.nodes if n.location.x==-558).color_ramp.elements:e.color=tuple(u*.785 for u in e.color[:3])+(1,)
   if name.startswith('Glass'):
    m.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.244

 light('Sign bounce',(1,-22,4.54),(.94,.908,.884),154,2.45,(3.02,-18.6,4.03))
if 'mist' in args:
 import bmesh
 cube=bpy.data.meshes.new('Air');ob=bpy.data.objects.new('Air',cube);sun.users_collection[0].objects.link(ob)
 bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bm.to_mesh(cube);bm.free()
 ob.location=(0,-8,8);ob.scale=(39,52,21);ob.display_type='WIRE'
 m=bpy.data.materials.new('Air');m.use_nodes=True;cube.materials.append(m);nt=m.node_tree
 scat=node('VolumeScatter',0,-295);scat.inputs['Density'].default_value=.0023;scat.inputs['Anisotropy'].default_value=.27
 out=nt.nodes['Material Output'];link(scat.outputs[0],out.inputs['Volume'])
 for l in list(out.inputs['Surface'].links):nt.links.remove(l)
if 'focus' in args:
 for cm,dist in [(H,19),(M,13)]:
  cm.data.dof.use_dof=True;cm.data.dof.focus_distance=dist;cm.data.dof.aperture_fstop=4

if 'shutter' in args:r.use_motion_blur=True;r.motion_blur_shutter=.5
