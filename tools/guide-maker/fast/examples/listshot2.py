from playwright.sync_api import sync_playwright
from PIL import Image; import io
L=[('forced-labor-assembly-whistleblower-constitution','งานและ'),('bank-under-control-deposit-interest','เงินและ'),('big-project-near-home-community-hearing','ที่อยู่'),('fake-government-post-verify-right-to-info','ภัยออนไลน์'),('rice-field-tenant-improve-buy-right','สัญญาทั่วไป')]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)))
    ims=[]
    for s,cat in L:
        pg.goto('http://localhost:3410/guide'); pg.wait_for_timeout(1200)
        pg.locator('.gd-chips button',has_text=cat).first.click(); pg.wait_for_timeout(1000)
        for i in range(40):
            if pg.locator(f'a.gd-lc[href="/guide/{s}"]').count(): break
            m=pg.locator('.gd-more')
            if m.count()==0: break
            m.first.click(); pg.wait_for_timeout(700)
        c=pg.locator(f'a.gd-lc[href="/guide/{s}"]'); c.scroll_into_view_if_needed(); pg.wait_for_timeout(600); ims.append(Image.open(io.BytesIO(c.screenshot())))
    W=max(i.width for i in ims); H=sum(i.height+8 for i in ims); o=Image.new('RGB',(W,H),'white'); y=0
    for i in ims: o.paste(i,(0,y)); y+=i.height+8
    o=o.resize((W//2,H//2)); o.save('/tmp/list5.png'); print('errors',errs); b.close()
