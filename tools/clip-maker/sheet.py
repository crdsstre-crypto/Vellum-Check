from PIL import Image
import glob
fs=sorted(glob.glob('c[0-9][0-9].jpg'))
for g in range(0,len(fs),6):
  W=Image.new('RGB',(1280,1080),'white')
  for k,f in enumerate(fs[g:g+6]):W.paste(Image.open(f).resize((640,360)),((k%2)*640,(k//2)*360))
  W.save(f'cs{g//6}.jpg',quality=80)
