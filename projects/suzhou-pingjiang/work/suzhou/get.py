import hashlib,requests,sys
from PIL import Image,ImageOps
names=["Suzhou_Pingjiang_Road.jpg","苏州平江路.jpg","A_gallery_bridge_in_Pingjiang_Road,_Gusu,_Suzhou,_Jiangsu,_China,_215000.jpg","A_stone_arch_bridge_in_Pingjiang_Road,_Suzhou.jpg","Suzhou_Shouxing_Qiao_2015.04.23_12-05-25.jpg","Pingjiang_Rd_Area_(6).jpg","Former_Residence_of_Pan_Linzhao_2012-03_01.JPG","平江路入口.jpg","苏州水乡-平江路.jpg","平江路河景.jpg"]
names.extend(["River-Pingjiang-Road.JPG","Stone_slab_bridge_in_Pingjiang_Road_(6650481181).jpg","Gate_of_Pingjiang_Road,_Suzhou.jpg","Canal_dans_le_centre_ancien_de_Suzhou_(16999191119).jpg","The_stone_steps_and_houses_along_the_riverside_of_Pingjiang_Road_(6650476957).jpg","Bridge_and_waterway_of_Suzhou,Suzhou,China.JPG","A_willow_and_a_boat_in_Pingjiang_Road_(6650483501).jpg","平江路水边屋_(6650474839).jpg","Pingjiang_road_in_fall_(4370839815).jpg"])
for i in map(int,sys.argv[1:]):
 n=names[i];m=hashlib.md5(n.encode()).hexdigest();p=m[0]+'/'+m[:2]+'/'+n
 try:
  for url in ['https://upload.wikimedia.org/wikipedia/commons/'+p,'https://thumb.wikimedia.org/wikipedia/commons/thumb/'+p+'/2560px-'+n]:
   r=requests.get(url,timeout=18,headers={'User-Agent':'SuzhouArchitecture/1.0 (https://github.com/cyzhang2023-gif/Harry-Potter---Blender) python-requests'})
   print(i,r.status_code,len(r.content),flush=True)
   if r.ok:
    path=f'p{i}.jpg';open(path,'wb').write(r.content);im=Image.open(path);print(im.size,im.getexif().get_ifd(34665).get(37386));im=ImageOps.exif_transpose(im);im.thumbnail((480,320));im.save('sm%d.jpg'%i);break
 except Exception as e:print(e)
