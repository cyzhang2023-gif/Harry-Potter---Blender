import bpy,bmesh
s=bpy.context.scene
for o in s.objects:
 if o.type!='MESH':continue
 d=o.data;bad=d.validate();bm=bmesh.new();bm.from_mesh(d)
 counts=[bad,sum(f.calc_area()<1e-11 for f in bm.faces),sum(not e.is_manifold for e in bm.edges),sum(not e.is_contiguous for e in bm.edges),sum(not v.link_faces for v in bm.verts)]
 if any(counts):print(o.name,counts)
 bm.free()
print('done',len(s.objects),sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'))
