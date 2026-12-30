from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from skimage.metrics import structural_similarity
import numpy as np,json,sys
out=Path('../../../outputs')
files=[Path('../p3.jpg'),out/'Suzhou.png',out/'Suzhou-v2.png']
images=[Image.open(p).convert('RGB') for p in files]
assert all(a.size==(1913,1380) for a in images)
regions={'全幅':(0,0,1913,1380),'树冠':(12,8,377,498),'石岸':(912,915,1403,1250),'白墙':(1319,160,1717,412),'桥与倒影':(253,698,770,1280),'木窗':(825,531,1169,916)}
def metrics():
 stats={}
 for name,rect in regions.items():
  im=[a.crop(rect) for a in images];x,y,z=[np.asarray(i).astype('float32') for i in im];g,h,k=[np.asarray(i.convert('L')) for i in im]
  score=lambda u,w:round(float(structural_similarity(u,w,data_range=255)),4)
  mae=lambda u,w:round(float(np.mean(np.abs(u-w))),2)
  stats[name]=[mae(x,y),mae(x,z),score(g,h),score(g,k)]+[round(float((a@[.2126,.7152,.0722]).mean()),1)for a in (x,y,z)]
  print(name,stats[name])
 Path('metrics.json').write_text(json.dumps(stats,ensure_ascii=False))
 for a in images:
  im=np.asarray(a);v=im@[.2126,.7152,.0722]
  print('Y',np.percentile(v,[1,10,50,90,99]).round(1),'RGB',im.mean((0,1)).round(2),'clipW/K',np.all(im==255,axis=2).mean().round(5),np.all(im==0,axis=2).mean().round(5))
 Q=eval(next(l for l in open('build.py')if l.startswith('Q=')).split('=',1)[1])
 for j,(x,y) in enumerate(Q):
  ref=Image.open('cache/q%d.png'%j).convert('RGB');full=images[2].crop((x,y,x+177,y+177));print('vs small render',j,mae(np.asarray(full).astype(float),np.asarray(ref)))
def plate():
 W=1913;H=1380;pad=72;gap=40
 p=Image.new('RGB',(3*W+2*pad+2*gap,2450),'#112529')
 d=ImageDraw.Draw(p)
 cream='#f4efde';pale='#b6ceca';green='#92d9c3';gold='#f2bf7b'
 def tx(x,y,text,size,color=pale,latin=False):
  f=ImageFont.truetype('/System/Library/Fonts/'+('Supplemental/Arial Bold.ttf' if latin else 'STHeiti Medium.ttc'),size)
  d.text((x,y),text,font=f,fill=color)
 tx(pad,40,'苏州平江路   /   一河两岸',90,cream)
 tx(pad+W+gap,67,'PINGJIANG   •   SUZHOU        /        CANAL STUDY     02',52,green,True)
 tx(pad+2*(W+gap),68,'1913 × 1380     /     70 mm     /     F1     /     Cycles CPU',48,pale,True)
 for y in [179,2249]:d.line((pad,y,p.width-pad,y),fill='#638380',width=3)
 details=[(48,64,'01   叶面与枝梢'),(1009,911,'02   错缝石岸'),(1296,351,'03   粉墙雨痕'),(368,923,'04   河面倒影'),(814,541,'05   灯笼与木窗')]
 for j,(im,cap,sub) in enumerate(zip(images,['实景照片','第一版','精修版'],['KEVIN A. McGILL     /     2012','SZ–PJ01     /     BLENDER','SZ–PJ02     /     BLENDER'])):
  x=pad+j*(W+gap)
  tx(x,216,cap,57,(green,pale,gold)[j]);tx(x+976,227,sub,40,pale,True)
  p.paste(im,(x,312))
  for i,(a,b,title) in enumerate(details):
   u=x+388*i
   tx(u,1745,title,35,(green,pale,gold)[j])
   p.paste(im.crop((a,b,a+361,b+361)),(u,1821))
 tx(pad,2290,'A stone arch bridge in Pingjiang Road, Suzhou   /   Kevin A. McGill   /   Wikimedia Commons   /   CC BY-SA 2.0    •    Full photograph and five crops on the left',40,pale,True)
 tx(pad,2360,'commons.wikimedia.org/wiki/File:A_stone_arch_bridge_in_Pingjiang_Road,_Suzhou.jpg       •       creativecommons.org/licenses/by-sa/2.0/',37,green,True)
 tx(3980,2290,'三栏均保留完整画幅。下排按原像素截取相同位置。',43,cream)
 tx(3980,2360,'对照重点为轮廓、光色、表面细节及水面反射。',37,pale)
 path=out/'Suzhou-v2-comparison.png';assert not path.exists()
 p.save(path,compress_level=4)
 check=Image.open(path);check.load()
 for j,im in enumerate(images):
  x=pad+j*(W+gap)
  assert im.tobytes()==check.crop((x,312,x+W,312+H)).tobytes()
  for i,(a,b,title) in enumerate(details):
   u=x+388*i
   assert im.crop((a,b,a+361,b+361)).tobytes()==check.crop((u,1821,u+361,2182)).tobytes()
 print('OK 3 + 15',check.size)
 p.resize((1770,727)).save('comparison.jpg',quality=93)
if sys.argv[1]=='metrics':metrics()
if sys.argv[1]=='plate':plate()

