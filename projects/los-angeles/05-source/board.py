import sys
from PIL import Image,ImageDraw,ImageFont
w=500;h=333
out=Image.new('RGB',(1500,h+47),'#141b22');d=ImageDraw.Draw(out)
font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
for i,a in enumerate(['master',*sys.argv[1:3]]):
 if a!='-':out.paste(Image.open('master.png' if i==0 else 'test/'+a+'.png').resize((w,h),1),(i*w,0))
 d.text((i*w+15,h+12),['Levi Clancy   /   CC BY-SA 4.0    •    resized','Previous   /   '+a,'F1   /   '+a][i],font=font)
out.save('test/'+sys.argv[2]+'-board.png')
