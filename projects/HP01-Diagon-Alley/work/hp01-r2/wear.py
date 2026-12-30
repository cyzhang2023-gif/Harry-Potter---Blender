if stone and not road:
 base.node.color_ramp.elements[0].color=col(h,.765 if f in ['Column','Edge','Stone'] else .572)
 base.node.color_ramp.elements[1].color=col(h,1.084)
 if f in ('Portland','Brick','Ochre','Plum','Stucco','Column'):
  sep=node('SeparateXYZ',-884,1042);link(pos,sep.inputs[0])
  height=sep.outputs[2]
  def calc(op,A,B,x,y):
   n=node('Math',x,y);n.operation=op
   for idx,val in enumerate([A,B]):
    if type(val) in [float,int]:n.inputs[idx].default_value=val
    else:link(val,n.inputs[idx])
   return n.outputs[0]
  damp=calc('MULTIPLY',height,-.96,-627,1080);damp=calc('ADD',damp,1,-451,1080);damp.node.use_clamp=True
  if f!='Column':
   flow=node('VectorMath',-1204,1500);flow.operation='MULTIPLY';link(pos,flow.inputs[0]);flow.inputs[1].default_value=(7.9,7.9,.54)
   rain=noise(1.37,-976,1450,flow.outputs[0])
   ao=node('AmbientOcclusion',-728,1814);ao.samples=2;ao.inputs['Distance'].default_value=.51
   edge=calc('SUBTRACT',1,ao.outputs['AO'],-533,1724)
   stains=calc('MULTIPLY',edge,rain,-323,1510);damp=calc('ADD',damp,stains,-141,1319)
  mix=node('MixRGB',133,879);link(damp,mix.inputs[0]);link(base,mix.inputs[1]);mix.inputs[2].default_value=col('433324');link(mix.outputs[0],ip[0])
if f in ['Oak','Timber','Panel','Trim','Bronze','Chestnut','Jade','Wine','Sage','Navy','Indigo']:
 vsc=node('VectorMath',-1223,727);vsc.operation='MULTIPLY';vsc.inputs[1].default_value=(1,1,11) if f in ('Oak','Trim') else (6,6,.34);link(pos,vsc.inputs[0]);link(vsc.outputs[0],coarse.node.inputs[0])
if f in ['Gold','Letter']:base.node.color_ramp.elements[0].color=col(h,.63)
if f=='Glass' and cat=='02':
 ip['Emission Color'].default_value=col('ffc585')
 a=next(n for n in nt.nodes if n.location.x==-409);a.color_ramp.elements[0].color=(.23,.23,.23,1);a.color_ramp.elements[1].color=(.139,.139,.139,1)
if 'wear' in args and f=='Portland':
 em=node('Emission',710,822);link(damp,em.inputs[0]);link(em.outputs[0],nt.nodes['Material Output'].inputs[0])

