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
  a=-5-i*4;b=a-4;x=s*([6.86,5.49,4.24,4.12,4.31,4.19][i] if s==1 else [4.45,4.17,4.24,4.12,4.31,4.19][i])
  polygon([(x,a),(s*10,a),(s*10,b),(x,b)],['#648279','#8ca69d'][i%2])
 for y in []:
  polygon([(s*6,y-5),(s*16,y-5),(s*16,y),(s*(6+y*1.3+4),y)],'#8b9286') if y==0 else None
polygon([(8.24,3.89),(9.34,5.1),(14.5,2.4),(13.8,1)],"#c98433")
polygon([(12,-5),(18,-5),(18,3),(12,3)],"#647b88")
polygon([(-1,0),(1,0),(1,3),(-1,3)],"#f7de65")
for x,y in [(-1.5,-11),(2,-12),(-.45,-10.4),(1,-8),(1,-6),(1.65,-14),(-2,-6),(-2,-18),(2,-19)]:
 u,v=pt(x,y);d.ellipse((u-5,v-5,u+5,v+5),"#653946")
for a,y in [('H',-25),("M",-16.23)]:
 d.line([pt(0,y),pt(0,0)],'#bc4e1b',2);d.text(pt(.3,y),a,'black')
for i,t in enumerate(['HP01-R2 /  metres   +Y up   14px/m','Bank front 7.30   radius 3.22','Pier offsets +-1.42 and +-2.75','Lane 8.4   bays 4.0   shopfronts project ~0.7','H street view Y -25    M -16.23','Side street setback at building corners','Fixed views. No crossing. Distances estimated.']):d.text((540,182+27*i),t,'#192a32')
im.resize((620,413)).save('audit/plan.png')
p=Image.new('RGB',(720,320),'#eee9df');d=ImageDraw.Draw(p)
for x,y,w,c in [(-9,10,4.8,'#648279'),(4.2,11,4.8,'#8ca69d'),(-3.65,14,7.3,'#d5c3a5')]:
 d.rectangle((230+x*19,285-y*18,230+(x+w)*19,285),c)
for z in [0,.75,5.38,6.08,7.59,12.35,14]:
 d.line((155,285-z*18,470,285-z*18),'#453d32');d.text((480,278-z*18),str(z)+' m','#292522')
d.text((30,10),'END ELEVATION   /   street wings at front. Levels estimated.','#141520')
p.save('audit/section.png')
v=Image.new('RGB',(880,330),'#eee9df');g=ImageDraw.Draw(v)
for a,b,z,h,colr in [(-29,-5,4.49,10,'#a4bcae'),(-3.22,0,6.08,7.59,'#c49b76'),(0,3.4,5.38,14,'#c3ac7e'),(3.4,5.25,6.3,7.87,'#bd782a')]:
 g.rectangle((614+19*a,286-18*h,614+19*b,286-18*z),colr)
for i in range(5):g.rectangle((614-83+i*5,286-(i+1)*2.7,673,286),'#514945')
for a,z,tt in [(-25,1.56,'H'),(-16.23,1.697,'M'),(-11,2.35,'hat')]:
 x=614+19*a;g.line((x,286,x,286-z*18),'black',3);g.text((x-5,247-z*18),tt,'black')
g.line((18,286,845,286),'black');g.text((27,301),'Street 0 m > step 5 x 0.15 > hall 0.75 | lintel 3.93 | clear 3.18 | arcade at x=8.5, underside 6.3 m','black')
v.save('audit/cut.png')
