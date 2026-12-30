if 'paintcheck' in args:
 s.camera=H;r.resolution_x,r.resolution_y=2400,1600;r.resolution_percentage=100
 bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=path('versions/shade.blend'))
 sun.data.energy=.14;s.world.node_tree.nodes['Background'].inputs[0].default_value=(1.38,1.38,1.38,1)
 shoot(H,'soft',15)
 sun.rotation_euler=V((.36,1,-.562)).to_track_quat('-Z','Y').to_euler();sun.data.energy=4.4;sun.data.angle=.019
 s.world.node_tree.nodes['Background'].inputs[0].default_value=(.55,.55,.55,1)
 shoot(H,'hard',15)
 r.use_border=r.use_crop_to_border=True;r.border_min_x=.222;r.border_max_x=.358;r.border_min_y=.176;r.border_max_y=.458
 shoot(H,'native',100)
 quit()
if 'ready' in args:
 r.use_motion_blur=False;r.use_border=False;r.use_crop_to_border=False;r.filepath='//HP01.png'
 s.cycles.samples=18;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.037;s.cycles.adaptive_min_samples=6;s.cycles.seed=7139
 s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
 s.cycles.sample_clamp_indirect=8
 s['01 | 街景 H']='2400 × 1600   /   23 mm'
 s['02 | 比对 M']='1917 × 797   /   29.0913 mm'
 s['03 | 场景']='《魔法石》对角巷环境研究   /   F1   /   HP01-R2'
 for cam in [H,M]:cam.data.passepartout_alpha=1
 for sc in bpy.data.screens:
  for area in sc.areas:
   if area.type=='VIEW_3D':
    sp=area.spaces.active;sp.overlay.show_overlays=False;sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=5
    sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD'
 for c in list(bpy.data.collections):
  if not len(c.objects) and c.name.startswith('09'):bpy.data.collections.remove(c)
 s.camera=H;r.resolution_x=2400;r.resolution_y=1600;r.resolution_percentage=100
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=path('versions/'+v+'.blend'))
 quit()
if 'tiles' in args:
 s.cycles.samples=12
 for nm,(a,b,x,y) in {'goods':(0,.232,.27,.64),'feet':(.618,.139,.812,.346),'bank':(.312,.483,.646,.877)}.items():
  if 'clear' in args and nm!='goods':continue
  if 'clear' in args:
   for o in s.objects:
    if o.get('finish')=='Bottle':o.hide_render=True
  r.use_border=r.use_crop_to_border=True;r.border_min_x=a;r.border_max_x=x;r.border_min_y=b;r.border_max_y=y
  shoot(M if nm=='bank' else H,nm,100)
 quit()
if 'soft' in args:
 sun.data.energy=.1;s.world.node_tree.nodes['Background'].inputs[0].default_value=(1.24,1.24,1.24,1)
if 'hard' in args:
 sun.rotation_euler=V((.29,1,-.53)).to_track_quat('-Z','Y').to_euler();sun.data.energy=4;sun.data.angle=.016
if 'crop' in args:
 r.use_border=r.use_crop_to_border=True;r.border_min_x=.02;r.border_max_x=.25;r.border_min_y=.101;r.border_max_y=.324
 shoot(H,'C',100)
elif 'proof' in args:
 s.camera=H;r.resolution_x,r.resolution_y=2400,1600;r.resolution_percentage=100
 bpy.context.preferences.filepaths.save_version=0;bpy.ops.wm.save_as_mainfile(filepath=path('versions/'+v+'.blend'))
else:shoot(H,'H',28)
