// ===== EP5 "อ่านคำพิพากษาศาลฎีกา" =====
// ---------- ห้องคอมพิวเตอร์คณะ (ห้องสมุด) ----------
function monitor(x,y,s,on){return '<g transform="translate('+x+' '+y+') scale('+s+')"><rect x="-70" y="-100" width="140" height="92" rx="8" fill="#3b4250" '+IKs+'/><rect x="-62" y="-92" width="124" height="76" rx="4" fill="'+(on?'#dff1ff':'#5a6270')+'"/>'+(on?'<path d="M-52 -80h70M-52 -68h96M-52 -56h80M-52 -44h90M-52 -32h60" stroke="#9fb8d0" stroke-width="5" stroke-linecap="round"/>':'')+'<path d="M-10 -8h20l6 18h-32z" fill="#6a7280" '+IKs+'/><rect x="-36" y="8" width="72" height="8" rx="3" fill="#6a7280" stroke="#2a1d14" stroke-width="2.5"/></g>'}
function labBg(eve){var o='<defs>'+L('lbw',eve?['#e8c4a8','#d6a888']:['#eef0e8','#dfe3d6'])+L('lbs',eve?['#7a6aa8','#f29a7a','#ffd29a']:['#a9dcff','#e3f4ff','#fff6dc'])+RG('lbl',eve?'#ffc890':'#fff6d8',.55)+'</defs><rect width="1280" height="720" fill="url(#lbw)"/>';
 o+='<rect x="760" y="60" width="460" height="320" rx="10" fill="url(#lbs)" '+IKs+'/>'+(eve?'<circle cx="1000" cy="330" r="50" fill="#fff0c0"/>':cloud2(880,140,.6))+'<g transform="translate(990 380) scale(.55)">'+lushTree(-200,0,.9)+lushTree(220,0,.8,'#86c472','#5f9f55','#b4e096')+'</g><path d="M990 60v320M760 220h460" stroke="#fffaf0" stroke-width="10"/><rect x="760" y="60" width="460" height="320" rx="10" fill="none" '+IKs+'/><rect x="750" y="376" width="480" height="14" rx="4" fill="#e8dcc6" '+IKs+'/>';
 o+='<path d="M780 380L1200 380 1290 720 600 720z" fill="'+(eve?'#ffc890':'#fff6d0')+'" opacity=".22"/>';
 o+=bookcase(60,110).replace('ห้องอ่านหนังสือ 24 ชม.','ตำรากฎหมาย');
 o+='<rect x="430" y="90" width="260" height="56" rx="10" fill="#2f5a8a" '+IKs+'/>'+txt(560,127,'ห้องสืบค้น · คณะนิติฯ',22,'#fff3c4');
 o+='<rect y="430" width="1280" height="34" fill="#c9a77e" '+IKs+'/><rect y="464" width="1280" height="256" fill="#8a6a4e"/>';
 o+=monitor(470,430,.9,1)+monitor(650,430,.9,0)+monitor(1150,430,.85,1);
 o+='<circle cx="640" cy="300" r="440" fill="url(#lbl)"/>';return o}
function laptopFg(x,y){return '<g transform="translate('+x+' '+y+')"><path d="M-150 0h300l30 24h-360z" fill="#c4ccd6" '+IKs+'/><rect x="-130" y="-170" width="260" height="170" rx="10" fill="#3b4250" '+IKs+'/><rect x="-118" y="-158" width="236" height="146" rx="4" fill="#dff1ff"/><rect x="-108" y="-148" width="120" height="14" rx="4" fill="#9e3b2e"/><path d="M-108 -118h200M-108 -102h216M-108 -86h180M-108 -70h206M-108 -54h170M-108 -38h196" stroke="#9fb8d0" stroke-width="6" stroke-linecap="round"/></g>'}
function labFg(){return '<rect x="-20" y="610" width="1320" height="24" rx="6" fill="#b07a4e" '+IKs+'/><rect x="-20" y="634" width="1320" height="110" fill="#8a5a3a" '+IKs+'/>'+stickyPad(960,600,'#ffe08a',-6)+highlighter(300,606,-8,'#ffd84d')}
// จอยาว ๆ เลื่อนลงครั้งเดียว
// ---------- บันไดศาล 3 ชั้น ----------
// ---------- เลขฎีกา ----------
function dekaNo(lt,t1,t2){var o='',a=popS(lt-.1,.5);o+='<g transform="translate(640 300) scale('+Math.max(.02,a).toFixed(3)+')"><rect x="-430" y="-110" width="860" height="220" rx="30" fill="#000" opacity=".18" transform="translate(8 10)"/><rect x="-430" y="-110" width="860" height="220" rx="30" fill="#fffdf6" '+IKs+' stroke-width="4"/><rect x="-410" y="-90" width="250" height="36" rx="18" fill="#2a1d14"/>'+txt(-285,-64,'คำพิพากษาศาลฎีกาที่',20,'#f2c14e');
 var h1=K((lt-t1)/.4),h2=K((lt-t2)/.4);
 o+='<rect x="-360" y="-34" width="370" height="110" rx="18" fill="#7fb8ff" opacity="'+(.25+.5*h1).toFixed(2)+'"/><rect x="70" y="-34" width="290" height="110" rx="18" fill="#f2c14e" opacity="'+(.25+.5*h2).toFixed(2)+'"/>'+txt(-175,56,'12725',100,'#2a1d14')+txt(40,56,'/',100,'#2a1d14')+txt(215,56,'2555',100,'#2a1d14')+'</g>';
 [[465,'เลขที่คำพิพากษา','#2f5a8a',t1],[855,'ปี พ.ศ.','#a8741a',t2]].forEach(function(l){var p=lt-l[3];if(p<0)return;var s=popS(p,.4);o+='<g transform="translate('+l[0]+' 470) scale('+Math.max(.02,s).toFixed(3)+')"><path d="M-10 -40l10 -18 10 18z" fill="'+l[2]+'"/><rect x="-130" y="-40" width="260" height="56" rx="16" fill="'+l[2]+'" '+IKs+'/>'+txt(0,-2,l[1],26,'#fff8e8')+'</g>'});
 return o}

// ---------- ย่อสั้น vs ฉบับเต็ม ----------
// ---------- หน้าฎีกาจริง (ย่อสั้น) ----------
function dekaPage(lt,t0){var p=lt-t0;if(p<0)return '';var e=eo(K(p/.6)),x=640+500*(1-e);return '<g transform="translate('+x.toFixed(1)+' 330) scale(.94) rotate('+(-2*(1-e)).toFixed(2)+')">'+paper(-430,-250,860,500,'deka.supremecourt.or.th','#9e3b2e')+txt(-400,-180,'คำพิพากษาศาลฎีกาที่ 12725/2555',34,'#9e3b2e','start')+fo(-400,-150,800,380,'ความรับผิดตาม ป.พ.พ. มาตรา 420 เป็นความรับผิดของตนเองที่เกิดจากการกระทำโดยจงใจหรือประมาทเลินเล่อ ส่วนความรับผิดตามมาตรา 437 วรรคหนึ่ง เป็นความรับผิดของผู้ครอบครองหรือควบคุมดูแลยานพาหนะอันเดินด้วยกำลังเครื่องจักรกล…','font-size:30px;line-height:1.7;color:#3a2c1e')+'<rect x="-400" y="196" width="230" height="40" rx="10" fill="#efe2cf" stroke="#2a1d14" stroke-width="2.5"/>'+txt(-285,223,'ฉบับย่อสั้น (บางส่วน)',19,'#6a5236')+'</g>'+(p>.6&&p<1.3?sparks(1060,140,p-.6,120):'')}

// ---------- ถนนบนเขา + รถพ่วงพลิก ----------
// ---------- ตาชั่ง 420 / 437 ----------
// ---------- เช็กลิสต์อ่านฎีกา ----------
function dekaCheck(lt,ts){var o='',I=[['ข้อเท็จจริง','เกิดอะไรขึ้น ใครฟ้องใคร',H4.who],['ประเด็น','ศาลต้องตัดสินเรื่องอะไร',H4.how],['เหตุผลของศาล','ทำไมศาลตัดสินแบบนั้น',H4.eff]],a=eo(K(lt/.45));
 o+='<g opacity="'+K(lt/.25).toFixed(2)+'" transform="translate('+(60*(1-a)).toFixed(1)+' 0)"><rect x="568" y="104" width="652" height="400" rx="26" fill="#000" opacity=".16"/><rect x="560" y="96" width="660" height="400" rx="26" fill="#fffdf6" '+IKs+' stroke-width="4"/><rect x="584" y="74" width="300" height="44" rx="22" fill="#2a1d14"/>'+txt(734,103,'อ่านฎีกา หา 3 อย่าง',22,'#f2c14e');
 I.forEach(function(t,i){var y=190+i*104,p=lt-ts[i];if(p>=0){var sw=K(p/.45);o+='<rect x="576" y="'+(y-40)+'" width="'+(628*eo(sw)).toFixed(1)+'" height="84" rx="18" fill="'+t[2]+'" opacity=".22"/>'}
  o+='<circle cx="624" cy="'+y+'" r="26" fill="#fff8e8" stroke="#c9bfa8" stroke-width="3" stroke-dasharray="5 5"/>'+txt(668,y-2,t[0],32,p>=0?'#2a1d14':'#a89a84','start')+txt(668,y+30,t[1],20,p>=0?'#6a5236':'#c9bfa8','start');
  if(p>=0)o+='<g transform="translate(624 '+y+')">'+tickBadge(p)+'</g>'+(p<.6?sparks(624,y,p,70):'')});
 return o+'</g>'}

// ===== EP5 v2 scenes =====
var _uid=0;function uid(p){return p+(++_uid)}
function ez2(x){x=K(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}
// ---------- จอยาวพร้อมข้อความจริง เลื่อนลงครั้งเดียว ----------
var LS_TXT='<p style="color:#9e3b2e;font-size:21px;margin:0 0 6px">คำพิพากษาศาลฎีกาที่ 12725/2555</p>'+
'<p class="h">ย่อสั้น</p><p>ความรับผิดตาม ป.พ.พ. มาตรา 420 เป็นความรับผิดของตนเองที่เกิดจากการกระทำโดยจงใจหรือประมาทเลินเล่อ ส่วนความรับผิดตามมาตรา 437 วรรคหนึ่ง เป็นความรับผิดของผู้ครอบครองหรือควบคุมดูแลยานพาหนะอันเดินด้วยกำลังเครื่องจักรกล…</p>'+
'<p class="h">กฎหมายที่เกี่ยวข้อง</p>'+
'<p><b>ป.พ.พ. มาตรา 420</b> ผู้ใดจงใจหรือประมาทเลินเล่อ ทำต่อบุคคลอื่นโดยผิดกฎหมายให้เขาเสียหายถึงแก่ชีวิตก็ดี แก่ร่างกายก็ดี อนามัยก็ดี เสรีภาพก็ดี ทรัพย์สินหรือสิทธิอย่างหนึ่งอย่างใดก็ดี ท่านว่าผู้นั้นทำละเมิดจำต้องใช้ค่าสินไหมทดแทนเพื่อการนั้น</p>'+
'<p><b>มาตรา 425</b> นายจ้างต้องร่วมกันรับผิดกับลูกจ้างในผลแห่งละเมิดซึ่งลูกจ้างได้กระทำไปในทางการที่จ้างนั้น</p>'+
'<p><b>มาตรา 427</b> บทบัญญัติในมาตราทั้งสองก่อนนั้น ท่านให้ใช้บังคับแก่ตัวการและตัวแทนด้วย โดยอนุโลม</p>'+
'<p><b>มาตรา 437</b> บุคคลใดครอบครองหรือควบคุมดูแลยานพาหนะอย่างใด ๆ อันเดินด้วยกำลังเครื่องจักรกล บุคคลนั้นจะต้องรับผิดชอบเพื่อการเสียหายอันเกิดแต่ยานพาหนะนั้น เว้นแต่จะพิสูจน์ได้ว่าการเสียหายนั้นเกิดแต่เหตุสุดวิสัย หรือเกิดเพราะความผิดของผู้ต้องเสียหายนั้นเอง</p>'+
'<p><b>ป.วิ.พ. มาตรา 142</b> คำพิพากษาหรือคำสั่งของศาลที่ชี้ขาดคดีต้องตัดสินตามข้อหาในคำฟ้องทุกข้อ แต่ห้ามมิให้พิพากษาหรือทำคำสั่งให้สิ่งใด ๆ เกินไปกว่าหรือนอกจากที่ปรากฏในคำฟ้อง…</p>'+
'<p><b>มาตรา 225</b> ข้อเท็จจริงหรือข้อกฎหมายที่จะยกขึ้นอ้างในการยื่นอุทธรณ์นั้นคู่ความจะต้องกล่าวไว้โดยชัดแจ้งในอุทธรณ์และต้องเป็นข้อที่ได้ยกขึ้นว่ากันมาแล้วโดยชอบในศาลชั้นต้น ทั้งจะต้องเป็นสาระแก่คดีอันควรได้รับการวินิจฉัยด้วย</p>';
function longScreen(lt,t0){var p=lt-t0;if(p<0)return '';var a=eo(K(p/.5)),e=ez2((p-.5)/3.3),off=-700*e;
 var o='<g transform="translate('+(990+80*(1-a)).toFixed(1)+' 336) rotate(2.5)" opacity="'+K(p/.2).toFixed(2)+'">';
 o+='<rect x="-206" y="-262" width="424" height="536" rx="26" fill="#2a1d14" opacity=".2" transform="translate(10 12)"/><rect x="-212" y="-268" width="424" height="536" rx="26" fill="#3b4250" '+IKs+'/><rect x="-200" y="-256" width="400" height="512" rx="16" fill="#fffdf6"/>';
 o+='<path d="M-200 -240q0-16 16-16h368q16 0 16 16v30h-400z" fill="#efe4d0"/><path d="M-200 -210h400" stroke="#d6c7ac" stroke-width="2"/>'+[0,1,2].map(function(i){return '<circle cx="'+(-180+i*16)+'" cy="-233" r="5" fill="'+['#e8746a','#f2c14e','#7fc48a'][i]+'"/>'}).join('');
 o+='<rect x="-122" y="-246" width="300" height="26" rx="13" fill="#fff" stroke="#d6c7ac" stroke-width="2"/><path d="M-108 -232v-4a5 5 0 0 1 10 0v4" fill="none" stroke="#7a6a52" stroke-width="2"/><rect x="-111" y="-233" width="16" height="11" rx="2" fill="#7a6a52"/>'+txt(-88,-227,'deka.supremecourt.or.th',15,'#5a4a36','start');
 var cid=uid('lsc');o+='<clipPath id="'+cid+'"><rect x="-196" y="-206" width="392" height="458"/></clipPath><g clip-path="url(#'+cid+')"><g transform="translate(0 '+off.toFixed(1)+')">';
 o+='<foreignObject x="-182" y="-196" width="352" height="1600"><div xmlns="http://www.w3.org/1999/xhtml" style="font-family:Loma,sans-serif;font-size:16.5px;line-height:1.62;color:#3a2c1e"><style>p{margin:0 0 10px}.h{font-weight:700;color:#fff;background:#2f5a8a;display:inline-block;padding:0 10px 2px;border-radius:8px;margin:8px 0 6px;font-size:15px}b{color:#9e3b2e}</style>'+LS_TXT+'</div></foreignObject>';
 o+='</g></g>';
 o+='<rect x="186" y="-200" width="8" height="446" rx="4" fill="#ece2d0"/><rect x="186" y="'+(-200+(446-80)*e).toFixed(1)+'" width="8" height="80" rx="4" fill="#9a8a70"/>';
 o+='<rect x="-196" y="-206" width="392" height="18" fill="url(#lsf1)"/><rect x="-196" y="232" width="392" height="20" fill="url(#lsf2)"/><defs><linearGradient id="lsf1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf6"/><stop offset="1" stop-color="#fffdf6" stop-opacity="0"/></linearGradient><linearGradient id="lsf2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fffdf6" stop-opacity="0"/><stop offset="1" stop-color="#fffdf6"/></linearGradient></defs></g>';
 var q=p-2.0;if(q>0){var s=popS(q,.4);o+='<g transform="translate(800 96) rotate(-5) scale('+Math.max(.02,s).toFixed(3)+')"><rect x="-86" y="-30" width="172" height="60" rx="30" fill="#2a1d14" opacity=".2" transform="translate(4 6)"/><rect x="-86" y="-30" width="172" height="60" rx="30" fill="#d0453b" '+IKs+'/><g transform="translate(-58 0)"><rect x="-11" y="-14" width="22" height="28" rx="3" fill="#fff8e8" stroke="#2a1d14" stroke-width="2"/><path d="M-6 -6h12M-6 0h12M-6 6h8" stroke="#d0453b" stroke-width="2"/></g>'+txt(16,10,'ยาวมาก!',26,'#fff8e8')+'</g>'+(q<.6?sparks(800,96,q,90):'')}
 return o}

// ---------- ฉากศาลสวยขึ้น ----------
function courtSkyBg(){var o='<defs>'+L('csb',['#97ceff','#cfe9ff','#fff1dc'])+RG('css','#fff3c0',.95)+L('csh1',['#cfe6bd','#b2d59e'])+L('csh2',['#a9d68e','#8cc276'])+'</defs><rect width="1280" height="720" fill="url(#csb)"/>';
 o+='<circle cx="1100" cy="110" r="250" fill="url(#css)"/><circle cx="1100" cy="110" r="50" fill="#fff6d6" stroke="#2a1d14" stroke-width="3"/>';
 o+=cloud2(190,100,.85)+cloud2(610,64,.5)+cloud2(1200,240,.42);
 [[24,84,170],[112,64,230],[180,96,140],[1080,70,150],[1154,96,205],[1246,60,120]].forEach(function(b,i){o+='<rect x="'+b[0]+'" y="'+(512-b[2])+'" width="'+b[1]+'" height="'+b[2]+'" rx="8" fill="'+(i%2?'#bccfe8':'#c9d8ec')+'" stroke="#9fb3cf" stroke-width="2"/>'+(i==1||i==4?'<rect x="'+(b[0]+b[1]/2-4)+'" y="'+(512-b[2]-22)+'" width="8" height="22" fill="#9fb3cf"/>':'')});
 o+='<path d="M-10 520Q220 474 450 498T900 486T1290 470V730H-10Z" fill="url(#csh1)" '+IKs+'/>';
 o+=lushTree(1180,500,.55,'#86c472','#5f9f55','#b4e096')+lushTree(70,512,.5);
 o+='<path d="M-10 600Q320 566 650 588T1290 572V730H-10Z" fill="url(#csh2)" '+IKs+'/>'+flowers(80,650,5,3)+flowers(1120,640,5,6);
 return o}
function courthouse(x,y,s,glow){var o='<g transform="translate('+x+' '+y+') scale('+s+')">';
 if(glow>0){o+='<circle cx="0" cy="-120" r="'+(118+22*glow)+'" fill="#fff2b8" opacity="'+(.6*glow).toFixed(2)+'"/>';[[-150,-200,11],[150,-170,9],[-120,-40,8],[175,-60,10]].forEach(function(t,i){o+='<g opacity="'+glow.toFixed(2)+'">'+star5(t[0],t[1],t[2],i%2?'#fff3c4':'#ffd84d',i*18)+'</g>'})}
 o+='<ellipse cx="0" cy="4" rx="172" ry="10" fill="#2a1d14" opacity=".15"/><rect x="-162" y="-10" width="324" height="14" rx="3" fill="#d8ccb2" '+IKs+'/><rect x="-148" y="-22" width="296" height="13" rx="3" fill="#e6dbc4" '+IKs+'/>';
 o+='<rect x="-132" y="-146" width="264" height="125" fill="#efe4cf" '+IKs+'/><path d="M-22 -22v-60a22 22 0 0 1 44 0v60z" fill="#8a6a4e" '+IKs+'/><path d="M0 -104v82" stroke="#6e5238" stroke-width="2.5"/>';
 [-112,-74,-36,36,74,112].forEach(function(cx){o+='<rect x="'+(cx-9)+'" y="-136" width="18" height="114" fill="#fffaf0" stroke="#2a1d14" stroke-width="2.5"/><rect x="'+(cx+2)+'" y="-134" width="6" height="110" fill="#e8dcc6"/><rect x="'+(cx-13)+'" y="-142" width="26" height="8" rx="2" fill="#f4ead8" stroke="#2a1d14" stroke-width="2.5"/><rect x="'+(cx-13)+'" y="-28" width="26" height="7" rx="2" fill="#f4ead8" stroke="#2a1d14" stroke-width="2.5"/>'});
 o+='<rect x="-144" y="-162" width="288" height="20" fill="#e8dcc6" '+IKs+'/><path d="M-130 -152h260" stroke="#c9b48e" stroke-width="2"/>';
 o+='<path d="M-154 -162L0 -228L154 -162Z" fill="#f6eddc" '+IKs+'/><path d="M-118 -168L0 -218L118 -168Z" fill="none" stroke="#d8c8a8" stroke-width="3"/><circle cx="0" cy="-186" r="16" fill="#f2c14e" '+IKs+'/><path d="M-9 -190h18M0 -197v15M-5 -180h10" stroke="#8a5a1a" stroke-width="2.5" stroke-linecap="round"/><path d="M-12 -190l-3 6h6zM12 -190l-3 6h6z" fill="#8a5a1a"/></g>';
 return o}
function courtLadder(lt,ts,opt){opt=opt||{};var o='',S=[['ศาลชั้นต้น','รับฟ้อง · ตัดสินครั้งแรก','#8cc4ff','#4f8fd6'],['ศาลอุทธรณ์','รับอุทธรณ์จากศาลชั้นต้น','#c4a8f6','#8a6cd0'],['ศาลฎีกา','ศาลสูงสุด','#f6cc5e','#d39b22']];
 var X0=220,Y0=520,W=300,H=110,D=22,R=988;
 if(lt>=ts[0])o+='<ellipse cx="'+((X0+R)/2+14)+'" cy="'+(Y0+6)+'" rx="'+((R-X0)/2+46)+'" ry="15" fill="#2a1d14" opacity="'+(.16*K((lt-ts[0])/.3)).toFixed(2)+'"/>';
 S.forEach(function(st,i){var p=lt-ts[i];if(p<0)return;var e=eo(K(p/.5)),x=X0+i*W*.78,y=Y0-i*H,dy=40*(1-e),w=R-x,top=y-H,cy=top+H/2;
  o+='<g transform="translate(0 '+dy.toFixed(1)+')" opacity="'+K(p/.2).toFixed(2)+'">';
  o+='<path d="M'+R+' '+top+'l'+D+' '+(-D)+'v'+H+'l'+(-D)+' '+D+'z" fill="'+st[3]+'" '+IKs+'/>';
  o+='<path d="M'+x+' '+top+'l'+D+' '+(-D)+'h'+w+'l'+(-D)+' '+D+'z" fill="#fffaf0" '+IKs+'/><path d="M'+(x+6)+' '+(top-3)+'l'+(D-8)+' '+(-(D-8))+'h'+(w-14)+'l'+(-(D-8))+' '+(D-8)+'z" fill="'+st[2]+'" opacity=".5"/>';
  o+='<rect x="'+x+'" y="'+top+'" width="'+w+'" height="'+H+'" fill="'+st[2]+'" '+IKs+'/><rect x="'+(x+8)+'" y="'+(top+7)+'" width="'+(w-16)+'" height="9" rx="4.5" fill="#fff" opacity=".45"/><rect x="'+(x+1.5)+'" y="'+(y-18)+'" width="'+(w-3)+'" height="16" fill="'+st[3]+'" opacity=".3"/>';
  o+='<circle cx="'+(x+46)+'" cy="'+(cy+2)+'" r="28" fill="#2a1d14" opacity=".15"/><circle cx="'+(x+44)+'" cy="'+cy+'" r="28" fill="#fffdf6" '+IKs+'/>'+txt(x+44,cy+11,(i+1)+'',32,st[3]);
  o+=txt(x+86,cy+1,st[0],34,'#2a1d14','start')+txt(x+88,cy+30,st[1],18,'#3a2c1e','start')+'</g>'});
 var p3=lt-ts[2];if(p3>=0&&!opt.noHouse)o+=courthouse(838,190-22,.75,opt.glow!=null?opt.glow:K((p3-.3)/.6))+(p3>.3&&p3<1.2?sparks(838,90,p3-.3,160):'');
 if(opt.mark!=null){var m=opt.mark,mx=945,my=Y0-m*H-H/2-8;o+='<g transform="translate('+mx+' '+my+')"><ellipse cx="0" cy="30" rx="12" ry="4" fill="#2a1d14" opacity=".25"/><path d="M0 28l-18 -28h36z" fill="#d0453b" stroke="#2a1d14" stroke-width="3" stroke-linejoin="round"/><circle cy="-8" r="22" fill="#d0453b" stroke="#2a1d14" stroke-width="3"/><circle cy="-8" r="8" fill="#fff8e8"/><path d="M-12 -18a14 14 0 0 1 10 -6" stroke="#fff" stroke-width="3" fill="none" opacity=".6" stroke-linecap="round"/></g>'}
 return o}

// ---------- ย่อสั้น vs ฉบับเต็ม (ลูกศรใหม่ + ป้ายเลขลำดับ) ----------
function twoDocs(lt,t1,t2){var o='',D=[[700,'ย่อสั้น',5,'อ่านก่อน','#3fae6a',t1,-4,'1'],[1010,'ฉบับเต็ม',13,'อ่านทีหลัง','#5a9be0',t2,4,'2']];
 D.forEach(function(d){var p=lt-d[5];if(p<0)return;var e=eo(K(p/.5)),y=330+60*(1-e);var h=d[2]*20+90;o+='<g transform="translate('+d[0]+' '+y.toFixed(1)+') rotate('+d[6]+')" opacity="'+K(p/.2).toFixed(2)+'"><rect x="-126" y="'+(-h/2+8)+'" width="252" height="'+h+'" rx="14" fill="#000" opacity=".18" transform="translate(6 0)"/><rect x="-130" y="'+(-h/2)+'" width="260" height="'+h+'" rx="14" fill="#fffdf6" '+IKs+'/>'+txt(10,-h/2+40,d[1],30,'#2a1d14');
  for(var i=0;i<d[2];i++)o+='<path d="M-100 '+(-h/2+70+i*20)+'h'+(170+((i*37)%30))+'" stroke="#d9cdb8" stroke-width="8" stroke-linecap="round"/>';
  var nb=popS(p-.15,.4);if(nb>0)o+='<g transform="translate(-122 '+(-h/2+6)+') scale('+nb.toFixed(3)+') rotate(-8)"><circle r="30" fill="#2a1d14" opacity=".2" transform="translate(3 4)"/><circle r="30" fill="'+d[4]+'" '+IKs+'/><circle r="22" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="4 5" opacity=".75"/>'+txt(0,13,d[7],36,'#fff8e8')+'</g>';
  var b=popS(p-.4,.4);o+='<g transform="translate(0 '+(h/2+6)+') scale('+Math.max(.02,b).toFixed(3)+')"><rect x="-80" y="-22" width="160" height="44" rx="22" fill="'+d[4]+'" '+IKs+'/>'+txt(0,8,d[3],22,'#fff8e8')+'</g></g>'});
 var q=lt-t1-.5;if(q>0){var a=eo(K(q/.7)),L0=330,P0=[772,212],C=[872,52],P1=[982,120],pth='M'+P0+'Q'+C+' '+P1,g=uid('arg'),ang=Math.atan2(P1[1]-C[1],P1[0]-C[0])*57.3;
  o+='<defs><linearGradient id="'+g+'" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7fd39a"/><stop offset="1" stop-color="#7fb8ff"/></linearGradient></defs>';
  var da=' stroke-dasharray="'+L0+'" stroke-dashoffset="'+(L0*(1-a)).toFixed(1)+'"';
  o+='<path d="'+pth+'" stroke="#2a1d14" stroke-opacity=".18" stroke-width="24" fill="none" stroke-linecap="round" transform="translate(4 6)"'+da+'/><path d="'+pth+'" stroke="#2a1d14" stroke-width="22" fill="none" stroke-linecap="round"'+da+'/><path d="'+pth+'" stroke="url(#'+g+')" stroke-width="13" fill="none" stroke-linecap="round"'+da+'/>';
  var hs=popS(q-.62,.3);if(hs>0)o+='<g transform="translate('+P1+') rotate('+ang.toFixed(1)+') scale('+hs.toFixed(3)+')"><path d="M-6 -24L30 0 -6 24Z" fill="#2a1d14" opacity=".18" transform="translate(3 6)"/><path d="M-6 -24L30 0 -6 24Z" fill="#7fb8ff" stroke="#2a1d14" stroke-width="5" stroke-linejoin="round"/></g>';
  var ps=popS(q-.8,.4);if(ps>0)o+='<g transform="translate(838 50) rotate(-4) scale('+ps.toFixed(3)+')"><rect x="-84" y="-22" width="168" height="44" rx="22" fill="#2a1d14" opacity=".2" transform="translate(3 5)"/><rect x="-84" y="-22" width="168" height="44" rx="22" fill="#fff8e8" '+IKs+'/>'+txt(0,8,'อ่านตามลำดับ',22,'#2a1d14')+'</g>'+star5(934,40,10,'#ffd84d',10)}
 return o}

// ---------- ถนนบนเขา (สวยขึ้น) ----------
var TK={gy:470};
function capPts(p,l,r,f){var a=[p[0]+(l[0]-p[0])*f,p[1]+(l[1]-p[1])*f],b=[p[0]+(r[0]-p[0])*f,p[1]+(r[1]-p[1])*f],m=[(a[0]+b[0])/2,(a[1]+b[1])/2];return 'M'+a[0].toFixed(0)+' '+a[1].toFixed(0)+'L'+p[0]+' '+p[1]+'L'+b[0].toFixed(0)+' '+b[1].toFixed(0)+'L'+(m[0]+(b[0]-m[0])*.5).toFixed(0)+' '+(m[1]-6).toFixed(0)+'L'+m[0].toFixed(0)+' '+(m[1]+8).toFixed(0)+'L'+(m[0]-(m[0]-a[0])*.5).toFixed(0)+' '+(m[1]-4).toFixed(0)+'Z'}
function mountBg(){var o='<defs>'+L('mtb',['#86c6ff','#cbe8ff','#fff0d8'])+RG('mts','#fff3c4',.95)+L('mt1',['#b3c4e8','#d8e2f4'])+L('mt2',['#9fcca8','#c1e0bb'])+L('mt3',['#86c070','#a6d48c'])+L('mtr',['#9aa0aa','#7d838e'])+L('mtg',['#8fcd70','#70b456'])+'</defs>';
 o+='<rect width="1280" height="720" fill="url(#mtb)"/><circle cx="1000" cy="118" r="250" fill="url(#mts)"/><circle cx="1000" cy="118" r="46" fill="#fff6d6" stroke="#2a1d14" stroke-width="3"/>';
 o+=cloud2(220,92,.82)+cloud2(690,58,.5)+cloud2(1180,200,.42);
 var P=[[-20,380],[120,262],[230,318],[370,196],[500,322],[640,232],[790,318],[930,206],[1080,300],[1200,246],[1300,330]],d='M'+P.map(function(p){return p.join(' ')}).join('L')+'V470H-20Z';
 o+='<path d="'+d+'" fill="url(#mt1)" stroke="#2a1d14" stroke-width="2.5" stroke-linejoin="round"/>';
 [3,5,7].forEach(function(i){o+='<path d="'+capPts(P[i],P[i-1],P[i+1],.26)+'" fill="#fbfdff" stroke="#2a1d14" stroke-width="2.5" stroke-linejoin="round"/>'});
 o+='<path d="M-20 392Q300 362 640 388T1300 376V430H-20Z" fill="#fff" opacity=".5"/>';
 o+='<path d="M-20 452Q170 352 350 414T720 396T1080 404T1300 372V500H-20Z" fill="url(#mt2)" '+IKs+'/>';
 [[300,420,.32],[380,408,.26],[860,402,.3],[930,410,.24]].forEach(function(t){o+=lushTree(t[0],t[1],t[2],'#7cbc72','#5a9a58','#a8d898')});
 o+='<g transform="translate(0 -56)">';o+='<path d="M-20 474Q400 440 800 458T1300 446V560H-20Z" fill="url(#mt3)" '+IKs+'/>';
 o+=lushTree(90,470,.62)+lushTree(1205,458,.5,'#86c472','#5f9f55','#b4e096');
 for(var i=0;i<11;i++){var x=40+i*124,y=468-Math.sin((x+80)/1380*Math.PI)*12;o+='<rect x="'+(x-4)+'" y="'+(y-26)+'" width="8" height="28" fill="#c9ced6" stroke="#2a1d14" stroke-width="2"/>'}
 o+='<path d="M-20 450Q640 424 1300 444" stroke="#2a1d14" stroke-width="14" fill="none"/><path d="M-20 450Q640 424 1300 444" stroke="#e8ecf2" stroke-width="9" fill="none"/>';
 o+='<g transform="translate(1110 440)"><rect x="-4" y="-70" width="8" height="70" fill="#9aa1ab" stroke="#2a1d14" stroke-width="2.5"/><g transform="translate(0 -88) rotate(45)"><rect x="-28" y="-28" width="56" height="56" rx="6" fill="#ffd84d" stroke="#2a1d14" stroke-width="3"/></g><path d="M-6 -70V-88q0-12 12-12h2" stroke="#2a1d14" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M6 -110l14 10-14 10z" fill="#2a1d14" stroke="#2a1d14" stroke-width="2" stroke-linejoin="round"/></g>';
 o+='<path d="M-20 462Q640 440 1300 458L1300 556Q640 536 -20 560Z" fill="url(#mtr)" '+IKs+'/><path d="M-20 470Q640 448 1300 466" stroke="#f4f0e6" stroke-width="4" fill="none"/><path d="M-20 550Q640 530 1300 548" stroke="#f4f0e6" stroke-width="4" fill="none"/><path d="M-20 510Q640 490 1300 507" stroke="#ffe08a" stroke-width="5" stroke-dasharray="34 26" fill="none"/>';
 o+='<path d="M-20 556Q640 534 1300 552V800H-20Z" fill="url(#mtg)" '+IKs+'/></g>'+flowers(70,640,6,2)+flowers(1080,650,6,5)+flowers(540,700,4,4);
 return o}

// ---------- รถลากจูง ----------
function wheel(x,y,r,ang){var o='<g transform="translate('+x+' '+y+')"><circle r="'+r+'" fill="#2a1d14"/><circle r="'+(r*.62)+'" fill="#c4ccd6" stroke="#1a120c" stroke-width="2"/><g transform="rotate('+ang.toFixed(1)+')">';[0,72,144,216,288].forEach(function(a){o+='<circle cx="'+(Math.cos(a*Math.PI/180)*r*.38).toFixed(1)+'" cy="'+(Math.sin(a*Math.PI/180)*r*.38).toFixed(1)+'" r="'+(r*.1).toFixed(1)+'" fill="#5a6270"/>'});o+='<path d="M'+(-r*.82).toFixed(1)+' 0a'+(r*.82).toFixed(1)+' '+(r*.82).toFixed(1)+' 0 0 1 '+(r*.5).toFixed(1)+' '+(-r*.65).toFixed(1)+'" stroke="#4a4038" stroke-width="3" fill="none"/></g><circle r="'+(r*.18).toFixed(1)+'" fill="#8a929e" stroke="#1a120c" stroke-width="2"/></g>';return o}
function cabArt(ang,dv){var o='',c=uid('cw');
 o+='<rect x="-34" y="-100" width="10" height="44" rx="3" fill="#b8bec8" stroke="#2a1d14" stroke-width="2.5"/><rect x="-36" y="-104" width="14" height="8" rx="2" fill="#8a929e" stroke="#2a1d14" stroke-width="2"/>';
 o+='<rect x="-80" y="18" width="162" height="20" rx="6" fill="#4a505c" '+IKs+'/><rect x="-70" y="10" width="40" height="9" rx="3" fill="#2f343c" stroke="#2a1d14" stroke-width="2"/>';
 var body='M-26 28V-60q0-12 12-12H20q8 0 12 8L50 -22H72q8 0 8 8V28Z';
 o+='<path d="'+body+'" fill="#5fa8d3" '+IKs+'/><path d="M-20 -64H18" stroke="#fff" stroke-width="5" opacity=".45" stroke-linecap="round"/>';
 o+='<clipPath id="'+c+'"><path d="M-12 -62H18q5 0 8 6L42 -26H-12Z"/></clipPath><path d="M-12 -62H18q5 0 8 6L42 -26H-12Z" fill="#dff1ff"/><g clip-path="url(#'+c+')">';
 o+='<rect x="-6" y="-32" width="30" height="20" rx="8" fill="#f2a84e"/><circle cx="8" cy="-44" r="11" fill="#f2c4a0" stroke="#2a1d14" stroke-width="2.2"/><path d="M-4 -46q2 -12 13 -12t12 9h-6q-4 -3 -10 -2z" fill="#3a2418"/><path d="M-5 -49h29" stroke="#2f5a8a" stroke-width="5" stroke-linecap="round"/><path d="M-4 -52q6 -10 18 -6" stroke="#2f5a8a" stroke-width="5" fill="none"/><circle cx="2" cy="-43" r="3" fill="#f2b090" stroke="#2a1d14" stroke-width="1.5"/>';
 o+=dv?'<circle cx="14" cy="-45" r="3.2" fill="#fff" stroke="#2a1d14" stroke-width="1.5"/><circle cx="14.5" cy="-45" r="1.4" fill="#2a1d14"/><ellipse cx="15" cy="-37" rx="2" ry="2.6" fill="#2a1d14"/>':'<circle cx="14" cy="-45" r="1.8" fill="#2a1d14"/><path d="M12 -38q3 2 6 0" stroke="#2a1d14" stroke-width="1.8" fill="none" stroke-linecap="round"/>';
 o+='<path d="M10 -26q8 -6 18 -6" stroke="#f2a84e" stroke-width="7" stroke-linecap="round" fill="none"/><ellipse cx="31" cy="-31" rx="3" ry="10" fill="none" stroke="#2a1d14" stroke-width="3" transform="rotate(-18 31 -31)"/><circle cx="29" cy="-32" r="3.5" fill="#f2c4a0" stroke="#2a1d14" stroke-width="1.5"/>';
 o+='</g><path d="M-12 -62H18q5 0 8 6L42 -26H-12Z" fill="none" stroke="#2a1d14" stroke-width="2.5"/><path d="M-6 -58l10 0-14 22" stroke="#fff" stroke-width="3" opacity=".5" fill="none"/>';
 o+='<path d="M-14 -24V24M-14 -24H44" stroke="#2a1d14" stroke-width="2.2" fill="none" opacity=".7"/><rect x="-6" y="-14" width="14" height="5" rx="2.5" fill="#2f5a8a"/><rect x="-26" y="-4" width="106" height="10" fill="#ffd84d" stroke="#2a1d14" stroke-width="2"/>';
 o+='<path d="M46 -48h8v18" stroke="#2a1d14" stroke-width="3" fill="none"/><rect x="50" y="-56" width="9" height="20" rx="3" fill="#3b4250" stroke="#2a1d14" stroke-width="2"/>';
 o+='<rect x="74" y="-16" width="9" height="12" rx="3" fill="#fff2b0" stroke="#2a1d14" stroke-width="2"/><rect x="66" y="14" width="18" height="12" rx="4" fill="#c4ccd6" stroke="#2a1d14" stroke-width="2.5"/>';
 o+='<path d="M24 28a24 24 0 0 1 48 0" fill="#3b78a6" stroke="#2a1d14" stroke-width="3"/><path d="M-76 28a24 24 0 0 1 48 0" fill="#3b4250" stroke="#2a1d14" stroke-width="3"/>';
 o+=wheel(48,46,24,ang)+wheel(-52,46,24,ang);return o}
function cabRoof(){return '<rect x="-80" y="-48" width="162" height="96" rx="8" fill="#4a505c" '+IKs+'/><rect x="-26" y="-50" width="106" height="100" rx="12" fill="#4b90bf" '+IKs+'/><rect x="-14" y="-30" width="50" height="60" rx="8" fill="#5fa8d3" stroke="#2a1d14" stroke-width="2.5"/><circle cx="-50" cy="0" r="16" fill="#2f343c" stroke="#2a1d14" stroke-width="2.5"/>'}
function trailerArt(ang){var o='<rect x="-176" y="-34" width="342" height="16" rx="3" fill="#c98a52" '+IKs+'/><path d="M-170 -27h330" stroke="#a8703e" stroke-width="2"/><rect x="-170" y="-18" width="332" height="12" fill="#4a505c" '+IKs+'/>';
 o+='<rect x="96" y="-6" width="8" height="26" fill="#9aa1ab" stroke="#2a1d14" stroke-width="2"/><rect x="90" y="18" width="20" height="6" rx="2" fill="#6a7280" stroke="#2a1d14" stroke-width="2"/><rect x="-180" y="-32" width="8" height="10" rx="2" fill="#e8584a" stroke="#2a1d14" stroke-width="2"/>';
 o+='<path d="M-166 12a24 24 0 0 1 98 0" fill="#3b4250" stroke="#2a1d14" stroke-width="3"/>'+wheel(-140,12,22,ang)+wheel(-92,12,22,ang);return o}
function trailerRoof(){var o='<rect x="-176" y="-50" width="342" height="100" rx="6" fill="#c98a52" '+IKs+'/>';[-25,0,25].forEach(function(y){o+='<path d="M-170 '+y+'h330" stroke="#a8703e" stroke-width="2.5"/>'});return o}
// ทรงหมุนแบบ 3 มิติปลอม (พลิกเข้าหากล้อง)
function rollBody(xc,gy,th,hc,w,near,roof){var r=th*Math.PI/180,c=Math.cos(r),s=Math.sin(r),Lf=w*Math.abs(s)+hc*Math.abs(c),Y=gy-Lf,F=[];
 if(c>.001)F.push([w*c,'<g transform="translate('+xc.toFixed(1)+' '+(Y+w*s).toFixed(1)+') scale(1 '+c.toFixed(3)+')">'+near+'</g>']);
 if(c<-.001)F.push([-w*c,'<g transform="translate('+xc.toFixed(1)+' '+(Y-w*s).toFixed(1)+') scale(1 '+c.toFixed(3)+')">'+near+'</g>']);
 if(s>.02)F.push([hc*s,'<g transform="translate('+xc.toFixed(1)+' '+(Y-hc*c).toFixed(1)+') scale(1 '+s.toFixed(3)+')">'+roof+'</g>']);
 F.sort(function(a,b){return a[0]-b[0]});return F.map(function(f){return f[1]}).join('')}
// กล่องสินค้า
var BX=[[-138,0],[-72,0],[-6,0],[60,0],[126,0],[-105,1],[-39,1],[27,1],[93,1]];
function cbox(x,y,r,sq,dmg,i){var o='<g transform="translate('+x.toFixed(1)+' '+y.toFixed(1)+') rotate('+r.toFixed(1)+') scale('+(1+.18*(1-sq)).toFixed(3)+' '+sq.toFixed(3)+')">';
 if(dmg>0)o+='<path d="M-31 -27l-12 -15h28l15 15z" fill="#e2b678" stroke="#2a1d14" stroke-width="2.5" stroke-linejoin="round" opacity="'+K(dmg*2).toFixed(2)+'" transform="rotate('+(-20*dmg)+' -31 -27)"/>';
 o+='<rect x="-31" y="-27" width="62" height="54" rx="4" fill="'+(i%3==1?'#d4a060':'#dcae72')+'" '+IKs+'/><rect x="-6" y="-27" width="12" height="54" fill="#f2d494" opacity=".85"/><path d="M-31 -11h62" stroke="#b4824a" stroke-width="2"/>';
 o+='<g transform="translate(-19 8)"><path d="M-6 -9h12l-1.5 6q-4.5 4.5-9 0z" fill="#fff8e8" stroke="#9e3b2e" stroke-width="2"/><path d="M0 0v7M-4 7h8" stroke="#9e3b2e" stroke-width="2"/></g>';
 if(dmg>0)o+='<g opacity="'+dmg.toFixed(2)+'"><path d="M9 -27l-7 13 9 6-8 12 6 9" stroke="#2a1d14" stroke-width="2.6" fill="none" stroke-linejoin="round"/><path d="M31 6l-12 4 12 9z" fill="#8a5a32" stroke="#2a1d14" stroke-width="2"/></g>';
 return o+'</g>'}
function spill(x,y,i,p){if(p<=0)return '';var o='',k=eo(K(p/.35));[[-40,10,'g'],[34,14,'c'],[-14,22,'g'],[52,-2,'g'],[-56,-4,'c']].forEach(function(s,j){if((i+j)%2&&j>2)return;var sx=x+s[0]*k,sy=y+s[1]*k;o+=s[2]=='g'?'<path d="M'+sx.toFixed(1)+' '+(sy-7).toFixed(1)+'l7 9-11 2z" fill="#cfefff" stroke="#2a1d14" stroke-width="2" stroke-linejoin="round" transform="rotate('+(j*47+i*20)+' '+sx.toFixed(1)+' '+sy.toFixed(1)+')"/>':'<g transform="translate('+sx.toFixed(1)+' '+sy.toFixed(1)+') rotate('+(80+j*30)+')"><rect x="-6" y="-10" width="12" height="20" rx="3" fill="#e8746a" stroke="#2a1d14" stroke-width="2"/><rect x="-6" y="-3" width="12" height="6" fill="#fff8e8"/></g>'});return o}
function boxState(i,lt,tf,x0){var b=BX[i],bx=x0+b[0],by=TK.gy-68-27-b[1]*54,te=tf+.18+((i*7)%5)*.035,t=lt-te;if(t<0)return null;
 var vx=150+((i*53)%7)*38,vy=-(250+((i*37)%5)*75),g=1800,yl=TK.gy-14+((i*29)%4)*7,A=.5*g,C=by-yl,tl=(-vy+Math.sqrt(vy*vy-4*A*C))/(2*A),w=(i%2?1:-1)*(240+((i*41)%4)*90);
 if(t<tl)return {x:bx+vx*t,y:by+vy*t+A*t*t,r:w*t,sq:1,dmg:0,u:-1};
 var xl=bx+vx*tl,rl=w*tl,rr=Math.round(rl/90)*90,u=t-tl,k=1-Math.exp(-u*7);
 return {x:xl+vx*.2*k,y:yl,r:rl+(rr-rl)*eo(K(u/.3)),sq:1-.26*Math.exp(-u*12)*Math.cos(u*26),dmg:K((u-.05)/.25),u:u}}
function truck(lt,tA,tw,tf){var r=truck0(lt,tA,tw,tf);return r?'<g transform="translate(640 '+TK.gy+') scale(1.3) translate(-640 -'+TK.gy+')">'+r+'</g>':''}
function truck0(lt,tA,tw,tf){var p=lt-tA;if(p<0)return '';var V=130,X0=60,tc=Math.min(lt,tf),dist=V*(tc-tA),cx=X0+dist,ang=dist/24*57.3,o='',gy=TK.gy;
 // รอยล้อ (ส่าย)
 if(lt>tw){var e=Math.min(lt,tf),pts=[];for(var t=tw;t<=e;t+=.05){var xx=X0+V*(t-tA)-140,yy=gy+2+5*Math.sin((t-tw)*5.2);pts.push(xx.toFixed(0)+' '+yy.toFixed(0))}if(pts.length>1)o+='<path d="M'+pts.join('L')+'" stroke="#3a3632" stroke-width="7" fill="none" opacity=".35" stroke-linecap="round"/>'}
 if(lt<tf){var sw=lt>tw?Math.sin(Math.PI*K((lt-tw)/(tf-tw))):0,ph=(lt-tw)*5.2,rot=3.2*sw*Math.sin(ph),dy=6*sw*Math.sin(ph+1),dv=lt>tw+.4?1:0,bob=lt>tw?0:1.2*Math.sin(dist/26);
  o+='<ellipse cx="'+(cx-110).toFixed(1)+'" cy="'+(gy+4)+'" rx="300" ry="14" fill="#2a1d14" opacity=".2"/>';
  o+='<g transform="translate(0 '+dy.toFixed(1)+') rotate('+rot.toFixed(2)+' '+cx.toFixed(1)+' '+gy+')">';
  o+='<g transform="translate('+(cx-215).toFixed(1)+' '+(gy-34+bob*.5).toFixed(1)+')">'+trailerArt(ang)+'</g>';
  BX.forEach(function(b,i){o+=cbox(cx-215+b[0],gy-68-27-b[1]*54+bob*.5,0,1,0,i)});
  [-105,-6,93].forEach(function(sx){o+='<path d="M'+(cx-215+sx-30).toFixed(1)+' '+(gy-68)+'V'+(gy-176)+'h60V'+(gy-68)+'" stroke="#2a1d14" stroke-width="7" fill="none" opacity=".9"/><path d="M'+(cx-215+sx-30).toFixed(1)+' '+(gy-68)+'V'+(gy-176)+'h60V'+(gy-68)+'" stroke="#f2c14e" stroke-width="3.5" fill="none"/>'});
  o+='<g transform="translate('+cx.toFixed(1)+' '+(gy-72+bob).toFixed(1)+')">'+cabArt(ang,dv)+'</g></g>';
  if(p<4.2){[0,.5,1,1.5,2,2.5,3,3.5].forEach(function(t0){var q=p-t0;if(q>0&&q<.7)o+='<g opacity=".7">'+puff(X0+V*(tA+t0-tA)-375,gy-6,q)+'</g>'})}
  if(lt>tw){var q2=lt-tw-.3;if(q2>0){var s=popS(q2,.35);o+='<g transform="translate('+(cx+30).toFixed(1)+' '+(gy-200)+') scale('+s.toFixed(3)+')"><circle r="22" fill="#ffd84d" stroke="#2a1d14" stroke-width="3"/>'+txt(0,11,'!',30,'#d0453b')+'</g>'}}
  return o}
 // พลิกคว่ำ
 var u=lt-tf,sl=110*eo(K(u/1.35)),thT=180*ez2(u/1.0),thC=180*ez2((u-.16)/1.0),xc=cx+sl,bo=u>1.0?-14*Math.abs(Math.sin((u-1)*9))*Math.exp(-(u-1)*5):0,boC=u>1.16?-12*Math.abs(Math.sin((u-1.16)*9))*Math.exp(-(u-1.16)*5):0;
 o+='<path d="M'+(cx-330).toFixed(0)+' '+(gy+2)+'Q'+(cx-120).toFixed(0)+' '+(gy+10)+' '+(xc-60).toFixed(0)+' '+(gy+8)+'" stroke="#3a3632" stroke-width="10" fill="none" opacity="'+(.3*K(u/.6)).toFixed(2)+'" stroke-linecap="round"/>';
 o+='<ellipse cx="'+(xc-110).toFixed(1)+'" cy="'+(gy+6)+'" rx="290" ry="14" fill="#2a1d14" opacity=".2"/>';
 o+=rollBody(xc-215,gy+bo,thT,34,52,trailerArt(ang),trailerRoof());
 o+=rollBody(xc,gy+boC,thC,74,50,cabArt(ang,1),cabRoof());
 // กล่องกระเด็น
 var x0=cx-215,BS=[];BX.forEach(function(b,i){var st=boxState(i,lt,tf,x0);if(!st){if(u<.3)BS.push([gy-68-27-b[1]*54,cbox(x0+b[0]+sl*.3,gy-68-27-b[1]*54-10*K(u/.18),-6*K(u/.18),1,0,i)]);return}BS.push([st.y,spill(st.x,st.y+20,i,st.u>0?st.u-.05:0)+cbox(st.x,st.y,st.r,st.sq,st.dmg,i)+(st.u>0&&st.u<.6?puff(st.x,st.y+24,st.u):'')])});
 BS.sort(function(a,b){return a[0]-b[0]});o+=BS.map(function(b){return b[1]}).join('');
 // เศษกระจก
 var gq=u-1.1;if(gq>0&&gq<.9)[[-1,-1.2],[.6,-1.5],[1.3,-.9],[-.4,-1.7],[1.7,-1.3]].forEach(function(v,j){var gx=xc+30+v[0]*170*gq,gy2=gy-50+v[1]*300*gq+700*gq*gq;if(gy2>gy+10)gy2=gy+10;o+='<path d="M'+gx.toFixed(1)+' '+gy2.toFixed(1)+'l8 -10 6 12z" fill="#cfefff" stroke="#2a1d14" stroke-width="1.8" opacity="'+(1-K((gq-.6)/.3)).toFixed(2)+'"/>'});
 var iq=u-1.0;if(iq>0){o+=sparks(xc-120,gy-6,iq,140)+puff(xc-260,gy-4,iq)+puff(xc+40,gy-4,iq-.1)+puff(xc-120,gy,iq-.05);
  if(iq<.6)o+='<ellipse cx="'+(xc-110).toFixed(1)+'" cy="'+(gy-10)+'" rx="'+(120+380*eo(iq/.6)).toFixed(0)+'" ry="'+(30+60*eo(iq/.6)).toFixed(0)+'" fill="none" stroke="#fff6d0" stroke-width="'+(10*(1-iq/.6)).toFixed(1)+'" opacity="'+(1-iq/.6).toFixed(2)+'"/>';
  var s=popS(iq-.02,.38);if(s>0)o+='<g transform="translate('+(xc-40).toFixed(0)+' '+(gy-215)+') rotate(-8) scale('+s.toFixed(3)+')"><path d="M0 -70L18 -30 62 -50 38 -10 76 14 30 18 40 64 6 32 -24 70 -24 26 -72 30 -40 -2 -70 -36 -24 -30Z" fill="#2a1d14" opacity=".2" transform="translate(5 7)"/><path d="M0 -70L18 -30 62 -50 38 -10 76 14 30 18 40 64 6 32 -24 70 -24 26 -72 30 -40 -2 -70 -36 -24 -30Z" fill="#ffd84d" stroke="#2a1d14" stroke-width="4" stroke-linejoin="round"/><path d="M0 -44L10 -20 36 -30 22 -6 46 8 18 12 24 38 4 20 -14 42 -14 16 -42 18 -24 0 -42 -22 -14 -18Z" fill="#ff9a5a"/>'+txt(0,12,'โครม!',30,'#fff8e8','middle','stroke="#2a1d14" stroke-width="6" paint-order="stroke"')+'</g>'}
 return o}
function dmgTag(lt,t0){var p=lt-t0;if(p<0)return '';var s=popS(p,.42),o='<g opacity="'+K(p/.15).toFixed(2)+'"><path d="M1050 300Q1000 360 960 420" stroke="#2a1d14" stroke-width="6" fill="none" stroke-dasharray="3 10" stroke-linecap="round" opacity="'+K((p-.2)/.3).toFixed(2)+'"/></g>';
 o+='<g transform="translate(1080 262) rotate(4) scale('+Math.max(.02,s).toFixed(3)+')"><rect x="-130" y="-34" width="260" height="68" rx="20" fill="#2a1d14" opacity=".22" transform="translate(5 7)"/><rect x="-130" y="-34" width="260" height="68" rx="20" fill="#fffdf6" '+IKs+'/><rect x="-130" y="-34" width="76" height="68" rx="20" fill="#d0453b" '+IKs+'/><g transform="translate(-92 2)"><rect x="-18" y="-16" width="36" height="32" rx="3" fill="#dcae72" stroke="#2a1d14" stroke-width="2.5"/><path d="M2 -16l-5 10 7 5-6 10" stroke="#2a1d14" stroke-width="2.4" fill="none"/></g>'+txt(36,11,'สินค้าเสียหาย',28,'#9e3b2e')+'</g>'+(p<.6?sparks(1080,262,p,110):'');
 return o}
// ป้ายมาตรา (สวยขึ้น + ประกายวิ่ง)
function claimTags(lt,t1,t2){var o='',T=[['420','ทำละเมิด','จงใจหรือประมาทเลินเล่อ ทำให้เขาเสียหาย','#5a9be0','#8cc4ff',t1,-2.5],['425','นายจ้างร่วมรับผิด','ละเมิดที่ลูกจ้างทำในทางการที่จ้าง','#3f9a6a','#8fd4a8',t2,2]];
 T.forEach(function(t,i){var p=lt-t[5];if(p<0)return;var e=K(p/.55),sl=back(e),x=320-480*(1-sl),rot=t[6]+(1-eo(e))*-14,y=140+i*152,c=uid('ct');
  o+='<g transform="translate('+x.toFixed(1)+' '+y+') rotate('+rot.toFixed(2)+')" opacity="'+K(p/.15).toFixed(2)+'">';
  o+='<rect x="-260" y="-52" width="520" height="104" rx="22" fill="#2a1d14" opacity=".2" transform="translate(7 9)"/><clipPath id="'+c+'"><rect x="-260" y="-52" width="520" height="104" rx="22"/></clipPath><rect x="-260" y="-52" width="520" height="104" rx="22" fill="#fffdf6" '+IKs+'/>';
  o+='<g clip-path="url(#'+c+')"><rect x="-260" y="-52" width="164" height="104" fill="'+t[4]+'"/><rect x="-260" y="-52" width="164" height="28" fill="'+t[3]+'"/><circle cx="210" cy="40" r="60" fill="'+t[4]+'" opacity=".22"/>';
  var sh=K((p-.45)/.6);if(sh>0&&sh<1)o+='<rect x="'+(-320+640*sh).toFixed(0)+'" y="-70" width="46" height="150" fill="#fff" opacity=".55" transform="skewX(-20)"/>';
  o+='</g><path d="M-96 -52V52" stroke="#2a1d14" stroke-width="3"/><rect x="-260" y="-52" width="520" height="104" rx="22" fill="none" '+IKs+'/>'+txt(-178,-32,'ป.พ.พ. มาตรา',16,'#fff8e8')+txt(-178,30,t[0],50,'#2a1d14');
  o+=txt(-74,-4,t[1],30,'#2a1d14','start')+txt(-74,28,t[2],17,'#5a4630','start')+'</g>';
  var ss=p-.5;if(ss>0&&ss<.6)o+=sparks(x+220,y-40,ss,90)});
 var q=lt-t2-.35;if(q>0){var s=popS(q,.4);o+='<g transform="translate(170 216) scale('+Math.max(.02,s).toFixed(3)+')"><rect x="-74" y="-22" width="148" height="44" rx="22" fill="#2a1d14"/><g transform="translate(-44 0)" fill="none" stroke="#f2c14e" stroke-width="4"><rect x="-14" y="-7" width="16" height="14" rx="7"/><rect x="-2" y="-7" width="16" height="14" rx="7"/></g>'+txt(14,8,'ประกอบ',22,'#f2c14e')+'</g>'}
 return o}

// ===== EP5 v3 =====
function springTo(u,A){return u<0?0:A*(1-Math.exp(-5*u)*Math.cos(8*u))}
function lawMini(num,t1,t2,c1,c2,ic){var o='<rect x="-101" y="-55" width="210" height="116" rx="16" fill="#2a1d14" opacity=".2" transform="translate(4 6)"/><path d="M-105 -45q0-14 14-14h182q14 0 14 14v74l-28 28h-168q-14 0-14-14z" fill="#fffdf6" '+IKs+'/><path d="M105 29l-28 0 0 28" fill="#efe2cf" stroke="#2a1d14" stroke-width="3" stroke-linejoin="round"/>';
 o+='<path d="M-105 -45q0-14 14-14h182q14 0 14 14v14h-210z" fill="'+c1+'" '+IKs+'/><path d="M-96 -52h120" stroke="#fff" stroke-width="4" opacity=".45" stroke-linecap="round"/>'+txt(-16,-35,'มาตรา '+num,24,'#2a1d14')+'<g transform="translate(78 -44)">'+ic+'</g>';
 o+=txt(0,4,t1,22,'#2a1d14')+txt(0,32,t2,17,'#5a4630');return o}
var IC_MAG='<circle cx="-2" cy="-2" r="9" fill="#dff1ff" stroke="#2a1d14" stroke-width="2.5"/><path d="M5 5l7 7" stroke="#2a1d14" stroke-width="4" stroke-linecap="round"/>';
var IC_CAR='<path d="M-14 4v-6l5-7h18l5 7v6z" fill="#e8746a" stroke="#2a1d14" stroke-width="2.2" stroke-linejoin="round"/><rect x="-6" y="-8" width="12" height="5" rx="1.5" fill="#dff1ff"/><circle cx="-8" cy="5" r="3.5" fill="#2a1d14"/><circle cx="8" cy="5" r="3.5" fill="#2a1d14"/>';
function ribbon(lt,t0,x,y,label){var p=lt-t0;if(p<0)return '';var sx=back(K(p/.5)),o='<g transform="translate('+x+' '+y+')" opacity="'+K(p/.15).toFixed(2)+'">';
 var tl=eo(K((p-.25)/.3));o+='<g opacity="'+tl.toFixed(2)+'"><path d="M-200 -14h-56l18 26-18 26h56z" fill="#c9922e" '+IKs+' transform="translate('+(30*(1-tl)).toFixed(1)+' 0)"/><path d="M200 -14h56l-18 26 18 26h-56z" fill="#c9922e" '+IKs+' transform="translate('+(-30*(1-tl)).toFixed(1)+' 0)"/><path d="M-200 38l22 -14v14zM200 38l-22 -14v14z" fill="#8a5a1a" stroke="#2a1d14" stroke-width="2.5" stroke-linejoin="round"/></g>';
 o+='<g transform="scale('+Math.max(.02,sx).toFixed(3)+' 1)"><rect x="-204" y="-32" width="408" height="64" rx="10" fill="#2a1d14" opacity=".2" transform="translate(5 7)"/><rect x="-204" y="-32" width="408" height="64" rx="10" fill="#f6cc5e" '+IKs+'/><path d="M-192 -20h384M-192 20h384" stroke="#fff6d6" stroke-width="2.5" stroke-dasharray="6 6" opacity=".8"/>'+txt(22,12,label,32,'#2a1d14')+'</g>';
 var b=popS(p-.35,.4);if(b>0)o+='<g transform="translate(-150 0) scale('+b.toFixed(3)+') rotate(-8)"><circle r="30" fill="#d0453b" '+IKs+'/><path d="M-13 -6h26M-13 6h26M7 -16l-14 32" stroke="#fff8e8" stroke-width="5" stroke-linecap="round"/></g>';
 o+='</g>';if(p>.4&&p<1)o+=sparks(x+180,y-20,p-.4,90)+sparks(x-170,y+10,p-.45,70);return o}
function scalePans(lt,t1,t2,tb){var o=ribbon(lt,tb,880,92,'ใช้หลักต่างกัน');
 var tilt=springTo(lt-t1-.35,-7)+springTo(lt-t2-.35,7),a0=eo(K(lt/.5)),PY=-150;
 o+='<g transform="translate(880 '+(372+30*(1-a0)).toFixed(1)+') scale(.92)" opacity="'+K(lt/.25).toFixed(2)+'">';
 o+='<ellipse cx="0" cy="166" rx="150" ry="13" fill="#2a1d14" opacity=".16"/><path d="M-122 160h244l-20 -26h-204z" fill="#a8703a" '+IKs+'/><path d="M-110 152h220" stroke="#c98e50" stroke-width="3"/><path d="M-72 134h144l-16 -24h-112z" fill="#c9924e" '+IKs+'/>';
 o+='<rect x="-12" y="'+PY+'" width="24" height="262" fill="#d9a85a" '+IKs+'/><rect x="-3" y="'+(PY+6)+'" width="6" height="250" fill="#f6d690" opacity=".85"/>';
 [-92,-6,74].forEach(function(y){o+='<rect x="-19" y="'+y+'" width="38" height="12" rx="5" fill="#c9924e" stroke="#2a1d14" stroke-width="2.5"/>'});
 o+='<path d="M-11 '+(PY-8)+'h22l-5 -10h-12z" fill="#c9924e" stroke="#2a1d14" stroke-width="2.5"/><circle cy="'+(PY-34)+'" r="17" fill="#f2c14e" '+IKs+'/><circle cx="-5" cy="'+(PY-39)+'" r="5" fill="#fff6d0"/>';
 var r=tilt*Math.PI/180,L=236;
 [[-1,'420','ต้องจงใจ','หรือประมาทเลินเล่อ','#8cc4ff',IC_MAG,t1],[1,'437','กฎหมายสันนิษฐาน','ไม่ต้องดูว่าประมาทไหม','#f6cc5e',IC_CAR,t2]].forEach(function(s){var ex=s[0]*L*Math.cos(r),ey=PY+s[0]*L*Math.sin(r);
  o+='<g transform="translate('+ex.toFixed(1)+' '+ey.toFixed(1)+')">';
  [[-86,150],[86,150]].forEach(function(c){o+='<path d="M0 0L'+c[0]+' '+c[1]+'" stroke="#8a6a3e" stroke-width="3"/>';for(var k=1;k<5;k++)o+='<circle cx="'+(c[0]*k/5).toFixed(1)+'" cy="'+(c[1]*k/5).toFixed(1)+'" r="3" fill="#c9a24a" stroke="#2a1d14" stroke-width="1.5"/>'});
  o+='<circle r="8" fill="#c9924e" stroke="#2a1d14" stroke-width="2.5"/>';
  var p=lt-s[6];if(p>=0){var f=K(p/.35),dy=-320*(1-f*f),sq=p>.35?1-.12*Math.exp(-(p-.35)*10)*Math.cos((p-.35)*26):1;o+='<g transform="translate(0 '+(84+dy).toFixed(1)+') scale('+(1.12*(2-sq)).toFixed(3)+' '+(1.12*sq).toFixed(3)+')" opacity="'+K(p/.12).toFixed(2)+'">'+lawMini(s[1],s[2],s[3],s[4],'',s[5])+'</g>'}
  o+='<path d="M-104 150h208q-12 46 -104 46t-104 -46z" fill="#e6c46a" '+IKs+'/><path d="M-84 160q30 18 60 18" stroke="#fff6d0" stroke-width="4" fill="none" opacity=".7" stroke-linecap="round"/>';
  if(p>.35&&p<1)o+=sparks(0,90,p-.35,100);o+='</g>'});
 o+='<g transform="translate(0 '+PY+') rotate('+tilt.toFixed(2)+')"><rect x="-250" y="-8" width="500" height="16" rx="8" fill="#d9a85a" '+IKs+'/><path d="M-238 -2h476" stroke="#f6d690" stroke-width="4" stroke-linecap="round"/><circle cx="-244" r="11" fill="#c9924e" '+IKs+'/><circle cx="244" r="11" fill="#c9924e" '+IKs+'/></g><circle cy="'+PY+'" r="13" fill="#f2c14e" '+IKs+'/>';
 return o+'</g>'}
function tag437(lt,t0){var p=lt-t0;if(p<0)return '';var e=K(p/.5),sl=back(e),x=470+560*(1-sl),rot=3+(1-eo(e))*18,c=uid('t4'),o='';
 var a=K((p-.8)/.5);if(a>0){var L0=150;o+='<path d="M440 214Q440 262 520 290" stroke="#2a1d14" stroke-width="5" fill="none" stroke-dasharray="10 9" stroke-linecap="round" opacity=".85" clip-path="none" stroke-dashoffset="0" style="stroke-dasharray:10 9"/>'.replace('opacity=".85"','opacity="'+(.85*a).toFixed(2)+'"')+(a>.6?'<path d="M508 296l18 -2-8 -16" stroke="#2a1d14" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>':'')}
 o+='<g transform="translate('+x.toFixed(1)+' 150) rotate('+rot.toFixed(2)+')" opacity="'+K(p/.15).toFixed(2)+'"><rect x="-216" y="-52" width="432" height="104" rx="22" fill="#2a1d14" opacity=".2" transform="translate(7 9)"/><clipPath id="'+c+'"><rect x="-216" y="-52" width="432" height="104" rx="22"/></clipPath><rect x="-216" y="-52" width="432" height="104" rx="22" fill="#fffdf6" '+IKs+'/>';
 o+='<g clip-path="url(#'+c+')"><rect x="-216" y="-52" width="150" height="104" fill="#f6cc5e"/><rect x="-216" y="-52" width="150" height="28" fill="#d39b22"/><circle cx="190" cy="40" r="60" fill="#f6cc5e" opacity=".22"/>';
 var sh=K((p-.45)/.6);if(sh>0&&sh<1)o+='<rect x="'+(-300+600*sh).toFixed(0)+'" y="-70" width="46" height="150" fill="#fff" opacity=".55" transform="skewX(-20)"/>';
 o+='</g><path d="M-66 -52V52" stroke="#2a1d14" stroke-width="3"/><rect x="-216" y="-52" width="432" height="104" rx="22" fill="none" '+IKs+'/>'+txt(-141,-32,'ป.พ.พ. มาตรา',16,'#fff8e8')+txt(-141,30,'437',50,'#2a1d14');
 o+='<g transform="translate(-38 -10)">'+'<g transform="scale(1.3)">'+IC_CAR+'</g></g>'+txt(-10,-2,'คนขับ = ผู้ควบคุมรถ',26,'#2a1d14','start')+txt(-50,30,'โจทก์ยกขึ้นตอนอุทธรณ์',18,'#5a4630','start');
 var st=popS(p-.55,.35);if(st>0)o+='<g transform="translate(176 -50) rotate(12) scale('+(st*(1+.6*(1-K((p-.55)/.2)))).toFixed(3)+')"><path d="M-52 -18h104l-8 18 8 18h-104l8 -18z" fill="#d0453b" '+IKs+'/>'+txt(0,9,'เหตุใหม่',22,'#fff8e8')+'</g>';
 o+='</g>';if(p>.55&&p<1.1)o+=sparks(x+176,100,p-.55,90);return o}
