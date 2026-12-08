import json,re,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
    pg.goto('file:///home/claude/clip5/ep.html');pg.wait_for_timeout(500)
    D=pg.evaluate('''SH.map(function(s){return {start:s.start,caps:(s.caps||[]).map(function(c){return {vo:c.vo,st:s.start+c.st,t:c.parts.join(' ')}})}})''')
    T=pg.evaluate('TOTAL')
    CH=[(0,'เปิดเรื่อง','ฝนปีหนึ่งไปซื้อประมวลกฎหมาย',3.5),(3,'ฉบับพิเศษ · รัฐธรรมนูญ','กฎหมายสูงสุด อื่น ๆ ขัดหรือแย้งไม่ได้',4.6),(5,'เล่ม 1 · ป.พ.พ.','6 บรรพ เรื่องระหว่างคนกับคน',4.6),(8,'เล่ม 2 · ป.อ.','3 ภาค และลหุโทษตามมาตรา 102',13.2),(11,'เล่ม 3–4 · ป.วิ.แพ่ง ป.วิ.อาญา','ขั้นตอนในศาล ฟ้อง สืบพยาน พิพากษา',6.5),(13,'จำง่าย + เคล็ดลับ','จับคู่ 4 เล่ม และวิธีเริ่มอ่าน',11.0)]
    chapters=[]
    for i,(si,ti,sub,off) in enumerate(CH):
        t0=round(D[si]['start'],1)
        pg.evaluate(f'seek({D[si]["start"]+off})');pg.screenshot(path=f'/tmp/ch{i}.png')
        Image.open(f'/tmp/ch{i}.png').convert('RGB').resize((240,136),Image.LANCZOS).save(f'/home/claude/vellum-check/public/guide-media/chap/ep3-law-codes-{i}.jpg',quality=82)
        chapters.append({'t':t0,'title':ti,'sub':sub,'img':f'/guide-media/chap/ep3-law-codes-{i}.jpg?v=1'})
    b.close()
WHO={'v2':'ฝน','v11':'ฝน','v18':'ฝน','v3':'น้องม้วน','v8':'น้องม้วน','v15':'น้องม้วน','v12':'อาจารย์'}
lines=[]
for s in D:
    for c in s['caps']:
        lines.append({'t':round(c['st'],1),'who':WHO.get(c['vo'],'ผู้บรรยาย'),'text':re.sub(r'\s+',' ',c['t'].replace('“','').replace('”','')).strip()})
m=int(T//60);sec=int(round(T-m*60))
clip={"id":"ep3-law-codes","title":"ประมวลกฎหมายหลักที่ต้องรู้ก่อน! 4 เล่ม + 1 ฉบับพิเศษ ฉบับไม่มีพื้นฐาน",
 "desc":"ปีหนึ่งต้องรู้จักประมวลกฎหมายเล่มไหนก่อน รัฐธรรมนูญ ป.พ.พ. ป.อ. ป.วิ.แพ่ง และ ป.วิ.อาญา แต่ละเล่มว่าด้วยเรื่องอะไร เล่มไหนคู่กับเล่มไหน เล่าผ่าน “ฝน” (ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ตัวบทอ้างอิงจากสำนักงานคณะกรรมการกฤษฎีกา ตรวจสอบ ธ.ค. 2569)",
 "tag":"ความรู้","pl":"เส้นทางสู่ทนาย","ep":3,"src":"/guide-media/ep3-law-codes.mp4?v=1","poster":"/guide-media/ep3-law-codes.jpg?v=1","ratio":"16/9","dur":f"{m}:{sec:02d}",
 "cta":{"label":"อ่านประมวลฉบับเต็มฟรี","href":"/library"},"chapters":chapters,"lines":lines}
json.dump(clip,open('clip3entry.json','w'),ensure_ascii=False,indent=1)
print(clip['dur'],[c['t'] for c in chapters],len(lines))
