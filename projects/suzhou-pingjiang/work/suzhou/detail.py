from PIL import Image
import sys
a=Image.open("cache/"+sys.argv[1]+".png");a.crop((896,379,1420,1199)).save('audit/detail.png')
