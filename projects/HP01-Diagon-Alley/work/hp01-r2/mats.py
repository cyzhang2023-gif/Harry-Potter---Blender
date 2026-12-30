import bpy,sys,os,math
s=bpy.context.scene;r=s.render;args=sys.argv[sys.argv.index('--')+1:];v=args[0];path=os.path.abspath
H,M=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda a:a.name)
sun=next(o for o in s.objects if o.type=='LIGHT')
from mathutils import Vector as V
def shoot(cam,tag,pct):
 s.camera=cam;r.resolution_x,r.resolution_y=(2400,1600) if cam==H else (1917,797);r.resolution_percentage=pct
 r.filepath=path('cache/'+v+tag+'.png');bpy.ops.render.render(write_still=True)
def col(h,a=1):return tuple((int(h[i:i+2],16)/255)**2.2*a for i in (0,2,4))+(1,)
palette=dict(Amber='9b5022',Band='685444',Bottle='57818c',Brick='814534',Bricks='5e4439',Bronze='5b3929',Casement='553027',Chestnut='4b231d',Clay='985f3d',Column='f3dbba',Drape='97633e',Edge='d1bfa5',Fascia='1a1a19',Fire='ffe9be',Flag='766b60',Glass='1d252b',Gold='e7ac4f',Indigo='363248',Ink='122125',Inset='281d17',Iron='352d29',Jade='194038',Kerb='998977',Letter='c99041',Lining='31221b',Mortar='302b26',Navy='1b323d',Oak='805137',Ochre='b28e71',Panel='34251f',Papyrus='cdab72',Paving='696057',Plum='735355',Portland='cfbda4',Rail='3b2a24',Roof='3b373b',Rum='591c0d',Sage='3d5136',Setts0='75685a',Setts1='655e54',Setts2='7c766f',Setts3='615749',Step='bdab92',Stone='e1cdae',Stucco='b09c84',Timber='47281e',Trim='362a24',Upper='534336',Wine='531c22')
def node(t,x,y):
 nd=nt.nodes.new('ShaderNode'+t);nd.location=(x,y);return nd
def link(a,b):nt.links.new(a,b)
def noise(scale,x,y,source):
 n=node('TexNoise',x,y);link(source,n.inputs[0]);n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=4.0;n.inputs['Roughness'].default_value=.64
 return n.outputs[0]
def ramp(source,A,B,x,y,l=.26,h=.72):
 n=node('ValToRGB',x,y);link(source,n.inputs[0])
 for e,c,x in zip(n.color_ramp.elements,[A,B],[l,h]):
  e.color=(c,c,c,1) if isinstance(c,(int,float)) else c;e.position=x
 return n.outputs[0]
exec(open('colors.py').read())
mats={}
for o in s.objects:
 if o.type!='MESH':continue
 f=o['finish'];cat=o.name[:2];key=f+(' '+cat if f in ('Glass','Gold','Fascia','Trim') else '')
 if key in mats:o.data.materials[0]=mats[key];continue
 m=mats[key]=bpy.data.materials.new(key);m.use_nodes=True;o.data.materials[0]=m
 nt=m.node_tree;p=nt.nodes['Principled BSDF'];p.location=(510,200);nt.nodes['Material Output'].location=(910,100);ip=p.inputs
 h=palette[f];m.diffuse_color=col(h);ip[0].default_value=col(h);pos=node('NewGeometry',-1250,50).outputs[0]
 road=f.startswith('Setts') or f=='Flag'
 stone=f in ('Brick','Bricks','Stone','Edge','Portland','Column','Kerb','Step','Mortar','Stucco','Ochre','Plum','Paving') or road
 metal=f in ('Gold','Letter','Rail','Iron','Bronze','Pewter')
 glass=f in ('Bottle','Glass','Upper','Ink','Amber','Rum')
 wood=not (metal or glass or stone)
 ip['Metallic'].default_value=(.89 if f in ('Gold','Letter') else .64) if metal else 0
 ip['IOR'].default_value=1.505
 coarse=noise(1.96 if stone else 5,-915,445,pos)
 grain=noise(43 if stone else 88,-890,-101,pos)
 base=ramp(coarse,col(h,.42 if stone else .39),col(h,1.23 if stone else 1.65),-582,421,.29,.683)
 link(base,ip[0])
 low,high=(.47,.86) if stone else ((.16,.42) if metal else ((.055,.196) if glass else (.23,.54)))
 rough=ramp(grain,low,high,-584,-28);link(rough,ip['Roughness'])
 b=node('Bump',195,-184);b.inputs['Strength'].default_value=.46 if road else .32
 b.inputs['Distance'].default_value=.023 if road else (.006 if stone else (.00028 if glass else .0019));link(grain,b.inputs['Height']);link(b.outputs[0],ip['Normal'])
 if road:
  wet=noise(.84,-913,-542,pos)
  levels=(.54,.8) if 'dry' in args else ((.085,.226) if 'wet' in args else (.133,.635))
  link(ramp(wet,*levels,-558,-464,.398,.568),ip['Roughness'])
  ip['Coat Weight'].default_value=.17 if 'dry' not in args else 0;ip['Coat Roughness'].default_value=.155
 if f=='Bottle':
  tr=node('BsdfTransparent',522,501);tr.inputs[0].default_value=(.95,.98,.97,1)
  mix=node('MixShader',778,402);mix.inputs[0].default_value=.83;link(p.outputs[0],mix.inputs[1]);link(tr.outputs[0],mix.inputs[2]);link(mix.outputs[0],nt.nodes['Material Output'].inputs[0])
 if f in ('Fire','Glass','Upper'):
  ip['Emission Color'].default_value=col('ffb354' if f=='Fire' else 'ff9944')
  ip['Emission Strength'].default_value=7 if f=='Fire' else .072
  if f=='Glass':
   xyz=node('SeparateXYZ',-888,766);link(pos,xyz.inputs[0]);rmp=ramp(xyz.outputs[2],.96,.036,-409,763,0,.985)
   z=node('Math',-693,798);z.operation='MULTIPLY';z.inputs[1].default_value=.273;link(xyz.outputs[2],z.inputs[0]);link(z.outputs[0],rmp.node.inputs[0]);link(rmp,ip['Emission Strength'])
 if f in ('Gold','Letter'):ip['Coat Weight'].default_value=.21
 if os.path.exists('wear.py'):exec(open('wear.py').read())
 exec(open('costumemat.py').read())
 if 'chan' in args:
  raw=ip['Roughness'] if 'rough' in args else ip[0];em=node('Emission',781,522);link(raw.links[0].from_socket,em.inputs[0]);link(em.outputs[0],nt.nodes['Material Output'].inputs[0])
s.cycles.max_bounces=5;s.cycles.transparent_max_bounces=8;s.cycles.samples=2 if 'tiny' in args else 3
if os.path.exists('light.py') and 'lit' in args:exec(open('light.py').read())
if 'prod' in args:exec(open('prod.py').read())
else:
 shoot(H,'H',46 if 'big' in args else (15 if 'tiny' in args else 28))
 if 'one' not in args:shoot(M,'M',46 if 'big' in args else (15 if 'tiny' in args else 28))

