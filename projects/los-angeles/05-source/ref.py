from PIL import Image
for i in [25,35,37,41,24]:
 im=Image.open('p%d.jpg'%i);print(i,im.size,im.getexif().get_ifd(34665).get(36867))
 if i==25:
  for j,(x,y) in enumerate([(1040,1180),(3850,3150)]):im.crop((x,y,x+800,y+515)).save('d%d.png'%j)
 else:
  im.thumbnail((725,478));im.save('r%d.png'%i)
