from PIL import Image,ImageDraw
p=Image.new('RGB',(720,480),'#abc8d7');d=ImageDraw.Draw(p)
d.rectangle((0,345,720,480),'#827466')
d.polygon([(0,480),(266,330),(470,330),(720,480)],'#b2a59b')
d.polygon([(115,328),(115,170),(261,86),(414,86),(605,204),(605,330)],'#b0a193')
d.rectangle((260,62,430,332),'#5d4f45')
for x in (269,305,367,406):
 d.polygon([(x,70),(x+16,70),(x+32,330),(x+16,330)],'#ede3d0')
for y in [50,171,320]:d.rounded_rectangle((251+y*.06,y,438+y*.06,y+27),8,'#dec7a6')
for n in range(3):
 for sign in [1,-1]:
  l=360-sign*(150+n*68);r=l-sign*90
  d.polygon([(l,98-44*n),(r,2-50*n),(r,396+n*49),(l,354+n*40)],['#57453f','#51433a','#202e31'][n])
  d.ellipse((l-33,143+14*n,l+33,178+14*n),'#986b39')
d.line((360,451,350,325),'white',3)
p.resize((400,267)).save('audit/h.png')
