import bpy
s=bpy.context.scene
m=bpy.data.materials.new('Grid');m.use_nodes=True;nt=m.node_tree
w=nt.nodes.new('ShaderNodeTexChecker');w.inputs['Scale'].default_value=3
p=nt.nodes.new('ShaderNodeNewGeometry');nt.links.new(p.outputs[0],w.inputs[0]);nt.links.new(w.outputs[0],nt.nodes['Principled BSDF'].inputs[0])
for o in s.objects:
 if o.type=='MESH':o.data.materials[0]=m
for i in 'HM':
 s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name[0]==i);s.render.resolution_x=620;s.render.resolution_y=411 if i=='H' else 258;s.render.filepath='//../audit/grid'+i+'.png';bpy.ops.render.render(write_still=True)
