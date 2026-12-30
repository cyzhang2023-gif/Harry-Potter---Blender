from PIL import Image,ImageDraw
import sys
a=sys.argv[1:];w=360;h=240
out=Image.new('RGB',(w*len(a),h+26))
for i,s in enumerate(a):
 im=Image.open('cache/'+s+'.png');out.paste(im.resize((w,round(w*im.height/im.width))),(w*i,25));ImageDraw.Draw(out).text((8+w*i,5),s,fill='white')
out.save('audit/tests.png')
