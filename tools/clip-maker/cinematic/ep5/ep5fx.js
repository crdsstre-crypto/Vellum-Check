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
function longScreen(lt,t0){var p=lt-t0;if(p<0)return '';var a=eo(K(p/.5)),sc=K((p-.6)/2.4),off=-260*(sc<.5?2*sc*sc:1-Math.pow(-2*sc+2,2)/2);var o='<g transform="translate('+(980+80*(1-a)).toFixed(1)+' 330) rotate(3)" opacity="'+K(p/.2).toFixed(2)+'"><rect x="-206" y="-226" width="420" height="460" rx="20" fill="#000" opacity=".2" transform="translate(6 8)"/><rect x="-210" y="-230" width="420" height="460" rx="20" fill="#3b4250" '+IKs+'/><clipPath id="lsc"><rect x="-194" y="-214" width="388" height="428" rx="8"/></clipPath><g clip-path="url(#lsc)"><rect x="-194" y="-214" width="388" height="428" fill="#fffdf6"/><g transform="translate(0 '+off.toFixed(1)+')">';
 o+='<rect x="-170" y="-196" width="250" height="26" rx="5" fill="#9e3b2e"/>';for(var i=0;i<26;i++){var w=[300,330,280,320,250,310][i%6];o+='<path d="M-170 '+(-150+i*24)+'h'+w+'" stroke="#d9cdb8" stroke-width="9" stroke-linecap="round"/>'}
 o+='</g></g><rect x="-194" y="-214" width="388" height="428" rx="8" fill="none" stroke="#2a1d14" stroke-width="2"/></g>';
 var q=lt-t0-2.6;if(q>0){var s=popS(q,.4);o+='<g transform="translate(1140 140) scale('+Math.max(.02,s).toFixed(3)+')"><rect x="-74" y="-26" width="148" height="52" rx="26" fill="#d0453b" '+IKs+'/>'+txt(0,9,'ยาวมาก!',24,'#fff8e8')+'</g>'}
 return o}

// ---------- บันไดศาล 3 ชั้น ----------
function courtSkyBg(){var o='<defs>'+L('csb',['#bfe0ff','#e6f3ff','#fff4e0'])+RG('css','#fff6c8',.9)+'</defs><rect width="1280" height="720" fill="url(#csb)"/><circle cx="1050" cy="120" r="170" fill="url(#css)"/>'+cloud2(220,110,.8)+cloud2(760,80,.55)+'<path d="M0 600Q320 570 640 590T1280 580V720H0Z" fill="#c9dcb8"/><path d="M0 640Q400 620 1280 650V720H0Z" fill="#b6d0a2"/>';return o}
function courthouse(x,y,s,glow){var o='<g transform="translate('+x+' '+y+') scale('+s+')">';if(glow>0)o+='<circle cx="0" cy="-120" r="'+(115+20*glow)+'" fill="#fff2b8" opacity="'+(.55*glow).toFixed(2)+'"/>';
 o+='<path d="M-130 -150L0 -210L130 -150Z" fill="#f2e8d6" '+IKs+'/><circle cx="0" cy="-168" r="14" fill="#f2c14e" '+IKs+'/><rect x="-124" y="-150" width="248" height="16" fill="#e8dcc6" '+IKs+'/>';
 for(var i=0;i<5;i++)o+='<rect x="'+(-108+i*50)+'" y="-134" width="18" height="110" fill="#fbf6ea" stroke="#2a1d14" stroke-width="2.5"/>';
 o+='<rect x="-134" y="-24" width="268" height="14" fill="#e8dcc6" '+IKs+'/><rect x="-144" y="-10" width="288" height="12" fill="#dccfb6" '+IKs+'/></g>';return o}
function courtLadder(lt,ts,opt){opt=opt||{};var o='',S=[['ศาลชั้นต้น','#7fb8ff'],['ศาลอุทธรณ์','#b99af2'],['ศาลฎีกา','#f2c14e']];
 var X0=220,Y0=520,W=300,H=110;
 S.forEach(function(st,i){var p=lt-ts[i];if(p<0)return;var e=eo(K(p/.5)),x=X0+i*W*.78,y=Y0-i*H,dy=40*(1-e);
  o+='<g transform="translate(0 '+dy.toFixed(1)+')" opacity="'+K(p/.2).toFixed(2)+'"><rect x="'+x+'" y="'+(y-H)+'" width="'+(W+(2-i)*W*.78)+'" height="'+H+'" fill="'+st[1]+'" '+IKs+'/><rect x="'+x+'" y="'+(y-H)+'" width="'+(W+(2-i)*W*.78)+'" height="16" fill="#fff" opacity=".35"/>'+txt(x+24,y-H/2+14,(i+1)+' · '+st[0],34,'#2a1d14','start')+'</g>'});
 var p3=lt-ts[2];if(p3>=0&&!opt.noHouse)o+=courthouse(838,190,.75,opt.glow!=null?opt.glow:K((p3-.3)/.6))+(p3>.3&&p3<1.2?sparks(838,90,p3-.3,160):'');
 if(opt.mark!=null){var m=opt.mark,mx=X0+m*W*.78+(m==2?250:320),my=Y0-m*H-H/2-6;o+='<g transform="translate('+mx+' '+my+')"><path d="M0 26l-16 -26h32z" fill="#d0453b" stroke="#2a1d14" stroke-width="3"/><circle cy="-10" r="22" fill="#d0453b" stroke="#2a1d14" stroke-width="3"/><circle cy="-10" r="8" fill="#fff8e8"/></g>'}
 return o}

// ---------- เลขฎีกา ----------
function dekaNo(lt,t1,t2){var o='',a=popS(lt-.1,.5);o+='<g transform="translate(640 300) scale('+Math.max(.02,a).toFixed(3)+')"><rect x="-430" y="-110" width="860" height="220" rx="30" fill="#000" opacity=".18" transform="translate(8 10)"/><rect x="-430" y="-110" width="860" height="220" rx="30" fill="#fffdf6" '+IKs+' stroke-width="4"/><rect x="-410" y="-90" width="250" height="36" rx="18" fill="#2a1d14"/>'+txt(-285,-64,'คำพิพากษาศาลฎีกาที่',20,'#f2c14e');
 var h1=K((lt-t1)/.4),h2=K((lt-t2)/.4);
 o+='<rect x="-360" y="-34" width="370" height="110" rx="18" fill="#7fb8ff" opacity="'+(.25+.5*h1).toFixed(2)+'"/><rect x="70" y="-34" width="290" height="110" rx="18" fill="#f2c14e" opacity="'+(.25+.5*h2).toFixed(2)+'"/>'+txt(-175,56,'12725',100,'#2a1d14')+txt(40,56,'/',100,'#2a1d14')+txt(215,56,'2555',100,'#2a1d14')+'</g>';
 [[465,'เลขที่คำพิพากษา','#2f5a8a',t1],[855,'ปี พ.ศ.','#a8741a',t2]].forEach(function(l){var p=lt-l[3];if(p<0)return;var s=popS(p,.4);o+='<g transform="translate('+l[0]+' 470) scale('+Math.max(.02,s).toFixed(3)+')"><path d="M-10 -40l10 -18 10 18z" fill="'+l[2]+'"/><rect x="-130" y="-40" width="260" height="56" rx="16" fill="'+l[2]+'" '+IKs+'/>'+txt(0,-2,l[1],26,'#fff8e8')+'</g>'});
 return o}

// ---------- ย่อสั้น vs ฉบับเต็ม ----------
function twoDocs(lt,t1,t2){var o='',D=[[700,'ย่อสั้น',5,'อ่านก่อน','#3fae6a',t1,-4],[1010,'ฉบับเต็ม',13,'อ่านทีหลัง','#7fb8ff',t2,4]];
 D.forEach(function(d){var p=lt-d[5];if(p<0)return;var e=eo(K(p/.5)),y=330+60*(1-e);var h=d[2]*20+90;o+='<g transform="translate('+d[0]+' '+y.toFixed(1)+') rotate('+d[6]+')" opacity="'+K(p/.2).toFixed(2)+'"><rect x="-126" y="'+(-h/2+8)+'" width="252" height="'+h+'" rx="14" fill="#000" opacity=".18" transform="translate(6 0)"/><rect x="-130" y="'+(-h/2)+'" width="260" height="'+h+'" rx="14" fill="#fffdf6" '+IKs+'/>'+txt(0,-h/2+40,d[1],30,'#2a1d14');
  for(var i=0;i<d[2];i++)o+='<path d="M-100 '+(-h/2+70+i*20)+'h'+(170+((i*37)%30))+'" stroke="#d9cdb8" stroke-width="8" stroke-linecap="round"/>';
  var b=popS(p-.4,.4);o+='<g transform="translate(0 '+(h/2+6)+') scale('+Math.max(.02,b).toFixed(3)+')"><rect x="-80" y="-22" width="160" height="44" rx="22" fill="'+d[4]+'" '+IKs+'/>'+txt(0,8,d[3],22,'#fff8e8')+'</g></g>'});
 var q=lt-t1-.2;if(q>0){var a=eo(K(q/.4));o+='<g opacity="'+a.toFixed(2)+'"><path d="M800 130Q855 90 905 130" stroke="#2a1d14" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M800 130Q855 90 905 130" stroke="#ffd84d" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M890 112l16 20-24 6" stroke="#2a1d14" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'+txt(853,84,'1 → 2',22,'#2a1d14')+'</g>'}
 return o}

// ---------- หน้าฎีกาจริง (ย่อสั้น) ----------
function dekaPage(lt,t0){var p=lt-t0;if(p<0)return '';var e=eo(K(p/.6)),x=640+500*(1-e);return '<g transform="translate('+x.toFixed(1)+' 330) scale(.94) rotate('+(-2*(1-e)).toFixed(2)+')">'+paper(-430,-250,860,500,'deka.supremecourt.or.th','#9e3b2e')+txt(-400,-180,'คำพิพากษาศาลฎีกาที่ 12725/2555',34,'#9e3b2e','start')+fo(-400,-150,800,380,'ความรับผิดตาม ป.พ.พ. มาตรา 420 เป็นความรับผิดของตนเองที่เกิดจากการกระทำโดยจงใจหรือประมาทเลินเล่อ ส่วนความรับผิดตามมาตรา 437 วรรคหนึ่ง เป็นความรับผิดของผู้ครอบครองหรือควบคุมดูแลยานพาหนะอันเดินด้วยกำลังเครื่องจักรกล…','font-size:30px;line-height:1.7;color:#3a2c1e')+'<rect x="-400" y="196" width="230" height="40" rx="10" fill="#efe2cf" stroke="#2a1d14" stroke-width="2.5"/>'+txt(-285,223,'ฉบับย่อสั้น (บางส่วน)',19,'#6a5236')+'</g>'+(p>.6&&p<1.3?sparks(1060,140,p-.6,120):'')}

// ---------- ถนนบนเขา + รถพ่วงพลิก ----------
function mountBg(){var o='<defs>'+L('mtb',['#a9d4ff','#dff0ff','#fff2dc'])+'</defs><rect width="1280" height="720" fill="url(#mtb)"/>'+cloud2(260,100,.8)+cloud2(900,70,.6);
 o+='<path d="M-40 520L220 230 420 430 640 170 900 450 1080 280 1320 520Z" fill="#9cc490" '+IKs+'/><path d="M640 170l-60 70 30 -6 30 30 30 -40 30 10z" fill="#fff" opacity=".7"/>';
 o+='<path d="M-40 560Q300 470 700 520T1320 480V720H-40Z" fill="#7fb36a" '+IKs+'/>';
 o+='<path d="M-40 640Q380 560 760 600T1320 560" stroke="#2a1d14" stroke-width="86" fill="none"/><path d="M-40 640Q380 560 760 600T1320 560" stroke="#8a8f98" stroke-width="80" fill="none"/><path d="M-40 640Q380 560 760 600T1320 560" stroke="#fff" stroke-width="4" stroke-dasharray="26 22" fill="none"/>';
 o+=lushTree(120,560,.7)+lushTree(1180,520,.6,'#86c472','#5f9f55','#b4e096')+'<g transform="translate(980 600)"><rect x="-4" y="-80" width="8" height="80" fill="#9aa1ab" stroke="#2a1d14" stroke-width="2.5"/><g transform="translate(0 -96) rotate(45)"><rect x="-30" y="-30" width="60" height="60" rx="6" fill="#ffd84d" stroke="#2a1d14" stroke-width="3"/></g><path d="M-12 -104q12 -16 24 0" stroke="#2a1d14" stroke-width="5" fill="none"/></g>';return o}
function truck(lt,t0,tf){var p=lt-t0;if(p<0)return '';var pf=lt-tf,dx=-260*(1-eo(K(p/1.2))),k=pf<0?0:eo(K(pf/.9)),r=180*k,hop=-110*Math.sin(Math.PI*k),sx=150*k;
 var o='<g transform="translate('+(560+(pf<0?dx:0)+sx).toFixed(1)+' '+(640+hop).toFixed(1)+')">';
 o+='<ellipse cx="-20" cy="'+(38-hop).toFixed(1)+'" rx="'+(220-60*Math.sin(Math.PI*k)).toFixed(0)+'" ry="18" fill="#000" opacity=".2"/><g transform="rotate('+r.toFixed(1)+' -22 -44)"><rect x="-200" y="-110" width="260" height="110" rx="8" fill="#e8746a" '+IKs+'/><rect x="-186" y="-96" width="232" height="18" rx="4" fill="#fff" opacity=".3"/><g transform="translate(-70 -55)"><rect x="-60" y="-34" width="120" height="68" rx="6" fill="#c9cfd8" stroke="#2a1d14" stroke-width="3"/><path d="M-40 -20h80M-40 0h80M-40 20h80" stroke="#8a8f98" stroke-width="6"/></g><rect x="66" y="-90" width="90" height="90" rx="10" fill="#5fa8d3" '+IKs+'/><rect x="88" y="-80" width="56" height="34" rx="5" fill="#dff1ff" stroke="#2a1d14" stroke-width="2.5"/>';
 [-150,-40,120].forEach(function(wx){o+='<circle cx="'+wx+'" cy="4" r="22" fill="#2a1d14"/><circle cx="'+wx+'" cy="4" r="9" fill="#c4ccd6"/>'});o+='</g></g>';
 if(pf>.85){var q=pf-.85;o+=puff(560+150,640,q)+puff(560+60,650,q-.1);var s1=popS(q-.1,.35);if(s1>0)o+='<g transform="translate(860 430) scale('+s1.toFixed(3)+')"><path d="M0 -44L12 -16 44 -26 22 0 46 22 14 18 6 48 -6 18 -40 30 -20 2 -44 -22 -12 -16Z" fill="#ffd84d" stroke="#2a1d14" stroke-width="3.5"/>'+txt(0,9,'โครม!',20,'#d0453b')+'</g>'}
 return o}
function claimTags(lt,t0){var o='',T=[['ม.420','ลูกจ้างขับประมาท',H4.how],['+ ม.425','นายจ้างต้องร่วมรับผิด',H4.eff]];T.forEach(function(t,i){var p=lt-t0-i*.9;if(p<0)return;var s=popS(p,.45);o+='<g transform="translate(330 '+(170+i*120)+') scale('+Math.max(.02,s).toFixed(3)+') rotate('+(i?3:-3)+')"><rect x="-230" y="-44" width="460" height="88" rx="20" fill="#000" opacity=".18" transform="translate(6 8)"/><rect x="-230" y="-44" width="460" height="88" rx="20" fill="#fffdf6" '+IKs+'/><rect x="-230" y="-44" width="150" height="88" rx="20" fill="'+t[2]+'" '+IKs+'/>'+txt(-155,12,t[0],32,'#2a1d14')+txt(70,10,t[1],26,'#2a1d14')+'</g>'});return o}

// ---------- ตาชั่ง 420 / 437 ----------
function scalePans(lt,t1,t2){var o='',a=eo(K(lt/.5));var tilt=0;o+='<g transform="translate(880 380) scale(.92)" opacity="'+K(lt/.2).toFixed(2)+'"><rect x="-10" y="-150" width="20" height="300" fill="#a8743f" '+IKs+'/><rect x="-90" y="140" width="180" height="26" rx="8" fill="#8a5a32" '+IKs+'/><circle cy="-160" r="16" fill="#f2c14e" '+IKs+'/><path d="M-240 -140H240" stroke="#2a1d14" stroke-width="12" stroke-linecap="round"/><path d="M-240 -140H240" stroke="#c9a24a" stroke-width="6" stroke-linecap="round"/>';
 [[-240,'ม.420','ต้องจงใจ','หรือประมาทเลินเล่อ',H4.how,t1],[240,'ม.437','กฎหมายสันนิษฐาน','ไม่ต้องดูว่าประมาทไหม',H4.exc,t2]].forEach(function(s){var p=lt-s[5],sh=p>=0?popS(p,.45):0;o+='<path d="M'+s[0]+' -140l-60 110M'+s[0]+' -140l60 110" stroke="#2a1d14" stroke-width="3"/><path d="M'+(s[0]-90)+' -30h180q-10 40 -90 40t-90 -40z" fill="#e6c46a" '+IKs+'/>';
  if(sh>0)o+='<g transform="translate('+s[0]+' -110) scale('+sh.toFixed(3)+')"><rect x="-130" y="-120" width="260" height="110" rx="18" fill="#fffdf6" '+IKs+'/><rect x="-130" y="-120" width="260" height="38" rx="18" fill="'+s[4]+'" '+IKs+'/>'+txt(0,-92,s[1],26,'#2a1d14')+txt(0,-54,s[2],22,'#2a1d14')+txt(0,-26,s[3],18,'#6a5236')+'</g>'});
 o+='</g>';var q=lt-t2-.6;if(q>0){var b=eo(K(q/.4));o+='<g opacity="'+b.toFixed(2)+'" transform="translate(880 90)"><rect x="-200" y="-26" width="400" height="52" rx="26" fill="#2a1d14"/>'+txt(0,9,'ใช้หลักต่างกัน',26,'#f2c14e')+'</g>'}
 return o}

// ---------- เช็กลิสต์อ่านฎีกา ----------
function dekaCheck(lt,ts){var o='',I=[['ข้อเท็จจริง','เกิดอะไรขึ้น ใครฟ้องใคร',H4.who],['ประเด็น','ศาลต้องตัดสินเรื่องอะไร',H4.how],['เหตุผลของศาล','ทำไมศาลตัดสินแบบนั้น',H4.eff]],a=eo(K(lt/.45));
 o+='<g opacity="'+K(lt/.25).toFixed(2)+'" transform="translate('+(60*(1-a)).toFixed(1)+' 0)"><rect x="568" y="104" width="652" height="400" rx="26" fill="#000" opacity=".16"/><rect x="560" y="96" width="660" height="400" rx="26" fill="#fffdf6" '+IKs+' stroke-width="4"/><rect x="584" y="74" width="300" height="44" rx="22" fill="#2a1d14"/>'+txt(734,103,'อ่านฎีกา หา 3 อย่าง',22,'#f2c14e');
 I.forEach(function(t,i){var y=190+i*104,p=lt-ts[i];if(p>=0){var sw=K(p/.45);o+='<rect x="576" y="'+(y-40)+'" width="'+(628*eo(sw)).toFixed(1)+'" height="84" rx="18" fill="'+t[2]+'" opacity=".22"/>'}
  o+='<circle cx="624" cy="'+y+'" r="26" fill="#fff8e8" stroke="#c9bfa8" stroke-width="3" stroke-dasharray="5 5"/>'+txt(668,y-2,t[0],32,p>=0?'#2a1d14':'#a89a84','start')+txt(668,y+30,t[1],20,p>=0?'#6a5236':'#c9bfa8','start');
  if(p>=0)o+='<g transform="translate(624 '+y+')">'+tickBadge(p)+'</g>'+(p<.6?sparks(624,y,p,70):'')});
 return o+'</g>'}
