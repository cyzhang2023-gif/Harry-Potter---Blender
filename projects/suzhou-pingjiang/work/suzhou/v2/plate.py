from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import sys,numpy as np
for name in sys.argv[1:]:
 R=eval(next(a for a in open('build.py') if a.startswith("ROIs=")).split('=',1)[1]);x,y,w,h=R[name]
 src=Image.open('../p3.jpg').convert('RGB');a=Image.open('../../../outputs/Suzhou.png').convert('RGB');b=Image.open('cache/'+name+'.png').convert('RGB')
 assert b.size==(w,h),b.size
 p=Image.new('RGB',(w*3+16,h+94),'#0b1c22');d=ImageDraw.Draw(p)
 for j,(im,t) in enumerate([(src.crop((x,y,x+w,y+h)),'01   /   PHOTO'),(a.crop((x,y,x+w,y+h)),'02   /   V1'),(b,'03   /   V2     '+name.upper())]):
  x0=(w+8)*j;p.paste(im,(x0,50));d.text((x0+12,12),t,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',21),fill='#bae3cf')
  print(name,j,np.asarray(im).mean((0,1)).round(1))
 d.text((14,h+61),'F1    •    100%    |    Photo crop    /    Kevin A. McGill    /    Wikimedia Commons    /    CC BY-SA 2.0    /    creativecommons.org/licenses/by-sa/2.0/',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',15),fill='#cedeeb')
 p.save(name+'.png')
