import sys
from playwright.sync_api import sync_playwright
from PIL import Image
out=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':900},device_scale_factor=2)
    for s in sys.argv[2:]:
        pg.goto('http://localhost:3410/guide/'+s); pg.wait_for_timeout(1500)
        for i,e in enumerate(pg.locator('.gd-comic, .gd-panel, figure.gd-pn, .gd-cm').all()[:2]):
            e.scroll_into_view_if_needed(); pg.wait_for_timeout(200); fn=f'/tmp/pz_{s}_{i}.png'; e.screenshot(path=fn); out.append(fn)
    b.close()
ims=[Image.open(f) for f in out]; W=max(i.width for i in ims)
o=Image.new('RGB',(W,sum(i.height for i in ims)),'white'); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.thumbnail((700,4000)); o.save(sys.argv[1])
