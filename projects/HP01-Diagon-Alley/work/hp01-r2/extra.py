# stone courses and lintels
for sg in [-1,1]:
 p=wing(sg)
 for i in range(5):
  u=(0 if sg>0 else -19)+i*3.8
  for a0 in (.21,2.449):
   for j in range(28):
    h=.468*j+.103
    block(2,'Edge' if j%7==0 else 'Portland',p,u+a0,u+a0+(.501 if a0<1 else .912),-.024-U(0,.021),.03,h,h+.456)
  for z in (4.84,9.15,13.18):
   block(2,'Stone',p,u+1.429,u+1.71,-.226,.035,z-.247,z+.094)
   for j in range(6):block(2,'Stone',p,u+.72+j*.31,u+.853+j*.31,-.155,.041,z+.13,z+.23)
  for h in (5.493,9.803):
   block(2,'Stone',p,u+.055,u+3.759,-.192,.03,h,h+.142)
for i in range(6):
 x=11.169+.79*i
 for j in range(5):box(11,'Iron',x,12.617,8.915+j*.217,.655,.056,.029)
 for sg in (-1,1):box(11,'Iron',x+.115*sg,12.62,9.387,.021,.076,1.363)
for j in range(2):
 block(11,'Stone',gallery,10.541,16.32,-.107,.05,8.08+j*.338,8.126+j*.338)
box(11,'Brick',15.77,20.5,5.69,7.42,3.42,11.38)
for i in range(5):
 x=12.904+i*1.356
 for j in range(3):
  z=1.72+j*3.443
  box(11,'Casement',x,18.74,z,.874,.153,2.17)
  for sg in (-1,1):box(11,'Trim',x+.493*sg,18.67,z,.117,.19,2.352)
  for a in [-1,-.5,0,.5,1]:box(11,'Trim',x,18.65,z+a,.9,.11,.04)
# Magical menagerie
p=wall(*shops[0])
block(3,'Wine',p,-2,2,-.444,-.151,.189,.67)
for z in [.31,.66,1.488,2.331,2.953]:
 block(3,'Timber',p,-1.992,1.999,-.395,-.112,z,z+.044)
for u in [-1.796,-.547,.531,1.473]:
 for z in [.695,1.554,2.383]:
  x,y,z=p(u,-.067,z)
  pole(7,'Gold',x,y,z,z+.053,.183,28)
  for i in range(13):
   t=tau*i/13
   wire(7,'Pewter',[(x+cos(t)*rr,y+sin(t)*rr,z+zz) for zz,rr in [(0,.156),(.238,.154),(.348,.104),(.398,.014)]],.006,5)
  pole(7,'Gold',x,y,z+.388,z+.449,.032,9)
# Two striped awnings and returned scallops
for ix in [2,7,10]:
 sg,ii,yy,aa,ee=shops[ix];p=wall(*shops[ix])
 for j in range(21):
  u=-1.93+.184*j;m=('Wine' if ix==2 else 'Moss') if j%2==0 else 'Canvas'
  def shadepos(x,b,z):return p(x,b,z+.317*b)
  block(6,m,shadepos,u,u+.184,-1.369,-.195,2.999,3.031)
  block(6,m,p,u,u+.184,-1.40,-1.361,2.433,2.623)
  a0,b0,z=p(u+.092,-1.38,2.436);rod(6,m,(a0-.019,b0,z),(a0+.019,b0,z),.091,14)
 for t in [-1,1]:rod(6,'Iron',p(t*1.871,-.11,2.275),p(t*1.871,-1.368,2.59),.028)
# Barrels, old posters and wicker parcels
for ix in [1,2,8,9]:
 sg,i0,y0,aa,ee=shops[ix];x=sg*(aa-1.197);y=y0-.815*sg
 if ix==8:continue
 for j in range(14):
  a=j*tau/14
  arcblock(7,'Oak' if j%4 else 'Timber',lambda u,v,z:(x+u*cos(a)-v*sin(a),y+u*sin(a)+v*cos(a),z),0,0,.237,.283,.122,.918,.217,3)
 for z in [.158,.324,.755,.875]:pole(7,'Iron',x,y,z,z+.039,.289,32)
 pole(7,'Wood',x,y,.891,.925,.274,28)
 for j in range(7):
  u=.17*cos(j*tau/7);t=.17*sin(j*tau/7)
  pole(7,'Papyrus',x+u,y+t,.925,1.192+.086*sin(j*4),.063,12)
  pole(7,'Wine',x+u,y+t,1.009,1.042,.065,12)
for j in range(8):
 x=-.918+j*.26
 box(2,'Gold',x,2.96,3.21,.038,.132,2.395)
box(2,'Inner',0,2.973,3.08,1.846,.05,1.84)
print('MATERIALS',sorted({k[1] for k in bank}))
