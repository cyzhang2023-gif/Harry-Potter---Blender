# streets
def wire(k,m,pts,r=.018,n=7):
 for a,b in zip(pts,pts[1:]):rod(k,m,a,b,r,n)
def lamp(k,x,y,z,w=1):
 for lo,hi,ra,rb,mt in [(-.53,-.31,.038,.084,'Iron'),(-.34,-.26,.084,.179,'Iron'),(-.27,-.24,.196,.196,'Gold'),(-.24,.23,.169,.251,'Fire'),(.23,.28,.285,.285,'Iron'),(.28,.45,.28,.062,'Iron'),(.45,.55,.047,.008,'Gold')]:
  pole(k,mt,x,y,z+lo*w,z+hi*w,ra*w,6,rb*w)
 for t in range(6):
  a=t*tau/6
  rod(k,'Iron',(x+w*.17*cos(a),y+w*.17*sin(a),z-w*.256),(x+w*.254*cos(a),y+w*.254*sin(a),z+w*.24),.021*w)
def spiral(k,pt,R=.2):
 wire(k,'Iron',[pt((R-.84*R*t/8)*cos(t),(R-.84*R*t/8)*sin(t)) for t in np.linspace(0,8,24)],.016)
for sg in [-1,1]:
 if sg>0:lamp(2,sg*3.77,-.76,5.4)
 if sg>0:rod(2,'Iron',(sg*3.50,-.18,4.8),(sg*3.77,-.76,4.9),.037)
 if sg>0:rod(2,'Iron',(sg*3.54,-.22,4.53),(sg*3.77,-.76,4.9),.023)
 for i in range(15):
  z=.14+i*.371
  block(2,'Stone',Id,sg*3.53-.25,sg*3.53+.25,-.355,.23,z,z+.35)
 p=wing(sg);a,b=sorted([0,sg*19])
 for z in (5.32,5.43,9.29,9.38,13.27,13.52,13.72):
  block(2,'Edge',p,a,b,-.24,.2,z,z+.063)
 for i in range(6):
  x=a+i*3.8-.285
  if x<a:continue
  block(2,'Stone',p,x-.203,x+.203,-.168,.122,0,13.61)
  for z in [5.2,9.08,13.08]:
   block(2,'Edge',p,x-.294,x+.294,-.26,.12,z,z+.15)
 for j in range(12):block(2,'Band',p,a,b,-.012,.03,.43*j,.43*j+.016)
for k,p,a,b,c,d in windows:
 if k!=2 and c<3:continue
 m='Stone' if k==2 else 'Trim';f='Bronze' if k==2 else 'Casement';n=3 if k==2 else 2
 for x in (a,b):
  block(k,m,p,x-.095,x+.095,-.082,.152,c-.07,d+.122)
  block(k,f,p,x-.049,x+.049,-.097,.155,c,d)
 for z in (c,d):
  block(k,m,p,a-.19,b+.19,-.16,.15,z-.079,z+.08)
  block(k,m,p,a-.124,b+.124,-.116,.15,z-.127,z+.127)
 for j in range(1,n): 
  x=a+(b-a)*j/n;block(k,f,p,x-.028,x+.028,.004,.153,c,d)
 for j in range(1,5):
  z=c+(d-c)*j/5;block(k,f,p,a,b,-.011,.153,z-.021,z+.021)
 if k==2:
  block(k,'Edge',p,a-.256,b+.256,-.211,.1,d+.143,d+.24)
  block(k,'Edge',p,a-.05,b+.05,-.09,.01,c-.36,c-.16)
 else:
  for j in (-1,1):
   x=(a+b)/2+.438*j
   block(k,'Drape',p,x-.14,x+.14,.17,.24,c,d)
# eastern gallery 
for sign in [1,-1]:
 x=sign*9.45
 for z,h,w,m in [(6.94,.36,2.61,'Stone'),(7.2,.17,2.88,'Edge'),(8.21,1.93,2.36,'Upper'),(9.23,.17,2.74,'Edge'),(9.4,.16,2.86,'Roof')]:
  box(5,m,x,-.92,z,w,8.35,h)
 for j in range(13):
  y=-5.04+j*.69
  box(5,'Casement',x-sign*1.18,y,8.21,.151,.081,1.94)
  for z in [7.6,8.19,8.84]:box(5,'Trim',x-sign*1.18,y,z,.1,1.2,.054)
 for y,sg in [(-4.83,1),(2.94,-1)]:
  rod(5,'Trim',(x-sign*.95,y,5.58),(x-sign*.95,y+sg*1.66,6.93),.118)
# stone setts
def stone(x,y,w,d,top,mat):
 a=w/2;b=d/2;h=U(.013,.027)
 coords=[(-a+h,-b),(a-h,-b),(a,-b+h),(a,b-h),(a-h,b),(-a+h,b),(-a,b-h),(-a,-b+h)]
 vs=[(x+u*(1-k/a),y+t*(1-k/b),z) for k,z in [(0,-.048),(0,top-.014),(.013,top)] for u,t in coords]
 geo(1,mat,vs,[tuple(range(7,-1,-1)),tuple(range(16,24))]+[(i+j,i+(j+1)%8,i+8+(j+1)%8,i+8+j) for i in (0,8) for j in range(8)])
for row in range(142):
 y=-26+.193*row;x=-2.75
 while x<2.7499:
  w=U(.25,.427)
  if x+w>2.54:w=2.75-x
  stone(x+w*.5,y,w-.011,U(.174,.186),U(-.003,.007)+.018*(1-abs(x/2.75)),'Setts'+str(pick([0,0,0,1,1,2,2,3])))
  x+=w
for sign in (-1,1):
 for j in range(30):
  box(1,'Kerb',sign*2.845,-5.4-j*.8,.044,.232,.787,.151)
  for l in range(2):stone(sign*(3.206+l*.55),-5.4-j*.8,.543,.786,.12,'Flag')
 for j in range(29):
  for a in range(14):stone(sign*(2.931+.35*j),-4.9+.365*a,.341,.356,U(-.004,.009),'Setts1')
print('Bays',[(i,y,round(y+7+4*i,7)) for sign,i,y,a,e in shops if sign==1])

for sign,i,y,a,e in shops:
 k=3 if sign<0 else 4;p=wall(sign,i,y,a,e)
 m=['Jade','Wine','Navy','Chestnut','Sage','Indigo'][(i+(sign>0)*3)%6]
 for side in (-1,1):
  u=side*1.876
  block(k,'Timber',p,u-.072,u+.072,-.127,.04,3.68,e)
  if side==1:
   rod(k,'Iron',p(u,-.163,3.88),p(u,-.163,e),.068)
   for h in [4,6,7.7,9.6]:block(k,'Iron',p,u-.079,u+.079,-.24,.08,h,h+.075)
  if (sign+i+side)%3:
   for j in range(4):
    block(k,'Timber',p,u-.113,u+.113,-.58+j*.073,-.05,3.49-j*.107,3.51-j*.107+.104)
 if i%2:
  for j in (0,1):
   z=3.8+j*(e-3.71)*.5
   block(k,'Timber',p,-2,2,-.111,.05,z,z+.143)
   rod(k,'Timber',p(-.379,-.061,z),p(.365,-.061,z+2.48),.061,4)
   for x in [-.347,.33]:block(k,'Timber',p,x-.055,x+.055,-.072,.075,z,z+(e-3.71)/2)
 for j in range(2+i%3):
  x,yc,z=p(-1.47+j*.38,.42,e+.098);h=U(.73,1.57)
  box(k,'Brick',x,yc,z+h/2,.457,.41,h)
  for f in [.0,-.15]:box(k,'Trim',x,yc,z+h+f,.54,.48,.092)
  pole(k,'Clay',x,yc,z+h,z+h+.41,.139,12,.1)
  pole(k,'Clay',x,yc,z+h+.358,z+h+.427,.137,12)
 # bracket and shop lamp
 u=-.65 if sign<0 else 1.86
 x,ly,z=p(u,-1.013,2.434 if i%2 else 2.62)
 lamp(6,x,ly,z,.845)
 rod(6,'Iron',p(u,0,z+.46),(x,ly,z+.46),.034)
 rod(6,'Iron',p(u,0,z+.72),(x,ly,z+.46),.022)
 spiral(6,lambda ox,oz:(x+sign*(.26+ox),ly,z+.308+oz),.157)
 if i<5 and not (i==2 and sign==1):
  z=([4.81,5.88,4.39,4.48,4.9] if sign==-1 else [5.99,4.67,5.62,4.02,5.1])[i]
  x,sy,_=p(.27 if sign<0 else -.38,-1.18,z)
  if sign<0 and i==0:x-=.71;z-=.31
  w=1.37 if i in [0,3] else 1.19;h=.89 if i%2==0 else .715
  mount=x+sign*(.74 if sign<0 and i==0 else 1.32);tip=x-sign*(w/2+.123);t=z+h/2+.337
  rod(6,'Iron',(mount,sy,t),(tip,sy,t),.035)
  rod(6,'Iron',(mount,sy,t-.31),(mount,sy,t+.67),.069)
  rod(6,'Iron',(mount,sy,t+.56),(x,sy,t),.026)
  for l in (-1,1):
   spiral(6,lambda ox,oz:(x+l*.52+ox,sy,t+.142+oz),.21)
   xx=x+l*w*.321
   rod(6,'Gold',(xx,sy,z+h/2-.04),(xx,sy,t),.019)
  if i==0 and sign<0:
   exec(open('cat.py').read())
  else:
   if i in [1,3] or sign==1 and i==0:
    for off,mat in [(0,'Gold'),(.04,m),(.076,'Gold'),(.09,m)]:
     geo(6,mat,[(x+(w/2-off)*cos(a*tau/48),sy+b,z+(h/2-off)*sin(a*tau/48)) for b in (-.048-off*.3,.04) for a in range(48)],[tuple(range(48)),tuple(range(95,47,-1))]+[(l,l+48,(l+1)%48+48,(l+1)%48) for l in range(48)])
   else:
    box(6,m,x,sy,z,w,.117,h)
    for l in [-1,1]:
     for f in [.032,.081]:
      box(6,'Gold',x+l*(w/2-f),sy-.061,z,.018,.029,h-2*f)
      box(6,'Gold',x,sy-.061,z+l*(h/2-f),w-2*f,.03,.019)
   name=(['MAGICAL','CAULDRONS','POTAGES','OLLIVANDERS','OWLS'] if sign<0 else ['HATS','APOTHECARY','WISEACRES','FLOURISH','TWILFITTS'])[i]
   sub=(['MENAGERIE','•  1402  •','FINE PEWTER','WANDS','E E Y L O P S'] if sign<0 else ['&  CAPS','ELIXIRS','INSTRUMENTS','& BLOTTS','ROBES'])[i]
   for st,sz,zz,ww in [(name,.147 if len(name)>7 else .188,.049,.802),(sub,.076,-.119,.557),('✦',.073,.21,.074)]:
    label(6,'Gold',st if st!='✦' else '*',lambda xx,yy,c:(x+xx,sy-.085+yy,z+c+zz),ww*w,sz,.023)
 # shelves, books, bottles
 for j in range(4):
  z=.615+.452*j
  arcblock(7,'Timber',p,.604,.55,.854,1.252,z-.048,z,1.095,24)
  for l in range(13):
   t=(l-6)*.156;X,Y,_=p(.604+1.127*sin(t),.55-1.127*cos(t),z)
   ht=U(.125,.347)
   if (sign>0 and i==3) or (j+i)%3==0:
    box(7,pick(['Papyrus','Navy','Chestnut','Jade','Wine']),X,Y,z+ht/2,.117,.15,ht,t-sign*pi/2)
    for f in [.036,ht-.026]:box(7,'Gold',X,Y,z+f,.121,.155,.011,t-sign*pi/2)
   else:
    ma=pick(['Jade','Rum','Wine','Amber','Ink']);ra=U(.036,.071)
    pole(7,ma,X,Y,z,z+.61*ht,ra,8)
    pole(7,ma,X,Y,z+.61*ht,z+.785*ht,ra,8,.023)
    pole(7,ma,X,Y,z+.78*ht,z+ht,.023,8)
    pole(7,'Papyrus',X,Y,z+.18*ht,z+.445*ht,ra+.002,8)
    pole(7,'Gold',X,Y,z+.932*ht,z+1.008*ht,.027,8)
 # street display
 if i<=4 and not (sign>0 and i==1):
  x=sign*(a-1.092);yy=y+.352*sign
  for j in range(1+(i%2 if sign==-1 else int(i==2))):
   h=.123+.471*j
   for b in (-1,1):
    for l in range(4):
     box(7,'Oak',x+b*.263,yy,h+.06+l*.114,.044,.686,.097)
     box(7,'Oak',x,yy+b*.325,h+.061+l*.114,.51,.049,.098)
    for f in [-1,1]:box(7,'Oak',x+.221*f,yy+.271*b,h+.237,.055,.068,.474)
   box(7,'Timber',x,yy,h+.441,.512,.61,.04)
  h+=.457
  if (i+sign)%3==0 or (sign==1 and i==3) or (sign==-1 and i==0):
   pole(7,'Gold',x,yy,h,h+.06,.27,24)
   for u in range(18):
    t=tau*u/18
    wire(7,'Gold',[(x+.23*cos(t)*cos(b),yy+.23*sin(t)*cos(b),h+.411*(b>0)+.246*sin(b)) for b in (0,.001,.4,.8,1.2,1.55)],.008,5)
   for d in [.13,.402,.45]:pole(7,'Gold',x,yy,h+d,h+d+.014,.242,24)
   pole(7,'Gold',x,yy,h+.62,h+.77,.044,9,.023)
  else:
   pole(7,'Iron',x,yy,h,h+.274,.156,24,.259)
   pole(7,'Iron',x,yy,h+.274,h+.46,.259,24,.211)
   pole(7,'Gold',x,yy,h+.455,h+.487,.23,24)
   pole(7,'Inset',x,yy,h+.486,h+.49,.203,24)
   wire(7,'Iron',[(x+.192*cos(t),yy,h+.442+.232*sin(t)) for t in np.linspace(0,pi,17)],.015)
print('Finishes',sorted(set(k[1] for k in bank)))
