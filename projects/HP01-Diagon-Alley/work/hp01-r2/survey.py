from PIL import Image,ImageDraw,ImageOps
from math import *
pins=[(380,176),(760,171),(567,113),(475,254),(660,247),(598,305),(816,294),(1057,230),(337,288),(96,163),(601,392),(888,201)]
def pj(x,y,z):
 a=x-.7365;b=y+16.2285;t=-.08283;p=.28211;f=1200*29.0913/36
 d=a*sin(t)+b*cos(t);l=z-1.697;w=d*cos(p)+l*sin(p)
 return (round(600+f*(a*cos(t)-b*sin(t))/w,2),round(249.46-f*(l*cos(p)-d*sin(p))/w,2))
def inv(X,Y,y):
 t=-.08283;p=.28211;f=1200*29.0913/36;x=(X-600)/f;z=(249.46-Y)/f;b=cos(p)-sin(p)*z;w=(y+16.2285)/(cos(t)*b-sin(t)*x)
 return round(.7365+w*(cos(t)*x+sin(t)*b),3),y,round(1.697+w*(sin(p)+z*cos(p)),3)
if __name__=='__main__':
 for f in ['refs/d2.src','cache/finalM.png']:
  im=ImageOps.grayscale(Image.open(f).resize((1200,499))).quantize(4).convert('RGB');d=ImageDraw.Draw(im)
  for i,(x,y) in enumerate(pins):
   d.ellipse((x-6,y-6,x+6,y+6),outline='red',width=2);d.text((x+8,y),str(i+1),fill='orange')
  im.resize((620,258)).save('audit/'+f.split('/')[0]+'.png')

