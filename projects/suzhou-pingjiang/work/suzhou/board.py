from PIL import Image,ImageDraw,ImageFont
a=Image.open('p3.jpg').convert('RGB')
b=Image.open('../../outputs/Suzhou.png').convert('RGB')
w,h=a.size;pad=70;gap=44
p=Image.new('RGB',(2*pad+gap+2*w,2296),'#0f2327')
d=ImageDraw.Draw(p);ink='#faf4dc';sage='#98cabc';gray='#bed2cf';amber='#ebad70'
def tx(x,y,value,size,fill=ink,eng=False):
 font=ImageFont.truetype('/System/Library/Fonts/'+('Supplemental/Arial Bold.ttf' if eng else 'STHeiti Medium.ttc'),size)
 d.text((x,y),value,font=font,fill=fill)
x=pad+w+gap
tx(pad,42,'苏州   /   平江路水巷',74)
tx(x,59,'PINGJIANG     •     SUZHOU       /       SZ–PJ01',46,sage,True)
d.line((pad,160,p.width-pad,160),fill='#577975',width=3)
for i,(px,title,im) in enumerate([(pad,'01    实景照片    /    Kevin A. McGill',a),(x,'02    三维重建    /    Blender Cycles',b)]):
 tx(px,188,title,43,sage if not i else amber)
 tx(px+1460,191,'1913 × 1380   /   70 mm',34,gray,True)
 p.paste(im,(px,259))
 for j,(left,top,n) in enumerate([(270,755,'拱券与桥腹'),(842,546,'木格窗与挂绿'),(316,981,'水面与倒影')]):
  offset=px+648*j
  tx(offset,1684,n,36,gray)
  p.paste(im.crop((left,top,left+617,top+329)),(offset,1746))
d.line((pad,2124,p.width-pad,2124),fill='#577975',width=2)
tx(pad,2153,'A stone arch bridge in Pingjiang Road, Suzhou    /    Kevin A. McGill    /    Wikimedia Commons    /    CC BY-SA 2.0     •     Left: full photograph and three crops',34,gray,True)
tx(pad,2210,'commons.wikimedia.org/wiki/File:A_stone_arch_bridge_in_Pingjiang_Road,_Suzhou.jpg      •      creativecommons.org/licenses/by-sa/2.0/',32,sage,True)
p.save('../../outputs/Suzhou-comparison.png')
p.resize((1250,716)).save('audit/board.jpg',quality=94)
