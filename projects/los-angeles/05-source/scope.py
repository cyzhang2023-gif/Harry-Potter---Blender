import numpy as np,cv2 as cv,sys
from PIL import Image
img=cv.imread(sys.argv[1]);Y,U,V=cv.split(cv.cvtColor(img,cv.COLOR_BGR2YCrCb))
A=np.indices(Y.shape)[1]
images=[]
for x,y in [(A*255/2399,255-Y),(U,V)]:
 h=np.histogram2d(y.ravel(),x.ravel(),bins=256,range=((0,256),(0,256)))[0]
 images.append(np.uint8(255*(np.log1p(h)/np.log1p(h.max()))**.76))
hist=np.zeros((256,256,3),np.uint8)
for i in range(3):
 a=img[:,:,i];z=np.bincount(a.ravel(),minlength=256)
 print('BGR'[i], 'mean, p1 p50 p99',np.round(a.mean(),1),np.percentile(a,(1,50,99)))
 for j,k in enumerate(z):hist[255-int(250*k/z.max()):,j,i]=255
cv.imwrite('test/scopes.png',np.hstack([cv.cvtColor(b,cv.COLOR_GRAY2BGR) for b in images]+[hist]))
