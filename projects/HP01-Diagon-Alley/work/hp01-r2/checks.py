def px(x,y,z):
 a,b,c=world_to_camera_view(s,M,V((x-z*.14510,y,z)))
 return np.array([1200*a,1200*797/1917*(1-b)])
dims(M,100);bpy.context.view_layer.update()
q=np.array([px(3.30*sin(a),-3.30*cos(a),7.591) for a in np.linspace(-pi/2,pi/2,65)])
points=[q[q[:,0].argmin()],q[q[:,0].argmax()],q[q[:,1].argmin()],px(-1.42,-2.3,5.743),px(1.42,-2.3,5.743),px(0,0,5.38),px(3.77,-.76,5.4)]
targets=np.array([(380,176),(760,171),(567,113),(475,254),(660,247),(598,305),(816,294)])
for i,(a,b) in enumerate(zip(points,targets)):print('PIN',i+1,a.round(2),abs(a-b).round(2))
assert np.max(abs(np.array(points)-targets))<=24
dims(H,100);bpy.context.view_layer.update()
