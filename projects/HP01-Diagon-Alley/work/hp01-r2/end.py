white=bpy.data.materials.new('Limestone study')
white.diffuse_color=(.66,.66,.66,1)
for (k,m),(vs,fs) in bank.items():
 if not vs:continue
 o=meshob(C[k],'%02d  /  '%k+m,vs,fs);o.data.materials.append(white);o['finish']=m
sun=obj(8,bpy.data.lights.new('Afternoon','SUN'),(1,-3,20))
sun.data.energy=2.5;sun.data.angle=.13;sun.rotation_euler=V((-.35,1,-.92)).to_track_quat('-Z','Y').to_euler()
s.cycles.use_denoising=True;s.cycles.max_bounces=2;s.cycles.samples=2
exec(open("diagnostic.py").read())
if os.path.exists('finalize.py'):exec(open('finalize.py').read())
bpy.context.view_layer.update()
def dims(c,p=28):
 s.camera=c;r.resolution_x,r.resolution_y=(1917,797) if c==M else (2400,1600);r.resolution_percentage=p
def shoot(c,n,p=28):dims(c,p);photo(v+n)
dims(H,100)
exec(open("checks.py").read())
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=path('versions/'+v+'.blend'))
pct=100 if 'hd' in args else (46 if 'large' in args else 28)
if 'single' not in args:
 shoot(H,'H',pct);shoot(M,'M',pct)
if 'audit' in args:
 A=camera('Survey',(-2,-12,3.7),.17,.24,19)
 shoot(A,'A',20);A.data.type='ORTHO';A.data.ortho_scale=51;C[1].hide_render=True
 for tag,vec in [('T',(0,-8,65)),('F',(0,-66,6)),('S',(-68,-8,6))]:
  A.location=vec;A.rotation_euler=(V((0,-8,6))-A.location).to_track_quat('-Z','Y').to_euler();shoot(A,tag,11)

