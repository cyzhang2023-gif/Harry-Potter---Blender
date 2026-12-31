import os,sys,hashlib
import numpy as np
from PIL import Image
from skimage.metrics import structural_similarity
p=sys.argv[1] if len(sys.argv)>1 else 'test/LA-P01.png'
with Image.open(p) as im:im.verify()
im=Image.open(p);im.load();assert im.mode=='RGB' and im.size==(2400,1596)
phot=Image.open('p25.jpg').convert('RGB').resize(im.size,Image.Resampling.LANCZOS)
def evaluate(a,b):
 aa=np.array(a).astype('float32');bb=np.array(b).astype('float32')
 la=np.array(a.convert('L'));lb=np.array(b.convert('L'))
 return [round(np.abs(aa-bb).mean().item(),2),round(structural_similarity(la,lb,data_range=255),4),round(la.mean(),1),round(lb.mean(),1)]
print(p,im.size,im.mode,hashlib.sha256(open(p,'rb').read()).hexdigest())
for name,rect in [('full',(0,0,2400,1596)),('hotel',(306,432,1240,1050)),('glass',(884,0,1450,438)),('leaves',(0,0,740,438)),('street',(0,1350,2400,1596))]:
 print(name,*evaluate(phot.crop(rect),im.crop(rect)))
print('saturation', np.mean(np.all(np.asarray(im)==255,axis=2)),np.mean(np.all(np.asarray(im)==0,axis=2)))
im.resize((1200,798),Image.Resampling.LANCZOS).save('test/large.png')
