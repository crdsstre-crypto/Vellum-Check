#!/usr/bin/env python3
"""ตัวกันพัง — รันก่อน push ทุกครั้ง:  python3 tools/guard/check.py
  1) เพดานความหนัก: วัดขนาดไฟล์ JS+CSS ที่หน้าแรกโหลด (ก่อนบีบอัด) ทุกธีม เทียบกับ tools/guard/budget.json
  2) เทียบภาพหน้าจอ: เว็บเวอร์ชันล่าสุดที่ commit แล้ว (HEAD) กับไฟล์ที่กำลังแก้ ทุกธีม × หน้าหลัก × มือถือ/คอม
ผ่านทั้งสองข้อ → exit 0 · ไม่ผ่าน → exit 1 พร้อมบอกว่าข้อไหน (ภาพเทียบอยู่ใน /tmp/guard/)
ตัวเลือก:
  --quick            เทียบภาพเฉพาะธีมนักสืบ+ปีใหม่ (เร็วกว่า)
  --budget-only      วัดแค่ความหนัก
  --shots-only       เทียบแค่ภาพ
  --base REF         เทียบกับ commit อื่น (ค่าเริ่ม HEAD)
  --update-budget    ตั้งเพดานใหม่ = ขนาดตอนนี้ + 3%  (ใช้เมื่อตั้งใจเพิ่มของจริง และบอกผู้ใช้ด้วย)
ถ้าภาพต่าง "โดยตั้งใจ" (งานที่ผู้ใช้สั่งให้เปลี่ยนหน้าตา) ไม่ต้องแก้ — ดูภาพใน /tmp/guard/ ว่าต่างเฉพาะจุดที่ตั้งใจ แล้ว push ได้
"""
import json, os, subprocess, sys, time, shutil, urllib.request
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
OUT = '/tmp/guard'; BUDGET = os.path.join(ROOT, 'tools', 'guard', 'budget.json')
THEMES = ['noir', 'paper', 'newyear', 'night', 'morning']
ITEMS = [{"id": i, "title": "รายงานตรวจสัญญา %d" % i, "contractType": "lease", "createdAt": "2026-12-0%dT10:27:00Z" % (1 + i % 6), "pinned": i == 17, "summary": {"check_detail": 3}} for i in range(17, 10, -1)]
SCREENS = {   # ชื่อ: (path, js ที่รันหลังเปิด, ล็อกอินไหม)
    'home':   ('/index.html', "scrollTo(0,0)", True),
    'check':  ('/index.html', "document.querySelectorAll('.bn-item')[0].click()", True),
    'acct':   ('/index.html', "document.querySelectorAll('.bn-item')[3].click()", True),
    'acct-end': ('/index.html', "document.querySelectorAll('.bn-item')[3].click();setTimeout(()=>{const s=document.querySelector('#authCard .sheet-body');if(s)s.scrollTop=s.scrollHeight},700)", True),
    'hist':   ('/index.html', "document.querySelectorAll('.bn-item')[2].click()", True),
    'tools':  ('/index.html', "window.VCTools&&VCTools.open()", True),
    'help':   ('/index.html', "window.VCHelp&&VCHelp.open()", True),
    'report': ('/index.html', "window.VCTrust&&VCTrust.open()", True),
    'remind': ('/index.html', "window.VCRemind&&VCRemind.open()", True),
    'login':  ('/index.html', "document.querySelectorAll('.bn-item')[3].click()", False),
}
EXTRA = {'library': ('/library', "scrollTo(0,0)", False)}   # หน้าที่ไม่ขึ้นกับธีม (เทียบครั้งเดียว)

def port_up(p):
    try: urllib.request.urlopen('http://localhost:%d/index.html' % p, timeout=2); return True
    except Exception: return False

def serve(root, port):
    subprocess.run("pkill -f 'PORT=%d '" % port, shell=True)
    env = dict(os.environ, ROOT=root, ADMIN='1', PORT=str(port))
    pr = subprocess.Popen(['node', os.path.join(ROOT, 'tools/guide-maker/preview/mini2.mjs')], env=env, cwd=root,
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(40):
        if port_up(port): return pr
        time.sleep(.5)
    raise SystemExit('เปิดเซิร์ฟเวอร์ทดสอบไม่ได้ (port %d)' % port)

def route_for(logged):
    def route(r):
        u = r.request.url
        if '/api/me' in u:
            return r.fulfill(json={"email": "a@b.c", "credits": 19, "voice_credits": 3, "name": "A"}) if logged else r.fulfill(status=401, json={"error": "no"})
        if '/api/history/inspections' in u: return r.fulfill(json={"items": ITEMS})
        if '/api/' in u and any(k in u for k in ('payments', 'remind', 'tickets', 'overview')): return r.fulfill(json={"items": []})
        return r.continue_()
    return route

def budget(port, update):
    from playwright.sync_api import sync_playwright
    cur = {}
    with sync_playwright() as p:
        b = p.chromium.launch()
        for th in THEMES:
            pg = b.new_page(viewport={'width': 390, 'height': 844}, is_mobile=True)
            pg.goto('http://localhost:%d/index.html?theme=%s' % (port, th), wait_until='load'); pg.wait_for_timeout(800)
            cur[th] = pg.evaluate("""(()=>{const n=performance.getEntriesByType('navigation')[0];let js=0,css=0;performance.getEntriesByType('resource').forEach(r=>{if(r.startTime>n.loadEventEnd)return;if(/\\.js(\\?|$)/.test(r.name))js+=r.decodedBodySize;else if(/\\.css(\\?|$)/.test(r.name))css+=r.decodedBodySize});return {js:Math.round(js/1024),css:Math.round(css/1024)}})()""")
            pg.close()
        b.close()
    if update or not os.path.exists(BUDGET):
        json.dump({th: {k: int(v * 1.03) + 5 for k, v in d.items()} for th, d in cur.items()}, open(BUDGET, 'w'), indent=1)
        print('ตั้งเพดานใหม่แล้ว:', BUDGET); return True
    lim = json.load(open(BUDGET)); ok = True
    print('\n[1] เพดานความหนัก (KB ก่อนบีบอัด ที่หน้าแรกโหลดก่อนพร้อมใช้)')
    for th, d in cur.items():
        for k in ('js', 'css'):
            L = lim.get(th, {}).get(k)
            bad = L is not None and d[k] > L
            ok &= not bad
            print('  %-8s %-3s %5d / เพดาน %5s  %s' % (th, k, d[k], L, 'เกิน!' if bad else 'ผ่าน'))
    return ok

def shots(base_port, new_port, themes):
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageChops
    jobs = [(th, n) + SCREENS[n] for th in themes for n in SCREENS] + [(None, n) + v for n, v in EXTRA.items()]
    bad = []
    def snap(b, port, th, path, js, logged, desk, f):
        vp = {'width': 1280, 'height': 800} if desk else {'width': 390, 'height': 844}
        pg = b.new_page(viewport=vp, is_mobile=not desk, has_touch=not desk, reduced_motion='reduce')
        pg.route('**/api/**', route_for(logged))
        q = ('?theme=%s' % th) if th else ''
        pg.goto('http://localhost:%d%s%s' % (port, path, q)); pg.wait_for_timeout(3200)
        try: pg.evaluate('()=>{' + js + '}')
        except Exception: pass
        pg.wait_for_timeout(2200); pg.screenshot(path=f); pg.close()
    def diff(a, c):
        A = Image.open(a).convert('RGB'); C = Image.open(c).convert('RGB')
        if A.size != C.size: return 100.0, None
        d = ImageChops.difference(A, C).convert('L').point(lambda v: 255 if v > 40 else 0)
        return d.histogram()[255] / (A.width * A.height) * 100, d.getbbox()
    print('\n[2] เทียบภาพหน้าจอ (เกิน 0.3% = ต่าง · ลองซ้ำอีกรอบก่อนตัดสิน เพราะมีอนิเมชัน)')
    with sync_playwright() as p:
        b = p.chromium.launch()
        for desk in (False, True):
            for th, n, path, js, logged in jobs:
                if desk and n in ('acct-end', 'remind', 'report', 'login'): continue
                tag = '%s_%s_%s' % ('pc' if desk else 'mob', th or 'all', n)
                fa, fb = '%s/%s_base.png' % (OUT, tag), '%s/%s_new.png' % (OUT, tag)
                pct = 0
                for attempt in range(2):
                    snap(b, base_port, th, path, js, logged, desk, fa); snap(b, new_port, th, path, js, logged, desk, fb)
                    pct, box = diff(fa, fb)
                    if pct <= 0.3: break
                if pct > 0.3:
                    bad.append((tag, pct, box))
                    A = Image.open(fa); C = Image.open(fb); o = Image.new('RGB', (A.width * 2 + 10, A.height), 'red'); o.paste(A, (0, 0)); o.paste(C, (A.width + 10, 0)); o.save('%s/DIFF_%s.png' % (OUT, tag))
                print('  %-28s %5.2f%%  %s' % (tag, pct, 'ต่าง!' if pct > 0.3 else 'ตรง'))
        b.close()
    return bad

def main():
    a = sys.argv[1:]
    base = a[a.index('--base') + 1] if '--base' in a else 'HEAD'
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT): os.remove(os.path.join(OUT, f))
    new_port, base_port = 3420, 3421
    procs = [serve(ROOT, new_port)]
    ok = True
    try:
        if '--shots-only' not in a:
            ok &= budget(new_port, '--update-budget' in a)
        if '--budget-only' not in a and '--update-budget' not in a:
            wt = '/tmp/guard-base'
            subprocess.run(['git', 'worktree', 'remove', '--force', wt], cwd=ROOT, capture_output=True)
            shutil.rmtree(wt, ignore_errors=True)
            subprocess.run(['git', 'worktree', 'add', '-q', '--detach', wt, base], cwd=ROOT, check=True)
            procs.append(serve(wt, base_port))
            bad = shots(base_port, new_port, ['noir', 'newyear'] if '--quick' in a else THEMES)
            subprocess.run(['git', 'worktree', 'remove', '--force', wt], cwd=ROOT, capture_output=True)
            if bad:
                ok = False
                print('\nภาพต่าง %d จุด → ดู /tmp/guard/DIFF_*.png (ซ้าย=ก่อน ขวา=หลัง) ถ้าต่างเฉพาะที่ตั้งใจแก้ = ผ่าน' % len(bad))
    finally:
        for pr in procs:
            try: os.killpg(pr.pid, 15)
            except Exception: pass
    print('\nผลรวม:', 'ผ่าน ✓' if ok else 'ไม่ผ่าน ✗')
    sys.exit(0 if ok else 1)

if __name__ == '__main__':
    main()
