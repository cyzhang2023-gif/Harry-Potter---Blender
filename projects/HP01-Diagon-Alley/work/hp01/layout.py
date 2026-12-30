from PIL import Image, ImageDraw
im=Image.new('RGB',(930,620),'#eee9df');d=ImageDraw.Draw(im)
def pt(x,y):return (272+x*14,167-y*14)
def polygon(points,c):d.polygon([pt(*p) for p in points],fill=c,outline='#323532')
polygon([(-3.65,0),(3.65,0),(16,9),(-16,9)],'#c6b18b')
d.pieslice([pt(-3.22,3.22),pt(3.22,-3.22)],0,180,fill='#d09e69')
for x,y in [(-2.75,-.48),(-1.42,-2.3),(1.42,-2.3),(2.75,-.48)]:
 u,v=pt(x,y);d.ellipse((u-5,v-5,u+5,v+5),'#4b4d4d')
for s in [-1,1]:
 for i in range(6):
  a=-5-i*4;b=a-4;x=s*(4.2 if i else 4.7)
  polygon([(x,a),(s*10,a),(s*10,b),(x,b)],['#648279','#8ca69d'][i%2])
 for y in [0,5,10]:
  polygon([(s*6,y-5),(s*16,y-5),(s*16,y),(s*(6+y*1.3+4),y)],'#8b9286') if y==0 else None
for a,y in [('H',-25),('M',-14)]:
 d.line([pt(0,y),pt(0,0)],'#bc4e1b',2);d.text(pt(.3,y),a,'black')
for i,t in enumerate(['HP01   /  metres   +Y up   14px/m','Bank front 7.30   radius 3.22','Pier offsets +-1.42 and +-2.75','Lane 8.4   bays 4.0   shopfronts project ~0.7','H street view Y -25    M approx. -14','Side street setback at building corners','Fixed views. No crossing. Distances estimated.']):d.text((540,182+27*i),t,'#192a32')
im.resize((620,413)).save('audit/plan.png')
p=Image.new('RGB',(720,320),'#eee9df');d=ImageDraw.Draw(p)
for x,y,w,c in [(-9,10,4.8,'#648279'),(4.2,11,4.8,'#8ca69d'),(-3.65,14,7.3,'#d5c3a5')]:
 d.rectangle((230+x*19,285-y*18,230+(x+w)*19,285),c)
for z in [0,.75,5.38,6.08,7.59,12.35,14]:
 d.line((155,285-z*18,470,285-z*18),'#453d32');d.text((480,278-z*18),str(z)+' m','#292522')
d.text((30,10),'END ELEVATION   /   street wings at front. Levels estimated.','#141520')
p.save('audit/section.png')
