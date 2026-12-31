def save(file):
 for area in bpy.context.screen.areas:
  if area.type=='VIEW_3D':
   space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.color_type='MATERIAL';space.clip_end=1400
 s['Revision']='LA-P01';s['Study']='Pershing Square | 2013 • fixed view | dimensions estimated'
 r.filepath='//LosAngeles.png';bpy.ops.wm.save_as_mainfile(filepath=path(file),compress=True)
