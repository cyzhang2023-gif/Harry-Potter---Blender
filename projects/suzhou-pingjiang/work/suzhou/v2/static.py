import bpy
s=bpy.context.scene
print("QC",len(bpy.data.armatures),len(bpy.data.actions),len(bpy.data.shape_keys),len(bpy.data.cache_files),len(bpy.data.sounds),sum(len(o.vertex_groups)for o in s.objects),sum(len(o.constraints) for o in s.objects),sum(o.animation_data!=None for o in s.objects),s.rigidbody_world,s.frame_start,s.frame_end,s.render.use_motion_blur)
print('QC',set(m.type for o in s.objects for m in o.modifiers))
