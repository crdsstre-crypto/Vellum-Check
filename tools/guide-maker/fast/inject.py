# ใส่ชุดของใหม่ในฉากรุ่นเก่า (return สุดท้ายของฟังก์ชันฉาก, ก่อนคนคนแรก) — ไม่ลบของเดิม
# ใช้: python3 inject.py [slug ...]  · ฉากที่ทำแล้วมี data-inject จะข้าม
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import restage as RS
from restage import *
ROOT = RS.ROOT
INJ = [
 ('supplier-price-hike', 'qhwarehouse', lambda: pallets(114, 146, 1) + crate(114, 128, w=30, h=20)),
 ('adverse-possession', 'apfence', lambda: woodhouse(196, 146, 70)),
 ('shop-security-trap', 'stnightguard', lambda: safe(232) + crate(274, 146, w=30, h=22)),
 ('qr-code-swap-scam', 'qsstickerhand', lambda: counter(52, 100, '#7a5a3a', '#4a3020', y=118) + plate(66, 124, 72, 'ร้านก๋วยเตี๋ยว', '#c0392b') + bowls(80, 112, 2)),
 ('food-foreign-object-claim', 'fothreatphone', lambda: teaktable(222, 146, 72) + bowls(222, 116, 2)),
 ('tips-service-charge', 'tcservicebill', lambda: roundtablecup(176)),
 ('clearance-sale-defect', 'csclearancerack', lambda: shirtrack(232)),
 ('adverse-possession', 'apsue', lambda: signpost(152, 'ที่ดินแปลงนี้', 'ฟ้องคืนใน 1 ปี', '#c0392b') + daydial(238, '1', 'ปี', 146, '#c0392b')),
 ('shop-website-ownership', 'swlockedserver', lambda: teaktable(132, 146, 62) + monitor(132, 116)),
 ('limited-partnership', 'lpsign', lambda: teaktable(204, 146, 76) + moneybag(190, 116, 'ลงหุ้น') + doc2(206, 86, 'หจก.', '#3d7ea6')),
 ('page-admin-hijack', 'pharcade', lambda: teaktable(252, 146, 52) + monitor(252, 116)),
 ('child-buyer-refund', 'kbphoneshop', lambda: plate(226, 124, 76, 'ร้านมือถือ', '#3d7ea6')),
 ('house-on-others-land', 'olright', lambda: surveytripod(112) + stakes(60, 150)),
 ('inflated-receipt-request', 'iraltered', lambda: teaktable(92, 146, 92) + calc(128, 116)),
 ('page-admin-hijack', 'phrenamedpage', lambda: teaktable(100, 146, 92) + monitor(140, 116)),
 ('oem-factory-copy', 'oecontracttable', lambda: teaktable(92, 146, 84)),
 ('unhappy-service-nopay', 'usfixagain', lambda: plant(262) + floorlamp(238)),
 ('tips-service-charge', 'tctipjar', lambda: sushi(200, 116, 3)),
 ('wrong-change-given', 'wcshortclaim', lambda: plant(212)),
 ('unhappy-service-nopay', 'ushaircut', lambda: plant(126) + floorlamp(100)),
]
TOP = {'qhwarehouse', 'qsstickerhand', 'tcservicebill', 'csclearancerack', 'tctipjar'}
REDO = set()
def run(only=None):
    n = 0
    for slug, name, fn in INJ:
        if only and slug not in only: continue
        p = os.path.join(ROOT, slug + '.panels.js'); s = open(p).read()
        i = s.find('\n ' + name + ':function(k)')
        m = re.search(r'\n [A-Za-z0-9_]+:function\(k\)', s[i+5:]); j = i+5+m.start() if m else len(s)
        b = s[i:j]
        if 'data-inject' in b:
            if name not in REDO: continue
            k0 = b.find('<g data-inject="1">'); dpt = 0; k1 = k0
            for mm in re.finditer(r'<(/?)g\b[^>]*?(/?)>', b[k0:]):
                if mm.group(1): dpt -= 1
                elif not mm.group(2): dpt += 1
                if dpt == 0: k1 = k0 + mm.end(); break
            if b[k0-2:k0] == "+'" and b[k1:k1+1] == "'": k0 -= 2; k1 += 1
            b = b[:k0] + b[k1:]
        r = b.rfind("return '")
        mm = re.search(r"'\+\s*(?:B|PR|W|M|P)\(", b[r:])
        if name in TOP:
            k = b.rfind(';}')
            b2 = b[:k] + "+'<g data-inject=\"1\">" + RS.esc(fn()) + "</g>'" + b[k:]
        else:
            k = r + (mm.start() if mm else b[r:].rfind("'"))
            b2 = b[:k] + '<g data-inject="1">' + RS.esc(fn()) + '</g>' + b[k:]
        s = s[:i] + b2 + s[j:]; open(p, 'w').write(s); n += 1
    print('injected', n)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--redo': REDO.update(x.split(':')[1] for x in a[1:]); run([x.split(':')[0] for x in a[1:]])
    else: run(a or None)
