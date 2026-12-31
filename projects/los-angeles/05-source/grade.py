import bpy,os,sys
s=bpy.context.scene;vs=s.view_settings;r=s.render
def grade():
 vs.gamma=.823;vs.exposure=.092
 vs.use_white_balance=True;vs.white_balance_temperature=5850;vs.white_balance_tint=-6
if sys.argv[-1]=='preview':
 im=bpy.data.images.load(os.path.abspath('test/LA-P01.png'));grade();im.save_render(os.path.abspath('test/proofgrade.png'),scene=s)
 quit()
grade()
bpy.context.preferences.filepaths.save_version=0
r.filepath='//LosAngeles.png'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('v/graded.blend'),compress=True)
r.filepath=os.path.abspath('test/graded.png')
bpy.ops.render.render(write_still=True)
