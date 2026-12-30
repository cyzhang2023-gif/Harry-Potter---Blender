import os,hashlib,shutil
from PIL import Image,ImageChops,PngImagePlugin
root='../../outputs/'
for name,src in [('HP01.png','cache/finalH.png'),('HP01-comparison.png','audit/compare.png')]:
 im=Image.open(src);meta=PngImagePlugin.PngInfo();meta.add(b'sRGB',b'\0')
 dst=root+name
 with open(dst,'xb') as file:Image.frombytes('RGB',im.size,im.tobytes()).save(file,'PNG',pnginfo=meta)
 a=Image.open(dst);print(name,a.format,a.mode,a.n_frames,a.size,a.info,open(dst,'rb').read(26)[24:],ImageChops.difference(im,a).getextrema())
with open('versions/assembled.blend','rb') as origin,open(root+'HP01.blend','xb') as destination:shutil.copyfileobj(origin,destination)

