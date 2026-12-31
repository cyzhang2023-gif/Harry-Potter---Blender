from PIL import Image,ImageDraw
a=Image.new('RGB',(1200,798),'white');d=ImageDraw.Draw(a)
for x1,x2,y,c in [(0,234,0,190),(258,714,0,175),(720,858,241,195),(836,985,0,180),(1004,1200,0,200),(1100,1200,56,124)]:
 d.rectangle((x1,y,x2,684),(c,c,c))
for x,y,w in [(43,136,120),(304,239,135),(536,299,105)]:
 d.polygon([(x-w,y+29),(x,y),(x+w,y+30),(x+w,603),(x-w,603)],'#5b5b5b')
 for i in range(5):d.rectangle((x-17-i*w*.18,y+14+i*4,x-7-i*w*.18,y+38+i*4),'#ddd')
d.rectangle((0,680,1200,798),'#878787')
for x,y in [(408,190),(895,212)]:
 d.line((x,780,x,y),fill='black',width=10)
 for j in (-1,1):d.line((x,y,x+j*96,y-44),fill='black',width=6)
for x,y,b in [(92,75,-220),(294,72,74),(943,382,943),(1058,417,1058)]:
 d.line((b,689,x,y),fill='#222',width=18)
 for i in [-1,1]:
  for dy in [-60,-30,0,34,70]:d.line((x,y,x+i*(100-abs(dy)*.53),y+dy),fill='#252525',width=16)
for i,(x,y) in enumerate([(304,239),(536,299),(408,190),(895,212),(516,573),(1018,748)]):
 d.ellipse((x-8,y-8,x+8,y+8),fill='#e0511b');d.text((x+10,y-14),str(i+1),fill='red')
a.thumbnail((650,450));a.save('diagram.png')
