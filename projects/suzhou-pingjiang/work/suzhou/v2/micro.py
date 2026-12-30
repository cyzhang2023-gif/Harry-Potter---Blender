from PIL import Image,ImageFont,ImageDraw
a=Image.open('../p3.jpg');b=Image.open('../../../outputs/Suzhou.png')
Q=eval(next(t for t in open('build.py') if t.startswith('Q=')).split('=',1)[1])
p=Image.new('RGB',(553,963),'#122228');d=ImageDraw.Draw(p)
for j,(x,y) in enumerate(Q):
 for i,u in enumerate((a.crop((x,y,x+177,y+177)),b.crop((x,y,x+177,y+177)),Image.open('cache/q%d.png'%j))):
  assert u.size==(177,177)
  p.paste(u,(5+i*183,39+181*j))
for i,title in enumerate(['01   PHOTO','02   V1','03   V2']):
 d.text((i*183+7,9),title,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',16))
d.text((5,944),'F1    /    Photo crops     Kevin A. McGill  ·  Wikimedia Commons   ·   CC BY-SA 2.0')
p.save('micro.png')
