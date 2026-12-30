# gallery supported on east bank return
def gallery(u,v,z):return (u,12.72+v,z+.096*(u-11.31))
block(5,'Stone',gallery,10.48,16.43,0,1.96,8.042,8.532)
block(5,'Roof',gallery,10.42,16.32,-.127,2.03,10.176,10.449)
if stage==30:block(9,'Proxy',gallery,10.53,16.1,0,1.85,8.5,10.18)
for z in (5.2,9.36,13.42):
 p=wing(1)
 for a,b in [(0,14.8),(14.8,19)]:
  block(2,'Stone',p,a,b,-.238,.062,z,z+.111)
if stage==30:
 p=wall(*shops[0]);block(3,'Trim',p,-2,2,-.7,0,3.38,3.792)

if stage>=31:
 face(5,gallery,'Stone',10.51,16.48,8.52,10.18,[(10.84+i*.79,11.509+i*.79,8.66,10.07) for i in range(6)],.208)
 block(5,'Lining',gallery,10.51,16.15,1.69,1.92,8.51,10.23)
 # bank transom and vestibule
 box(2,'Bronze',0,.104,3.887,2.35,.224,.172)
 box(2,'Glass',0,.17,4.638,2.34,.047,1.41)
 box(2,'Bronze',-.58,.068,2.309,1.159,.166,3.128)
 def leaf(u,v,z):return (1.16+cos(-1.248)*u-sin(-1.248)*v,.28+sin(-1.248)*u+cos(-1.248)*v,z)
 block(2,'Bronze',leaf,-1.148,0,-.09,.09,.75,3.81)
 for sg in [-1,1]:
  box(2,'Lining',sg*2.73,1.72,3.24,1.665,3.08,5.22)
  pole(2,'Column',sg*1.52,2.45,.748,5.46,.223,24)
 box(2,'Lining',0,3.135,3.32,7.32,.213,5.15)

if stage>=45:
 for p in [lambda u,v,z:(u,v+.065,z),leaf]:
  for z,z2 in [(.914,1.462),(1.588,2.894),(3.023,3.736)]:
   for a,m,dep in [(.083,'Inset',-.108),(.126,'Bronze',-.135),(.162,'Oak',-.152)]:
    block(2,m,p,-1.148+a,-a,dep,-.071,z+a-.081,z2-a+.081)
 for sg in (-1,1):
  p=wing(sg)
  for lo,hi in [(.1,5.28),(5.42,9.43),(9.74,13.51)]:
   block(2,'Stone',p,min(0,sg*.44),max(0,sg*.44),-.24,.093,lo,hi)
  for j in range(14):
   block(2,'Edge',p,min(0,sg*.51),max(0,sg*.51),-.291,.117,j*.374,.354+j*.374)
 for i in range(7):
  box(2,'Bronze',-1.015+i*.337,.046,4.627,.032,.165,1.423)
 for z in (3.94,4.12,5.057,5.286):box(2,'Bronze',0,.038,z,2.323,.177,.042)
 # coffer blocks and jambs
 for i in range(7):box(2,'Edge',0,-.115-i*.408,6.014,3.04,.094,.143)
 for z in (4.1,4.9):
  box(2,'Edge',0,2.934,z,3.82,.192,.106)
 p=wall(*shops[0])
 for z,q in [(3.709,.67),(3.628,.62),(3.555,.57),(3.418,.52),(3.026,.54)]:block(3,'Timber',p,-1.99,2.07,-q,-.168,z,z+.065)
 for j in range(11):
  u=-1.825+j*.362;block(3,'Chestnut',p,u-.034,u+.034,-.317,-.132,.382,3.023)

