import bpy,sys
s=bpy.context.scene
print('STATIC',s.frame_start,s.frame_end,len(s.objects),len(bpy.data.actions),len(bpy.data.libraries),s.sequence_editor)
for obj in s.objects:
 assert not obj.animation_data and not obj.constraints and not obj.parent
 if obj.type=='CAMERA':
  mw=obj.matrix_world.copy();l=obj.data.lens;obj.data.lens=l+7;bpy.context.view_layer.update();assert obj.matrix_world==mw;obj.data.lens=l
  print(obj.name,tuple(obj.location),obj.data.clip_start,obj.data.clip_end,obj.data.dof.use_dof,tuple(obj.rotation_euler))
print('Hidden', [o.name for o in s.objects if o.hide_render])
print('Mesh faces',sum(len(m.polygons) for m in bpy.data.meshes if m.users),'textures',[(i.name,i.source) for i in bpy.data.images if i.source=='FILE'])

