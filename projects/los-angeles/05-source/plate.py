from PIL import Image,ImageDraw,ImageFont
import sys
src=Image.open('p25.jpg').convert('RGB').resize((2400,1596),Image.Resampling.LANCZOS)
dst=Image.open(sys.argv[1]).convert('RGB')
paper='#10191e';white='#f3efe8';accent='#e9b66c';ash='#b2c6ce';mint='#7fd5be'
page=Image.new('RGB',(2496,1596),paper);ink=ImageDraw.Draw(page)
def label(x,y,t,sz,c=white,face='cn'):
 name='/System/Library/Fonts/'+{'cn':'STHeiti Medium.ttc','bold':'Supplemental/Arial Bold.ttf','plain':'Supplemental/Arial.ttf'}[face]
 ft=ImageFont.truetype(name,sz)
 ink.text((x,y),t,font=ft,fill=c,anchor='lt')
 return ink.textlength(t,font=ft)
label(40,34,'洛杉矶   /   潘兴广场',48)
label(550,45,'PERSHING SQUARE     •     DOWNTOWN LOS ANGELES',26,ash,'bold')
label(2130,44,'2013     /     LA–P01',30,accent,'bold')
ink.line((40,107,2456,107),'#41535d',2)
label(40,130,'01    实景照片',32,accent)
label(270,134,'Levi Clancy    /    CC BY-SA 4.0',25,ash,'plain')
label(1256,130,'02    Blender 重建',32,mint)
label(1550,134,'Cycles CPU    /    2400 × 1596    /    F1',25,ash,'plain')
for x,a in [(40,src),(1256,dst)]:page.paste(a.resize((1200,798),Image.Resampling.LANCZOS),(x,190))
label(40,1024,'同位置局部',34)
label(275,1032,'原片缩至交付尺寸后裁切。每组左侧为实拍，右侧为渲染，均按同一比例展示。',25,ash)
for i,(x,y,title) in enumerate([(368,0,'A    棕榈叶与楼间空隙'),(411,400,'B    酒店拱窗与檐角'),(1538,1248,'C    台阶与行人')]):
 left=40+810*i
 label(left,1094,title,26,white)
 for j,a in enumerate([src,dst]):
  xx=left+397*j
  ink.line((xx,1137,xx+388,1137),[accent,mint][j],4)
  page.paste(a.crop((x,y,x+389,y+322)),(xx,1142))
label(40,1495,'Photo: Levi Clancy, Pershing Square in Downtown Los Angeles (DTLA) 01, Wikimedia Commons. Resized and cropped for comparison.',24,ash,'plain')
label(40,1536,'Comparison plate © contributors  •  CC BY-SA 4.0  •  https://creativecommons.org/licenses/by-sa/4.0/   |   Source and reconstruction notes in LosAngeles-review.md',22,ash,'plain')
page.save(sys.argv[2])
page.resize((1248,798),Image.Resampling.LANCZOS).save('test/plate.png')
