import bpy
s=bpy.context.scene
import bmesh
vs=fs=op=0
for o in s.objects:
 if o.type!='MESH':continue
 g=o.data;vs+=len(g.vertices);fs+=len(g.polygons)
 if g.validate():print('invalid',o.name)
 a=bmesh.new();a.from_mesh(g);bd=sum(e.is_boundary for e in a.edges);op+=bd
 if bd and not o.get('finish').startswith(('Leaf','Grass','Ivy','Willow','Drip')):print('open',o.name,bd)
 if any(not e.is_manifold and not e.is_boundary or e.is_manifold and not e.is_contiguous for e in a.edges) or any(not v.link_faces for v in a.verts) or a.calc_volume(signed=True)<0 and not bd or any(f.calc_area()<1e-11 for f in a.faces):print('check',o.name,a.calc_volume(signed=True),min(f.calc_area()for f in a.faces))
 a.free()
print(len(s.objects),vs,fs,op,sum(m.show_render!=m.show_viewport for o in s.objects for m in o.modifiers))
print('QC faces',vs,fs,op)

