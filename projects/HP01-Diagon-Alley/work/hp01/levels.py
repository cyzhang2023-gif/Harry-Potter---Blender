from PIL import Image,ImageOps
import numpy as np,sys
for f in sys.argv[1:]:
 im=Image.open('cache/'+f+'.png').convert('L')
 print(f,'dark clip/bright clip in %',round(100*np.mean(np.array(im)<=2),4),round(100*np.mean(np.array(im)>=253),4),'levels',np.percentile(np.array(im),[1,10,50,95,99]))
 im.thumbnail((420,300));im.save('audit/'+f+'BW.png')
