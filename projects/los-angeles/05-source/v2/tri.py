from PIL import Image,ImageDraw,ImageFont
import sys
tag=sys.argv[1];size=(500,333);out=Image.new('RGB',(1500,382),'#182128');draw=ImageDraw.Draw(out);ft=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',17)
for i,p in enumerate(['../master.png','../../../outputs/LosAngeles.png',tag+'.png']):
 a=Image.open(p);out.paste(a.resize(size,1),(i*500,0));draw.text((i*500+16,346),['Levi Clancy  /  CC BY-SA 4.0   •   resized','LA 01   /   baseline','LA 02   /   '+tag][i],font=ft,fill='white')
out.save(tag+'-compare.png')
