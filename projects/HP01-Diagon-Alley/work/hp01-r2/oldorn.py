font=bpy.data.fonts.load('/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf')
def label(k,m,string,p,w,h,thick=.024,spacing=1.12):
 cu=bpy.data.curves.new('pair','FONT');cu.font=font;cu.body=string;cu.space_character=spacing;cu.extrude=.015;cu.resolution_u=5
 ob=obj(0,cu,(0,0,0));dg=bpy.context.evaluated_depsgraph_get();d=ob.evaluated_get(dg).to_mesh()
 ps=np.array([v.co[:] for v in d.vertices]);low=ps.min(0);high=ps.max(0)
 pts=[p(a,-c,b) for a,b,c in (ps-(high+low)/2)/(high-low)*[w,h,thick]]
 idx={};remap=[idx.setdefault(tuple(round(f,6) for f in point),len(idx)) for point in pts]
 geo(k,m,list(idx),[tuple(remap[g] for g in f.vertices) for f in d.polygons])
 ob.evaluated_get(dg).to_mesh_clear();bpy.data.objects.remove(ob,do_unlink=True);bpy.data.curves.remove(cu)
def arcText(a,b,c):
 t=a/3.04;return ((3.055-b)*sin(t),-(3.055-b)*cos(t),6.792+c)
label(2,'Letter','GRINGOTTS  BANK',arcText,5.29,.385,.056,1.18)
for x in (-1,1):
 for o in (.31,.66,.95,1.11):box(2,'Bronze',x*o,.059,4.46,.045,.108,1.78)
 for z in ([3.85,4.98] if x==1 else []):box(2,'Bronze',0,.061,z,2.36,.1,.038)
 for i in range(5):
  for j in (-1,1):rod(2,'Gold',(x*.66,.001,3.69+i*.30),(x*.95,.001,3.99+i*.30 if j==1 else 3.39+i*.30),.021)
 for z in [1.84,2.09]:
  rod(2,'Gold',(x*.19,.03,z),(x*.19,-.198,z),.04)
 pole(2,'Gold',x*.19,-.172,1.83,2.10,.038)
for sign,i,y,a,e in shops:
 if (fine and ('pair' not in args or (sign==-1 and i in [2,3]))) or (sign==-1 and i==3):
  k=3 if sign==-1 else 4;p=wall(sign,i,y,a,e)
  name=(['MENAGERIE','BOTTS','POTAGES','OLLIVANDERS','THE OWLERY','QUILLS'] if sign<0 else ['THE HATTER','APOTHECARY','WISEACRES','FLOURISH & BLOTTS','TWILFITTS','THE CAULDRON'])[i]
  label(k,'Gold',name,lambda u,v,z:p(u,v-.428,3.26+z),min(3.53,.294*len(name)),.224)
  for j in range(9):
   t=(j/4-1)*1.14
   for z in (.55,2.37,2.86):
    rod(k,'Gold',p(.604+1.30*sin(t),.55-1.30*cos(t),z),p(.604+1.361*sin(t),.55-1.361*cos(t),z),.019,8,.025)
  for z in (.28,.88):block(k,'Gold',p,-1.66,-.87,.038,.068,z,z+.017)
  rod(k,'Gold',p(-.92,.088,1.15),p(-.92,-.089,1.15),.044,14,.066)
  block(k,'Gold',p,-1.46,-1.1,.023,.084,.774,.83)
  block(k,'Step',p,-1.938,-.647,-.298,.229,.09,.148)
if fine:exec(open("street.py").read())
bpy.data.fonts.remove(font)
