from PIL import Image,ImageDraw,ImageFont
import sys
a,b=sys.argv[1:3]
ims=[Image.open('refs/d2.src'),Image.open('cache/'+a+'M.png'),Image.open('cache/'+b+'M.png')]
p=Image.new('RGB',(1480,480),'#182026');d=ImageDraw.Draw(p)
for i,im in enumerate(ims):
 x=12+490*i;d.text((x,9),['FILM     /     2001      Warner Bros.','PREVIOUS    /    '+a.upper(),'CURRENT    /    '+b.upper()][i],font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',15),fill='#f3dfbb')
 p.paste(im.resize((478,199),Image.Resampling.LANCZOS),(x,39));f=im.width/1917
 p.paste(im.crop(tuple(round(z*f) for z in (674,162,1152,377))).resize((478,215)),(x,250))
p.save('audit/'+b+'.jpg',quality=95)
