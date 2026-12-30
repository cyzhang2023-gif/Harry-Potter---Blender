from PIL import Image, ImageDraw,ImageFont
import sys
def show(prev,cur):
 w=1913; h=1380
 img=Image.new('RGB',(3*w,h+178),'#142027'); d=ImageDraw.Draw(img)
 font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',52)
 for i,(q,t) in enumerate([('p3.jpg','01    PINGJIANG     /     Reference'),('cache/'+prev+'.png','02    Previous     /     '+prev),('cache/'+cur+'.png','03    Revision     /     '+cur)]):
  a=Image.open(q);img.paste(a.resize((w,h)),(i*w,96));d.text((i*w+40,19),t,font=font)
  if i!=1:a.crop((392,540,1170,931)).save('audit/'+cur+str(i)+'.png')
 d.text((40,h+108),'Reference  /  Kevin A. McGill    •    Wikimedia Commons    •    CC BY-SA 2.0    •    creativecommons.org/licenses/by-sa/2.0/     |     3D     SZ-PJ01',font=font)
 img.save('audit/'+cur+'.jpg',quality=95);img.resize((1512,410)).save('audit/s.jpg',quality=92)
show(*sys.argv[1:])
