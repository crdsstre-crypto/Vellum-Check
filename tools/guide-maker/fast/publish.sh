#!/bin/bash
# publish.sh N slug order cover prefix → คัดลอก 4 ไฟล์เข้า repo GitHub, commit, push, อัปเดต HANDOFF
N=$1; S=$2; SRC=/home/claude/src/Vellum-Check-main; R=/home/claude/vellum-check
F="server/library/guides/$S.json public/guide-panels/$S.panels.js public/guide-cards/$S.card.js public/guide-covers/$S.cover.css"
for f in $F; do cp $SRC/$f $R/$f; done
# ด่านตรวจ: ตัวเลข/ตัวบท/พินัย ไม่ผ่าน (red) = ไม่ให้เผยแพร่ · yellow พิมพ์ให้ดูก่อน
LV=$(cd $R && python3 -I tools/guide-maker/audit.py >/dev/null && python3 -c "import json;g=json.load(open('server/library/guides-audit.json'))['guides'].get('$S',{});print(g.get('lv','?'));[print('  -',i['m']) for i in g.get('issues',[])]")
echo "ตรวจอัตโนมัติ $S: $LV"
if [ "${LV%%$'\n'*}" = "red" ]; then echo "❌ ไม่เผยแพร่ — แก้จุดสีแดงก่อน"; cd $R && git checkout -q -- $F 2>/dev/null; git clean -qf -- $F 2>/dev/null; exit 1; fi
cd $R && git pull -q --rebase origin main 2>/dev/null; git add $F server/library/guides-audit.json server/library/guides-lawbase.json && git commit -qm "Add guide: $S (${CAT:-ค้าขายและแบรนด์} order $3) [skip render]

${ATTRIB:?ตั้ง ATTRIB เป็นบรรทัด Co-Authored-By/Claude-Session ตามที่ระบบของแชตใหม่กำหนดก่อนรัน}" && git -c push.negotiate=true push -q origin main 2>&1 | tail -1
git log --oneline -1
cp /home/claude/work/g$N.py /home/claude/work/mk${N}c.py /home/claude/work/css$N.css /home/claude/tools/examples/ 2>/dev/null
[ -f /home/claude/tools/HANDOFF.md ] && python3 /home/claude/tools/fin.py $N $S $3 $4 $5 | tail -1; echo "published $S"
