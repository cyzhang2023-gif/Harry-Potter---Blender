import bpy,os,sys,math
from mathutils import Vector
s=bpy.context.scene;c=s.camera;r=s.render;dg=bpy.context.evaluated_depsgraph_get()
print(bpy.app.version_string,s.name,len(s.objects),len(bpy.data.libraries),c.name,c.location[:],c.data.lens,len(bpy.data.images),len(bpy.data.materials),len(bpy.data.lights),s.cycles.device)
print([(co.name[:4],len(co.objects),co.hide_render) for co in bpy.data.collections])
print([o.name for o in s.objects if o.type=='MESH' and (not o.data.materials or not o.active_material or o.hide_render)])
print(s.render.resolution_percentage,s.cycles.samples,s.render.filepath,s.frame_start,s.frame_end,s.cycles.use_denoising)
print(sorted((((o.matrix_world@o.closest_point_on_mesh(o.matrix_world.inverted()@c.location)[1])-c.location).length,o.name) for o in s.objects if o.type=='MESH')[:4],c.data.clip_start)
print([s.ray_cast(dg,Vector((-5.29,45,z)),Vector((0,1,0)),distance=6)[0]for z in [.5,1,2.5]])
pose=[o.matrix_world.copy() for o in s.objects]
for t in [0,.25,.5,.75,1]:
 s.frame_set(1,subframe=t);print(t,sum(o.matrix_world!=p for o,p in zip(s.objects,pose)))
print('color',s.view_settings.view_transform,s.view_settings.exposure,c.data.shift_y,c.data.clip_start,c.data.clip_end,s.unit_settings.scale_length)
print([o.name+':'+str(len(o.data.vertices)) for o in s.objects if o.type=='MESH'])
print(bpy.data.objects['02 / Arch'].dimensions[:])
