for ob in list(s.objects):
 if ob.get('finish') in ['Stone','Edge','Inset','Bronze','Step','Trim','Fascia','Panel','Jade','Wine','Navy','Chestnut','Sage','Indigo','Portland','Bricks','Column','Kerb']:
  b=ob.modifiers.new('Eased edges','BEVEL');b.width=.004 if ob.get('finish')!='Step' else .014;b.segments=2;b.limit_method='ANGLE';b.angle_limit=.47;b.use_clamp_overlap=False;b.harden_normals=True
if 'detail' in args:
 for cam,tag,rect in [(H,'front',(.001,.25,.1,.69)),(M,'letter',(.32,.64,.49,.81))]:
  s.camera=cam;r.resolution_x,r.resolution_y=((2400,1600) if cam==H else (1917,797))
  r.use_border=True;r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=rect
  photo(v+tag)
 r.use_border=False;r.use_crop_to_border=False
for ob in s.objects:
 if ob.type=='MESH' and ob.get('finish') in ['Bottle','Column','Edge','Stone','Jade','Navy','Chestnut','Indigo','Wine','Sage']:
  data=ob.data;data.set_sharp_from_angle(angle=.45);data.shade_smooth()
if 'shine' in args:
 m=bpy.data.materials.new('Polish');m.use_nodes=True
 q=m.node_tree.nodes['Principled BSDF'];q.inputs['Metallic'].default_value=.85;q.inputs['Roughness'].default_value=.205
 for ob in s.objects:
  if ob.type=='MESH':ob.data.materials[0]=m
  if ob.modifiers:print('BEVEL',ob.name,len(ob.data.polygons),len(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.polygons))
 lamp=obj(8,bpy.data.lights.new('Bar','AREA'),(0,-7,6));lamp.data.energy=3900;lamp.data.shape='RECTANGLE';lamp.data.size=.6;lamp.data.size_y=12
 s.camera=M;r.resolution_x=640;r.resolution_y=266;s.cycles.samples=5
 for j in range(3):
  lamp.location.x=5*j-5;lamp.rotation_euler=(V((-.9,-2,6))-lamp.location).to_track_quat('-Z','Y').to_euler()
  photo(v+str(j))
 quit()
for ob in s.objects:
 if ob.type=='MESH' and ob.name.startswith('10 '):
  ob.data.set_sharp_from_angle(angle=.93);ob.data.shade_smooth()
