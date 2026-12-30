from PIL import Image,ImageDraw,ImageFont
import sys
v=sys.argv[1]
page=Image.new('RGB',(1936,366),'#11191e')
for i,im in enumerate([Image.open('refs/d2.src').crop((598,98,1238,412)),Image.open('cache/nearbank.png'),Image.open('cache/'+v+'bank.png')]):
 page.paste(im,(4+644*i,38));ImageDraw.Draw(page).text((10+644*i,8),['Film / Warner Bros.','12 spp','18 spp / adaptive'][i],font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',18),fill='white')
page.save('audit/'+v+'100.png')
