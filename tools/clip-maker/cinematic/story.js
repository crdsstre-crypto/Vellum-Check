// ===== EP1 "ไฟล์คดี" cinematic story =====
var INKc='#2a1d14';
function plain(t){return t.replace(/<[^>]+>/g,'')}
function K(x){return x<0?0:x>1?1:x}
function ease(x){x=K(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}
function eo(x){x=K(x);return 1-Math.pow(1-x,3)}
function elastic(x){if(x<=0)return 0;if(x>=1)return 1;return 1-Math.exp(-6.5*x)*Math.cos(x*Math.PI*3.4)}
function mouthAt(text,tl){var P=plain(text||'').replace(/[“”"]/g,'');if(!P||tl<0.05)return 0;var i=Math.floor(tl*12);if(i>=P.length)return 0;var c=P[i];if(/[\s!?.,…]/.test(c))return 0;var h=(i*7+c.charCodeAt(0))%6;return h<2?2:h<5?1:0}
function SV(inner){return '<svg viewBox="0 0 1280 720" width="1280" height="720">'+inner+'</svg>'}
function L(id,stops,x2,y2){return '<linearGradient id="'+id+'" x1="0" y1="0" x2="'+(x2==null?0:x2)+'" y2="'+(y2==null?1:y2)+'">'+stops.map(function(s,i){return '<stop offset="'+(i/(stops.length-1))+'" stop-color="'+s+'"/>'}).join('')+'</linearGradient>'}
function RG(id,c,o){return '<radialGradient id="'+id+'"><stop offset="0" stop-color="'+c+'" stop-opacity="'+o+'"/><stop offset="1" stop-color="'+c+'" stop-opacity="0"/></radialGradient>'}
var IK='stroke="'+INKc+'" stroke-width="3" stroke-linejoin="round"';
// ---------- characters ----------
var CH={
 fon:{outfit:'student',hair:'bob',hairC:'#3a2418'},
 law:{outfit:'robe',hair:'short',skin:'#e8b890',skinS:'#c98f66'},
 cli:{outfit:'casual',hair:'short',top:'#c97b5a',hairC:'#3a2a20'},
 jud:{outfit:'judge',hair:'bun',hairC:'#a0a0a0',browC:'#7a7a7a',glasses:1,skin:'#f0c8a0'},
 pro:{outfit:'suit',hair:'side',jacket:'#3b3f4a',tie:'#2f5a8a',skin:'#d9a57a',skinS:'#b98258'},
 off:{outfit:'office',hair:'pony',hairC:'#4a2a1a',top:'#d6e8f5'}
};
// ---------- backgrounds ----------
function roomBg(night){var w1=night?'#2e3d55':'#f4e2cc',w2=night?'#243246':'#ecd3b6',fl=night?'#3a3446':'#c99a72';
 return '<defs>'+L('rw',[w1,w2])+L('rsky',night?['#0f1d3a','#2a3f6a']:['#9fd2ff','#e8f6ff'])+RG('lampg','#ffd98a',night?.75:.25)+'</defs><rect width="1280" height="720" fill="url(#rw)"/>'+
 '<rect x="760" y="70" width="380" height="300" rx="8" fill="url(#rsky)" '+IK+'/>'+(night?'<circle cx="1050" cy="140" r="30" fill="#fff6d0"/><g fill="#ffd98a" opacity=".8">'+[...Array(24)].map(function(_,i){return '<rect x="'+(775+((i*53)%350))+'" y="'+(250+((i*37)%100))+'" width="8" height="10"/>'}).join('')+'</g><path d="M760 300h380v70H760z" fill="#16223a" opacity=".8"/>':'<circle cx="1060" cy="140" r="40" fill="#fff6d0" opacity=".9"/>'+cloud2(860,150,.5))+
 '<path d="M950 70v300M760 220h380" stroke="'+(night?'#3b4a66':'#fffaf0')+'" stroke-width="10"/>'+
 '<path d="M730 50h70q-14 170 10 340h-80zM1170 50h-70q14 170-10 340h80z" fill="'+(night?'#5a4a7a':'#f39a8e')+'" '+IK+'/>'+
 '<g transform="translate(90 260)">'+[0,1,2].map(function(r){return '<rect x="0" y="'+(r*90)+'" width="250" height="12" fill="#8a5a32" '+IK+'/>'+[0,1,2,3,4,5,6].map(function(i){return '<rect x="'+(14+i*32)+'" y="'+(r*90-64+(i%3)*6)+'" width="24" height="'+(64-(i%3)*6)+'" fill="'+['#c0504a','#4a7ab0','#e0b040','#5a9a6a','#8a5aa0','#d07a50','#6a8ab0'][(i+r)%7]+'" opacity="'+(night?.7:1)+'" '+IK+'/>'}).join('')}).join('')+'</g>'+
 '<rect x="430" y="120" width="140" height="180" rx="6" fill="'+(night?'#8a7aa8':'#fff3c4')+'" '+IK+' transform="rotate(-3 500 210)"/><circle cx="500" cy="190" r="40" fill="'+(night?'#c9b0e0':'#f2c14e')+'" opacity=".8"/>'+
 '<rect y="560" width="1280" height="160" fill="'+fl+'"/><rect y="556" width="1280" height="10" fill="'+(night?'#4a4458':'#fffaf0')+'"/>'+
 (night?'<circle cx="420" cy="470" r="420" fill="url(#lampg)"/>':'<path d="M760 370L1140 370L900 720L420 720Z" fill="#fff8e0" opacity=".25"/>');}
function deskFg(night){return '<rect x="40" y="520" width="760" height="30" rx="8" fill="'+(night?'#6a4a32':'#b07a45')+'" '+IK+'/><rect x="60" y="550" width="720" height="200" fill="'+(night?'#5a3e2a':'#9a6a3a')+'" '+IK+'/><path d="M180 520l-30-100h120l-30 100z" fill="#ffd98a" '+IK+'/><path d="M210 420v-80l40-20" stroke="'+INKc+'" stroke-width="8" fill="none"/>'+(night?'<circle cx="210" cy="520" r="160" fill="#ffd98a" opacity=".18"/>':'')+'<rect x="420" y="490" width="140" height="30" rx="4" fill="#e9e2d0" '+IK+'/><rect x="600" y="470" width="90" height="50" rx="4" fill="#7fa2ff" '+IK+'/>'}
function courtBg(){return '<defs>'+L('cw',['#6a4a32','#4a3222'])+RG('cl','#ffe2a8',.6)+'</defs><rect width="1280" height="720" fill="url(#cw)"/>'+[...Array(9)].map(function(_,i){return '<rect x="'+(10+i*142)+'" y="60" width="120" height="380" rx="6" fill="#7a5638" stroke="#2a1d14" stroke-opacity=".5" stroke-width="3"/>'}).join('')+
 '<circle cx="640" cy="170" r="90" fill="#d9b45a" '+IK+'/><circle cx="640" cy="170" r="70" fill="#f2d48a" '+IK+'/>'+scales(640,180,.38,'#8a5a32')+
 '<rect x="380" y="300" width="520" height="40" fill="#5a3a22" '+IK+'/><rect x="400" y="340" width="480" height="140" fill="#6a4a2e" '+IK+'/>'+
 '<path d="M150 0L330 0L520 560L250 560Z" fill="#ffe2a8" opacity=".14"/><path d="M950 0L1130 0L1030 560L760 560Z" fill="#ffe2a8" opacity=".1"/>'+
 '<rect y="480" width="1280" height="240" fill="#3e2a1c"/><rect y="476" width="1280" height="8" fill="#8a6a4a"/><ellipse cx="640" cy="600" rx="520" ry="90" fill="url(#cl)"/>'}
function courtFg(){return '<g opacity=".95">'+'<rect x="-20" y="610" width="560" height="40" rx="10" fill="#4a3020" '+IK+'/><rect x="-20" y="650" width="560" height="90" fill="#3a2418" '+IK+'/><rect x="760" y="610" width="560" height="40" rx="10" fill="#4a3020" '+IK+'/><rect x="760" y="650" width="560" height="90" fill="#3a2418" '+IK+'/></g>'}
function benchBg(){return '<defs>'+L('bw',['#3a2a20','#5a3e2a'])+RG('bl','#ffe2a8',.55)+'</defs><rect width="1280" height="720" fill="url(#bw)"/>'+[...Array(11)].map(function(_,i){return '<rect x="'+(i*120-20)+'" y="0" width="100" height="720" fill="#6a4a32" opacity=".45"/>'}).join('')+'<circle cx="640" cy="120" r="300" fill="url(#bl)"/><circle cx="640" cy="110" r="74" fill="#d9b45a" '+IK+'/>'+scales(640,118,.32,'#6a4a2a')}
function benchFg(){return '<path d="M80 470h1120v40H80z" fill="#5a3a22" '+IK+'/><path d="M110 510h1060v230H110z" fill="#4a2e1c" '+IK+'/><path d="M110 520h1060" stroke="#d9b45a" stroke-width="5"/>'+[0,1,2,3].map(function(i){return '<rect x="'+(170+i*250)+'" y="550" width="190" height="150" rx="8" fill="none" stroke="#2a1d14" stroke-opacity=".5" stroke-width="4"/>'}).join('')+'<rect x="900" y="436" width="90" height="34" rx="6" fill="#8a5a32" '+IK+'/>'}
function extBg(){return '<defs>'+L('es',['#3d3266','#b0607a','#f2a07a'])+RG('eg','#ffd08a',.8)+'</defs><rect width="1280" height="720" fill="url(#es)"/><circle cx="980" cy="430" r="260" fill="url(#eg)"/>'+
 '<g fill="#2e2448" opacity=".7">'+[...Array(14)].map(function(_,i){var h=60+((i*47)%110);return '<rect x="'+(i*96)+'" y="'+(440-h)+'" width="70" height="'+h+'"/>'}).join('')+'</g>'+
 '<path d="M300 200L640 100L980 200z" fill="#efe2cf" '+IK+'/><circle cx="640" cy="164" r="22" fill="#d9b45a" '+IK+'/><rect x="300" y="200" width="680" height="26" fill="#efe2cf" '+IK+'/>'+cols(340,240,520,7,92,52).replace(/#fffaf0/g,'#efe2cf').replace(/#e8dcc4/g,'#d8c8b0')+'<rect x="300" y="520" width="680" height="24" fill="#efe2cf" '+IK+'/><path d="M260 544h760v22H260zM220 566h840v22H220zM180 588h920v24H180z" fill="#dccbb0" '+IK+'/>'+
 '<rect y="612" width="1280" height="108" fill="#4a3a52"/>'+lampPost(150,640)+lampPost(1130,640)+'<circle cx="150" cy="390" r="60" fill="#fff3c4" opacity=".35"/><circle cx="1130" cy="390" r="60" fill="#fff3c4" opacity=".35"/>'}
function officeBg(){return '<defs>'+L('ow',['#e6f0f2','#d4e4e8'])+'</defs><rect width="1280" height="720" fill="url(#ow)"/>'+
 '<rect x="720" y="60" width="480" height="330" rx="6" fill="#cfe8ff" '+IK+'/><g fill="#a8c4dc">'+[0,1,2,3,4,5].map(function(i){return '<rect x="'+(740+i*76)+'" y="'+(200+((i*43)%90))+'" width="60" height="'+(190-((i*43)%90))+'"/>'}).join('')+'</g>'+[...Array(10)].map(function(i,k){return '<rect x="720" y="'+(68+k*32)+'" width="480" height="12" fill="#fffaf0" opacity=".9"/>'}).join('')+
 '<path d="M720 390h480L1000 720H380z" fill="#fff" opacity=".18"/>'+clock(560,110)+'<rect x="80" y="120" width="330" height="14" fill="#c9d6dc"/>'+[0,1,2,3,4].map(function(i){return '<rect x="'+(96+i*58)+'" y="'+(70-(i%2)*10)+'" width="44" height="'+(50+(i%2)*10)+'" fill="'+['#7fa2ff','#f39a8e','#5fcaa8','#f2c14e','#b99af2'][i]+'" '+IK+'/>'}).join('')+
 '<rect y="560" width="1280" height="160" fill="#b8a48c"/><rect y="556" width="1280" height="8" fill="#fffaf0"/>'+plant(1220,600,.8,'#7fa2ff')}
function officeFg(){return '<rect x="560" y="500" width="700" height="30" rx="8" fill="#e8b47a" '+IK+'/><rect x="580" y="530" width="660" height="220" fill="#d9a066" '+IK+'/><path d="M900 500l16-120h170l-16 120z" fill="#4a4f5a" '+IK+'/><path d="M914 486l13-94h140l-13 94z" fill="#dff1ff"/>'+stack(640,486,4)}
// ---------- inserts ----------
function phoneInsert(lt){var buzz=lt>.6&&lt<1.1?Math.sin((lt-.6)*90)*4*(1-(lt-.6)/.5):0;var pop=elastic((lt-.6)/.6);
 return '<g transform="translate('+(640+buzz)+' 380)"><path d="M-170 340Q-200 120 -150 40L-120 40L-110 340Z" fill="#e8b890" '+IK+'/>'+
 '<rect x="-160" y="-300" width="320" height="600" rx="40" fill="#1c2030" '+IK+'/><rect x="-146" y="-284" width="292" height="568" rx="30" fill="#f4efe6"/><rect x="-146" y="-284" width="292" height="70" rx="30" fill="#e8dfd0"/><circle cx="-106" cy="-249" r="20" fill="#f39a8e" '+IK+'/><text x="-76" y="-240" font-size="26" font-weight="700" fill="#2a1d14" font-family="Loma">แม่</text><text x="0" y="-180" font-size="20" fill="#8a7a6a" text-anchor="middle" font-family="Loma">22:15</text>'+
 '<g transform="translate(-130 -140)"><rect width="220" height="70" rx="20" fill="#fff" '+IK+'/><text x="18" y="44" font-size="24" fill="#2a1d14" font-family="Loma">กินข้าวยังลูก</text></g>'+
 (lt>.6?'<g transform="translate(-130 -50) scale('+pop+')"><rect width="262" height="110" rx="20" fill="#fff" '+IK+'/><text x="18" y="44" font-size="24" font-weight="700" fill="#2a1d14" font-family="Loma">เรียนนิติฯ จบไป</text><text x="18" y="82" font-size="24" font-weight="700" fill="#2a1d14" font-family="Loma">เป็นทนายเหรอลูก?</text></g>':'')+
 '<path d="M150 360Q170 200 140 120Q130 90 110 100L100 140Q90 60 60 70L56 120Q40 60 10 80L20 200Q0 160 -20 180L40 300L60 360Z" fill="#f0c49a" '+IK+'/><path d="M110 100q20 30 26 60M60 70q16 30 16 60M10 80q16 30 20 70" fill="none" stroke="#c98f66" stroke-width="3"/></g>'}
function licenseInsert(lt){var y=380+60*(1-eo(lt/.7));return '<g transform="translate(640 '+y+') rotate(-3)"><rect x="-300" y="-180" width="600" height="360" rx="16" fill="#f7efdc" '+IK+'/><rect x="-284" y="-164" width="568" height="328" rx="10" fill="none" stroke="#d9b45a" stroke-width="6"/>'+
 '<circle cx="-200" cy="-80" r="56" fill="#d9b45a" '+IK+'/>'+scales(-200,-74,.22,'#8a5a32')+'<text x="-120" y="-96" font-size="38" font-weight="700" fill="#2a1d14" font-family="Loma">ใบอนุญาต</text><text x="-120" y="-50" font-size="30" font-weight="700" fill="#2a1d14" font-family="Loma">ให้เป็นทนายความ</text>'+
 '<rect x="140" y="-110" width="110" height="140" rx="8" fill="#dfe6ee" '+IK+'/><circle cx="195" cy="-60" r="26" fill="#e8b890"/><path d="M155 30q40-50 80 0z" fill="#2f3a56"/>'+
 '<path d="M-250 40h340M-250 80h300M-250 120h220" stroke="#b9ad96" stroke-width="8" stroke-linecap="round"/><text x="140" y="80" font-size="20" fill="#7a6a5a" font-family="Loma">สภาทนายความ</text></g>'+
 '<path d="M180 720Q200 560 300 520L380 560Q330 600 320 720Z" fill="#e8b890" '+IK+'/><path d="M1100 720Q1080 560 980 520L900 560Q950 600 960 720Z" fill="#e8b890" '+IK+'/>'}
function gavelInsert(lt){var a=lt<.35?-50*ease(lt/.35):lt<.5?-50*(1-ease((lt-.35)/.15)):0;return '<g transform="translate(560 420)"><ellipse cx="80" cy="190" rx="200" ry="40" fill="#000" opacity=".3"/><rect x="-10" y="130" width="200" height="60" rx="14" fill="#8a5a32" '+IK+'/><rect x="0" y="120" width="180" height="20" rx="8" fill="#a8744a" '+IK+'/><g transform="translate(-80 0) rotate('+a+' 260 60)">'+gavel(200,60,1.1,0)+'</g></g>'}
function contractInsert(lt){var q=eo((lt-.8)/1.3);return '<rect width="1280" height="720" fill="#9a6a3a"/><g transform="translate(640 380) rotate(-4)"><rect x="-330" y="-300" width="660" height="620" rx="6" fill="#fffdf6" '+IK+'/><text x="-280" y="-230" font-size="34" font-weight="700" fill="#2a1d14" font-family="Loma">สัญญาจ้างบริการ</text>'+
 [0,1,2,3,4,5,6,7,8].map(function(i){var y=-170+i*48;return i===4?'<rect x="-286" y="'+(y-30)+'" width="'+(560*q)+'" height="40" rx="6" fill="#ffd84d" opacity=".85"/><text x="-280" y="'+y+'" font-size="28" font-weight="700" fill="#2a1d14" font-family="Loma">ข้อ 7 ผู้ว่าจ้างบอกเลิกได้ทันทีโดยไม่คืนเงิน</text>':'<path d="M-280 '+(y-10)+'h'+(i%3==2?380:540)+'" stroke="#c9bfa8" stroke-width="12" stroke-linecap="round"/>'}).join('')+
 '<g transform="translate('+(-286+560*q)+' 12) rotate(-30)"><rect x="0" y="-16" width="150" height="34" rx="8" fill="#ffd84d" '+IK+'/><rect x="110" y="-16" width="44" height="34" rx="6" fill="#3a2a12" '+IK+'/><path d="M0 -12l-20 10l20 10z" fill="#e8b020" '+IK+'/><path d="M60 18Q80 90 200 120L240 80Q150 60 120 18z" fill="#f0c8a0" '+IK+'/></g></g>'}
// ---------- cards ----------
var ICS={law:IC.law,jud:IC.jud,pro:IC.pro,off:IC.off};
function icn(k,s){return '<svg viewBox="0 0 40 40" width="'+s+'" height="'+s+'">'+IC[k].replace(/^<svg[^>]*>|<\/svg>$/g,'')+'</svg>'}
function tab(no,en,th,k){return '<div class="tab"><i>'+icn(k,40)+'</i><div><span class="pill">แฟ้มที่ '+no+' · FILE 0'+no+'</span><b>'+th+'</b><small>'+en+'</small></div></div>'}
function data(lab,big,unit){return '<div class="data"><span class="pill">'+lab+'</span><b>'+big+'</b><em>'+unit+'</em></div>'}
function steps(title,arr){return '<div class="steps"><span class="pill">'+title+'</span>'+arr.map(function(a,i){return '<div class="st" data-i="'+i+'"><u>'+(i+1)+'</u><span>'+a+'</span></div>'}).join('')+'</div>'}
// ---------- shots ----------
// cap: [t, start, dur, who]
var SH=[
 {d:5,bg:roomBg(1),blur:1.5,grade:'night',ch:[['fon',{x:900,y:690,s:.62,pose:'hold',prop:'phone',expr:'neutral',gaze:-1}]],fg:deskFg(1),caps:[['คืนก่อนยื่นเลือกคณะ',.5,4.3]],cards:[[data('ตัวละคร · CHARACTER','ฝน','ม.6 · อายุ 17'),.9,'up']],tr:'fade'},
 {d:4.4,bg:roomBg(1),blur:14,grade:'night',ins:phoneInsert,caps:[['แม่ส่งข้อความมา',.3,3.9]],sfx:[[.6,'buzz']]},
 {d:4.2,bg:roomBg(1),blur:9,grade:'night',ch:[['fon',{x:640,y:2190,s:2.6,expr:'worry',gaze:0}]],caps:[['“จบนิติฯ… ต้องเป็นทนายอย่างเดียวเหรอ?”',.3,3.8,'fon']]},
 {d:6.2,bg:roomBg(1),blur:4,grade:'night',ch:[['fon',{x:900,y:1060,s:1.05,expr:'surprise',gaze:-1}]],fg:deskFg(1),m:{x:270,y:290,s:210,at:.3},caps:[['“ไม่ใช่ครับ! มีอย่างน้อย 4 ทาง”',.6,2.9,'m'],['“มาเปิดแฟ้มดูกันทีละอาชีพ”',3.6,2.5,'m']],sfx:[[.3,'pop']]},
 {d:5.6,bg:courtBg(),blur:1,grade:'warm',ch:[['law',{x:520,y:640,s:.58,expr:'neutral',gaze:1}],['cli',{x:700,y:650,s:.56,expr:'worry',gaze:-1}]],fg:courtFg(),fgBlur:5,caps:[['ทนายความ',.6,1.8],['ทำงานแทนลูกความ',2.6,2.8]],cards:[[tab(1,'LAWYER','ทนายความ','law'),.25,'slide']],tr:'fade'},
 {d:6.4,bg:courtBg(),blur:8,grade:'warm',ch:[['law',{x:560,y:2010,s:2.4,expr:'neutral',pose:'talk',gaze:1}]],fg:'<ellipse cx="1180" cy="700" rx="230" ry="300" fill="#c97b5a"/><circle cx="1150" cy="330" r="150" fill="#3a2a20"/>',fgBlur:14,caps:[['“ผมให้คำปรึกษา ร่างสัญญา”',.3,2.9,'law'],['“ร่างคำฟ้อง และว่าความในศาล”',3.3,2.9,'law']]},
 {d:5.6,bg:courtBg(),blur:14,grade:'warm',ins:licenseInsert,caps:[['จะว่าความในศาลได้ ต้องมีใบอนุญาต',.3,2.6],['ที่คนเรียกกันว่า “ตั๋วทนาย”',3,2.5]]},
 {d:7.4,bg:courtBg(),blur:16,grade:'dark',caps:[['ตั๋วทนาย ได้มา 2 ทาง',.3,2.2],['ทางแรก “ตั๋วรุ่น” · ทางที่สอง “ตั๋วปี”',2.7,4.5]],cards:[[data('ทางได้ตั๋ว · ROUTES','2','ทาง'),.3,'up'],[steps('ทางที่ 1 · ตั๋วรุ่น',['สอบภาคทฤษฎี','ฝึกงาน 6 เดือน','สอบภาคปฏิบัติ']),1.2,'steps','left:330px;top:120px'],[steps('ทางที่ 2 · ตั๋วปี',['ฝึกงานในสำนักงาน<br>ทนายความครบ 1 ปี','แล้วค่อยสอบ']),3.0,'steps','left:740px;top:120px']]},
 {d:5.4,bg:benchBg(),blur:1,grade:'warm',ch:[['jud',{x:640,y:980,s:.9,expr:'firm',gaze:0}]],fg:benchFg(),caps:[['ผู้พิพากษา',.6,1.8],['ไม่อยู่ข้างใคร',2.6,2.6]],cards:[[tab(2,'JUDGE','ผู้พิพากษา','jud'),.25,'slide']],tr:'fade'},
 {d:3.4,bg:benchBg(),blur:12,grade:'warm',ins:gavelInsert,caps:[['ฟังทั้งสองฝ่าย แล้วตัดสินตามกฎหมาย',.7,2.6]],cards:[['<div class="onom">ป๊อก!</div>',.5,'pop','left:820px;top:200px']],sfx:[[.5,'knock']]},
 {d:7,bg:benchBg(),blur:8,grade:'warm',ch:[['jud',{x:440,y:1960,s:2.3,expr:'neutral',pose:'talk',gaze:1}]],caps:[['“ทางนี้ยาวที่สุด ต้องผ่าน 3 ด่าน”',.3,3,'jud'],['สนามสอบแยกตามวุฒิ เงื่อนไขอายุ-ประสบการณ์ต่างกัน',3.6,3.3]],cards:[[steps('ด่านสู่ผู้พิพากษา',['จบ ป.ตรี นิติศาสตร์','สอบเนติบัณฑิต','สอบคัดเลือก<br>ผู้ช่วยผู้พิพากษา']),.8,'steps','left:790px;top:110px']]},
 {d:5.2,bg:extBg(),blur:.5,grade:'dusk',ch:[['pro',{x:470,y:610,s:.5,expr:'neutral',pose:'hold',prop:'file',gaze:1}]],caps:[['อัยการ',.6,1.6],['ฟ้องคดีอาญาแทนรัฐ',2.4,2.6]],cards:[[tab(3,'PROSECUTOR','อัยการ','pro'),.25,'slide']],tr:'fade'},
 {d:6.8,bg:extBg(),blur:7,grade:'dusk',ch:[['pro',{x:420,y:1020,s:1.02,expr:'happy',pose:'hold',prop:'file',gaze:1}]],caps:[['“คนเรียกเราว่า ทนายของแผ่นดิน”',.3,2.9,'pro'],['เส้นทางคล้ายผู้พิพากษา',3.4,3.1]],cards:[[steps('ด่านสู่อัยการ',['จบ ป.ตรี นิติศาสตร์','สอบเนติบัณฑิต','สอบคัดเลือก<br>อัยการผู้ช่วย']),3.4,'steps','left:760px;top:110px']]},
 {d:5.4,bg:officeBg(),blur:.5,grade:'cool',ch:[['off',{x:440,y:660,s:.58,expr:'happy',pose:'open',gaze:1}]],fg:officeFg(),caps:[['นิติกร',.6,1.6],['ฝ่ายกฎหมายของหน่วยงานรัฐหรือบริษัท',2.4,2.8]],cards:[[tab(4,'LEGAL OFFICER','นิติกร','off'),.25,'slide']],tr:'fade'},
 {d:5.6,blur:0,grade:'cool',ins:contractInsert,caps:[['ตรวจสัญญา ร่างระเบียบ ดูเรื่องร้องเรียน',.3,2.7],['ส่วนใหญ่ไม่ต้องขึ้นศาล',3.2,2.2]]},
 {d:4.8,bg:officeBg(),blur:8,grade:'cool',ch:[['off',{x:720,y:2010,s:2.4,expr:'happy',gaze:-1}]],caps:[['“นิติกรรัฐ ต้องสอบตามที่หน่วยงานประกาศรับ”',.3,4.2,'off']]},
 {d:8.4,bg:roomBg(0),blur:3,grade:'morning',ch:[['fon',{x:420,y:1060,s:1.05,expr:'happy',gaze:1}]],m:{x:150,y:320,s:170},caps:[['“เลือกได้ตั้ง 4 ทางเลยนี่นา”',.4,2.6,'fon'],['ทนาย · ผู้พิพากษา · อัยการ · นิติกร',3.4,4.6]],cards:[['<div class="sum"><span class="pill">สรุปแฟ้มคดี · SUMMARY</span>'+[['law','ทนายความ','อยู่ข้างลูกความ · ต้องมีตั๋วทนาย'],['jud','ผู้พิพากษา','ตัดสินคดี · เนติฯ + สอบผู้ช่วยฯ'],['pro','อัยการ','ฟ้องคดีแทนรัฐ · เนติฯ + สอบอัยการผู้ช่วย'],['off','นิติกร','กฎหมายในองค์กร · สอบตามหน่วยงาน']].map(function(r,i){return '<div class="sr" data-i="'+i+'"><i style="background:'+COL[r[0]]+'">'+icn(r[0],30)+'</i><b>'+r[1]+'</b><span>'+r[2]+'</span></div>'}).join('')+'</div>',2.9,'steps','left:700px;top:118px']],tr:'fade'},
 {d:6,fin:1,grade:'none',caps:[],tr:'fade'}
];
// ---------- build ----------
var T=0;SH.forEach(function(s){s.start=T;T+=s.d;s.end=T});var TOTAL=T;
var ink=document.getElementById('ink');
function uid(str,i){return str.replace(/id="([\w-]+)"/g,'id="$1_'+i+'"').replace(/url\(#([\w-]+)\)/g,'url(#$1_'+i+')')}
var GR={night:'linear-gradient(180deg,rgba(20,30,70,.35),rgba(10,10,30,.25))',warm:'linear-gradient(180deg,rgba(255,190,110,.18),rgba(60,30,10,.25))',dark:'linear-gradient(180deg,rgba(0,0,0,.45),rgba(0,0,0,.55))',dusk:'linear-gradient(180deg,rgba(80,40,120,.22),rgba(255,140,90,.12))',cool:'linear-gradient(180deg,rgba(120,170,220,.12),rgba(20,40,60,.15))',morning:'linear-gradient(180deg,rgba(255,230,170,.18),rgba(255,200,150,.08))',none:'none'};
SH.forEach(function(s,i){var el=document.createElement('section');el.className='sh';var h='';
 if(s.fin){h='<div class="endc"><div class="ser">ซีรีส์ · เส้นทางสู่ทนาย ฉบับไม่มีพื้นฐาน</div><div class="ept">ตอนที่ 1<br><b>4 อาชีพกฎหมาย<br>ต่างกันยังไง?</b></div><div class="nx"><span class="pill">ตอนต่อไป · EP.2</span><b>เรียนนิติศาสตร์ 4 ปี เรียนอะไรบ้าง</b></div><div class="lib">อ่านกฎหมายจริงฟรี · vellumcheck.com/library</div><div class="dis">ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ขั้นตอนและคุณสมบัติให้ตรวจกับประกาศล่าสุดของสภาทนายความ สำนักงานศาลยุติธรรม และสำนักงานอัยการสูงสุด</div></div>';}
 else{
  if(s.bg)h+='<div class="L" style="filter:blur('+(s.blur||0)+'px);inset:-30px">'+SV(uid(s.bg,i)).replace('<svg ','<svg style="position:absolute;left:30px;top:30px" ')+'</div>';
  h+='<div class="L dyn"></div>';
  if(s.fg)h+='<div class="L" style="filter:blur('+(s.fgBlur||0)+'px)">'+SV(uid(s.fg,i))+'</div>';
  h+='<div class="L grade" style="background:'+GR[s.grade||'none']+'"></div><div class="L vig"></div>';
  (s.cards||[]).forEach(function(c,j){h+='<div class="cd k-'+c[2]+'" data-at="'+c[1]+'" style="'+(c[3]||'')+'">'+c[0]+'</div>'});
 }
 el.innerHTML=h;ink.appendChild(el);s.el=el;s.dyn=el.querySelector('.dyn');s.cds=[].slice.call(el.querySelectorAll('.cd'));
 if(s.m){s.mk=''}
});
var CAP=document.getElementById('cap'),BLK=document.getElementById('blk');
function mascotSvg(s,mo,eye){var b=mbody(s.armM||'wave','none','',s.m.s);return b.replace('<g class="vf"></g>','<g class="vf">'+face(eye,mo,'happy')+'</g>')}
function seek(t0){var t=Math.floor(t0*12+1e-6)/12;var capT='',capO=0,blk=0;
 SH.forEach(function(s,i){var vis=t0>=s.start&&t0<s.end;s.el.style.visibility=vis?'visible':'hidden';if(!vis)return;var lt=t-s.start,lt0=t0-s.start;
  var nx=SH[i+1];if(nx&&nx.tr==='fade'&&s.end-t0<.3)blk=Math.max(blk,1-(s.end-t0)/.3);if(s.tr==='fade'&&lt0<.35&&i>0)blk=Math.max(blk,1-lt0/.35);if(i===0&&lt0<.6)blk=Math.max(blk,1-lt0/.6);
  if(i===SH.length-1&&s.end-t0<1)blk=Math.max(blk,1-(s.end-t0));
  // captions
  (s.caps||[]).forEach(function(c){if(lt0>=c[1]&&lt0<c[1]+c[2]){capT=c[0];capO=Math.min(K((lt0-c[1])/.15),K((c[1]+c[2]-lt0)/.15))}});
  if(s.fin)return;
  // dynamic layer: characters + inserts + mascot
  var o='';
  (s.ch||[]).forEach(function(c,ci){var base=CH[c[0]],p=Object.assign({},base,c[1]);var mo=0;(s.caps||[]).forEach(function(cp){if(cp[3]===c[0]&&lt>=cp[1]&&lt<cp[1]+cp[2])mo=mouthAt(cp[0],lt-cp[1])});p.mouth=mo;p.blink=((t+i*.7+ci*1.3)%3.6)<.12;o+=human(p)});
  if(s.ins)o+=s.ins(lt);
  s.dyn.innerHTML=SV(o);
  if(s.m){var mo2=0;(s.caps||[]).forEach(function(cp){if(cp[3]==='m'&&lt>=cp[1]&&lt<cp[1]+cp[2])mo2=mouthAt(cp[0],lt-cp[1])});var pin=elastic((lt-(s.m.at||0))/.7);var eye=((t+.4)%3.3)<.12?'closed':(mo2?'open':'happy');
   var key=mo2+eye;if(!s.mEl){s.mEl=document.createElement('div');s.mEl.className='mm';s.mEl.style.left=s.m.x+'px';s.mEl.style.top=s.m.y+'px';s.dyn.parentNode.insertBefore(s.mEl,s.dyn.nextSibling)}
   if(key!==s.mk){s.mEl.innerHTML=mbody(lt<3.6&&s.m.at!=null?'cheer':'open','none','',s.m.s);s.mEl.querySelector('.vf').innerHTML=face(eye,mo2,'happy');s.mk=key+(lt<3.6?'a':'b')}
   s.mEl.style.transform='scale('+(lt<(s.m.at||0)?0:pin)+')';s.mEl.style.opacity=lt<(s.m.at||0)?0:1}
  // cards
  s.cds.forEach(function(e){var at=+e.dataset.at,k=e.className.match(/k-(\w+)/)[1],p=lt-at;if(p<0){e.style.opacity=0;return}e.style.opacity=1;
   if(k==='slide'){var q=eo(p/.6);e.style.transform='translateX('+(-60*(1-q))+'px)';e.style.opacity=K(p/.3)}
   else if(k==='up'){var q2=eo(p/.6);e.style.transform='translateY('+(40*(1-q2))+'px)';e.style.opacity=K(p/.3)}
   else if(k==='pop'){e.style.transform='scale('+elastic(p/.6)+') rotate(-6deg)'}
   else if(k==='steps'){var q3=eo(p/.5);e.style.transform='translateY('+(30*(1-q3))+'px)';e.style.opacity=K(p/.3);[].forEach.call(e.querySelectorAll('[data-i]'),function(r){var pi=p-.5-(+r.dataset.i)*.55;r.style.opacity=pi<0?0:K(pi/.25);r.style.transform='translateX('+(pi<0?-20:-20*(1-eo(pi/.4)))+'px)'})}
  });
 });
 CAP.innerHTML=capT?'<span>'+capT+'</span>':'';CAP.style.opacity=capO;BLK.style.opacity=blk;
}
var SFX=[];SH.forEach(function(s){(s.sfx||[]).forEach(function(x){SFX.push([s.start+x[0],x[1]])});(s.cards||[]).forEach(function(c){SFX.push([s.start+c[1],c[2]==='pop'?'thump':'paper']);if(c[2]==='steps'){var n=(c[0].match(/data-i=/g)||[]).length;for(var j=0;j<n;j++)SFX.push([s.start+c[1]+.5+j*.55,'tick'])}});if(s.tr==='fade')SFX.push([s.start,'swish'])});
window.CLIP={total:TOTAL,scenes:SH.map(function(s){return{start:s.start,end:s.end}}),sfx:SFX.sort(function(a,b){return a[0]-b[0]})};
seek(0);
