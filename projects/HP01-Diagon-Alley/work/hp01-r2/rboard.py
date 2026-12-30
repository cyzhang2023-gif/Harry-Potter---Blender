from PIL import Image,ImageDraw,ImageOps
b=Image.new('RGB',(1000,390),'#17222a')
for j,(f,w,h) in enumerate([('refs/d2.src',498,207),('cache/finalH.png',498,332)]):
 im=ImageOps.grayscale(Image.open(f).resize((w,h))).convert('RGB')
 d=ImageDraw.Draw(im)
 for x,y in ([(130,173),(208,172),(320,195),(410,164)] if not j else [(116,211),(177,200),(346,202),(395,232)]):
  d.polygon([(x-12,h),(x-8,y+11),(x-16,y+8),(x,y-3),(x+15,y+8),(x+8,y+11),(x+14,h)],'#423837')
 d.line((w*.5,h,w*.48,h*.486),'#efc680',2)
 b.paste(im,(j*500,39));ImageDraw.Draw(b).text((j*500+13,12),['M  /  F1  /  29.09 mm','H  /  F1  /  23 mm'][j],'white')
b.save('audit/story.jpg')
