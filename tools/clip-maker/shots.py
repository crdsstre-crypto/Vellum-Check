import sys,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    pg.goto('file:///home/claude/clip1/ep1.html');pg.wait_for_timeout(500)
    C=pg.evaluate('CLIP');print('total',round(C['total'],1),errs)
    for i,s in enumerate(C['scenes']):
        if len(sys.argv)>1 and str(i) not in sys.argv[1].split(','): continue
        t=s['end']-0.8
        pg.evaluate(f'seek({t})');pg.wait_for_timeout(50)
        pg.screenshot(path=f'shot{i}.jpg',type='jpeg',quality=80)
    b.close()
