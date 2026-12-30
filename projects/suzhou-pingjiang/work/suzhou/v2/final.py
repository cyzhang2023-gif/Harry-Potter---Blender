import bpy,os
s=bpy.context.scene;r=s.render
p=bpy.path.abspath(r.filepath)
assert not os.path.exists(p) and os.path.realpath(p)==os.path.abspath('../../../outputs/Suzhou-v2.png')
assert s.cycles.device=='CPU' and s.cycles.samples==16 and r.resolution_percentage==100 and len(s.objects)==157 and not len(bpy.data.libraries) and not r.use_border and not s.render.use_motion_blur
print('QC',s.name,s.frame_current,p,flush=True)
bpy.ops.render.render(write_still=True)
