from PIL import Image,ImageDraw
import json
im=Image.new('RGB',(1220,1520),'#172832')
files=['photo.jpg','a0.jpg','a1.jpg','a2.jpg','plan.png','shape.png','ins.png','part17.jpg']+['cache/'+a+'.png' for a in 'neutral 3 14 mass massF massT massS massside structure structureside solid wire cut clear naked inside holes proxy proxyS proxyT align alignT alignF alignS reverse'.split()]
for i,f in enumerate(files):
 a=Image.open('../'+f);a.load();a.thumbnail((300,178));x=i%4*305;y=i//4*190;im.paste(a,(x,y));ImageDraw.Draw(im).text((x,y+175),f)
im.save("base.png")
