import cv2,numpy as np
from PIL import Image
out=np.zeros((384,960,3),np.uint8)
for n,t in enumerate(['H','M']):
 a=np.asarray(Image.open('cache/final'+t+'.png'));y,u,v=cv2.split(cv2.cvtColor(a,cv2.COLOR_RGB2YCrCb))
 print(t,'RGB levels',np.percentile(a,[.5,50,99.5],axis=(0,1)))
 for k,(x,z) in enumerate([(np.broadcast_to(np.linspace(0,255,a.shape[1]),y.shape),y),(u,v)]):
  h=np.histogram2d(z.ravel(),x.ravel(),bins=(192,320),range=((0,256),(0,256)))[0];out[n*192:n*192+192,k*320:k*320+320]=np.clip(np.log1p(h[::-1])*39,0,255).astype(np.uint8)[:,:,None]
 for i in range(3):
  for j,ct in enumerate(np.bincount(a[:,:,i].ravel(),minlength=256)):
   out[n*192+191-min(190,int(np.log1p(ct)*16)):n*192+192,672+j,i]=195
Image.fromarray(out).save('audit/scopes.png')
