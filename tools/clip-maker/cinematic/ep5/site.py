import json,re,subprocess
from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
    pg.goto('file:///home/claude/clip7/ep.html');pg.wait_for_timeout(500)
    D=pg.evaluate('''SH.map(function(s){return {start:s.start,caps:(s.caps||[]).map(function(c){return {vo:c.vo,st:s.start+c.st,t:c.parts.join(' ')}})}})''')
    T=pg.evaluate('TOTAL')
    CH=[(1,'เปิดเรื่อง','การบ้านอ่านฎีกาเรื่องจริง',3.2),(3,'ศาลยุติธรรม 3 ชั้น','ชั้นต้น · อุทธรณ์ · ฎีกา',13),(4,'เลขฎีกา + ย่อสั้น','อ่านเลขยังไง อ่านฉบับไหนก่อน',7),(7,'ฎีกาเรื่องจริง 12725/2555','รถพ่วงพลิกคว่ำ ฟ้องนายจ้าง',13),(11,'ศาลฎีกาว่ายังไง','ม.420 กับ ม.437 ใช้หลักต่างกัน',12),(14,'เคล็ดลับอ่านฎีกา','หา 3 อย่าง',8)]
    chapters=[]
    for i,(si,ti,sub,off) in enumerate(CH):
        t0=round(D[si]['start'],1)
        pg.evaluate(f'seek({D[si]["start"]+off})');pg.screenshot(path=f'/tmp/ch{i}.png')
        Image.open(f'/tmp/ch{i}.png').convert('RGB').resize((240,136),Image.LANCZOS).save(f'/home/claude/vellum-check/public/guide-media/chap/ep5-read-deka-{i}.jpg',quality=82)
        chapters.append({'t':t0,'title':ti,'sub':sub,'img':f'/guide-media/chap/ep5-read-deka-{i}.jpg?v=1'})
    b.close()
WHO={'v2':'ฝน','v12':'ฝน','v18':'ฝน','v3':'น้องม้วน','v7':'น้องม้วน','v16':'น้องม้วน','v14':'อาจารย์','v15':'อาจารย์'}
lines=[]
for s in D:
    for c in s['caps']:
        lines.append({'t':round(c['st'],1),'who':WHO.get(c['vo'],'ผู้บรรยาย'),'text':re.sub(r'\s+',' ',c['t'].replace('“','').replace('”','')).strip()})
m=int(T//60);sec=int(round(T-m*60))
clip={"id":"ep5-read-deka","title":"อ่านคำพิพากษาศาลฎีกายังไง! แกะฎีกาเรื่องจริงทีละขั้น ฉบับไม่มีพื้นฐาน",
 "desc":"ฎีกามาจากไหน อ่านเลขฎีกายังไง ควรเริ่มจากฉบับย่อสั้นหรือฉบับเต็ม แล้วลองแกะคำพิพากษาศาลฎีกาที่ 12725/2555 เรื่องรถพ่วงพลิกคว่ำ ทำไมศาลบอกว่า ป.พ.พ. ม.420 กับ ม.437 ใช้หลักต่างกัน และทำไมยกเรื่องใหม่ตอนอุทธรณ์ไม่ได้ (ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ฎีกาอ้างอิงจาก deka.supremecourt.or.th · ตัวบทจากสำนักงานคณะกรรมการกฤษฎีกา ตรวจสอบ ธ.ค. 2569)",
 "tag":"ความรู้","pl":"เส้นทางสู่ทนาย","ep":5,"src":"/guide-media/ep5-read-deka.mp4?v=1","poster":"/guide-media/ep5-read-deka.jpg?v=1","ratio":"16/9","dur":f"{m}:{sec:02d}",
 "cta":{"label":"ค้นฎีกาฉบับเต็ม (เว็บศาลฎีกา)","href":"https://deka.supremecourt.or.th","sub":"ฉบับเต็มจากระบบสืบค้นของศาลฎีกา"},"chapters":chapters,"lines":lines}
json.dump(clip,open('clip5entry.json','w'),ensure_ascii=False,indent=1)
print(clip['dur'],[c['t'] for c in chapters],len(lines))
