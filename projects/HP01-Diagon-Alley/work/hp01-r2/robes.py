def visitor(idx,item):
 x,y,h,a,style,hat=item
 si,co=sin(a),cos(a);k=10;w=h/1.84
 def at(u,t,z):b=.064*sin(idx*17)*max(z-.84,0);l=.044*cos(idx*9)*max(z-.72,0);return (x+w*(co*(u+b)-si*(t+l)),y+w*(si*(u+b)+co*(t+l)),.012+w*(z+u*.126*sin(3.25*idx)*max(0,z-.57)))
 coat=['Aubergine','Cassock','Cypress','Slate','Claret','Sable','Madder','Moss'][(idx*5+1)%8]
 felt=['Sable','Cassock','Felt','Cypress','Slate','Aubergine'][style]
 hair=['Hair','Ash','Copper','Hair','Fawn'][idx%5]
 def loft(m,rows,fold=0,n=36,warp=0):
  pts=[];fs=[]
  for j,row in enumerate(rows):
   z,rx,ry,xx,yy=row
   for l in range(n):
    t=l*tau/n;f=1+fold*(sin(11*t+.94*z+idx)+.54*sin(17*t-1.6*z)+.66*cos(7*t-.62*z))
    pts.append(at(xx+rx*f*cos(t),yy+ry*f*sin(t),z+warp*(cos(t+.9)+.386*sin(3*t+.2))))
    if j:
     q=(j-1)*n+l;u=(j-1)*n+(l+1)%n;fs.append((q,u,u+n,q+n))
  fs.extend([tuple(range(n-1,-1,-1)),tuple(range((len(rows)-1)*n,len(pts)))])
  geo(k,m,pts,fs)
 def egg(m,xx,yy,zz,rx,ry,rz,n=16):
  loft(m,[(zz+rz*sin(t),rx*cos(t),ry*cos(t),xx,yy) for t in np.linspace(-1.49,1.49,9)],0,n)
 def tube(m,pts,rad):
  for a0,b0 in zip(pts,pts[1:]):rod(k,m,at(*a0),at(*b0),rad,7)
 for sg in (-1,1):
  u=.116*sg;t=(idx%3-1)*.091*sg
  egg('Boot',u,t+.043,.064,.077,.148,.064)
  rod(k,'Boot',at(u,t,.073),at(u,0,.774),.067,12,.104)
  loft(coat,[(.763,.087,.089,sg*.258,.118),(.92,.091,.083,sg*.261,.07),(1.19,.076,.077,sg*.238,0),(1.356,.094,.118,sg*.222,.012),(1.47,.084,.102,sg*.193,0),(1.49,.056,.076,sg*.177,0)],.024,24)
  egg('Glove',sg*.251,.141,.725,.049,.063,.095)
 hem=.098+.057*(idx%4)
 loft(coat,[(hem,.316,.282,.0,-.04),(.52,.285,.219,0,-.036),(.926,.214,.157,0,-.011),(1.092,.193,.143,0,-.01),(1.31,.239,.151,0,0),(1.454,.261,.136,0,.024),(1.496,.198,.114,0,.026),(1.54,.081,.073,0,.025)],.046,64,.009)
 loft(felt,[(1.225,.32,.196,0,0),(1.408,.302,.179,0,0),(1.491,.237,.155,0,0),(1.53,.143,.113,0,.021),(1.57,.107,.098,0,.023)],.044,56,.018)
 egg('Skin',0,.048,1.696,.112,.129,.155)
 egg(hair,0,.006,1.719,.137,.124,.152)
 radius=[.249,.147,.207,.263,.172,.134][style];peak=1.83+hat/w*(.359 if style==0 else 1);lean=[-.079,.039,-.04,.06,-.01,.034][style]
 loft(felt,[(1.788,radius*.96,radius*.9,0,.03),(1.81,radius,radius*.954,0,.03),(1.831,.132,.144,0,.03)],.011,48,.021)
 top=[.116,.088,.127,.019,.024,.05][style]
 loft(felt,[(1.787,.137,.141,0,.03),(1.864,.143,.15,0,.03),(1.857+hat*(.03 if style==0 else .16),.132,.127,lean*.26,.029),(peak-(.022 if style==0 else .055),top+.024,top+.025,lean*.77,.053),(peak,top,top*.99,lean,.063)],.034,42,.011)
 if stage>=45:exec(open('costume.py').read(),globals(),locals())
for idx,item in enumerate(crowd):
 if (fine and ('pair' not in args or idx in [0,1,13,14,15])) or idx in (0,6,13):visitor(idx,item)

