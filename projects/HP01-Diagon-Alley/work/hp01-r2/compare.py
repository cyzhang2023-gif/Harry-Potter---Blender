from PIL import Image,ImageDraw,ImageFont
import json
src=Image.open('refs/d2.src').convert('RGB')
img=Image.open('cache/finalM.png').convert('RGB')
data=json.load(open('audit/metrics.json'))
W=2600;bg='#141d21';iv='#f6f0df';gold='#e4b97c';pale='#becbca';sep='#435154'
page=Image.new('RGB',(W,1730),bg);d=ImageDraw.Draw(page)
def write(x,y,s,sz,colour=iv,style=0):
 file=['STHeiti Light.ttc','STHeiti Medium.ttc','Supplemental/Times New Roman Bold.ttf','Supplemental/Arial Bold.ttf','Menlo.ttc','Supplemental/Songti.ttc'][style]
 font=ImageFont.truetype('/System/Library/Fonts/'+file,sz)
 d.text((x,y),s,font=font,fill=colour)
def rule(y):d.line((66,y,2534,y),fill=sep,width=2)
write(68,50,'HP  /  01     +     DIAGON ALLEY                                      ARCHITECTURE    /    FILM STUDY',24,gold,4)
write(67,98,'对角巷     /     古灵阁门廊',65,iv,5)
write(1590,99,'M     29.09 mm     ·     1917 × 797 px',32,gold,4)
write(1590,155,'双图使用相同画幅，未经透视拉伸。街景主图另用 H 机位。',28,pale)
rule(221)
for x,im,title,desc in [(68,src,'01    电影参考','《哈利·波特与魔法石》    /    Warner Bros.'),(1324,img,'02    Blender 复拍','Cycles CPU    /    F1    /    HP01-D1')]:
 write(x,254,title,34,iv,1);write(x+597,261,desc,25,pale)
 page.paste(im.resize((1208,502),Image.Resampling.LANCZOS),(x,319))
rule(857)
write(68,886,'局部对照',38,iv,1);write(303,894,'上排原片，下排复拍     /     原始像素 1∶1，店招分别取景',28,pale)
write(1648,895,'七点最大单轴偏差   7.84 px  （按 1200 px 宽核算）',28,gold)
for n,(x,l,t,w,title,note) in enumerate([(68,598,147,640,'弧檐与字带','柱位接近。复拍字重偏厚，金色较深。'),(764,0,143,502,'左侧店招','复拍改作金属猫剪影，店檐坡度偏缓。'),(1324,794,493,508,'门厅与前景','复拍为闭门空街，未重建演员。'),(1888,1270,314,644,'壁灯与连桥','桥廊偏大，翼楼的阴影和窗格有差异。')]):
 write(x,965,title,30,gold,1)
 for i,im in enumerate([src,img]):
  lx,ty=(118,277) if n==1 and i else (l,t)
  page.paste(im.crop((lx,ty,lx+w,ty+225)),(x,1020+i*236))
 write(x,1507,note,24,iv)
rule(1580)
write(68,1617,'灰度平均绝对误差     全幅  %.1f     /     弧檐区域  %.1f     /     左侧  %.1f     /     右侧  %.1f     （0–255）'%tuple(data[q][0] for q in ('full','bank','left','right')),28,pale)
write(68,1661,'位置误差仅针对手工选择的建筑锚点。灰度差同时受光线、人物、布景与画质影响。原图出处、测量框及局限见随附报告。',24,pale)
page.save('audit/compare.png')
page.resize((1170,779),Image.Resampling.LANCZOS).save('audit/verify.jpg',quality=94)

