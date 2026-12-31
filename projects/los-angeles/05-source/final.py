import bpy,sys,os,time
s=bpy.context.scene;r=s.render;path=os.path.abspath;cam=s.camera
v=sys.argv[-1]
exec(open('save.py').read())
def render(t):
 r.filepath=path('test/'+t+'.png');bpy.ops.render.render(write_still=True)
def crop(x0,y0,x1,y1,tag):
 r.resolution_percentage=100;r.use_border=True;r.use_crop_to_border=True
 r.border_min_x=x0/2400;r.border_max_x=x1/2400;r.border_min_y=1-y1/1596;r.border_max_y=1-y0/1596
 render(tag);r.use_border=False;r.use_crop_to_border=False
r.resolution_percentage=100;s.cycles.samples=16;s.cycles.adaptive_threshold=.055;s.cycles.adaptive_min_samples=4;s.cycles.use_adaptive_sampling=True;s.cycles.max_bounces=2
s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE'
r.use_persistent_data=True;s.cycles.seed=1306
if v=='native':
 crop(336,44,867,675,'palmwindow')
 crop(1490,1045,1920,1596,'contact2')
 crop(750,1220,1020,1596,'auto')
 quit()
cy=s.cycles
print('PROFILE',r.engine,cy.device,cy.samples,cy.adaptive_threshold,cy.adaptive_min_samples,cy.denoiser,cy.max_bounces,cy.diffuse_bounces,cy.glossy_bounces,cy.transmission_bounces,cy.transparent_max_bounces,cy.volume_bounces,cy.caustics_reflective,cy.caustics_refractive,cy.sample_clamp_direct,cy.sample_clamp_indirect,r.use_motion_blur,r.use_simplify,r.use_persistent_data)
if v=='settings':
 for t in [False,True]:
  cy.use_denoising=t;crop(502,429,731,628,'oidn'+str(int(t)))
 quit()
if v=='sample':
 for num in [4,8]:
  cy.samples=num;crop(502,429,731,628,'s'+str(num))
 quit()
print('PASS',s.view_layers[0].use_pass_combined,r.film_transparent,r.image_settings.file_format,r.image_settings.color_mode)
if v=='passes':
 cy.samples=2;cy.seed=0;r.resolution_percentage=22;render('combined')
 quit()
if v=='bench':
 save('v/candidate.blend')
 crop(502,429,731,628,'recovery')
 quit()
