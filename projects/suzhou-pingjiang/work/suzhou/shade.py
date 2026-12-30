def col(h):return tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
def surf(m):
 mat=bpy.data.materials.new(m);mat.use_nodes=True;t=mat.node_tree;link=t.links.new
 def n(tag,x,y):
  node=t.nodes.new('ShaderNode'+tag);node.location=(x,y);return node
 b=t.nodes.get('Principled BSDF');pin=b.inputs
 def setv(tag,val):pin[tag].default_value=val
 out=t.nodes.get('Material Output')
 tc=n('TexCoord',-1330,210);coords=tc.outputs['Object']
 def scale(vec,src=coords):
  z=n('VectorMath',-1100,280);z.operation='MULTIPLY';link(src,z.inputs[0]);z.inputs[1].default_value=vec;return z.outputs[0]
 def noise(vec,f,det,y=240):
  a=n('TexNoise',-878,y);link(vec,a.inputs[0]);a.inputs['Scale'].default_value=f;a.inputs['Detail'].default_value=det;a.inputs['Roughness'].default_value=.635;return a.outputs[0]
 def ramp(fac,lo,hi,a=.19,d=.81,x=-575,y=270):
  r=n('ValToRGB',x,y);link(fac,r.inputs[0]);p,q=r.color_ramp.elements;p.position=a;q.position=d;p.color=lo;q.color=hi;return r.outputs[0]
 def bump(fac,dist,strength):
  h=n('Bump',-271,-303);h.inputs['Distance'].default_value=dist;h.inputs['Strength'].default_value=strength;link(fac,h.inputs['Height']);link(h.outputs[0],pin['Normal'])
 def vary(u):return u[int(m[-1])]
 color='aaa699';rough=.74;met=0;ior=1.48;tex=None;veggie=False
 if m=='Canal':
  color='102d32';rough=.008;ior=1.333
  no=noise(scale((.69,3.35,1)),1.22,2.15);bump(no,.0036,.45)
 elif m.startswith(('Leaf','Ivy','Grass','Willow')):
  color=vary(['335628','5b7327','204631','507028','738432','336036']) if m.startswith('Leaf') else vary(['1a462c','275831','3d6a37','1c4e36']) if m.startswith('Ivy') else vary(['3c5f28','647541','8e873f','356037','1c4225']) if m.startswith('Grass') else vary(['ada132','917428','89953c'])
  rough=.39;veggie=True
 elif m=='Glass':
  color='14222a';rough=.165;ior=1.51;setv('Transmission Weight',.52)
 elif m.startswith(('Tile','Endtile','Clay','Edge','Drip','Slate')):
  color='343a40';rough=.48;tex=('161d22','5d6772',6,.002)
 elif m in ['Panel','Upper','Rail','Cedar','Board','Post','Lintel','Teak','Reed','Bracket','Grille','Trunk','Twig']:
  v1=m in ['Teak','Cedar','Reed'];tex=('23170f','814828',5,.002) if v1 else ('181313','64412d',4,.003);rough=.51
  coords=scale((3,3,.48) if m not in ['Rail','Lintel','Teak'] else (3,.52,3))
 elif m.startswith(('Whitewash','Plaster','Far','Pier')) and m!='Far windows':tex=('c7c6c4','e3e3dd',1.43,.003);rough=.84
 elif m.startswith(('Rock','Masonry','Keystone','Arch','Coping','Beam stone','Parapet','Lip','Fillet','Sill','Step','Bank','Base','Brace','Lane')):
  color=vary(['695f57','817a72','a29a8c','75665b','716056','97806a','796f69']) if m.startswith(('Rock','Masonry','Keystone')) else '61574c' if m in ('Arch','Bank','Base') else 'a8a194' if m in ('Coping','Parapet','Lip','Lane') else '847f75'
  tex=('292726',color,3.63,.011);rough=.82
 elif m=='Moss':color='182914'
 elif m=='Silk':color='a81804';setv('Emission Color',col('ff3708'));setv('Emission Strength',.119)
 elif m=='Pot':color='bd5524'
 elif m=='Bronze':color='896331';met=.88;rough=.29
 elif m=='Fan':color='283239'
 elif m=='Blue plate':color='197ebf'
 elif m=='Cable':color='646763'
 elif m=='Far windows':color='354048';rough=.22
 if tex:
  lo,hi,fs,dist=tex;no=noise(coords,fs,5);base=ramp(no,col(lo),col(hi),.223,.683)
  bump(noise(coords,41,2,-258),dist,.67)
  link(base,pin[0]);color=hi
  if m in ('Whitewash','Plaster','Far','Arch','Bank','Base') or m.startswith(('Rock','Masonry','Keystone','Sill','Parapet')):
   stone=m not in ('Whitewash','Plaster','Far')
   gp=n('NewGeometry',-1590,791);sp=n('SeparateXYZ',-1264,922);link(gp.outputs[0],sp.inputs[0])
   a=n('MapRange',-990,917);link(sp.outputs[2],a.inputs[0]);a.inputs[1].default_value=.11 if stone else 2.01;a.inputs[2].default_value=.9 if stone else 2.41;a.inputs[3].default_value=.38 if stone else .32;a.inputs[4].default_value=0.
   stre=scale((6,6,.59));stre.node.location=(-1288,642)
   rain=noise(stre,2.61,4,611);dirt=ramp(rain,(.24,.18,.151,1),(1,1,1,1),.21,.5,-626,631)
   mix=n('MixRGB',-351,679);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.58 if stone else .16;link(base,mix.inputs[1]);link(dirt,mix.inputs[2])
   wet=n('MixRGB',-119,672);wet.blend_type='MULTIPLY';link(a.outputs[0],wet.inputs[0]);link(mix.outputs[0],wet.inputs[1]);wet.inputs[2].default_value=(.09,.12,.13,1);link(wet.outputs[0],pin[0])
   br=n('Math',-174,990);br.operation='SUBTRACT';br.inputs[0].default_value=rough;link(a.outputs[0],br.inputs[1]);link(br.outputs[0],pin['Roughness'])
 else:setv('Base Color',col(color))
 mat.diffuse_color=col(color);setv('Roughness',rough);setv('Metallic',met);setv('IOR',ior)
 if veggie:
  tr=n('BsdfTranslucent',0,-615);tr.inputs[0].default_value=col(color)
  mix=n('MixShader',326,6);mix.inputs[0].default_value=.31;link(b.outputs[0],mix.inputs[1]);link(tr.outputs[0],mix.inputs[2]);out.location=(601,6);link(mix.outputs[0],out.inputs[0])
 return mat
for o in list(s.objects):
 if o.type=='MESH':o.data.materials[0]=surf(o['finish'])
s.cycles.max_bounces=5;s.cycles.glossy_bounces=3;s.cycles.diffuse_bounces=2;s.cycles.blur_glossy=0;s.cycles.samples=7;s.cycles.use_adaptive_sampling=True
