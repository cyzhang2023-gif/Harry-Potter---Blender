import bpy,sys,os
s=bpy.context.scene;r=s.render;P=os.path.abspath;cy=s.cycles
cy.samples=16;cy.adaptive_threshold=.052;cy.adaptive_min_samples=5;cy.use_adaptive_sampling=True;cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE';cy.seed=0
r.resolution_percentage=100;r.use_border=False;r.filepath='//Suzhou.png'
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  a=area.spaces.active;a.region_3d.view_perspective='CAMERA';a.region_3d.view_camera_zoom=1.0;a.overlay.show_overlays=False;a.shading.color_type='MATERIAL'
s.camera.data.passepartout_alpha=1
s['Version']='SZ-PJ01 / Pingjiang • Frame 1 • Cycles CPU';s['Guide']='00 Camera / 02 Bridge / 06 Timbers / 08 Bank / 09–11 Planting / 13 Light'
bpy.ops.wm.save_as_mainfile(filepath=P("versions/quality.blend"),relative_remap=False)
r.filepath=P('cache/quality.png');bpy.ops.render.render(write_still=True)
