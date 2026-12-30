import bpy
s=bpy.context.scene;o=bpy.data.objects['06 / Cedar']
a=o.location.copy();o.location.x+=.01;bpy.context.view_layer.update();assert o.is_editable and o.data.is_editable and abs(o.location.x-a.x-.01)<1e-5
o.location=a;assert o.location==a
print('QC edit ok',s.name,len(s.objects),len(bpy.data.libraries),len(bpy.data.images),len(bpy.data.fonts),len(bpy.data.cache_files),s.render.filepath)
