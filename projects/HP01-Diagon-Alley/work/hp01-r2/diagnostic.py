if 'inspect' in args:
 for o in list(s.objects):
  if o.type=='MESH':
   if 'wire' in args:o.modifiers.new('Wire','WIREFRAME').thickness=.033
   if 'trans' in args and o.get('finish')=='Glass':
    m=bpy.data.materials.new('Window');m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];p.inputs['Transmission Weight'].default_value=1;p.inputs['Roughness'].default_value=.04;o.data.materials[0]=m
 s.cycles.max_bounces=6
 r.resolution_x=212;r.resolution_y=220;r.resolution_percentage=100
 A=camera('Door',(-.45,-5.6,3),0,0,36)
 if 'inside' in args:A.location=(-.45,2.94,3);A.data.lens=19;A.rotation_euler.z=pi
 if 'section' in args:
  A.location=(-5,-1,3);A.rotation_euler.z=-1.32;A.data.clip_start=4.4;A.data.lens=29
 s.camera=A;photo(v);quit()
