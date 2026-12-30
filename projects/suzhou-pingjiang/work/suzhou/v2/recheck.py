import bpy,os,sys,math
from mathutils import Vector
s=bpy.context.scene;c=s.camera;r=s.render;dg=bpy.context.evaluated_depsgraph_get()
print(bpy.app.version_string,s.name,len(s.objects),len(bpy.data.libraries),c.name,c.location[:],c.data.lens,len(bpy.data.images),len(bpy.data.materials),len(bpy.data.lights),s.cycles.device)
print([(co.name[:4],len(co.objects),co.hide_render) for co in bpy.data.collections])
print([o.name for o in s.objects if o.type=='MESH' and (not o.data.materials or not o.active_material or o.hide_render)])
print(s.render.resolution_percentage,s.cycles.samples,s.render.filepath,s.frame_start,s.frame_end,s.cycles.use_denoising)
print(sorted((((o.matrix_world@o.closest_point_on_mesh(o.matrix_world.inverted()@c.location)[1])-c.location).length,o.name) for o in s.objects if o.type=='MESH' and not o.hide_render)[:4],c.data.clip_start)
print([s.ray_cast(dg,Vector((-5.29,45,z)),Vector((0,1,0)),distance=6)[0]for z in [.5,1,2.5]])
pose=[o.matrix_world.copy() for o in s.objects]
for t in [0,.25,.5,.75,1]:
 s.frame_set(1,subframe=t);print(t,sum(o.matrix_world!=p for o,p in zip(s.objects,pose)))
print('color',s.view_settings.view_transform,s.view_settings.exposure,c.data.shift_y,c.data.clip_start,c.data.clip_end,s.unit_settings.scale_length)
from bpy_extras.object_utils import world_to_camera_view
def projected():
 bpy.context.view_layer.update()
 for p,x,y in [((xc,46,3),304,453),((xc-3,46,0),165,590),((xc+3,46,0),443,590),(loc(.19,-.62,2.17),665,522),((R(28),28,0),710,699),(loc(11.56,-.87,5.56),453,315),(loc(7.37,-.08,8.36),559,132),((3.34,27.82,5.54),806,275),((-3.43,62.46,9.36),427,232)]:
  i,j,h=world_to_camera_view(s,cam,Vector(p));print('QC project',x,y,round(i*1100-x,1),round((1-j)*1100*1380/1913-y,1))
cam=c;xc=-5.29;R=lambda y:2.09-.271*(y-28);loc=lambda u,d,z:(R(28+u)+d,28+u,z)
projected()
