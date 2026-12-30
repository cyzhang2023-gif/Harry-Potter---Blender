import bpy,bmesh
s=bpy.context.scene
for o in s.objects:
 if o.type!='MESH':continue
 d=o.data;bad=d.validate();bm=bmesh.new();bm.from_mesh(d)
 counts=[bad,sum(f.calc_area()<1e-11 for f in bm.faces),sum(not e.is_manifold for e in bm.edges),sum(not e.is_contiguous for e in bm.edges),sum(not v.link_faces for v in bm.verts)]
 if any(counts):print(o.name,counts)
 bm.free()
print('done',len(s.objects),sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'))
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
s.render.resolution_percentage=19;s.render.filepath='//../audit/wire.png';bpy.ops.render.render(write_still=True)
