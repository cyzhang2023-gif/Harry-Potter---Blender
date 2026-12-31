from PIL import Image,ImageDraw
from math import *
im=Image.new('RGB',(1000,580),'#f6f4ee');d=ImageDraw.Draw(im)
def poly(pts,c,name=''):
 d.polygon(pts,c,'#2e4054')
 if name:d.text(pts[0],name,fill='#1a2832')
def urban(x,y):return 290+1.12*x,540-1.12*y
def tower(x,y,w,h,l):
 poly([urban(x+.66*u-.751*v,y+.751*u+.66*v) for u,v in [(0,0),(w,0),(w,h),(0,h)]],'#c58460',l)
for i in [-1,0,1]:tower(-31.2+27*i,212+32*i,19,26,'B'+str(i+2))
tower(-31.2-27-.751*26,212-32+.66*26,103,14,'Rear')
for a,b,w,h in [(-14,352,73,72),(46,395,38,44),(96,361,47,39),(119,428,48,40),(22,303,19,19)]:tower(a,b,w,h,'High')
for j in [-1,1]:d.line([urban(0,0),urban(j*137,457)],'#ae5028',2)
d.text((15,12),'PLAN   A   /   +Y    Camera at (0,0)    m    |    estimated','#283040')
d.text((15,558),'Hotel corners   (-58,180)  (-31,212)  (-4,244)    |    step 42 m','#283040')
for i in range(0,450,50):d.text(urban(-180,i),str(i),'#737477')
def pix(x,y):return 740+x*12,520-(y-21)*12
def rect(a,b,x,y,c):
 poly([pix(a,b),pix(x,b),pix(x,y),pix(a,y)],c)
rect(-19,22,19,32,'#a4abb3');rect(-19,32,19,60,'#e7dbc6');rect(-19,40,19,60,'#8db59f')
for i in range(9):rect(1,37+.32*i,6.5,37+.32*(i+1),'#c7b5a7')
for x,y in [(-3,33),(4.88,33.8),(6.9,33),(8.2,46),(11,48),(-10.9,44),(-7,56)]:
 a,b=pix(x,y);d.ellipse((a-4,b-4,a+4,b+4),'#17394e')
rect(-5.2,27.7,-.8,29.5,'#374558')
for y in [22,32,37,40,52,60]:d.text(pix(-20,y),str(y),'#283040')
d.text((520,12),'PLAN   B   /   street and steps    |    m    |    estimated','#283040')
d.text((525,551),'Curb Y=32      steps Y=37-40      terrace Y>=40      fixed camera','#283040')
im.resize((750,435)).save('plan.png')
