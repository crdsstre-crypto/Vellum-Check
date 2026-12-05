import sys,json
from playwright.sync_api import sync_playwright
from PIL import Image, ImageDraw
items=json.load(open(sys.argv[1]))[int(sys.argv[2]):int(sys.argv[3])]
fs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':900},device_scale_factor=1)
    for it in items:
        sl,idx=it[1],it[2]
        pg.goto('http://localhost:3410/guide/'+sl); pg.wait_for_timeout(1100)
        els=pg.locator('.gd-comic, .gd-panel, figure.gd-pn, .gd-cm').all()
        if idx<len(els):
            e=els[idx]; e.scroll_into_view_if_needed(); pg.wait_for_timeout(150); fn='/tmp/g_%s_%d.png'%(sl,idx); e.screenshot(path=fn); fs.append((sl,idx,fn))
    b.close()
W=360;cols=2;H=170
o=Image.new('RGB',(W*cols,H*((len(fs)+1)//2)),'white'); d=ImageDraw.Draw(o)
for i,(sl,idx,f) in enumerate(fs):
    im=Image.open(f); im=im.resize((W,int(im.height*W/im.width))); x=(i%cols)*W; y=(i//cols)*H
    o.paste(im.crop((0,0,W,H)),(x,y)); d.rectangle((x,y,x+150,y+11),fill='black'); d.text((x+2,y),'%d %s'%(i+int(sys.argv[2]),sl[:24]),fill='white')
o.save(sys.argv[4])
