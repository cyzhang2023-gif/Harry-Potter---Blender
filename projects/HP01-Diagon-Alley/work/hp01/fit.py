import numpy as np
from scipy.optimize import least_squares
def calc(v):
 fx,y,x,yaw,pitch,z,height,r,zdoor,hcol,lean=v
 def proj(xm,ym,zm):
  dx=xm-x-lean*zm;dy=ym+y
  tx=dx*np.cos(yaw)-dy*np.sin(yaw);ty=dy*np.cos(yaw)+dx*np.sin(yaw)
  tz=zm-z;dep=ty*np.cos(pitch)+tz*np.sin(pitch)
  return np.array([600+fx*tx/dep,249.46-fx*(tz*np.cos(pitch)-ty*np.sin(pitch))/dep])
 pp=np.array([proj(r*np.sin(t),-r*np.cos(t),height) for t in np.linspace(-1.57,1.57,121)])
 return np.array([pp[pp[:,0].argmin()],pp[pp[:,0].argmax()],pp[pp[:,1].argmin()],proj(-1.42,-2.3,hcol),proj(1.42,-2.3,hcol),proj(0,0,zdoor),proj(4.14,-.76,5.4),proj(0,-r+.22,hcol+.34)])
aim=np.array([[380,176],[760,171],[567,113],[475,254],[660,247],[598,305],[816,294],[569,215]])
v0=[815,14,0,0,.41,1.5,7.95,3.22,5,6.23,.065]
st=np.array([220,2.5,1,.09,.14,.4,.7,.23,.4,.42,.09])
def loss(v):return np.r_[((calc(v)-aim)[[0,1,2,3,4,5,7]]/6).ravel(),(v-v0)/st]
v=least_squares(loss,v0).x
print(v,calc(v).round(2),sep='\n')
