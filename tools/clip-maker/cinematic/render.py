import subprocess,os,sys,json,time
from playwright.sync_api import sync_playwright
FPS=30
os.makedirs('parts',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720},device_scale_factor=1.5)
    pg.goto('file:///home/claude/clip3/ep.html');pg.wait_for_timeout(600)
    C=pg.evaluate('CLIP');json.dump(C,open('clip.json','w'))
    sc=C['scenes'];only=sys.argv[1].split(',') if len(sys.argv)>1 else None
    for i,s in enumerate(sc):
        if only and str(i) not in only: continue
        a=s['start'];e=s['end'] if i<len(sc)-1 else C['total']
        n=round((e-a)*FPS) if i<len(sc)-1 else round(C['total']*FPS)-round(a*FPS)
        f0=round(a*FPS)
        tmp=f'parts/tmp{i}.mp4'
        ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','23','-tune','animation','-pix_fmt','yuv420p','-r',str(FPS),tmp],stdin=subprocess.PIPE)
        t0=time.time()
        for k in range(n):
            pg.evaluate(f'seek({(f0+k)/FPS})')
            ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close()
        if ff.wait()==0: os.replace(tmp,f'parts/s{i:02d}.mp4')
        print(i,n,round(time.time()-t0,1),flush=True)
    b.close()
