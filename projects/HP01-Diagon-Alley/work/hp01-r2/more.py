def block(k,m,p,a,b,d,e,z,h):
 if min(b-a,e-d,h-z)<.00001:return
 geo(k,m,[p(u,v,w) for w in (z,h) for u,v in [(a,d),(b,d),(b,e),(a,e)]],bf)
def wall(sign,i,y,a,e):
 def p(u,v,z):
  if sign<0 and i==0:
   return (-a-v+.21*u+.066*max(0,z-3.4),y+u,z*1.234)
  return (sign*(a+v-max(z-3.3,0)*(.02+.023*((i+sign)%4))+.04*u*sin(i*9+sign)),y-sign*u,z)
 return p
Id=lambda x,y,z:(x,y,z)
for sign,i,y,a,e in shops:
 k=3 if sign<0 else 4;p=wall(sign,i,y,a,e)
 block(k,'Trim',p,-2,2,-.51,.2,3.53,3.76)
 block(k,'Fascia',p,-1.99,1.99,-.42,.0,3.02,3.55)
 block(k,'Roof',p,-2.02,2.02,-.38,5.12,e,e+.18)
 block(k,'Trim',p,-2,2,-.26,.15,e-.29,e)
 if stage<31:
  block(k,'Bay',p,-1.54,1.04,-.64,.14,.12,2.96)
for j,(z,h,rr) in enumerate([(.75,5.33,.345),(7.591,5.01,.305)]):
 for x,y in [(-2.73,-.56),(-1.42,-2.30),(1.42,-2.30),(2.73,-.56)]:
  for t,ht,rad in [(0,.39,.51),(.39,.15,.44),(h-.37,.17,.405),(h-.2,.13,.53)]:
   pole(2,'Stone',x,y,z+t,z+t+ht,rad,36)
  box(2,'Edge',x,y,z+h-.057,.97,.94,.115,.28 if x>0 else -.28)
for z,w,th in [(7.47,3.345,.052),(7.56,3.35,.064),(6.36,3.15,.134),(6.13,3.12,.11),(13.65,3.4,.15)]:
 disk(2,'Edge',w,z,th)
for i in range(32):
 t=-1.52+i*3.04/31
 pole(2,'Rail',2.68*sin(t),-2.68*cos(t),7.59,8.55,.032,8)
 if i:rod(2,'Rail',q,(2.68*sin(t),-2.68*cos(t),8.55),.053)
 q=(2.68*sin(t),-2.68*cos(t),8.55)
for i in range(4):
 pole(2,'Stone',0,0,13.6+i*.17,13.77+i*.17,3.18-.16*i,60)

windows=[]
def face(k,p,mat,L,R,z1,z2,holes,wide=.24):
 x=L
 for a,b,c,d in sorted(holes):
  assert a>=x-.00001 and c>=z1 and d<=z2
  for l,r0,low,high in [(x,a,z1,z2),(a,b,z1,c),(a,b,d,z2)]:
   block(k,mat,p,l,r0,0,wide,low,high)
  if not (k==2 and p==Id and c<1):block(k,'Glass',p,a,b,.145,.169,c,d)
  windows.append((k,p,a,b,c,d))
  x=b
 block(k,mat,p,x,R,0,wide,z1,z2)
def wing(sign):
 if sign==1:
  return lambda u,v,z:(3.67+.604*u-.797*v-.292*max(0,u-14.8),.797*u+.604*v+.139*max(0,u-14.8),z)
 return lambda u,v,z:(sign*3.67+.799*u-sign*.601*v,.601*sign*u+.799*v,z)
if stage>=29 and stage<31:
 for sign in (-1,1):
  p=wing(sign)
  for j in range(5):
   a,b=sorted([3.8*j*sign,3.8*(j+1)*sign])
   block(2,'Portland',p,a,b,0,1.2,0,13.7)
if stage>=30:exec(open("east.py").read())
if stage>=31:
 face(2,Id,'Portland',-3.67,3.67,0,7.59,[(-1.16,1.16,.75,5.38)])
 face(2,Id,'Portland',-3.67,3.67,7.59,13.71,[(-1.04,1.04,7.74,11.78)])
 for z in [.75,7.59,13.72]:box(2,'Edge',0,1.73,z-.095,7.34,3.49,.19)
 for sign in (-1,1):
  p=wing(sign);a,b=sorted([0,sign*19])
  for level,(lo,hi) in enumerate([(0,5.41),(5.41,9.71),(9.71,13.72)]):
   face(2,p,'Portland',a,b,lo,hi,[(a+1.58+3.8*i-.71,a+1.58+3.8*i+.71,lo+1.03,hi-.62) for i in range(5)])
   for u,w in ([(0,14.8),(14.8,b)] if sign>0 else [(a,b)]):block(2,'Edge',p,u,w,-.19,3.4,hi-.24,hi)
  block(2,'Lining',p,a,b,3.15,3.56,-.1,13.7)
 for sign,i,y,a,e in shops:
  k=3 if sign<0 else 4;p=wall(sign,i,y,a,e)
  mat=['Brick','Ochre','Stucco','Plum'][(i+(sign>0))%4]
  face(k,p,'Panel',-1.994,1.994,.10,3.71,[(-1.83,-.75,.14,2.85),(-.54,1.77,.54,2.88)])
  for u in [-1.994,1.817]:block(k,mat,p,u,u+.177,.235,5.04,.1,e)
  block(k,'Lining',p,-1.99,1.99,4.94,5.14,.08,e)
  for j in (0,1):
   lo=3.71+j*(e-3.71)/2;hi=lo+(e-3.71)/2
   face(k,p,mat,-1.994,1.994,lo,hi,[(-1.63,-.43,lo+.54,hi-.47),(.41,1.61,lo+.54,hi-.47)])
   block(k,'Trim',p,-1.995,1.995,-.06,5,lo-.19,lo)
  block(k,'Lining',p,-1.99,1.99,.23,5,.02,.12)
if 'inspect' in args:
 for key in list(bank):
  if key[0]!=2 or key[1] not in ['Glass','Portland','Edge','Bronze'] or (key[1]=='Glass' and ('clear' in args or 'inside' in args)):del bank[key]

if stage>=32 and not fine:
 for sign,i,y,a,e in shops:
  p=wall(sign,i,y,a,e)
  if not (sign==-1 and i==3 and stage>=44):block(9,'Proxy',p,-.54,1.77,-.71,0,.108,2.97)
  if i<2:continue
  box(9,'Proxy',sign*(a-.96),y+.51,4.09+i%2*.69,1.34,.131,.77)
  box(9,'Proxy',sign*(a-.94),y-.1,1,.58,.59,1.79)
 box(9,'Proxy',3.77-.145*5.4,-.76,5.4,.44,.44,.52)

def arcblock(k,m,p,x,y,r1,r2,za,zb,angle=1.25,n=30):
 vs=[];fs=[]
 for j in range(n+1):
  t=angle*(2*j/n-1)
  for rr,zz in [(r1,za),(r2,za),(r2,zb),(r1,zb)]:
   vs.append(p(x+rr*sin(t),y-rr*cos(t),zz))
  if j:
   for i in range(4):
    a=(j-1)*4+i;b=(j-1)*4+(i+1)%4;fs.append((a,b,b+4,a+4))
 fs.extend([(3,2,1,0),(4*n,4*n+1,4*n+2,4*n+3)])
 geo(k,m,vs,[tuple(reversed(t)) for t in fs])
def bay(k,p,m):
 x=.604;y=.55;rad=1.31;A=1.14
 for r0,r1,z,h,mat in [(.54,1.31,.107,.57,m),(1.274,1.298,.57,2.865,'Bottle'),(.56,1.32,2.865,3.02,m)]:
  arcblock(k,mat,p,x,y,r0,r1,z,h,A,36)
 for side in [-1,1]:
  u=x+side*1.18;block(k,m,p,u-.052,u+.052,-.064,.04,.11,3.01)
 if stage<45:return
 if os.path.exists('bay.py'):exec(open('bay.py').read(),globals(),locals())
def doBays():
 for sign,i,y,a,e in shops:
  if (fine and ('pair' not in args or (sign==-1 and i in [2,3]))) or (sign==-1 and i==3):
   k=3 if sign==-1 else 4;p=wall(sign,i,y,a,e);m=['Jade','Wine','Navy','Chestnut','Sage','Indigo'][(i+(sign>0)*3)%6]
   if i!=0 or sign==1:bay(k,p,m)
if stage>=44:
 doBays()
 for z,ra in [(6.079,3.11),(6.258,3.18),(7.22,3.115),(7.36,3.314),(13.47,3.32)]:
  disk(2,'Edge',ra,z,.064,96)

if stage>=45:
 for j,(z,h,rr) in enumerate([(.75,5.33,.345),(7.591,5.01,.305)]):
  for x,y in [(-2.73,-.56),(-1.42,-2.30),(1.42,-2.30),(2.73,-.56)]:
   for t,ht,rad,ra in [(.1,.06,.54,.54),(.54,.11,.44,.362),(.65,.055,.387,.37),(h-.64,.065,.34,.34),(h-.57,.21,.306,.40),(h-.4,.05,.44,.44),(h-.23,.12,.41,.55),(h-.18,.06,.558,.558)]:
    pole(2,'Edge',x,y,z+t,z+t+ht,rad,48,ra)
 for x in (-1,1):
  for i in range(4):
   w=.105*i;box(2,'Stone',x*(1.22+w),-.047*i,3.09,.117,.14+.047*i,4.82+w)
   box(2,'Stone',0,-.047*i,5.41+w,2.45+w*2,.14+.047*i,.115)
  box(2,'Portland',x*3.53,-.046,6.96,.443,.56,13.69)
 print('Joinery',2*1.31*sin(1.14),.55-1.31*cos(1.14),'pane radial',1.274,1.298,'mullions',1.296,'base',.11,'course',.57,'head',2.865)
if stage>=46:exec(open('ornament.py').read())
if stage>=32:exec(open('people.py').read())
print('Used',sorted({k[1] for k in bank}))
