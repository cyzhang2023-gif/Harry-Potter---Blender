if cat=='10' and f not in ('Bronze','Gold','Boot'):
 fiber=f not in ('Glove','Skin','Hair','Ash','Fawn','Copper')
 if fiber:
  ip['Sheen Weight'].default_value=.114;ip['Sheen Roughness'].default_value=.633
  grain.node.inputs['Scale'].default_value=235;b.inputs['Distance'].default_value=.0011
  for e,c0 in zip(rough.node.color_ramp.elements,[.58,.887]):e.color=(c0,c0,c0,1)
  ip['Specular IOR Level'].default_value=.188
 elif f=='Skin':
  ip['Subsurface Weight'].default_value=.116;ip['Subsurface Scale'].default_value=.006
  ip['Specular IOR Level'].default_value=.282
if f=='Inner':
 ip['Emission Color'].default_value=col('ffcb72');ip['Emission Strength'].default_value=1.7
if f=='Letter':
 ip['Metallic'].default_value=.69
 for e,c0 in zip(rough.node.color_ramp.elements,[.26,.525]):e.color=(c0,c0,c0,1)
if f=='Glass':
 ip['Specular IOR Level'].default_value=.31
 if cat=='02':
  ip['Emission Color'].default_value=col('ddbea1')
  for e,lum in zip(a.color_ramp.elements,[.071,.017]):e.color=(lum,lum,lum,1)
 else:
  rr=next(n for n in nt.nodes if n.location.x==-409)
  for e,lum in zip(rr.color_ramp.elements,[.52,.014]):e.color=(lum,lum,lum,1)

if f in ['Portland','Edge','Stone','Column','Step','Kerb','Brick','Stucco','Trim','Timber','Oak','Bronze','Pewter','Iron','Gold','Letter']:
 streak=node('VectorMath',-1230,-870);streak.operation='MULTIPLY'
 streak.inputs[1].default_value=(14,14,1.31) if stone else (31,24,7)
 link(pos,streak.inputs[0]);flow=noise(.93,-908,-983,streak.outputs[0])
 stains2=ramp(flow,.048,.69,-658,-907,.443,.672)
 ao2=node('AmbientOcclusion',-648,-1473);ao2.inputs['Distance'].default_value=.43 if stone else .113;ao2.samples=2
 inv=node('Math',-271,-1187);inv.operation='SUBTRACT';inv.inputs[0].default_value=1.08;link(ao2.outputs['AO'],inv.inputs[1])
 amt=node('Math',-41,-1073);amt.operation='MULTIPLY';link(inv.outputs[0],amt.inputs[0]);link(stains2,amt.inputs[1])
 patina=node('MixRGB',240,-838);link(ip[0].links[0].from_socket,patina.inputs[1]);link(amt.outputs[0],patina.inputs[0])
 patina.inputs[2].default_value=col('48382e' if stone else '3e493e' if metal else 'b69b6f')
 link(patina.outputs[0],ip[0])
 if 'patina' in args:
  em=node('Emission',719,911);link(amt.outputs[0],em.inputs[0]);link(em.outputs[0],nt.nodes['Material Output'].inputs[0])
if f=='Inner':ip['Emission Strength'].default_value=.49
if f=='Glass' and cat=='02':
 grad=next(n for n in nt.nodes if n.location.x==-409)
 for e,lum in zip(grad.color_ramp.elements,[.077,.033]):e.color=(lum,lum,lum,1)
if f=='Slate' and cat=='06':
 ip['Emission Color'].default_value=col('c1b594');ip['Emission Strength'].default_value=.177

