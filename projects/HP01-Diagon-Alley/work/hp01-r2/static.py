import bpy
s=bpy.context.scene
exec(open('audit.py').read())
print('armatures keys groups systems sound strips',len(bpy.data.armatures),len(bpy.data.shape_keys),sum(len(o.vertex_groups) for o in s.objects),sum(len(o.particle_systems) for o in s.objects),len(bpy.data.sounds),len(s.sequence_editor.strips_all) if s.sequence_editor else 0)
print('mods',set(m.type for o in s.objects for m in o.modifiers),'blur',s.render.use_motion_blur,'cache',len(bpy.data.cache_files))
base=[o.matrix_world.copy() for o in s.objects]
for sub in (0,.25,.5,.75,0):
 s.frame_set(1,subframe=sub)
 assert all(a==o.matrix_world for a,o in zip(base,s.objects))
print('stable',len(base))
s.render.resolution_percentage=14
for tag in ('a','b'):
 s.render.filepath='//../audit/reopen'+tag+'.png';bpy.ops.render.render(write_still=True)
import os
print('collections',[(c.name[:2],len(c.objects)) for c in bpy.data.collections])
print('camera',s.camera.name,s.render.filepath,'lights',len(bpy.data.lights),'materials',sum(m.users>0 for m in bpy.data.materials))
assert all(o.type!='MESH' or o.active_material and 'Proxy' not in o.name for o in s.objects)
