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
