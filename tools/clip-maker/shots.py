import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
    pg.goto('file:///home/claude/clip1/ep1c.html');pg.wait_for_timeout(500)
    C=pg.evaluate('CLIP');print('total',round(C['total'],1),len(C['scenes']),errs[:5])
    ts=[float(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 else [s['end']-0.6 for s in C['scenes']]
    for k,t in enumerate(ts):
        pg.evaluate(f'seek({t})');pg.screenshot(path=f'c{k:02d}.jpg',type='jpeg',quality=80)
    b.close()
