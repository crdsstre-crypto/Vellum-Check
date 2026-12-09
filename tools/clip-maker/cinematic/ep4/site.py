import json,re,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
    pg.goto('file:///home/claude/clip6/ep.html');pg.wait_for_timeout(500)
    D=pg.evaluate('''SH.map(function(s){return {start:s.start,caps:(s.caps||[]).map(function(c){return {vo:c.vo,st:s.start+c.st,t:c.parts.join(' ')}})}})''')
    T=pg.evaluate('TOTAL')
    CH=[(0,'เปิดเรื่อง','คืนแรกที่ฝนอ่านประมวลเอง',2.8),(3,'สูตร ถ้า… แล้ว…','องค์ประกอบ กับ ผลทางกฎหมาย',10.5),(5,'แกะ ป.พ.พ. มาตรา 420','ใคร · ทำยังไง · เกิดอะไร · ผล',23.5),(6,'ลองใช้กับเรื่องจริง','เพื่อนเดินชนจนแว่นแตก เช็กทีละข้อ',3.8),(8,'คำเล็กที่มีน้ำหนักมาก','ต้อง · อาจ · เว้นแต่ (ม.21–22)',10),(10,'เคล็ดลับ + สรุป','อ่านมาตราข้าง ๆ เสมอ',4.6)]
    chapters=[]
    for i,(si,ti,sub,off) in enumerate(CH):
        t0=round(D[si]['start'],1)
        pg.evaluate(f'seek({D[si]["start"]+off})');pg.screenshot(path=f'/tmp/ch{i}.png')
        Image.open(f'/tmp/ch{i}.png').convert('RGB').resize((240,136),Image.LANCZOS).save(f'/home/claude/vellum-check/public/guide-media/chap/ep4-read-statutes-{i}.jpg',quality=82)
        chapters.append({'t':t0,'title':ti,'sub':sub,'img':f'/guide-media/chap/ep4-read-statutes-{i}.jpg?v=1'})
    b.close()
WHO={'v2':'ฝน','v10':'ฝน','v18':'ฝน','v3':'น้องม้วน','v6':'น้องม้วน','v13':'น้องม้วน','v17':'น้องม้วน','v11':'อาจารย์'}
lines=[]
for s in D:
    for c in s['caps']:
        lines.append({'t':round(c['st'],1),'who':WHO.get(c['vo'],'ผู้บรรยาย'),'text':re.sub(r'\s+',' ',c['t'].replace('“','').replace('”','')).strip()})
m=int(T//60);sec=int(round(T-m*60))
clip={"id":"ep4-read-statutes","title":"อ่านตัวบทกฎหมายยังไงให้เข้าใจ! สูตรแกะมาตรา ฉบับไม่มีพื้นฐาน",
 "desc":"เปิดประมวลแล้วอ่านไม่รู้เรื่อง? สูตรแกะตัวบท “ถ้า… แล้ว…” แยกองค์ประกอบกับผลทางกฎหมาย ลองแกะ ป.พ.พ. มาตรา 420 ทีละท่อน และคำเล็กที่มีน้ำหนักมาก ต้อง · อาจ · เว้นแต่ ผ่านมาตรา 21–22 (ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ตัวบทอ้างอิงจากสำนักงานคณะกรรมการกฤษฎีกา ตรวจสอบ ธ.ค. 2569)",
 "tag":"ความรู้","pl":"เส้นทางสู่ทนาย","ep":4,"src":"/guide-media/ep4-read-statutes.mp4?v=1","poster":"/guide-media/ep4-read-statutes.jpg?v=1","ratio":"16/9","dur":f"{m}:{sec:02d}",
 "cta":{"label":"อ่านประมวลฉบับเต็มฟรี","href":"/library"},"chapters":chapters,"lines":lines}
json.dump(clip,open('clip4entry.json','w'),ensure_ascii=False,indent=1)
print(clip['dur'],[c['t'] for c in chapters],len(lines))
