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
