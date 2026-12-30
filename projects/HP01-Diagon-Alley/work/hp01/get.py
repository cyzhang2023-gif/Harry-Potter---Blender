import requests,sys,io,concurrent.futures
from PIL import Image
def get(it):
 i,url=it
 try:
  r=requests.get(url,timeout=15)
  pic=Image.open(io.BytesIO(r.content));print(i,pic.size,flush=True);open('refs/'+i+'.src','wb').write(r.content);open('refs/'+i+'.url','w').write(url)
  pic.thumbnail((630,350));pic.convert('RGB').save('refs/'+i+'.jpg',quality=94)
 except Exception as e:print(i,str(e)[:65])
if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(3) as p:list(p.map(get,[(t.split('|')[0],t.split('|')[1].strip()) for t in sys.stdin]))
