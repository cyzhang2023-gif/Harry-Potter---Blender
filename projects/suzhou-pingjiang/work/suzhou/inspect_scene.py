import bpy,math
from mathutils import Vector
s=bpy.context.scene;c=s.camera;r=s.render;dg=bpy.context.evaluated_depsgraph_get()
print(bpy.app.version_string,s.name,len(s.objects),len(bpy.data.libraries),c.name,c.location[:],c.data.lens,len(bpy.data.images),len(bpy.data.materials),len(bpy.data.lights),s.cycles.device)
print([(co.name[:4],len(co.objects),co.hide_render) for co in bpy.data.collections])
print([o.name for o in s.objects if o.type=='MESH' and (not o.data.materials or not o.active_material or o.hide_render)])
print(s.render.resolution_percentage,s.cycles.samples,s.render.filepath,s.frame_start,s.frame_end,s.cycles.use_denoising)
o=bpy.data.objects['06 / Cedar'];old=o.location.copy();o.location.x+=.01;dg.update();print('edit',o.is_editable,o.data.is_editable,o.location.x-old.x,len(bpy.data.fonts),len(bpy.data.sounds),len(bpy.data.cache_files));o.location=old;dg.update();print('restored',o.location==old)
