import bpy,bmesh
s=bpy.context.scene
for o in s.objects:
 if o.type!='MESH':continue
 bm=bmesh.new();bm.from_mesh(o.data);bm.normal_update();before=[f.normal.copy() for f in bm.faces];bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]);bm.normal_update()
 inv=sum(f.normal.dot(n)<0 for n,f in zip(before,bm.faces))
 if inv:print(o.name,'flipped',inv)
 bm.free()
m=bpy.data.materials.new('Wire');m.use_nodes=True;nt=m.node_tree;w=nt.nodes.new('ShaderNodeWireframe');w.use_pixel_size=True;w.inputs[0].default_value=.49
n=nt.nodes.new('ShaderNodeMath');n.operation='SUBTRACT';n.inputs[0].default_value=.87;nt.links.new(w.outputs[0],n.inputs[1]);nt.links.new(n.outputs[0],nt.nodes['Principled BSDF'].inputs[0])
for o in s.objects:
 if o.type=='MESH':o.data.materials[0]=m
s.render.resolution_percentage=25;s.render.filepath='//../audit/wire.png';bpy.ops.render.render(write_still=True)
