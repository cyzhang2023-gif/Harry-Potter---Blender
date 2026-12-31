from PIL import Image,ImageDraw,ImageFont
import sys
img=Image.open('p25.jpg').convert('RGB').resize((2400,1596),Image.Resampling.LANCZOS)
panels=[((336,44),'palmwindow'),((1490,1045),'contact2'),((750,1220),'auto')]
for (x,y),name in panels:
 im=Image.open('test/'+name+'.png');w,h=im.size
 board=Image.new('RGB',(w*2+8,h),'#101a20');board.paste(img.crop((x,y,x+w,y+h)));board.paste(im,(w+8,0));board.save('test/'+name+'-cmp.png')
