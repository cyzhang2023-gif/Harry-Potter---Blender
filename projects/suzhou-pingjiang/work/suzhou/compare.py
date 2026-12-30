import sys
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from skimage.metrics import structural_similarity
f=sys.argv[1]
a=Image.open('p3.jpg').convert('RGB')
b=Image.open(f).convert('RGB')
assert a.size==b.size==(1913,1380)
def comp(n,r=None):
 x,y=[(im.crop(r) if r else im) for im in [a,b]]
 p,q=[np.asarray(im).astype(float) for im in [x,y]]
 print(n,'MAE',round(np.abs(p-q).mean(),2),'SSIM',round(structural_similarity(np.asarray(x.convert('L')),np.asarray(y.convert('L')),data_range=255),4),'RGB',np.mean(p,axis=(0,1)).round(1),np.mean(q,axis=(0,1)).round(1))
comp('Full')
for nm,q in [('Bridge',(253,698,770,1280)),('Wood',(825,531,1169,916)),('Wall',(1319,160,1717,412)),('Tree',(12,8,377,498))]:comp(nm,q)
def points(im):
 x=np.array(im);print('white/black',np.all(x==255,axis=-1).mean(),np.all(x==0,axis=-1).mean())
points(a);points(b)
crop=Image.new('RGB',(1200,900))
for i,q in enumerate([(91,42),(824,526),(355,899)]):
 for j,im in enumerate((a,Image.open("cache/afternoon.png").resize(a.size),b)):
  x,y=q;crop.paste(im.crop((x,y,x+400,y+300)),(400*j,300*i))
crop.save('audit/focus.png')
