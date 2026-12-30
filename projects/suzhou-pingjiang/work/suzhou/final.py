import bpy,os
s=bpy.context.scene;r=s.render
p=bpy.path.abspath(r.filepath)
assert not os.path.exists(p) and os.path.realpath(p)==os.path.abspath('../../outputs/Suzhou.png')
assert s.cycles.device=='CPU' and s.cycles.samples==16 and r.resolution_percentage==100 and len(s.objects)==114 and not len(bpy.data.libraries)
print('OK',s.frame_current,p,flush=True)
bpy.ops.render.render(write_still=True)
