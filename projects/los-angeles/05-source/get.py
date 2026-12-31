import hashlib,requests,sys,json,io
from PIL import Image,ImageOps
names=json.load(open("names.json"))
for i in map(int,sys.argv[2:]):
 n=names[i];m=hashlib.md5(n.encode()).hexdigest();p=m[0]+'/'+m[:2]+'/'+n
 try:
  url='https://upload.wikimedia.org/wikipedia/commons/'+p if sys.argv[1]=='big' else 'https://thumb.wikimedia.org/wikipedia/commons/thumb/'+p+'/500px-'+n
  r=requests.get(url,timeout=18,headers={'User-Agent':'LAStreetStudy/1.0 (https://github.com/cyzhang2023-gif/Harry-Potter---Blender) python-requests'})
  print(i,r.status_code,len(r.content),flush=True)
  if r.ok:
   if sys.argv[1]=='big':open(f'p{i}.jpg','wb').write(r.content)
   im=Image.open(io.BytesIO(r.content));print(im.size,im.getexif().get_ifd(34665).get(37386));im=ImageOps.exif_transpose(im);im.thumbnail((370,250));im.save('sm%d.jpg'%i)
 except Exception as e:print(e)
