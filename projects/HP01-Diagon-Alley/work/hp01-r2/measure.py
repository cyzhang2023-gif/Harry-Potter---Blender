from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2,json
src=Image.open('refs/d2.src').convert('RGB')
img=Image.open('cache/finalM.png').convert('RGB')
assert img.size==src.size==(1917,797)
def stat(im):
 return cv2.cvtColor(np.asarray(im),cv2.COLOR_RGB2GRAY).astype(np.float64)
a,b=map(stat,[src,img])
def blur(a):return cv2.GaussianBlur(a,(11,11),1.5)
u,v=blur(a),blur(b)
con=(2*u*v+6.5025)/(u*u+v*v+6.5025)
sim=con*(2*(blur(a*b)-u*v)+58.5225)/(blur(a*a)+blur(b*b)-u*u-v*v+58.5225)
results={}
for name,(l,t,r,h) in dict(full=(0,0,1917,797),bank=(600,168,1217,393),door=(835,480,1026,672),left=(0,0,547,677),right=(1260,0,1917,668)).items():
 z=np.s_[t:h,l:r]; results[name]=[round(float(x),3) for x in (abs(a[z]-b[z]).mean(),sim[z].mean(),a[z].mean(),b[z].mean())]
print(results)
with open('audit/metrics.json','w') as out:json.dump(results,out)
img.resize((958,398),Image.Resampling.LANCZOS).save('audit/checkM.png')

