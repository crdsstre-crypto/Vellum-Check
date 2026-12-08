// ===== EP1 "ไฟล์คดี" cinematic story =====
var INKc='#2a1d14';
function plain(t){return t.replace(/<[^>]+>/g,'')}
function K(x){return x<0?0:x>1?1:x}
function ease(x){x=K(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}
function eo(x){x=K(x);return 1-Math.pow(1-x,3)}
function back(x){var c=1.6;x=K(x);return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}
function elastic(x){if(x<=0)return 0;if(x>=1)return 1;return 1-Math.exp(-6.5*x)*Math.cos(x*Math.PI*3.4)}
function mouthAt(text,tl){var P=plain(text||'').replace(/[“”"]/g,'');if(!P||tl<0.05)return 0;var i=Math.floor(tl*12);if(i>=P.length)return 0;var c=P[i];if(/[\s!?.,…]/.test(c))return 0;var h=(i*7+c.charCodeAt(0))%6;return h<2?2:h<5?1:0}
function SV(inner){return '<svg viewBox="0 0 1280 720" width="1280" height="720">'+inner+'</svg>'}
function L(id,stops,x2,y2){return '<linearGradient id="'+id+'" x1="0" y1="0" x2="'+(x2==null?0:x2)+'" y2="'+(y2==null?1:y2)+'">'+stops.map(function(s,i){return '<stop offset="'+(i/(stops.length-1))+'" stop-color="'+s+'"/>'}).join('')+'</linearGradient>'}
function RG(id,c,o){return '<radialGradient id="'+id+'"><stop offset="0" stop-color="'+c+'" stop-opacity="'+o+'"/><stop offset="1" stop-color="'+c+'" stop-opacity="0"/></radialGradient>'}
var IK='stroke="'+INKc+'" stroke-width="3" stroke-linejoin="round"';
// ---------- characters ----------
var CH={
 fon:{outfit:'student',hair:'bob',hairC:'#3a2418',lash:1},
 law:{outfit:'robe',hair:'short',skin:'#e8b890',skinS:'#c98f66'},
 cli:{outfit:'casual',hair:'short',top:'#c97b5a',hairC:'#3a2a20'},
 jud:{outfit:'judge',hair:'bun',hairC:'#a0a0a0',browC:'#7a7a7a',glasses:1,skin:'#f0c8a0',lash:1},
 pro:{outfit:'suit',hair:'side',jacket:'#3b3f4a',tie:'#2f5a8a',skin:'#d9a57a',skinS:'#b98258'},
 off:{outfit:'office',hair:'pony',hairC:'#4a2a1a',top:'#d6e8f5',lash:1}
};
// ---------- backgrounds ----------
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
// ---------- cards ----------
var ICS={law:IC.law,jud:IC.jud,pro:IC.pro,off:IC.off};
function icn(k,s){return '<svg viewBox="0 0 40 40" width="'+s+'" height="'+s+'">'+IC[k].replace(/^<svg[^>]*>|<\/svg>$/g,'')+'</svg>'}
function tab(no,en,th,k){return '<div class="tab"><i>'+icn(k,40)+'</i><div><span class="pill">แฟ้มที่ '+no+' · FILE 0'+no+'</span><b>'+th+'</b><small>'+en+'</small></div></div>'}
function data(lab,big,unit){return '<div class="data"><span class="pill">'+lab+'</span><b>'+big+'</b><em>'+unit+'</em></div>'}
function steps(title,arr,ts,note){return '<div class="steps"'+(ts?' data-ts="'+ts.join(',')+'"':'')+'><span class="pill">'+title+'</span>'+arr.map(function(a,i){return '<div class="st" data-i="'+i+'"><u>'+(i+1)+'</u><span>'+a+'</span></div>'}).join('')+(note?'<div class="nt2" data-i="'+arr.length+'"><span>'+note+'</span></div>':'')+'</div>'}
// ---------- shots ----------
// cap: [t, start, dur, who]
var SH=[
 {d:5,bg:roomBg(1),blur:.6,grade:'night',ch:[['fon',{x:900,y:690,s:.62,pose:'hold',prop:'phone',expr:'neutral',gaze:-1}]],fg:deskFg(1),caps:[{vo:'v1a',parts:['คืนก่อนยื่นเลือกคณะ…','ฝน นักเรียน ม.6 ยังตัดสินใจไม่ได้'],at:.4}],cards:[[data('ตัวละคร · CHARACTER','ฝน','ม.6 · อายุ 17'),.9,'up']],tr:'fade'},
 {d:4.4,bg:roomBg(1),blur:14,grade:'night',ins:phoneInsert,caps:[{vo:'v1b',parts:['แล้วแม่ก็ส่งข้อความมา'],at:1.4}],sfx:[[1.3,'buzz']]},
 {d:4.2,bg:roomBg(1),blur:5,grade:'night',ch:[['fon',{x:640,y:2190,s:2.6,expr:'worry',gaze:0}]],caps:[{vo:'v2',who:'fon',parts:['“จบนิติฯ… ต้องเป็นทนายอย่างเดียวเหรอ?”'],at:.3}]},
 {d:6.2,bg:roomBg(1),blur:2.5,grade:'night',ch:[['fon',{x:900,y:1060,s:1.05,expr:'surprise',gaze:-1}]],fg:deskFg(1,1),m:{x:250,y:290,s:210,at:.3},caps:[{vo:'v3',who:'m',parts:['“ไม่ใช่ครับ! มีอย่างน้อย 4 ทาง”'],at:.6},{vo:'v4',who:'m',parts:['“มาเปิดแฟ้มดูกันทีละอาชีพ”']}],sfx:[[.3,'pop']]},
 {d:5.6,bg:courtBg(),blur:1,grade:'warm',ch:[['law',{x:520,y:640,s:.58,expr:'neutral',gaze:1}],['cli',{x:700,y:650,s:.56,expr:'worry',gaze:-1}]],fg:courtFg(),fgBlur:5,caps:[{vo:'v5',parts:['แฟ้มที่ 1… ทนายความ','ทำงานแทนลูกความ'],at:.5}],cards:[[tab(1,'LAWYER','ทนายความ','law'),.25,'slide']],tr:'fade'},
 {d:6.4,bg:courtBg(),blur:4.5,grade:'warm',ch:[['law',{x:560,y:2010,s:2.4,expr:'neutral',pose:'talk',gaze:1}]],fg:'<ellipse cx="1180" cy="700" rx="230" ry="300" fill="#c97b5a"/><circle cx="1150" cy="330" r="150" fill="#3a2a20"/>',fgBlur:14,caps:[{vo:'v6',who:'law',parts:['“ผมให้คำปรึกษา ร่างสัญญา”','“ร่างคำฟ้อง และว่าความในศาล”'],at:.3}]},
 {d:5.6,bg:courtBg(),blur:14,grade:'warm',ins:licenseInsert,caps:[{vo:'v7',parts:['จะว่าความในศาลได้ ต้องมีใบอนุญาตจากสภาทนายความ','ที่คนเรียกกันว่า “ตั๋วทนาย”'],at:.3}]},
 {d:7.4,bg:courtBg(),blur:9,grade:'dark',caps:[{vo:'v8',parts:['ตั๋วทนายได้มา 2 ทาง','“ตั๋วรุ่น” สอบก่อน แล้วฝึกงาน 6 เดือน','“ตั๋วปี” ฝึกงานให้ครบ 1 ปี แล้วค่อยสอบ'],at:.3}],cards:[[data('ทางได้ตั๋ว · ROUTES','2','ทาง'),.3,'up'],[steps('ทางที่ 1 · ตั๋วรุ่น (อบรมวิชาว่าความ)',['อบรม + สอบภาคทฤษฎี','ฝึกงาน 6 เดือนขึ้นไป','สอบภาคปฏิบัติ']),'c0+2.5','steps','left:330px;top:120px'],[steps('ทางที่ 2 · ตั๋วปี',['ฝึกงานในสำนักงาน<br>ทนายความ 1 ปีขึ้นไป','แล้วค่อยสอบ']),'c0+6.2','steps','left:740px;top:120px']]},
 {d:5.4,bg:benchBg(),blur:1,grade:'warm',ch:[['jud',{x:640,y:980,s:.9,expr:'firm',gaze:0}]],fg:benchFg(),caps:[{vo:'v9',parts:['แฟ้มที่ 2… ผู้พิพากษา','คนที่ไม่อยู่ข้างใคร'],at:.5}],cards:[[tab(2,'JUDGE','ผู้พิพากษา','jud'),.25,'slide']],tr:'fade'},
 {d:3.4,dmin:3.4,bg:benchBg(),blur:12,grade:'warm',ins:gavelInsert,caps:[{vo:'v10',parts:['ฟังทั้งสองฝ่าย แล้วตัดสินตามกฎหมาย'],at:.8}],cards:[['<div class="onom">ป๊อก!</div>',.56,'pop','left:860px;top:150px']],sfx:[[.55,'knock']]},
 {d:7,bg:benchBg(),blur:4.5,grade:'warm',ch:[['jud',{x:440,y:1960,s:2.3,expr:'neutral',pose:'talk',gaze:1}]],caps:[{vo:'v11',who:'jud',parts:['“ทางนี้ยาวที่สุด ต้องผ่าน 3 ด่าน”'],at:.3},{vo:'v12',parts:['สนามสอบแยกตามวุฒิ เงื่อนไขต่างกันไป']}],cards:[[steps('ด่านสู่ผู้พิพากษา',['จบ ป.ตรี นิติศาสตร์','สอบเนติบัณฑิต','สอบคัดเลือก<br>ผู้ช่วยผู้พิพากษา'],null,'* อายุและประสบการณ์ที่ต้องมี<br>ต่างกันตามสนามสอบ'),.8,'steps','left:790px;top:132px']]},
 {d:5.2,bg:extBg(),blur:.5,grade:'dusk',ch:[['pro',{x:470,y:610,s:.5,expr:'neutral',pose:'hold',prop:'file',gaze:1}]],caps:[{vo:'v13',parts:['แฟ้มที่ 3… อัยการ','ฟ้องคดีอาญาแทนรัฐ'],at:.5}],cards:[[tab(3,'PROSECUTOR','อัยการ','pro'),.25,'slide'],[steps('งานของอัยการ',['ฟ้องคดีอาญาแทนรัฐ','ว่าต่าง แก้ต่างคดีให้รัฐ','รักษาผลประโยชน์ของรัฐ'],[.35,.85,1.35]),'c0+1.3','steps','left:790px;top:150px']],tr:'fade'},
 {d:6.8,bg:extBg(),blur:4,grade:'dusk',ch:[['pro',{x:420,y:1020,s:1.02,expr:'happy',pose:'hold',prop:'file',gaze:1}]],caps:[{vo:'v14',who:'pro',parts:['“คนเรียกเราว่า ทนายของแผ่นดิน”'],at:.3},{vo:'v15',parts:['เส้นทางคล้ายผู้พิพากษา','เนติบัณฑิต แล้วสอบคัดเลือกอัยการผู้ช่วย']}],cards:[[steps('ด่านสู่อัยการ',['จบ ป.ตรี นิติศาสตร์','สอบเนติบัณฑิต','สอบคัดเลือก<br>อัยการผู้ช่วย'],null,'* มีเงื่อนไขอายุและประสบการณ์<br>ตามประกาศรับสมัคร'),'c1','steps','left:760px;top:132px']]},
 {d:5.4,bg:officeBg(),blur:.5,grade:'cool',ch:[['off',{x:440,y:660,s:.58,expr:'happy',pose:'open',gaze:1}]],fg:officeFg(),caps:[{vo:'v16',parts:['แฟ้มที่ 4… นิติกร','ฝ่ายกฎหมายของหน่วยงานรัฐหรือบริษัท'],at:.5}],cards:[[tab(4,'LEGAL OFFICER','นิติกร','off'),.25,'slide']],tr:'fade'},
 {d:5.6,blur:0,grade:'cool',ins:contractInsert,caps:[{vo:'v17',parts:['ตรวจสัญญา ร่างระเบียบ ดูเรื่องร้องเรียน','ส่วนใหญ่ไม่ต้องขึ้นศาล'],at:.3}]},
 {d:4.8,bg:officeBg(),blur:4.5,grade:'cool',ch:[['off',{x:720,y:2010,s:2.4,expr:'happy',gaze:-1}]],caps:[{vo:'v18',who:'off',parts:['“นิติกรรัฐ ต้องสอบตามที่หน่วยงานประกาศรับนะ”'],at:.3}]},
 {d:8.4,bg:roomBg(0),blur:3,grade:'morning',ch:[['fon',{x:420,y:1060,s:1.05,expr:'happy',gaze:1}]],m:{x:150,y:320,s:170},caps:[{vo:'v19',who:'fon',parts:['“เลือกได้ตั้ง 4 ทางเลยนี่นา”'],at:.4},{vo:'v20',parts:['ทนาย · ผู้พิพากษา · อัยการ · นิติกร','ทางไหนที่ใช่สำหรับคุณ?']}],cards:[['<div class="sum"><span class="pill">สรุปแฟ้มคดี · SUMMARY</span>'+[['law','ทนายความ','อยู่ข้างลูกความ · ต้องมีตั๋วทนาย'],['jud','ผู้พิพากษา','ตัดสินคดี · เนติฯ + สอบผู้ช่วยฯ'],['pro','อัยการ','ฟ้องคดีแทนรัฐ · เนติฯ + สอบอัยการผู้ช่วย'],['off','นิติกร','กฎหมายในองค์กร · สอบตามหน่วยงาน']].map(function(r,i){return '<div class="sr" data-i="'+i+'"><i style="background:'+COL[r[0]]+'">'+icn(r[0],30)+'</i><b>'+r[1]+'</b><span>'+r[2]+'</span></div>'}).join('')+'</div>','c1','steps','left:700px;top:118px']],tr:'fade'},
 {d:6,dmin:6,fin:1,grade:'none',caps:[],tr:'fade'}
];
// ---------- voice timeline ----------
SH.forEach(function(s){var cur=0,out=[];(s.caps||[]).forEach(function(c,ci){var V=VO[c.vo];var st=Math.max(c.at!=null?c.at:0,cur+(ci?0.3:0));c.st=st;
  var n=c.parts.length,segs=V.segs,tot=c.parts.reduce(function(a,p){return a+plain(p).length},0),acc=0,b=[0];
  for(var k=0;k<n-1;k++){acc+=plain(c.parts[k]).length;var tg=acc/tot*V.dur,best=null;for(var si=1;si<segs.length;si++){var bb=(segs[si-1][1]+segs[si][0])/2;if(best===null||Math.abs(bb-tg)<Math.abs(best-tg))best=bb}b.push(best==null?tg:best)}
  b.push(V.dur+.3);for(var k2=0;k2<n;k2++)out.push([c.parts[k2],st+b[k2],b[k2+1]-b[k2],c.who,c.vo,st]);cur=st+V.dur});
 s.capsC=out;if(out.length)s.d=Math.max(s.dmin||2.6,cur+.75);
 (s.cards||[]).forEach(function(cd){if(typeof cd[1]==='string'){var m=cd[1].match(/^c(\d+)([+-][\d.]+)?$/);cd[1]=s.caps[+m[1]].st+(m[2]?+m[2]:0)}});
});
// ---------- build ----------
var T=0;SH.forEach(function(s){s.start=T;T+=s.d;s.end=T});var TOTAL=T;
var ink=document.getElementById('ink');
function uid(str,i){return str.replace(/id="([\w-]+)"/g,'id="$1_'+i+'"').replace(/url\(#([\w-]+)\)/g,'url(#$1_'+i+')')}
var GR={night:'linear-gradient(180deg,rgba(20,30,70,.2),rgba(10,10,30,.12))',warm:'linear-gradient(180deg,rgba(255,200,120,.14),rgba(60,30,10,.12))',dark:'linear-gradient(180deg,rgba(0,0,0,.28),rgba(0,0,0,.38))',dusk:'linear-gradient(180deg,rgba(80,40,120,.22),rgba(255,140,90,.12))',cool:'linear-gradient(180deg,rgba(120,170,220,.12),rgba(20,40,60,.15))',morning:'linear-gradient(180deg,rgba(255,230,170,.18),rgba(255,200,150,.08))',none:'none'};
SH.forEach(function(s,i){var el=document.createElement('section');el.className='sh';var h='';
 if(s.fin){h='<div class="endc"><div class="ser">ซีรีส์ · เส้นทางสู่ทนาย ฉบับไม่มีพื้นฐาน</div><div class="ept">ตอนที่ 1<br><b>4 อาชีพกฎหมาย<br>ต่างกันยังไง?</b></div><div class="nx"><span class="pill">ตอนต่อไป · EP.2</span><b>เรียนนิติศาสตร์ 4 ปี เรียนอะไรบ้าง</b></div><div class="lib">อ่านกฎหมายจริงฟรี · vellumcheck.com/library</div><div class="dis">ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย · ขั้นตอนและคุณสมบัติให้ตรวจกับประกาศล่าสุดของสภาทนายความ สำนักงานศาลยุติธรรม และสำนักงานอัยการสูงสุด</div></div>';}
 else{
  if(s.bg)h+='<div class="L" style="filter:blur('+(s.blur||0)+'px) saturate(1.18) contrast(1.05);inset:-30px">'+SV(uid(s.bg,i)).replace('<svg ','<svg style="position:absolute;left:30px;top:30px" ')+'</div>';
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
function voMouth(s,who,lt){var m=0;(s.capsC||[]).forEach(function(cp){if(cp[3]===who&&lt>=cp[5]){var V=VO[cp[4]],i=Math.floor((lt-cp[5])*12);if(i<V.env.length){var lv=V.env[i];m=lv>.6?2:lv>.22?1:0}}});return m}
function seek(t0){var t=Math.floor(t0*12+1e-6)/12;var capT='',capO=0,blk=0;
 SH.forEach(function(s,i){var vis=t0>=s.start&&t0<s.end;s.el.style.visibility=vis?'visible':'hidden';if(!vis)return;var lt=t-s.start,lt0=t0-s.start;
  var nx=SH[i+1];if(nx&&nx.tr==='fade'&&s.end-t0<.3)blk=Math.max(blk,1-(s.end-t0)/.3);if(s.tr==='fade'&&lt0<.35&&i>0)blk=Math.max(blk,1-lt0/.35);if(i===0&&lt0<.6)blk=Math.max(blk,1-lt0/.6);
  if(i===SH.length-1&&s.end-t0<1)blk=Math.max(blk,1-(s.end-t0));
  // captions
  (s.capsC||[]).forEach(function(c){if(lt0>=c[1]&&lt0<c[1]+c[2]){capT=c[0];capO=Math.min(K((lt0-c[1])/.15),K((c[1]+c[2]-lt0)/.15))}});
  if(s.fin)return;
  // dynamic layer: characters + inserts + mascot
  var o='';
  (s.ch||[]).forEach(function(c,ci){var base=CH[c[0]],p=Object.assign({},base,c[1]);var mo=voMouth(s,c[0],lt);p.mouth=mo;p.blink=((t+i*.7+ci*1.3)%3.6)<.12;o+=human(p)});
  if(s.ins)o+=s.ins(lt);
  if(s.m&&s.m.at!=null)o+=burst(s.m.x+s.m.s/2,s.m.y+s.m.s*.55,(lt-s.m.at-.1)/.8,10,s.m.s*.45,1,null,.4);
  s.dyn.innerHTML=SV(o);
  if(s.m){var mo2=voMouth(s,'m',lt);var pin=back((lt-(s.m.at||0))/.45);var eye=((t+.4)%3.3)<.12?'closed':(mo2?'open':'happy');
   var key=mo2+eye;if(!s.mEl){s.mEl=document.createElement('div');s.mEl.className='mm';s.mEl.style.left=s.m.x+'px';s.mEl.style.top=s.m.y+'px';s.dyn.parentNode.insertBefore(s.mEl,s.dyn.nextSibling)}
   if(key!==s.mk){s.mEl.innerHTML=mbody(lt<3.6&&s.m.at!=null?'cheer':'open','none','',s.m.s);s.mEl.querySelector('.vf').innerHTML=face(eye,mo2,'happy');s.mk=key+(lt<3.6?'a':'b')}
   s.mEl.style.transform='scale('+(lt<(s.m.at||0)?0:pin)+')';s.mEl.style.opacity=lt<(s.m.at||0)?0:1}
  // cards
  s.cds.forEach(function(e){var at=+e.dataset.at,k=e.className.match(/k-(\w+)/)[1],p=lt-at;if(p<0){e.style.opacity=0;return}e.style.opacity=1;
   var wipe=function(d){var q=eo(p/d);(e.firstElementChild||e).style.clipPath='inset(-40px '+(100-100*q).toFixed(1)+'% -40px -40px)';return q};
   if(k==='slide'||k==='up'){var q=wipe(.6);e.style.transform='translateX('+(-16*(1-q)).toFixed(1)+'px)'}
   else if(k==='pop'){var q4=back(p/.4);e.style.transform='scale('+q4.toFixed(3)+') rotate('+(-18+12*K(p/.4)).toFixed(1)+'deg)';e.style.opacity=K(p/.12)}
   else if(k==='steps'){wipe(.6);var TS=e.firstElementChild&&e.firstElementChild.dataset.ts?e.firstElementChild.dataset.ts.split(',').map(Number):null;[].forEach.call(e.querySelectorAll('[data-i]'),function(r){var ii=+r.dataset.i,pi=p-(TS&&TS[ii]!=null?TS[ii]:.45+ii*.55);r.style.opacity=pi<0?0:K(pi/.2);var u=r.querySelector('u,i');if(u)u.style.transform='scale('+(pi<0?0:back(pi/.35)).toFixed(3)+')';var sp=r.querySelector('span');if(sp)sp.style.clipPath='inset(-10px '+(pi<0?100:100-100*eo(pi/.45)).toFixed(1)+'% -10px -10px)'})}
  });
 });
 CAP.innerHTML=capT?'<span>'+capT+'</span>':'';CAP.style.opacity=capO;BLK.style.opacity=blk;
}
var SFX=[];SH.forEach(function(s){(s.sfx||[]).forEach(function(x){SFX.push([s.start+x[0],x[1]])});(s.cards||[]).forEach(function(c){SFX.push([s.start+c[1],c[2]==='pop'?'thump':'paper']);if(c[2]==='steps'){var n=(c[0].match(/class="st"/g)||[]).length,tm=c[0].match(/data-ts="([^"]+)"/),TS=tm?tm[1].split(',').map(Number):null;for(var j=0;j<n;j++)SFX.push([s.start+c[1]+(TS?TS[j]+.05:.5+j*.55),'tick'])}});if(s.tr==='fade')SFX.push([s.start,'swish'])});
var VOP=[];SH.forEach(function(s){(s.caps||[]).forEach(function(c){VOP.push([s.start+c.st,c.vo])})});
window.CLIP={vo:VOP,total:TOTAL,scenes:SH.map(function(s){return{start:s.start,end:s.end}}),sfx:SFX.sort(function(a,b){return a[0]-b[0]})};
seek(0);
