import bpy,sys,os
s=bpy.context.scene;r=s.render;args=sys.argv[sys.argv.index('--')+1:];v=args[0]
assert s.cycles.device=='CPU' and not s.render.use_border
print('Master',s.name,r.filepath,s.cycles.samples,s.cycles.adaptive_threshold,s.cycles.seed,s.cycles.denoiser,flush=True)
H,M=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda o:o.name)
def render(cam,tag,crop=None,pct=100):
 s.camera=cam;r.resolution_x,r.resolution_y=(2400,1600) if cam==H else (1917,797);r.resolution_percentage=pct
 if crop:
  r.use_border=r.use_crop_to_border=True;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=crop
 else:r.use_border=r.use_crop_to_border=False
 r.filepath=os.path.abspath('cache/'+v+tag+'.png');bpy.ops.render.render(write_still=True)
if 'test' in args:
 render(M,'bank',(.312,.646,.483,.877))
 render(H,'hero',(.732,.903,.64,.851))
 render(H,'lamp',(.059,.204,.405,.609))
if 'low' in args:
 render(H,'H',None,22);render(M,'M',None,22)

if 'params' in args:
 for cfg,ls in [(s.cycles,'device samples use_adaptive_sampling adaptive_threshold adaptive_min_samples seed use_denoising denoiser diffuse_bounces glossy_bounces transmission_bounces volume_bounces max_bounces transparent_max_bounces caustics_reflective caustics_refractive sample_clamp_direct sample_clamp_indirect'),(r,'engine resolution_x resolution_y resolution_percentage use_simplify use_motion_blur use_persistent_data')]:
  print([(k,getattr(cfg,k,None)) for k in ls.split()])
if 'noise' in args:
 s.cycles.use_denoising='raw' not in args
 render(M,'strip',(.40,.594,.537,.73))
if 'fullM' in args or 'fullH' in args:
 assert v=='final'
 tag='M' if 'fullM' in args else 'H'
 assert not os.path.exists('cache/final'+tag+'.png')
 print('F1',tag,flush=True);render(M if tag=='M' else H,tag)
if 'verify' in args:
 exec(open("audit.py").read())
 assert s.camera==H and r.filepath=='//HP01.png' and not bpy.data.libraries and not bpy.data.cache_files and not bpy.data.actions
 assert not [o for o in s.objects if o.type=='FONT']
 print('External',bpy.utils.blend_paths(absolute=True))
 o=next(o for o in s.objects if o.get('finish')=='Letter')
 xyz=o.data.vertices[0].co.copy();o.data.vertices[0].co.x+=.012;assert (o.data.vertices[0].co-xyz).length>.01;o.data.vertices[0].co=xyz;o.data.update()
 print('Edit restored',o.name,(o.data.vertices[0].co-xyz).length)
 render(M,'strip',(.40,.594,.537,.73))
if 'whiter' in args:
 s.cycles.samples=2
 render(M,'M')
 render(H,'H',None,32)
if 'stamp' in args:
 s.cycles.samples=3
 for t,rect in [('cat',(0,.205,.43,.853)),('word',(.312,.646,.483,.877)),('hair',(.891,1,.12,.69))]:render(M,t,rect)

if 'kit' in args:
 s.cycles.samples=2
 render(M,'M',None,34)
 cam=H;cam.location=(-.01,-16.9,1.25);from mathutils import Vector
 cam.rotation_euler=(Vector((-1.83,-18.74,1.07))-cam.location).to_track_quat('-Z','Y').to_euler()
 render(H,'A',None,19)

