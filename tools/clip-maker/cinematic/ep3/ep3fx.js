// ===== EP3 "ประมวลกฎหมายหลักที่ต้องรู้ก่อน" — scenes & inserts =====
var BK3={con:'#d9a93a',civ:'#2a4f7a',cri:'#9e3b2e',cpr:'#4f84b0',crp:'#d0705a'};
var IKs='stroke="#2a1d14" stroke-width="3" stroke-linejoin="round"';
function bk(x,y,s,c,ls){return '<g transform="translate('+x+' '+y+') scale('+s+')">'+cover2(c,ls)+'</g>'}
function popS(p,d){return p<0?0:back(K(p/(d||.42)))}
function txt(x,y,t,sz,c,anc,extra){return '<text x="'+x+'" y="'+y+'" text-anchor="'+(anc||'middle')+'" '+TX+' font-size="'+sz+'" fill="'+(c||'#2a1d14')+'" '+(extra||'')+'>'+t+'</text>'}
function sparks(cx,cy,p,sz){var o='';[[-1,-.8,.9,0],[1.1,-.5,.7,.12],[-.8,.6,.6,.25],[.9,.7,.8,.18],[0,-1.2,.6,.3]].forEach(function(s,j){var q=K((p-s[3])/.7),a=Math.sin(Math.PI*q);if(a>0)o+='<g opacity="'+a.toFixed(2)+'">'+star5(cx+s[0]*sz,cy+s[1]*sz,sz*.16*s[2]*(.5+a*.5),j%2?'#fff3c4':'#ffd84d',j*15)+'</g>'});return o}
function booktab(no,ab,full,c){return '<div class="tab"><i style="background:'+c+'"><span class="yn" style="color:#fff8e8">'+no+'</span></i><div><span class="pill">เล่มที่ '+no+' · BOOK '+no+'</span><b>'+ab+'</b><small style="letter-spacing:0;font-size:19px;font-weight:700">'+full+'</small></div></div>'}

// ---------- 1. ร้านถ่ายเอกสารหน้ามหาวิทยาลัย ----------
function copier(x,y,s){return '<g transform="translate('+x+' '+y+') scale('+s+')"><rect x="-96" y="-210" width="192" height="210" rx="10" fill="#e9e6df" '+IKs+'/><rect x="-104" y="-232" width="208" height="30" rx="6" fill="#d4d0c6" '+IKs+'/><rect x="-80" y="-190" width="110" height="34" rx="5" fill="#3b4250" '+IKs+'/><rect x="-72" y="-182" width="60" height="18" rx="3" fill="#9fe0c0"/><circle cx="52" cy="-173" r="9" fill="#5fcaa8" '+IKs+'/><rect x="-96" y="-120" width="192" height="10" fill="#cfcac0"/><rect x="-80" y="-96" width="160" height="22" rx="4" fill="#d4d0c6" '+IKs+'/><rect x="-80" y="-56" width="160" height="22" rx="4" fill="#d4d0c6" '+IKs+'/><rect x="100" y="-150" width="60" height="16" rx="3" fill="#fffdf6" '+IKs+'/><rect x="-86" y="-4" width="20" height="10" fill="#2a1d14"/><rect x="66" y="-4" width="20" height="10" fill="#2a1d14"/></g>'}
function sheetPile(x,y,n,c){var o='';for(var i=0;i<n;i++)o+='<rect x="'+(x+((i*7)%5)-2)+'" y="'+(y-8-i*8)+'" width="96" height="9" rx="2" fill="'+(i%3===2?c:'#fffdf6')+'" stroke="#2a1d14" stroke-width="2"/>';return o}
function coilBook(x,y,c,t){var o='<rect x="'+x+'" y="'+(y-120)+'" width="88" height="120" rx="4" fill="'+c+'" '+IKs+'/><rect x="'+(x+12)+'" y="'+(y-96)+'" width="64" height="30" rx="3" fill="#fffdf6"/>'+txt(x+44,y-74,t,15)+'';for(var k=0;k<7;k++)o+='<path d="M'+(x-6)+' '+(y-110+k*16)+'q6 -8 14 0" fill="none" stroke="#5a5a62" stroke-width="3"/>';return o}
function copyBg(){var o='<defs>'+L('cpw',['#fbe9d6','#f3d6bd'])+L('cps',['#a9dbf5','#e4f4fb','#fff4dc'])+RG('cpl','#fff6d8',.7)+'</defs><rect width="1280" height="720" fill="url(#cpw)"/>';
 // storefront glass + campus gate outside
 o+='<clipPath id="cpwin"><rect x="30" y="70" width="380" height="440" rx="10"/></clipPath><g clip-path="url(#cpwin)"><rect x="30" y="70" width="380" height="440" fill="url(#cps)"/>'+hillsFar(380,'#bfe0b4');
 o+='<g><rect x="80" y="230" width="34" height="200" fill="#efe2cf" '+IKs+'/><rect x="300" y="230" width="34" height="200" fill="#efe2cf" '+IKs+'/><path d="M66 238Q207 140 348 238" fill="none" stroke="#c8603f" stroke-width="18"/><path d="M66 238Q207 140 348 238" fill="none" stroke="#2a1d14" stroke-width="3" opacity=".5"/><rect x="150" y="196" width="114" height="34" rx="6" fill="#fff8e8" '+IKs+'/>'+txt(207,221,'มหาวิทยาลัย',18,'#9a412e')+'</g>';
 o+=tree(390,440,.9,'#7fb05c')+'<rect x="30" y="430" width="380" height="80" fill="#cdbfa8"/></g><path d="M220 300v210M30 300h380" stroke="#fffaf0" stroke-width="12" opacity=".95"/><path d="M220 300v210M30 300h380" stroke="#2a1d14" stroke-width="2" opacity=".35"/><path d="M60 90l90 0-90 130z" fill="#fff" opacity=".35"/><rect x="30" y="70" width="380" height="440" rx="10" fill="none" '+IKs+'/>';
 o+='<path d="M30 510L410 510 640 720 0 720z" fill="#fff6d8" opacity=".4"/>';
 // banner
 o+='<path d="M560 0v20M1100 0v20" stroke="#2a1d14" stroke-width="3"/><rect x="510" y="18" width="640" height="58" rx="12" fill="#2f5a8a" '+IKs+'/>'+txt(830,58,'ถ่ายเอกสาร · เข้าเล่ม · ชีทสรุป',30,'#fff3c4');
 // copiers
 o+=copier(560,520,1)+copier(790,520,.92);
 // shelf of codes + coil sheets
 o+='<rect x="930" y="110" width="320" height="410" rx="6" fill="#d9b48a" '+IKs+'/>';
 [210,320,430].forEach(function(y,r){o+='<rect x="940" y="'+(y-96)+'" width="300" height="94" fill="#b98f66"/><rect x="930" y="'+y+'" width="320" height="12" fill="#c49a6c" '+IKs+'/>'});
 var cs=[BK3.civ,BK3.cri,BK3.cpr,BK3.crp,BK3.con,'#3f6b47','#6a3f62'];
 for(var j=0;j<4;j++)o+='<g transform="translate('+(980+j*66)+' 210)"><rect x="-26" y="-88" width="52" height="88" rx="3" fill="'+cs[j]+'" '+IKs+'/><rect x="-18" y="-70" width="36" height="16" rx="2" fill="#f7efdc"/><path d="M-26 -30h52" stroke="#e6c46a" stroke-width="3"/></g>';
 o+=coilBook(960,320,'#f39a8e','ชีท ปี 1')+coilBook(1070,320,'#7fa2ff','สรุปแพ่ง')+'<rect x="1170" y="236" width="56" height="28" rx="5" fill="#ffd84d" '+IKs+'/>'+txt(1198,256,'ใหม่!',16);
 o+=sheetPile(960,430,6,'#fbd7a0')+sheetPile(1100,430,4,'#c7e3f6');
 o+='<circle cx="700" cy="200" r="420" fill="url(#cpl)"/><rect y="520" width="1280" height="200" fill="#d8c3a4"/><rect y="516" width="1280" height="8" fill="#2a1d14" opacity=".45"/>';
 return o}
function copyFg(){var o='<rect x="-20" y="590" width="1320" height="26" rx="8" fill="#f2dcc0" '+IKs+'/><rect x="-20" y="616" width="1320" height="140" fill="#b5523b" '+IKs+'/><path d="M-20 636h1320" stroke="#e6c46a" stroke-width="4"/>';
 o+=sheetPile(80,590,9,'#fbd7a0')+sheetPile(200,590,5,'#c7e3f6')+'<rect x="1040" y="540" width="150" height="50" rx="6" fill="#fff8e8" '+IKs+'/>'+txt(1115,574,'ชีทสรุป ปี 1',20,'#9e3b2e');return o}

// ---------- 4 เล่มหลัก + 1 ฉบับพิเศษ ----------
function fourPlusOne(lt,t){return '<g transform="translate(0 -46)">'+fourPlusOne0(lt,t)+'</g>'}
function fourPlusOne0(lt,t){var o='<defs>'+RG('fpg','#ffe9a8',.85)+'</defs>';
 o+='<path d="M520 470h740v16H520z" fill="#6a4a2e" '+IKs+'/><path d="M520 486h740v8H520z" fill="#3a2418"/>';
 var B=[[BK3.civ,['ป.พ.พ.']],[BK3.cri,['ป.อ.']],[BK3.cpr,['ป.วิ.','แพ่ง']],[BK3.crp,['ป.วิ.','อาญา']]];
 B.forEach(function(b,i){var p=lt-(t[0]+i*.28);if(p<0)return;var x=590+i*124,sc=popS(p);o+='<ellipse cx="'+x+'" cy="474" rx="'+(60*eo(p/.4))+'" ry="7" fill="#000" opacity=".25"/>'+bk(x,470+14*(1-eo(p/.4)),.72*Math.max(.02,sc),b[0],b[1]);
  if(p<.6)o+=txt(x,250-40*eo(p/.5),String(i+1),44,'#fff8e8','middle','stroke="#2a1d14" stroke-width="6" paint-order="stroke" opacity="'+(1-K(p/.6)).toFixed(2)+'"')});
 var p=lt-t[1];if(p>=0){var x=1130;if(p<1.2)o+='<circle cx="'+x+'" cy="330" r="'+(70+130*eo(p/1))+'" fill="url(#fpg)" opacity="'+(1-K(p/1.2)).toFixed(2)+'"/>';
  o+='<ellipse cx="'+x+'" cy="474" rx="'+(74*eo(p/.4))+'" ry="8" fill="#000" opacity=".28"/>'+bk(x,470,.9*Math.max(.02,popS(p,.5)),BK3.con,['รัฐ','ธรรมนูญ'])+sparks(x,330,p,150);
  o+='<g opacity="'+K(p/.3).toFixed(2)+'"><rect x="'+(x-70)+'" y="'+(176-10*(1-eo(p/.4)))+'" width="140" height="34" rx="17" fill="#2a1d14"/>'+txt(x,199,'+1 ฉบับพิเศษ',19,'#f2c14e')+'</g>'}
 var q=lt-t[2];if(q>=0){var a=eo(q/.5);o+='<g opacity="'+a.toFixed(2)+'" transform="translate(0 '+(20*(1-a)).toFixed(1)+')">';
  o+='<rect x="560" y="506" width="650" height="44" rx="10" fill="#f7efdc" opacity=".95" '+IKs+'/>';
  for(var k2=0;k2<9;k2++)o+='<rect x="'+(576+k2*22)+'" y="514" width="16" height="28" rx="2" fill="'+['#9a8f80','#b5ab9c','#8a8072'][k2%3]+'" stroke="#2a1d14" stroke-width="1.6"/>';
  o+=txt(990,537,'+ พ.ร.บ. อื่น ๆ อีกมาก (เรียนทีหลัง)',22,'#5a4630')+'</g>'}
 return o}

// ---------- 2. ห้องจัดแสดง: รัฐธรรมนูญ ----------
function vaultBg(){var o='<defs>'+L('vw',['#22324e','#1a2640'])+'<linearGradient id="vbm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2c0" stop-opacity=".5"/><stop offset="1" stop-color="#fff2c0" stop-opacity="0"/></linearGradient>'+RG('vfl','#ffe2a0',.5)+'</defs><rect width="1280" height="720" fill="url(#vw)"/>';
 o+='<path d="M380 560V230Q640 20 900 230V560Z" fill="#2c3f60" '+IKs+'/><path d="M420 560V250Q640 80 860 250V560Z" fill="#1f2d48"/>';
 [150,1130].forEach(function(x){o+='<rect x="'+(x-46)+'" y="120" width="92" height="440" fill="#d8ccb6" '+IKs+'/><rect x="'+(x-60)+'" y="100" width="120" height="26" fill="#e8dcc6" '+IKs+'/><rect x="'+(x-60)+'" y="554" width="120" height="26" fill="#e8dcc6" '+IKs+'/><path d="M'+(x-20)+' 130v420M'+(x+20)+' 130v420" stroke="#b8aa92" stroke-width="4"/>'});
 o+='<path d="M560 0L720 0L860 600L420 600Z" fill="url(#vbm)"/>';
 o+='<rect y="580" width="1280" height="140" fill="#162036"/><ellipse cx="640" cy="610" rx="420" ry="60" fill="url(#vfl)"/>';
 o+='<path d="M520 470h240l-20 30H540z" fill="#efe6d4" '+IKs+'/><rect x="550" y="500" width="180" height="90" fill="#e2d6be" '+IKs+'/><path d="M590 500v90M640 500v90M690 500v90" stroke="#c4b498" stroke-width="4"/><path d="M530 590h220v14H530z" fill="#efe6d4" '+IKs+'/>';
 return o}
function goldBook(lt){var o='<defs>'+RG('gbg','#ffe9a8',.9)+'</defs>',p=lt-.15;if(p<0)return '';
 o+='<circle cx="640" cy="330" r="'+(120+60*eo(p/1.2))+'" fill="url(#gbg)" opacity="'+(.55+.45*(1-K(p/1.4))).toFixed(2)+'"/>';
 o+=bk(645,470-30*eo(p/1),1.25*Math.max(.02,popS(p,.6)),BK3.con,['รัฐ','ธรรมนูญ'])+sparks(640,310,p,200);
 if(p<1)for(var r=0;r<10;r++){var a=r/10*Math.PI*2,r1=150+120*eo(p),r2=r1+40;o+='<path d="M'+(640+Math.cos(a)*r1).toFixed(1)+' '+(320+Math.sin(a)*r1*.8).toFixed(1)+'L'+(640+Math.cos(a)*r2).toFixed(1)+' '+(320+Math.sin(a)*r2*.8).toFixed(1)+'" stroke="#ffe9a0" stroke-width="6" stroke-linecap="round" opacity="'+(1-K(p)).toFixed(2)+'"/>'}
 return o}
// pyramid: tiers [label, small, t0]
function pyramid(lt,ts){var o='',T=[['รัฐธรรมนูญ','กฎหมายสูงสุด',BK3.con,'#fff8e8'],['พ.ร.บ. · ประมวลกฎหมาย','',BK3.civ,'#fff8e8'],['พ.ร.ฎ. · กฎกระทรวง','',"#6f8a7a",'#fff8e8']];
 var cx=520,y0=96,h=136;
 T.forEach(function(t,i){var p=lt-ts[i];if(p<0)return;var a=eo(p/.45),top=y0+i*h,wt=i===0?0:(i*h)*1.15,wb=((i+1)*h)*1.15,dy=-24*(1-a);
  var path=i===0?'M'+cx+' '+top+'L'+(cx+wb)+' '+(top+h)+'H'+(cx-wb)+'Z':'M'+(cx-wt)+' '+top+'H'+(cx+wt)+'L'+(cx+wb)+' '+(top+h)+'H'+(cx-wb)+'Z';
  o+='<g transform="translate(0 '+dy.toFixed(1)+')" opacity="'+K(p/.2).toFixed(2)+'"><path d="'+path+'" fill="'+t[2]+'" '+IKs+'/>';
  if(i===0){o+=txt(cx,top+h-34,t[0],30,t[3]);}else o+=txt(cx,top+h/2+14,t[0],34,t[3]);
  o+='</g>';
  if(i===0&&p<1.1)o+=sparks(cx,top+70,p,110)});
 var p0=lt-ts[0];if(p0>=0){var a0=eo(p0/.4);o+='<g opacity="'+a0.toFixed(2)+'"><path d="M'+(cx+150)+' 150h120" stroke="#f2c14e" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>'+txt(cx+290,160,'สูงสุด',34,'#f2c14e','start')+'</g>'}
 var p3=lt-ts[3];if(p3>=0){o+=stamp(lt,ts[3]+.25,1010,330,'ขัดไม่ได้','#d0453b',-8)}
 return o}

// ---------- 3. ห้องติวกลุ่ม (ป.พ.พ.) ----------
function tutorBg(){var o='<defs>'+L('tuw',['#efe9f6','#e2d9ee'])+L('tus',['#bfe6ff','#eaf7ff'])+RG('tul','#fff8e6',.6)+'</defs><rect width="1280" height="720" fill="url(#tuw)"/>';
 o+='<rect x="80" y="70" width="700" height="400" rx="10" fill="#fbfcfd" '+IKs+'/><rect x="80" y="460" width="700" height="16" rx="4" fill="#c9cfd8" '+IKs+'/><rect x="120" y="448" width="40" height="10" rx="3" fill="#2a4f7a"/><rect x="170" y="448" width="40" height="10" rx="3" fill="#9e3b2e"/>';
 o+='<path d="M120 110q40-14 80 0" fill="none" stroke="#c8d2de" stroke-width="5" stroke-linecap="round"/>';
 [['#ffe08a',690,100,6],['#ffc2b8',700,190,-5],['#c8ecc4',620,108,-3]].forEach(function(s){o+='<g transform="translate('+s[1]+' '+s[2]+') rotate('+s[3]+')"><rect width="64" height="64" fill="'+s[0]+'" '+IKs+'/><path d="M10 22h42M10 36h30" stroke="#2a1d14" stroke-width="2.5" opacity=".45"/></g>'});
 o+='<rect x="860" y="80" width="360" height="300" rx="8" fill="url(#tus)" '+IKs+'/>'+tree(1000,380,1.1,'#8fc46a')+'<path d="M1040 80v300M860 230h360" stroke="#fffaf0" stroke-width="10"/><path d="M860 80h360v300H860z" fill="none" '+IKs+'/><path d="M880 100l60 0-60 90z" fill="#fff" opacity=".4"/>';
 o+='<path d="M860 380L1220 380 1300 720 700 720z" fill="#fff8de" opacity=".3"/>'+plant(1230,560,.9,'#7fa2ff','#6fae5e');
 o+='<circle cx="560" cy="220" r="420" fill="url(#tul)"/><rect y="560" width="1280" height="160" fill="#c9b49a"/><rect y="556" width="1280" height="8" fill="#2a1d14" opacity=".4"/>';return o}
function tutorFg(){var o='<ellipse cx="660" cy="760" rx="640" ry="140" fill="#e8b47a" '+IKs+'/><ellipse cx="660" cy="770" rx="600" ry="110" fill="#d9a066"/>';
 o+='<g transform="translate(240 668) rotate(-8)"><rect x="-70" y="-46" width="140" height="92" rx="6" fill="#3b4250" '+IKs+'/><rect x="-60" y="-38" width="120" height="74" rx="3" fill="#cfe8ff"/></g>';
 o+=book2(880,620,200,44,BK3.civ,'ป.พ.พ.')+'<g transform="translate(1110 650) rotate(10)"><rect x="-26" y="-34" width="52" height="64" rx="8" fill="#fff8e8" '+IKs+'/><path d="M26 -16q20 0 18 18t-18 14" fill="none" '+IKs+'/></g>';return o}
// six books (บรรพ) as index tabs
var BANP=['หลักทั่วไป','หนี้','เอกเทศสัญญา','ทรัพย์สิน','ครอบครัว','มรดก'],BPC=['#7fa2ff','#f2c14e','#f39a8e','#5fcaa8','#e88fb4','#b99af2'];
function sixTabs(lt,ts,hdr){var o='',x0=150,y0=90,W=360,H=440;
 var a=eo(lt/.5);o+='<g transform="translate(0 '+(30*(1-a)).toFixed(1)+')" opacity="'+a.toFixed(2)+'">';
 o+='<ellipse cx="'+(x0+W/2)+'" cy="'+(y0+H+18)+'" rx="230" ry="18" fill="#000" opacity=".22"/>';
 // tabs behind cover
 BANP.forEach(function(n,i){var p=lt-ts[i];if(p<0)return;var e=eo(p/.4),y=y0+28+i*68,w=40+(500)*e;
  o+='<g><rect x="'+(x0+W-20)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="56" rx="10" fill="'+BPC[i]+'" '+IKs+'/>';
  if(e>.55)o+='<g opacity="'+K((e-.55)/.45).toFixed(2)+'">'+txt(x0+W+20,y+38,'บรรพ '+(i+1),22,'#2a1d14','start','opacity=".75"')+txt(x0+W+120,y+40,n,32,'#2a1d14','start')+'</g>';
  if(p<.5)o+=sparks(x0+W+20+w,y+28,p,60);o+='</g>'});
 o+='<rect x="'+(x0+10)+'" y="'+(y0+10)+'" width="'+W+'" height="'+H+'" rx="8" fill="#fbf3df" '+IKs+'/>';
 o+='<rect x="'+x0+'" y="'+y0+'" width="'+W+'" height="'+H+'" rx="10" fill="'+BK3.civ+'" '+IKs+'/><rect x="'+x0+'" y="'+y0+'" width="44" height="'+H+'" rx="10" fill="'+shade(BK3.civ,-.3)+'"/><rect x="'+(x0+70)+'" y="'+(y0+24)+'" width="'+(W-96)+'" height="'+(H-48)+'" rx="6" fill="none" stroke="#e6c46a" stroke-width="3"/>';
 o+='<g transform="translate('+(x0+W/2+22)+' '+(y0+110)+')">'+scales(0,0,.45,'#e6c46a')+'</g><rect x="'+(x0+90)+'" y="'+(y0+200)+'" width="'+(W-140)+'" height="120" rx="8" fill="#f7efdc" '+IKs+'/>'+txt(x0+W/2+20,y0+258,'ป.พ.พ.',50)+txt(x0+W/2+20,y0+298,'6 บรรพ',26,'#6a5236');
 o+='</g>';
 if(hdr!=null&&lt>=hdr){var q=eo((lt-hdr)/.45);o+='<g opacity="'+q.toFixed(2)+'" transform="translate(0 '+(-12*(1-q)).toFixed(1)+')"><rect x="470" y="22" width="440" height="52" rx="26" fill="#2a1d14"/>'+txt(690,58,'เรื่องระหว่าง “คน” กับ “คน”',27,'#f2c14e')+'</g>'}
 return o}

// ---------- 4. ทางชีวิต (ป.พ.พ. ตามเราไปทุกที่) ----------
function lifeBg(){var o='<defs>'+L('lfs',['#ffd9c2','#ffeedd','#e8f6ec'])+RG('lfn','#fff4c8',.9)+'</defs><rect width="1280" height="720" fill="url(#lfs)"/><circle cx="1050" cy="170" r="200" fill="url(#lfn)"/><circle cx="1050" cy="170" r="54" fill="#fff4c8" '+IKs+'/>';
 o+=cloud2(260,120,1)+cloud2(700,90,.8)+hillsFar(420,'#cfe6bf')+treeline(470,'#a8d088',3);
 o+='<rect y="460" width="1280" height="260" fill="#bcdca0"/>';
 o+='<path d="M-40 640C200 600 260 520 460 530S760 600 900 540 1140 470 1320 480" fill="none" stroke="#2a1d14" stroke-width="86" stroke-linecap="round" opacity=".85"/><path d="M-40 640C200 600 260 520 460 530S760 600 900 540 1140 470 1320 480" fill="none" stroke="#f2e2c4" stroke-width="80" stroke-linecap="round"/>';
 o+=flowers(120,560,5,2)+flowers(1100,600,6,5);return o}
function lifeIcon(k){if(k===0)return '<ellipse cx="0" cy="6" rx="34" ry="26" fill="#fff8e8" '+IKs+'/><circle cx="0" cy="-20" r="22" fill="#f2c9a4" '+IKs+'/><path d="M-30 6q30 22 60 0" fill="#c7e3f6" '+IKs+'/><path d="M-8 -22h0M8 -22h0" stroke="#2a1d14" stroke-width="5" stroke-linecap="round"/><path d="M-6 -12q6 5 12 0" fill="none" stroke="#2a1d14" stroke-width="2.5"/>';
 if(k===1)return '<circle cx="-14" cy="4" r="24" fill="none" stroke="#e6b33a" stroke-width="9"/><circle cx="-14" cy="4" r="24" fill="none" stroke="#2a1d14" stroke-width="2.5"/><circle cx="16" cy="4" r="24" fill="none" stroke="#d0d6de" stroke-width="9"/><circle cx="16" cy="4" r="24" fill="none" stroke="#2a1d14" stroke-width="2.5"/><path d="M-22 -30l8-10 8 10-8 8z" fill="#bfe9ff" '+IKs+'/>';
 if(k===2)return '<path d="M-38 -2L0 -36L38 -2V36H-38Z" fill="#fff8e8" '+IKs+'/><path d="M-46 0L0 -42L46 0" fill="none" stroke="#c8603f" stroke-width="10" stroke-linecap="round"/><path d="M-46 0L0 -42L46 0" fill="none" stroke="#2a1d14" stroke-width="2.5"/><rect x="-10" y="10" width="20" height="26" fill="#b5523b" '+IKs+'/><rect x="14" y="-2" width="16" height="14" fill="#bfe6ff" '+IKs+'/>';
 return '<rect x="-30" y="-30" width="60" height="64" rx="4" fill="#fffdf6" '+IKs+'/><path d="M-30 -30q-12 0-12 10t12 10M30 34q12 0 12-10t-12-10" fill="#efe2cf" '+IKs+'/><path d="M-18 -12h36M-18 0h36M-18 12h24" stroke="#b9ad96" stroke-width="3"/><path d="M8 22l10 18 4-10 10 2-10-16" fill="#b5523b" '+IKs+'/>'}
function lifeRoad(lt,ts,tb){return '<g transform="translate(0 -64)">'+lifeRoad0(lt,ts,tb)+'</g>'}
function lifeRoad0(lt,ts,tb){var o='',P=[[200,560,'เกิด','บรรพ 1'],[480,500,'แต่งงาน','บรรพ 5'],[780,540,'ซื้อบ้าน','บรรพ 3 · 4'],[1080,470,'มรดก','บรรพ 6']];
 P.forEach(function(q,i){var p=lt-ts[i];if(p<0)return;var s=popS(p,.45),x=q[0],y=q[1];
  o+='<g transform="translate('+x+' '+(y-150)+') scale('+Math.max(.02,s).toFixed(3)+')"><path d="M0 60V150" stroke="#2a1d14" stroke-width="10"/><path d="M0 60V150" stroke="#a8825c" stroke-width="5"/><circle r="66" fill="#fff8e8" '+IKs+'/><circle r="58" fill="'+BPC[[0,4,2,5][i]]+'" opacity=".45"/>'+lifeIcon(i)+'<rect x="-64" y="76" width="128" height="40" rx="10" fill="#2a1d14"/>'+txt(0,104,q[2],24,'#fff8e8')+'</g>';
  if(p<.6)o+=sparks(x,y-150,p,90);
  if(tb!=null&&lt>=tb+i*.18){var pb=lt-tb-i*.18,sb=popS(pb,.4);o+='<g transform="translate('+(x+52)+' '+(y-196)+') scale('+Math.max(.02,sb).toFixed(3)+') rotate(10)"><rect x="-30" y="-22" width="60" height="40" rx="6" fill="'+BK3.civ+'" '+IKs+'/>'+txt(0,6,'ป.พ.พ.',15,'#fff8e8')+'</g>'}
  o+='<g opacity="'+K((p-.3)/.3).toFixed(2)+'">'+txt(x,y+12,q[3],22,'#2a1d14','middle','stroke="#fff8e8" stroke-width="6" paint-order="stroke"')+'</g>'});
 return o}

// ---------- 5. ห้องเลกเชอร์ใหญ่ (ป.อ.) ----------
function audBg(){var o='<defs>'+L('auw',['#7a4e36','#5e3a28'])+L('aus',['#fbfaf4','#ece8dc'])+RG('aul','#fff2cc',.5)+'</defs><rect width="1280" height="720" fill="url(#auw)"/>';
 [60,1120].forEach(function(x){o+='<rect x="'+x+'" y="60" width="100" height="420" rx="6" fill="#8a5c40" stroke="#2a1d14" stroke-opacity=".5" stroke-width="3"/>'});
 o+='<rect x="260" y="40" width="760" height="410" rx="8" fill="#3a2a20" '+IKs+'/><rect x="276" y="56" width="728" height="378" rx="4" fill="url(#aus)"/><path d="M640 0v40" stroke="#2a1d14" stroke-width="4"/>';
 o+='<path d="M640 470L276 56H1004Z" fill="#fff" opacity="0"/><circle cx="640" cy="240" r="420" fill="url(#aul)"/>';
 o+='<rect x="1000" y="380" width="120" height="180" rx="6" fill="#4a2e1c" '+IKs+'/><path d="M990 380h140l-10-24H1000z" fill="#6a4a2e" '+IKs+'/><circle cx="1060" cy="460" r="22" fill="#d9b45a" '+IKs+'/>';
 o+='<rect y="540" width="1280" height="180" fill="#4a2e1e"/>';return o}
function audFg(){var o='';[[640,690,1500,'#8a2f2f'],[640,760,1700,'#7a2626']].forEach(function(r,k){o+='<path d="M'+(r[0]-r[2]/2)+' '+r[1]+'Q'+r[0]+' '+(r[1]-60)+' '+(r[0]+r[2]/2)+' '+r[1]+'V800H'+(r[0]-r[2]/2)+'Z" fill="'+r[3]+'" '+IKs+'/>';
  for(var i=0;i<9;i++){var x=r[0]-r[2]/2+120+i*(r[2]-240)/8,y=r[1]-34*Math.sin(Math.PI*(i/8))*1.5-6;o+='<ellipse cx="'+x+'" cy="'+(y-4)+'" rx="40" ry="34" fill="'+['#2b1d14','#3a2418','#4a2a1a'][(i+k)%3]+'"/>'}});return o}
function screenBook(lt,t0,c,ls,lab,X){X=X||660;var p=lt-t0;if(p<0)return '';var a=eo(p/.45);
 return '<g opacity="'+a.toFixed(2)+'">'+bk(X,410-14*(1-a),1.25*Math.max(.02,popS(p,.5)),c,ls)+'<g opacity="'+K((p-.3)/.3).toFixed(2)+'">'+txt(X+200,200,lab,34,'#2a1d14','start')+'</g></g>'}

// ---------- 6. ขั้นตอนในศาล (ป.วิ.) ----------
function procBg(){var o='<defs>'+'<radialGradient id="pcb" cx=".5" cy=".4" r=".85"><stop offset="0" stop-color="#f3fbf6"/><stop offset=".65" stop-color="#dff2ea"/><stop offset="1" stop-color="#c9e6dc"/></radialGradient>'+'</defs><rect width="1280" height="720" fill="url(#pcb)"/>';
 o+=cloud2(180,90,.7)+cloud2(1080,120,.6)+'<ellipse cx="640" cy="700" rx="760" ry="120" fill="#bfdfd2"/>';return o}
function node(x,y,ic,lab,c,p,small){var s=popS(p,.45);var o='<g transform="translate('+x+' '+y+') scale('+Math.max(.02,s).toFixed(3)+')"><circle r="62" fill="#fff8e8" '+IKs+'/><circle r="54" fill="'+c+'" opacity=".5"/>'+ic+'<rect x="-84" y="72" width="168" height="44" rx="12" fill="#2a1d14"/>'+txt(0,103,lab,small?22:26,'#fff8e8')+'</g>';if(p<.6)o+=sparks(x,y,p,90);return o}
var PIC={sue:'<rect x="-26" y="-32" width="52" height="64" rx="4" fill="#fffdf6" '+IKs+'/><path d="M-14 -16h28M-14 -4h28M-14 8h16" stroke="#b9ad96" stroke-width="3"/><path d="M10 30l26-40 8 6-26 40-12 4z" fill="#f2c14e" '+IKs+'/>',
 wit:'<circle cx="-6" cy="-14" r="16" fill="#f2c9a4" '+IKs+'/><path d="M-30 30q4-28 24-28t24 28z" fill="#5fcaa8" '+IKs+'/><path d="M14 -40h30v22h-18l-8 8v-8h-4z" fill="#fff" '+IKs+'/>',
 jud:'<g transform="rotate(-30)"><rect x="-30" y="-14" width="44" height="28" rx="5" fill="#a8743f" '+IKs+'/><rect x="-6" y="12" width="10" height="34" fill="#a8743f" '+IKs+'/></g><rect x="-34" y="22" width="56" height="12" rx="3" fill="#6a4a2e" '+IKs+'/>',
 inv:'<circle cx="-6" cy="-6" r="20" fill="#dff1ff" '+IKs+'/><path d="M8 8l22 22" stroke="#2a1d14" stroke-width="10" stroke-linecap="round"/><path d="M8 8l22 22" stroke="#6a4a2e" stroke-width="5" stroke-linecap="round"/><path d="M-30 -36h48l-6 10h-36z" fill="#2f3f66" '+IKs+'/>',
 pro:'<rect x="-32" y="-14" width="64" height="44" rx="6" fill="#5a4632" '+IKs+'/><path d="M-12 -14v-10h24v10" fill="none" '+IKs+'/><path d="M-32 4h64" stroke="#2a1d14" stroke-width="2.5"/><rect x="-6" y="0" width="12" height="10" rx="2" fill="#e6c46a" '+IKs+'/>'};
function arrowP(x1,y1,x2,y2,q,c){var x=x1+(x2-x1)*q,y=y1+(y2-y1)*q;var o='<path d="M'+x1+' '+y1+'L'+x.toFixed(1)+' '+y.toFixed(1)+'" stroke="'+(c||'#2a1d14')+'" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 16"/>';if(q>.95){var a=Math.atan2(y2-y1,x2-x1);o+='<path d="M'+(x2-Math.cos(a-.5)*22).toFixed(1)+' '+(y2-Math.sin(a-.5)*22).toFixed(1)+'L'+x2+' '+y2+'L'+(x2-Math.cos(a+.5)*22).toFixed(1)+' '+(y2-Math.sin(a+.5)*22).toFixed(1)+'" fill="none" stroke="'+(c||'#2a1d14')+'" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'}return o}
function courtPath(lt,ts){var o='',N=[[420,170,PIC.sue,'ฟ้อง','#f2c14e'],[720,170,PIC.wit,'สืบพยาน','#5fcaa8'],[1020,170,PIC.jud,'พิพากษา','#b99af2']];
 var p0=lt-ts[0]+1.6;if(p0>=0){var a=eo(p0/.4);o+='<g opacity="'+a.toFixed(2)+'"><rect x="320" y="34" width="800" height="300" rx="24" fill="#fff" opacity=".55" '+IKs+'/>'+txt(720,70,'ขั้นตอนในศาล (ภาพรวม)',26,'#3f6b5a')+'</g>'}
 N.forEach(function(n,i){var p=lt-ts[i];if(p<0)return;if(i>0)o+=arrowP(N[i-1][0]+70,n[1],n[0]-74,n[1],eo(K(p/.35)));o+=node(n[0],n[1],n[2],n[3],n[4],p)});
 // criminal lane
 var p3=lt-ts[3];if(p3>=0){var a3=eo(p3/.4);o+='<g opacity="'+a3.toFixed(2)+'"><rect x="70" y="352" width="720" height="168" rx="22" fill="#fff4ee" opacity=".9" stroke="#d0705a" stroke-width="3" stroke-dasharray="10 8"/><rect x="90" y="336" width="250" height="36" rx="18" fill="#d0705a"/>'+txt(215,361,'คดีอาญาส่วนใหญ่',21,'#fff8e8')+'</g>';
  o+=node(220,430,PIC.inv,'ตำรวจสอบสวน','#7fa2ff',p3,1)}
 var p4=lt-ts[4];if(p4>=0){o+=arrowP(296,430,486,430,eo(K(p4/.35)),'#d0705a')+node(560,430,PIC.pro,'อัยการฟ้อง','#e6c46a',p4,1);
  var p5=p4-.6;if(p5>=0)o+=arrowP(540,372,450,300,eo(K(p5/.45)),'#d0705a')}
 return o}
function twoBooks(lt,t0,t1){var o='<path d="M380 520h520v16H380z" fill="#6a4a2e" '+IKs+'/>';[[540,BK3.cpr,['ป.วิ.','แพ่ง'],t0,'แพ่ง'],[740,BK3.crp,['ป.วิ.','อาญา'],t1,'อาญา']].forEach(function(b){var p=lt-b[3];if(p<0)return;o+='<ellipse cx="'+b[0]+'" cy="524" rx="'+(80*eo(p/.4))+'" ry="8" fill="#000" opacity=".25"/>'+bk(b[0],520,1.15*Math.max(.02,popS(p,.5)),b[1],b[2])+sparks(b[0],300,p,140)});return o}

// ---------- 7. จับคู่ ----------
function pairBg(){var o='<defs><radialGradient id="prb" cx=".6" cy=".45" r=".9"><stop offset="0" stop-color="#fff8ef"/><stop offset=".6" stop-color="#f6e6f2"/><stop offset="1" stop-color="#e3d6ee"/></radialGradient>'+RG('prg','#ffd84d',.3)+'</defs><rect width="1280" height="720" fill="url(#prb)"/><circle cx="820" cy="320" r="360" fill="url(#prg)"/>';
 o+='<circle cx="1160" cy="110" r="70" fill="#fff" opacity=".45"/><circle cx="130" cy="620" r="110" fill="#fff" opacity=".35"/>';return o}
function pairs(lt,ts){var o='',R=[[250,BK3.civ,['ป.พ.พ.'],BK3.cpr,['ป.วิ.','แพ่ง'],'แพ่ง','สิทธิ · หน้าที่','ขั้นตอนในศาล'],[500,BK3.cri,['ป.อ.'],BK3.crp,['ป.วิ.','อาญา'],'อาญา','ความผิด · โทษ','ขั้นตอนในศาล']];
 R.forEach(function(r,k){var y=r[0],pa=lt-ts[k*3],pb=lt-ts[k*3+1],pl=lt-ts[k*3+2];
  if(pl>=0){var q=eo(K(pl/.5));o+='<rect x="'+(560)+'" y="'+(y-118)+'" width="'+(560*q).toFixed(1)+'" height="110" rx="55" fill="'+(k?'#f7d9d2':'#d6e4f3')+'" '+IKs+'/>';
   if(q>.6)o+='<g opacity="'+K((q-.6)/.4).toFixed(2)+'"><circle cx="840" cy="'+(y-63)+'" r="34" fill="#fff8e8" '+IKs+'/><circle cx="830" cy="'+(y-63)+'" r="13" fill="none" stroke="'+(k?BK3.cri:BK3.civ)+'" stroke-width="6"/><circle cx="850" cy="'+(y-63)+'" r="13" fill="none" stroke="'+(k?BK3.crp:BK3.cpr)+'" stroke-width="6"/>'+txt(840,y-122,'ฝั่ง'+r[5],22,'#2a1d14','middle','stroke="#fff8ef" stroke-width="6" paint-order="stroke"')+'</g>'}
  if(pa>=0)o+=bk(640,y,.62*Math.max(.02,popS(pa,.45)),r[1],r[2])+'<g opacity="'+K((pa-.3)/.3).toFixed(2)+'">'+txt(640,y+30,r[6],20,'#5a4630')+'</g>';
  if(pb>=0)o+=bk(1040,y,.62*Math.max(.02,popS(pb,.45)),r[3],r[4])+'<g opacity="'+K((pb-.3)/.3).toFixed(2)+'">'+txt(1040,y+30,r[7],20,'#5a4630')+'</g>';
  if(pl>=0&&pl<.7)o+=sparks(840,y-63,pl,90)});return o}

// ---------- 8. โต๊ะอ่านหนังสือยามเย็น ----------
function eveBg(){var o='<defs>'+L('evw',['#f4d6b8','#e9bf9c'])+L('evs',['#7a6aa8','#e98a8a','#ffc48a','#ffe6b0'])+RG('evl','#ffd08a',.6)+'</defs><rect width="1280" height="720" fill="url(#evw)"/>';
 o+='<rect x="620" y="60" width="560" height="380" rx="10" fill="url(#evs)" '+IKs+'/><circle cx="960" cy="340" r="54" fill="#fff0b8" opacity=".95"/>';
 o+='<g fill="#5a4a7a" opacity=".75">'+[0,1,2,3,4,5,6].map(function(i){var h=50+((i*53)%90);return '<rect x="'+(630+i*78)+'" y="'+(440-h)+'" width="64" height="'+h+'"/>'}).join('')+'</g>';
 o+='<path d="M900 60v380M620 250h560" stroke="#fff4e0" stroke-width="12"/><path d="M620 60h560v380H620z" fill="none" '+IKs+'/><path d="M600 40h600" stroke="#8a5a3a" stroke-width="10" stroke-linecap="round"/>';
 o+='<path d="M600 46q40 200 10 420" fill="#f39a8e" opacity=".85" '+IKs+'/><path d="M1200 46q-40 200-10 420" fill="#f39a8e" opacity=".85" '+IKs+'/>';
 o+='<path d="M620 440L1180 440 1260 720 520 720z" fill="#ffd8a0" opacity=".3"/>'+shelf(90,180,300);
 o+='<circle cx="600" cy="400" r="420" fill="url(#evl)"/><rect y="560" width="1280" height="160" fill="#a8745a"/>';return o}
function eveFg(){return '<rect x="300" y="520" width="900" height="30" rx="8" fill="#c98a52" '+IKs+'/><rect x="320" y="550" width="860" height="200" fill="#a86a3e" '+IKs+'/>'+
 '<path d="M1080 520l-30-110" stroke="#2a1d14" stroke-width="8"/><path d="M1000 410l60-50 50 40z" fill="#f2c14e" '+IKs+'/><ellipse cx="1080" cy="520" rx="40" ry="8" fill="#5a3a22"/>'+book2(420,476,190,44,BK3.civ,'ป.พ.พ.')+'<g transform="translate(700 500)"><rect x="-22" y="-34" width="44" height="54" rx="7" fill="#fff8e8" '+IKs+'/><path d="M22 -20q16 0 14 14t-14 10" fill="none" '+IKs+'/></g>'}
function pageInsert(lt,tEx){var a=eo(lt/.5),o='<g transform="translate(0 '+(40*(1-a)).toFixed(1)+')" opacity="'+a.toFixed(2)+'"><ellipse cx="560" cy="540" rx="430" ry="24" fill="#000" opacity=".25"/>';
 o+='<path d="M150 110q205-30 410 0v420q-205-30-410 0z" fill="#fffdf6" '+IKs+'/><path d="M560 110q205-30 410 0v420q-205-30-410 0z" fill="#fbf6ea" '+IKs+'/><path d="M560 110v420" stroke="#d9c9a6" stroke-width="3"/>';
 o+='<rect x="190" y="146" width="150" height="40" rx="8" fill="'+BK3.civ+'"/>'+txt(265,175,'มาตรา ๑๕',24,'#fff8e8');
 var L1=['สภาพบุคคลย่อมเริ่มแต่เมื่อ','คลอดแล้วอยู่รอดเป็นทารก','และสิ้นสุดลงเมื่อตาย'];
 L1.forEach(function(l,i){o+=txt(190,240+i*52,l,30,'#2a1d14','start')});
 o+='<path d="M190 254h0" />'+txt(190,440,'ป.พ.พ. (วรรคหนึ่ง)',20,'#8a6a40','start');
 for(var i=0;i<6;i++)o+='<path d="M600 '+(170+i*50)+'h'+(320-(i%3)*60)+'" stroke="#e2d6bc" stroke-width="10" stroke-linecap="round"/>';
 o+='</g>';
 var p=lt-tEx;if(p>=0){var s=popS(p,.45);o+='<g transform="translate(990 300) scale('+Math.max(.02,s).toFixed(3)+')"><path d="M-170 -150h340a20 20 0 0 1 20 20v220a20 20 0 0 1-20 20H-60l-50 50v-50h-60a20 20 0 0 1-20-20v-220a20 20 0 0 1 20-20z" fill="#fff8e8" '+IKs+'/><rect x="-150" y="-134" width="140" height="34" rx="17" fill="#2a1d14"/>'+txt(-80,-110,'ตัวอย่าง',20,'#f2c14e')+'<g transform="translate(-90 -10)">'+lifeIcon(0)+'</g>'+txt(40,-30,'คลอดแล้ว',26,'#2a1d14')+txt(40,6,'อยู่รอด',26,'#2a1d14')+txt(40,50,'→ เป็น “บุคคล”',24,'#2a4f7a')+'</g>';if(p<.6)o+=sparks(990,300,p,140)}
 return o}

// ---------- 9. ท้องฟ้าค่ำ ----------
function nightBg(){var o='<defs>'+L('ngs',['#1e2a54','#3a3f78','#7a6aa8','#e8a8a8'])+RG('ngm','#fff6d0',.8)+'</defs><rect width="1280" height="720" fill="url(#ngs)"/><circle cx="1040" cy="150" r="140" fill="url(#ngm)"/><circle cx="1040" cy="150" r="46" fill="#fff6d8" '+IKs+'/><circle cx="1058" cy="140" r="38" fill="#3a3f78" opacity=".0"/>';
 [[160,90],[320,170],[520,60],[700,140],[860,80],[1200,260],[90,260]].forEach(function(s,i){o+=star5(s[0],s[1],5+(i%3)*2,'#fff3c4',i*12)});
 o+='<path d="M0 470Q300 420 640 450T1280 430V720H0Z" fill="#2c3a5e"/>';
 o+='<g fill="#24304e"><rect x="120" y="360" width="160" height="110"/><path d="M110 360L200 300 290 360z"/><rect x="860" y="330" width="220" height="140"/><path d="M850 330L970 270 1090 330z"/></g>';
 [[150,400],[200,400],[250,400],[890,370],[950,370],[1010,370],[890,420],[1010,420]].forEach(function(w){o+='<rect x="'+w[0]+'" y="'+w[1]+'" width="22" height="26" fill="#ffd88a" opacity=".85"/>'});
 o+='<rect y="560" width="1280" height="160" fill="#3a4a3a"/><path d="M0 560h1280" stroke="#2a1d14" stroke-width="3" opacity=".5"/>'+lampPost(380,600)+lampPost(1180,600)+'<circle cx="380" cy="350" r="70" fill="#fff3c4" opacity=".25"/><circle cx="1180" cy="350" r="70" fill="#fff3c4" opacity=".25"/>';return o}

// ================= v2 (ตามที่ผู้ใช้ทัก 8 ฉาก) =================
// ---- ต้นไม้พุ่มแน่น: เส้นขอบเฉพาะด้านนอก ----
function lushTree(x,y,s,c1,c2,c3){c1=c1||'#7cbf6a';c2=c2||'#5c9e52';c3=c3||'#a9dc8c';var C=[[0,-150,66],[-56,-118,50],[56,-116,52],[-30,-192,48],[34,-188,46],[0,-96,44]];
 var o='<g transform="translate('+x+' '+y+') scale('+s+')"><ellipse cx="0" cy="4" rx="80" ry="12" fill="#000" opacity=".18"/><path d="M-14 4Q-9 -50 -8 -100L8 -100Q10 -50 14 4Z" fill="#9a6a44" '+IKs+'/><path d="M-6 -86Q-26 -104 -40 -110M6 -92Q24 -106 38 -112" stroke="#2a1d14" stroke-width="7" stroke-linecap="round" fill="none"/><path d="M-6 -86Q-26 -104 -40 -110M6 -92Q24 -106 38 -112" stroke="#9a6a44" stroke-width="3.5" stroke-linecap="round" fill="none"/>';
 C.forEach(function(c){o+='<circle cx="'+c[0]+'" cy="'+c[1]+'" r="'+c[2]+'" fill="none" stroke="#2a1d14" stroke-width="7"/>'});
 C.forEach(function(c){o+='<circle cx="'+c[0]+'" cy="'+c[1]+'" r="'+c[2]+'" fill="'+c1+'"/>'});
 o+='<path d="M-100 -110Q-60 -70 0 -66Q60 -70 104 -112Q100 -60 50 -56Q0 -40 -50 -56Q-96 -64 -100 -110Z" fill="'+c2+'" opacity=".7"/>';
 [[-14,-178,22],[-62,-132,16],[40,-206,15],[44,-136,17]].forEach(function(h){o+='<circle cx="'+h[0]+'" cy="'+h[1]+'" r="'+h[2]+'" fill="'+c3+'" opacity=".85"/>'});
 [[-40,-150],[20,-120],[60,-160],[-10,-210]].forEach(function(q){o+='<path d="M'+q[0]+' '+q[1]+'q6 -8 12 0" fill="none" stroke="#2a1d14" stroke-width="2.5" opacity=".45"/>'});
 return o+'</g>'}
function bushRow(x0,x1,y,c1,c2){var o='',x=x0,k=0;var ink='';var fills='';while(x<x1){var r=26+((k*13)%12);ink+='<circle cx="'+x+'" cy="'+(y-r*.6)+'" r="'+r+'" fill="none" stroke="#2a1d14" stroke-width="6"/>';fills+='<circle cx="'+x+'" cy="'+(y-r*.6)+'" r="'+r+'" fill="'+(k%2?c1:c2)+'"/>';x+=r*1.25;k++}
 o=ink+fills+'<rect x="'+(x0-30)+'" y="'+(y-8)+'" width="'+(x1-x0+60)+'" height="30" fill="'+c2+'"/>';return o}
function campusHall(x,y){var o='<g transform="translate('+x+' '+y+')"><rect x="-120" y="-96" width="240" height="96" fill="#fbf1e2" '+IKs+'/><path d="M-138 -96L0 -150L138 -96Z" fill="#e48a6a" '+IKs+'/><path d="M-110 -100L0 -142L110 -100" fill="none" stroke="#fff3e0" stroke-width="3" opacity=".7"/><circle cx="0" cy="-116" r="12" fill="#f2c14e" '+IKs+'/>';
 for(var i=0;i<6;i++)o+='<rect x="'+(-100+i*38)+'" y="-86" width="14" height="80" fill="#ffffff" stroke="#2a1d14" stroke-width="2"/>';
 return o+'<rect x="-134" y="-6" width="268" height="10" fill="#e8dcc6" stroke="#2a1d14" stroke-width="2"/></g>'}
function uniGate(){var o='';
 [[86,'L'],[334,'R']].forEach(function(q){var x=q[0];o+='<rect x="'+(x-22)+'" y="236" width="44" height="214" fill="#fdf3e4" '+IKs+'/><rect x="'+(x-22)+'" y="236" width="12" height="214" fill="#efdcc0"/><rect x="'+(x-30)+'" y="222" width="60" height="18" rx="4" fill="#f2c14e" '+IKs+'/><rect x="'+(x-30)+'" y="440" width="60" height="14" rx="3" fill="#e8d4b4" '+IKs+'/><path d="M'+(x-10)+' 222v-18h20v18" fill="#2a1d14"/><circle cx="'+x+'" cy="194" r="14" fill="#fff6c8" '+IKs+'/><circle cx="'+(x-4)+'" cy="190" r="4" fill="#fff"/>'});
 o+='<path d="M64 250Q210 150 356 250" fill="none" stroke="#2a1d14" stroke-width="30" stroke-linecap="round"/><path d="M64 250Q210 150 356 250" fill="none" stroke="#c8603f" stroke-width="24" stroke-linecap="round"/><path d="M70 246Q210 154 350 246" fill="none" stroke="#f2c14e" stroke-width="4"/>';
 o+='<path d="M194 186Q210 150 226 186Z" fill="#f2c14e" '+IKs+'/><circle cx="210" cy="160" r="7" fill="#ffd84d" '+IKs+'/><rect x="146" y="184" width="128" height="40" rx="8" fill="#fff8e8" '+IKs+'/><rect x="152" y="190" width="116" height="28" rx="5" fill="none" stroke="#c8603f" stroke-width="2"/>'+txt(210,211,'มหาวิทยาลัย',18,'#9a412e');
 return o}
function copyBg(){var o='<defs>'+L('cpw',['#fbe9d6','#f3d6bd'])+L('cps',['#8fcff2','#d4eefb','#fff1d6'])+RG('cpl','#fff6d8',.7)+RG('cpsun','#fff4c0',.95)+L('cpro',['#efe2cc','#d9c6a8'])+'</defs><rect width="1280" height="720" fill="url(#cpw)"/>';
 o+='<clipPath id="cpwin"><rect x="30" y="70" width="380" height="440" rx="10"/></clipPath><g clip-path="url(#cpwin)"><rect x="30" y="70" width="380" height="440" fill="url(#cps)"/><circle cx="340" cy="120" r="90" fill="url(#cpsun)"/>';
 o+='<g transform="translate(120 112) scale(.45)">'+cloud2(0,0,1)+'</g><g transform="translate(300 160) scale(.32)">'+cloud2(0,0,1)+'</g>';
 o+=hillsFar(360,'#c6e4b8')+campusHall(210,392)+lushTree(52,430,.62,'#86c472','#5f9f55','#b4e096')+lushTree(372,436,.7);
 o+='<path d="M150 450L270 450 330 510 90 510Z" fill="url(#cpro)" stroke="#2a1d14" stroke-width="2.5"/><path d="M210 452v56" stroke="#fff8ea" stroke-width="4" stroke-dasharray="10 10"/>';
 o+=bushRow(30,140,470,'#7cbf6a','#5f9f55')+bushRow(290,420,470,'#7cbf6a','#5f9f55');
 [[50,452,'#ff8fb0'],[96,446,'#ffd84d'],[316,450,'#fff'],[380,444,'#ff8fb0'],[120,456,'#fff']].forEach(function(f){o+='<circle cx="'+f[0]+'" cy="'+f[1]+'" r="6" fill="'+f[2]+'" stroke="#2a1d14" stroke-width="2"/>'});
 o+=uniGate()+'<path d="M40 80l110 0-110 160z" fill="#fff" opacity=".22"/><path d="M180 80l40 0-110 160h-40z" fill="#fff" opacity=".14"/></g><rect x="30" y="70" width="380" height="440" rx="10" fill="none" stroke="#2a1d14" stroke-width="5"/><rect x="22" y="506" width="396" height="16" rx="5" fill="#e8d4b4" '+IKs+'/>';
 o+='<path d="M30 520L410 520 640 720 0 720z" fill="#fff6d8" opacity=".4"/>';
 o+='<path d="M560 0v20M1100 0v20" stroke="#2a1d14" stroke-width="3"/><rect x="510" y="18" width="640" height="58" rx="12" fill="#2f5a8a" '+IKs+'/>'+txt(830,58,'ถ่ายเอกสาร · เข้าเล่ม · ชีทสรุป',30,'#fff3c4');
 o+=copier(560,520,1)+copier(790,520,.92);
 o+='<rect x="930" y="110" width="320" height="410" rx="6" fill="#d9b48a" '+IKs+'/>';
 [210,320,430].forEach(function(y){o+='<rect x="940" y="'+(y-96)+'" width="300" height="94" fill="#b98f66"/><rect x="930" y="'+y+'" width="320" height="12" fill="#c49a6c" '+IKs+'/>'});
 var cs=[BK3.civ,BK3.cri,BK3.cpr,BK3.crp];
 for(var j=0;j<4;j++)o+='<g transform="translate('+(980+j*66)+' 210)"><rect x="-26" y="-88" width="52" height="88" rx="3" fill="'+cs[j]+'" '+IKs+'/><rect x="-18" y="-70" width="36" height="16" rx="2" fill="#f7efdc"/><path d="M-26 -30h52" stroke="#e6c46a" stroke-width="3"/></g>';
 o+=coilBook(960,320,'#f39a8e','ชีท ปี 1')+coilBook(1070,320,'#7fa2ff','สรุปแพ่ง')+'<rect x="1170" y="236" width="56" height="28" rx="5" fill="#ffd84d" '+IKs+'/>'+txt(1198,256,'ใหม่!',16);
 o+=sheetPile(960,430,6,'#fbd7a0')+sheetPile(1100,430,4,'#c7e3f6');
 o+='<circle cx="700" cy="200" r="420" fill="url(#cpl)"/><rect y="520" width="1280" height="200" fill="#d8c3a4"/><rect y="516" width="1280" height="8" fill="#2a1d14" opacity=".45"/>';
 return o}

// ---- ฉบับพิเศษ: เปิดตัวแบบอลังการ ----
function confetti3(cx,cy,p,n,seed){var o='',r=seed||7,cs=['#ffd84d','#fff3c4','#f39a8e','#7fa2ff','#5fcaa8','#e6b33a'];if(p<0||p>2)return '';
 for(var i=0;i<n;i++){r=(r*9301+49297)%233280;var a=r/233280*Math.PI*2;r=(r*9301+49297)%233280;var v=260+r/233280*260;var x=cx+Math.cos(a)*v*p,y=cy+Math.sin(a)*v*p*.8+300*p*p;var f=1-K((p-1.2)/.8);if(f<=0)continue;var c=cs[i%6],rot=(i*47+p*360*(i%2?1:-1))%360;
  o+='<g transform="translate('+x.toFixed(1)+' '+y.toFixed(1)+') rotate('+rot.toFixed(0)+')" opacity="'+f.toFixed(2)+'">'+(i%3===0?'<rect x="-6" y="-3" width="12" height="6" rx="1" fill="'+c+'" stroke="#2a1d14" stroke-width="1.5"/>':i%3===1?'<circle r="4.5" fill="'+c+'" stroke="#2a1d14" stroke-width="1.5"/>':star5(0,0,7,c,0))+'</g>'}return o}
function ribbon(x,y,w,txt0,c,p){var a=eo(K(p/.35)),ww=w*a,d=shade(c,-.3),h=ww/2;return '<g transform="translate('+x+' '+y+')" opacity="'+K(p/.12).toFixed(2)+'"><path d="M'+(h-16)+' -6H'+(h+36)+'l-12 15 12 15H'+(h-16)+'Z" fill="'+d+'" '+IKs+'/><path d="M'+(-h+16)+' -6H'+(-h-36)+'l12 15-12 15H'+(-h+16)+'Z" fill="'+d+'" '+IKs+'/><path d="M'+(h-16)+' 22L'+(h-2)+' 30V22Z" fill="'+shade(c,-.5)+'" stroke="#2a1d14" stroke-width="2"/><path d="M'+(-h+16)+' 22L'+(-h+2)+' 30V22Z" fill="'+shade(c,-.5)+'" stroke="#2a1d14" stroke-width="2"/><rect x="'+(-h)+'" y="-22" width="'+ww.toFixed(1)+'" height="44" rx="6" fill="'+c+'" '+IKs+'/>'+(a>.7?txt(0,8,txt0,22,'#2a1d14','middle','opacity="'+K((a-.7)/.3).toFixed(2)+'"'):'')+'</g>'}
function fourPlusOne0(lt,t){var o='<defs>'+RG('fpg','#ffe9a8',.9)+'<linearGradient id="fpb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff2c0" stop-opacity=".0"/><stop offset=".35" stop-color="#fff2c0" stop-opacity=".7"/><stop offset="1" stop-color="#fff2c0" stop-opacity=".15"/></linearGradient><linearGradient id="fpr" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6d0" stop-opacity=".75"/><stop offset="1" stop-color="#fff6d0" stop-opacity="0"/></linearGradient></defs>';
 o+='<path d="M520 470h740v16H520z" fill="#6a4a2e" '+IKs+'/><path d="M520 486h740v8H520z" fill="#3a2418"/>';
 var B=[[BK3.civ,['ป.พ.พ.']],[BK3.cri,['ป.อ.']],[BK3.cpr,['ป.วิ.','แพ่ง']],[BK3.crp,['ป.วิ.','อาญา']]];
 B.forEach(function(b,i){var p=lt-(t[0]+i*.28);if(p<0)return;var x=590+i*124,sc=popS(p);o+='<ellipse cx="'+x+'" cy="474" rx="'+(60*eo(p/.4))+'" ry="7" fill="#000" opacity=".25"/>'+bk(x,470+14*(1-eo(p/.4)),.72*Math.max(.02,sc),b[0],b[1]);
  if(p<.6)o+=txt(x,250-40*eo(p/.5),String(i+1),44,'#fff8e8','middle','stroke="#2a1d14" stroke-width="6" paint-order="stroke" opacity="'+(1-K(p/.6)).toFixed(2)+'"')});
 var p=lt-t[1];if(p>=0){var x=1130,cy=340;var dim=K(p/.25)*(1-K((p-2.2)/.6));
  o+='<rect x="-60" y="-60" width="1400" height="900" fill="#140c08" opacity="'+(.5*dim).toFixed(2)+'"/>';
  var bm=K(p/.3)*(1-K((p-1.8)/.8));if(bm>0)o+='<path d="M'+(x-50)+' -60H'+(x+50)+'L'+(x+140)+' 480H'+(x-140)+'Z" fill="url(#fpb)" opacity="'+bm.toFixed(2)+'"/>';
  var rf=K((p-.35)/.3)*(1-K((p-1.4)/1.2));if(rf>0){var rot=12*eo(K((p-.35)/2.4));for(var r=0;r<16;r++){var a=(r/16*360+rot)*Math.PI/180,w=.06,L1=90,L2=520*eo(K((p-.35)/.6));o+='<path d="M'+(x+Math.cos(a-w)*L1).toFixed(1)+' '+(cy+Math.sin(a-w)*L1).toFixed(1)+'L'+(x+Math.cos(a)*L2).toFixed(1)+' '+(cy+Math.sin(a)*L2).toFixed(1)+'L'+(x+Math.cos(a+w)*L1).toFixed(1)+' '+(cy+Math.sin(a+w)*L1).toFixed(1)+'Z" fill="url(#fpr)" opacity="'+(rf*(r%2?.55:.9)).toFixed(2)+'"/>'}}
  o+='<circle cx="'+x+'" cy="'+cy+'" r="'+(90+120*eo(K(p/1)))+'" fill="url(#fpg)" opacity="'+(.55+.45*(1-K((p-1)/1.2))).toFixed(2)+'"/>';
  var q=K((p-.15)/.75),dy=200*(1-eo(q)),sc=.92*Math.max(.02,back(q)),rt=-14*(1-back(K((p-.15)/.9)));
  if(p>=.15){o+='<ellipse cx="'+x+'" cy="474" rx="'+(78*eo(q))+'" ry="8" fill="#000" opacity=".3"/><g transform="rotate('+rt.toFixed(2)+' '+x+' 470)">'+bk(x,470+dy,sc,BK3.con,['รัฐ','ธรรมนูญ'])+'</g>';
   var sh=K((p-.5)/.7);if(sh>0&&sh<1){var sx2=x-120+260*eo(sh);o+='<clipPath id="fpcl"><rect x="'+(x-78)+'" y="250" width="144" height="222" rx="6"/></clipPath><g clip-path="url(#fpcl)"><path d="M'+(sx2-30)+' 240L'+(sx2+10)+' 240L'+(sx2-60)+' 480L'+(sx2-100)+' 480Z" fill="#fff" opacity=".55"/></g>'}}
  var w1=p-.85;if(w1>0&&w1<.9){var e1=eo(w1/.9);o+='<ellipse cx="'+x+'" cy="470" rx="'+(60+260*e1)+'" ry="'+(10+40*e1)+'" fill="none" stroke="#ffd84d" stroke-width="'+(8*(1-e1)+1)+'" opacity="'+(1-e1).toFixed(2)+'"/>'}
  o+=confetti3(x,cy,p-.8,26,11)+sparks(x,cy-20,p-.6,190);
  if(p>.95)o+=ribbon(x-20,206,190,'+1 ฉบับพิเศษ','#ffd84d',p-.95)}
 var q2=lt-t[2];if(q2>=0){var a=eo(q2/.5);o+='<g opacity="'+a.toFixed(2)+'" transform="translate(0 '+(20*(1-a)).toFixed(1)+')"><rect x="560" y="506" width="650" height="44" rx="10" fill="#f7efdc" opacity=".95" '+IKs+'/>';
  for(var k2=0;k2<9;k2++)o+='<rect x="'+(576+k2*22)+'" y="514" width="16" height="28" rx="2" fill="'+['#9a8f80','#b5ab9c','#8a8072'][k2%3]+'" stroke="#2a1d14" stroke-width="1.6"/>';
  o+=txt(990,537,'+ พ.ร.บ. อื่น ๆ อีกมาก (เรียนทีหลัง)',22,'#5a4630')+'</g>'}
 return o}

// ---- ตราประทับแบบใหม่ ----
function sealIcon(kind){if(kind==='no')return '<circle r="22" fill="none" stroke="#fff8ec" stroke-width="7"/><path d="M-15 -15L15 15" stroke="#fff8ec" stroke-width="7" stroke-linecap="round"/>';
 return '<path d="M0 -24L24 18H-24Z" fill="none" stroke="#fff8ec" stroke-width="6" stroke-linejoin="round"/><path d="M0 -8v12" stroke="#fff8ec" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="12" r="3.6" fill="#fff8ec"/>'}
function seal(lt,t0,x,y,t,col,kind,rot){var p=lt-t0;if(p<0)return '';var w=pw(t)*31+150,h=100,o='';
 var d=K(p/.26),sIn=2.3-1.3*d*d,imp=p>.26?p-.26:-1,sx=1,sy=1;if(imp>=0){var b=Math.exp(-imp*9)*Math.cos(imp*28);sx=1+.07*b;sy=1-.09*b;sIn=1}
 if(imp>=0&&imp<.7){var e=eo(imp/.7);o+='<g transform="translate('+x+' '+y+') rotate('+rot+')"><rect x="'+(-w/2-60*e)+'" y="'+(-h/2-40*e)+'" width="'+(w+120*e)+'" height="'+(h+80*e)+'" rx="'+(24+20*e)+'" fill="none" stroke="'+col+'" stroke-width="'+(6*(1-e)+1)+'" opacity="'+(1-e).toFixed(2)+'"/>';
  for(var k=0;k<10;k++){var a=k/10*Math.PI*2,r1=w*.42+30*e,r2=r1+40*e;o+='<path d="M'+(Math.cos(a)*r1).toFixed(1)+' '+(Math.sin(a)*r1*.45).toFixed(1)+'L'+(Math.cos(a)*r2).toFixed(1)+' '+(Math.sin(a)*r2*.45).toFixed(1)+'" stroke="#fff3c4" stroke-width="5" stroke-linecap="round" opacity="'+(1-e).toFixed(2)+'"/>'}o+='</g>'}
 o+='<g transform="translate('+x+' '+y+') rotate('+rot+') scale('+(sIn*sx).toFixed(3)+' '+(sIn*sy).toFixed(3)+')" opacity="'+K(p/.1).toFixed(2)+'">';
 o+='<rect x="'+(-w/2+6)+'" y="'+(-h/2+8)+'" width="'+w+'" height="'+h+'" rx="20" fill="#000" opacity=".22"/><rect x="'+(-w/2)+'" y="'+(-h/2)+'" width="'+w+'" height="'+h+'" rx="20" fill="#fff8ec" stroke="'+col+'" stroke-width="7"/><rect x="'+(-w/2+10)+'" y="'+(-h/2+10)+'" width="'+(w-20)+'" height="'+(h-20)+'" rx="13" fill="none" stroke="'+col+'" stroke-width="2.5" stroke-dasharray="7 6"/>';
 o+='<g transform="translate('+(-w/2+60)+' 0)"><circle r="36" fill="'+col+'" stroke="#2a1d14" stroke-width="3"/>'+sealIcon(kind)+'</g>'+txt(32,17,t,46,col)+'</g>';
 if(imp>=0){[[-.55,-.7,6],[.6,-.75,5],[.58,.8,7],[-.5,.85,4],[.15,-.95,4]].forEach(function(s){var a=K(imp/.15);o+='<circle cx="'+(x+s[0]*w*.62).toFixed(1)+'" cy="'+(y+s[1]*h*.9).toFixed(1)+'" r="'+(s[2]*a).toFixed(1)+'" fill="'+col+'" opacity=".75"/>'})}
 return o}
function pyramid(lt,ts){var o='',T=[['รัฐธรรมนูญ','กฎหมายสูงสุด',BK3.con,'#fff8e8'],['พ.ร.บ. · ประมวลกฎหมาย','',BK3.civ,'#fff8e8'],['พ.ร.ฎ. · กฎกระทรวง','',"#6f8a7a",'#fff8e8']];
 var cx=520,y0=96,h=136;
 T.forEach(function(t,i){var p=lt-ts[i];if(p<0)return;var a=eo(p/.45),top=y0+i*h,wt=i===0?0:(i*h)*1.15,wb=((i+1)*h)*1.15,dy=-24*(1-a);
  var path=i===0?'M'+cx+' '+top+'L'+(cx+wb)+' '+(top+h)+'H'+(cx-wb)+'Z':'M'+(cx-wt)+' '+top+'H'+(cx+wt)+'L'+(cx+wb)+' '+(top+h)+'H'+(cx-wb)+'Z';
  o+='<g transform="translate(0 '+dy.toFixed(1)+')" opacity="'+K(p/.2).toFixed(2)+'"><path d="'+path+'" fill="'+t[2]+'" '+IKs+'/>';
  o+=i===0?txt(cx,top+h-34,t[0],30,t[3]):txt(cx,top+h/2+14,t[0],34,t[3]);o+='</g>';
  if(i===0&&p<1.1)o+=sparks(cx,top+70,p,110)});
 var p0=lt-ts[0];if(p0>=0){var a0=eo(p0/.4);o+='<g opacity="'+a0.toFixed(2)+'"><path d="M'+(cx+150)+' 150h120" stroke="#f2c14e" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>'+txt(cx+290,160,'สูงสุด',34,'#f2c14e','start')+'</g>'}
 var p3=lt-ts[3];if(p3>=0){var f=K(p3/.3);o+='<path d="M'+(cx-150)+' 430Q'+(cx-210)+' 330 '+(cx-118)+' 236" fill="none" stroke="#fff3c4" stroke-width="6" stroke-dasharray="3 14" stroke-linecap="round" opacity="'+(.85*f).toFixed(2)+'"/>';
  var hit=K((p3-.2)/.2);if(hit>0)o+='<g transform="translate('+(cx-118)+' 236)" opacity="'+hit.toFixed(2)+'"><circle r="26" fill="#d0453b" stroke="#2a1d14" stroke-width="3"/><path d="M-10 -10L10 10M10 -10L-10 10" stroke="#fff8ec" stroke-width="6" stroke-linecap="round"/></g>';
  o+=seal(lt,ts[3]+.3,1000,330,'ขัดไม่ได้','#d0453b','no',-7)}
 return o}

// ---- 6 บรรพ: แอนิเมชันใหม่ + ไอคอนวาดมือ ----
function bIcon(i){var I=IKs;if(i===0)return '<circle cx="0" cy="-8" r="9" fill="#f2c9a4" '+I+'/><path d="M-14 14q2-14 14-14t14 14z" fill="#fff8e8" '+I+'/>';
 if(i===1)return '<ellipse cx="0" cy="8" rx="15" ry="6" fill="#e6b33a" '+I+'/><ellipse cx="0" cy="1" rx="15" ry="6" fill="#f2c14e" '+I+'/><ellipse cx="0" cy="-6" rx="15" ry="6" fill="#ffd84d" '+I+'/>'+txt(0,-2,'฿',11,'#8a5a1a');
 if(i===2)return '<rect x="-12" y="-15" width="24" height="30" rx="3" fill="#fffdf6" '+I+'/><path d="M-6 -6h12M-6 1h12M-6 8h7" stroke="#b9ad96" stroke-width="2.5"/>';
 if(i===3)return '<path d="M-15 0L0 -14L15 0V14H-15Z" fill="#fff8e8" '+I+'/><rect x="-4" y="4" width="8" height="10" fill="#b5523b" stroke="#2a1d14" stroke-width="2"/>';
 if(i===4)return '<path d="M0 14C-22 0 -16 -16 -6 -14C-2 -13 0 -9 0 -8C0 -9 2 -13 6 -14C16 -16 22 0 0 14Z" fill="#ff8fb0" '+I+'/>';
 return '<rect x="-11" y="-14" width="22" height="28" rx="3" fill="#fffdf6" '+I+'/><path d="M-11 -14q-6 0-6 5t6 5M11 14q6 0 6-5t-6-5" fill="#efe2cf" stroke="#2a1d14" stroke-width="2.5"/>'}
function sixTabs(lt,ts,hdr){var o='',x0=150,y0=90,W=360,H=440;
 var a=eo(lt/.55);o+='<g transform="translate('+(-60*(1-a)).toFixed(1)+' 0) rotate('+(-5*(1-a)).toFixed(2)+' 330 300)" opacity="'+K(lt/.25).toFixed(2)+'">';
 o+='<ellipse cx="'+(x0+W/2)+'" cy="'+(y0+H+18)+'" rx="230" ry="18" fill="#000" opacity=".22"/>';
 BANP.forEach(function(n,i){var p=lt-ts[i];if(p<0)return;var e=back(K(p/.5)),y=y0+28+i*68+(-14*(1-eo(K(p/.35)))),w=40+520*e,X=x0+W-20;
  var gl=1-K((p-.2)/1.1);o+='<g>';
  if(gl>0)o+='<rect x="'+(X-6)+'" y="'+(y-6)+'" width="'+(w+12).toFixed(1)+'" height="68" rx="14" fill="none" stroke="#fff8e0" stroke-width="7" opacity="'+gl.toFixed(2)+'"/>';
  o+='<rect x="'+X+'" y="'+y+'" width="'+w.toFixed(1)+'" height="56" rx="12" fill="'+BPC[i]+'" '+IKs+'/><rect x="'+(X+8)+'" y="'+(y+5)+'" width="'+Math.max(0,w-16).toFixed(1)+'" height="12" rx="6" fill="#fff" opacity=".35"/>';
  var nb=popS(p-.1,.35);o+='<g transform="translate('+(X+54)+' '+(y+28)+') scale('+Math.max(.02,nb).toFixed(3)+')"><circle r="19" fill="#fff8e8" stroke="#2a1d14" stroke-width="3"/>'+txt(0,8,String(i+1),22,'#2a1d14')+'</g>';
  var lw=K((p-.15)/.45);o+='<clipPath id="stc'+i+'"><rect x="'+(X+80)+'" y="'+(y-4)+'" width="'+(330*eo(lw)).toFixed(1)+'" height="64"/></clipPath><g clip-path="url(#stc'+i+')">'+txt(X+86,y+40,n,32,'#2a1d14','start')+'</g>';
  var ic=popS(p-.3,.4);o+='<g transform="translate('+(X+w-34).toFixed(1)+' '+(y+28)+') scale('+Math.max(.02,ic*1.15).toFixed(3)+')"><circle r="23" fill="#fff8e8" opacity=".9" stroke="#2a1d14" stroke-width="2.5"/>'+bIcon(i)+'</g>';
  if(p<.7)o+=sparks(X+w,y+28,p-.1,64);o+='</g>'});
 o+='<rect x="'+(x0+10)+'" y="'+(y0+10)+'" width="'+W+'" height="'+H+'" rx="8" fill="#fbf3df" '+IKs+'/>';
 o+='<rect x="'+x0+'" y="'+y0+'" width="'+W+'" height="'+H+'" rx="10" fill="'+BK3.civ+'" '+IKs+'/><rect x="'+x0+'" y="'+y0+'" width="44" height="'+H+'" rx="10" fill="'+shade(BK3.civ,-.3)+'"/><rect x="'+(x0+70)+'" y="'+(y0+24)+'" width="'+(W-96)+'" height="'+(H-48)+'" rx="6" fill="none" stroke="#e6c46a" stroke-width="3"/>';
 o+='<g transform="translate('+(x0+W/2+22)+' '+(y0+110)+')">'+scales(0,0,.45,'#e6c46a')+'</g><rect x="'+(x0+90)+'" y="'+(y0+200)+'" width="'+(W-140)+'" height="120" rx="8" fill="#f7efdc" '+IKs+'/>'+txt(x0+W/2+20,y0+258,'ป.พ.พ.',50)+txt(x0+W/2+20,y0+298,'6 บรรพ',26,'#6a5236');
 var cnt=BANP.filter(function(_,i){return lt>=ts[i]}).length;if(cnt>0){var pc=lt-ts[cnt-1];var sc=1+.25*Math.exp(-pc*8);o+='<g transform="translate('+(x0+W-8)+' '+(y0+16)+') scale('+sc.toFixed(3)+')"><circle r="26" fill="#ffd84d" stroke="#2a1d14" stroke-width="3"/>'+txt(0,9,cnt+'/6',20,'#2a1d14')+'</g>'}
 o+='</g>';
 if(hdr!=null&&lt>=hdr){var q=eo((lt-hdr)/.45);o+='<g opacity="'+q.toFixed(2)+'" transform="translate(0 '+(-12*(1-q)).toFixed(1)+')"><rect x="470" y="22" width="440" height="52" rx="26" fill="#2a1d14"/>'+txt(690,58,'เรื่องระหว่าง “คน” กับ “คน”',27,'#f2c14e')+'</g>'}
 return o}

// ---- ป.อ.: การ์ดคำถามพร้อมภาพวาด ----
function crimeIcon(){var I=IKs;return '<circle cx="-6" cy="-26" r="15" fill="#f2c9a4" '+I+'/><path d="M-22 -32q16-16 32 0" fill="#2a1d14"/><rect x="-21" y="-30" width="30" height="7" rx="3" fill="#2a1d14"/><path d="M-26 30q0-34 20-38q20 4 20 38z" fill="#3b3f4a" '+I+'/><path d="M10 -8q34 -6 30 26q-4 22 -30 16z" fill="#c9a77e" '+I+'/><path d="M14 2q8 -4 16 0" stroke="#2a1d14" stroke-width="2.5" fill="none"/>'+txt(26,22,'฿',16,'#6a4a2e')+'<path d="M-38 -38q-6 -10 2 -16M-44 -24q-10 -4 -10 -12" stroke="#2a1d14" stroke-width="3" fill="none" stroke-linecap="round"/>'}
function penaltyIcon(){var I=IKs;return '<circle cx="-18" cy="-6" r="15" fill="none" stroke="#2a1d14" stroke-width="10"/><circle cx="-18" cy="-6" r="15" fill="none" stroke="#c4ccd6" stroke-width="6"/><circle cx="14" cy="-6" r="15" fill="none" stroke="#2a1d14" stroke-width="10"/><circle cx="14" cy="-6" r="15" fill="none" stroke="#c4ccd6" stroke-width="6"/><path d="M-3 -6h4" stroke="#2a1d14" stroke-width="5"/>'+
 [0,1,2].map(function(k){return '<ellipse cx="'+(28)+'" cy="'+(28-k*8)+'" rx="16" ry="6" fill="'+['#e6b33a','#f2c14e','#ffd84d'][k]+'" '+I+'/>'}).join('')+txt(28,26,'฿',10,'#8a5a1a')}
function qCard(lt,t0,x,y,t,ic,rot,f){var p=lt-t0;if(p<0||f<=0)return '';var a=popS(p,.45);return '<g opacity="'+(K(p/.15)*f).toFixed(2)+'" transform="translate('+x+' '+y+') rotate('+(rot*(2-a)).toFixed(2)+') scale('+Math.max(.02,a).toFixed(3)+')"><rect x="-206" y="-56" width="420" height="118" rx="20" fill="#000" opacity=".18" transform="translate(6 8)"/><rect x="-210" y="-60" width="420" height="118" rx="20" fill="#fff8e8" '+IKs+'/><rect x="-198" y="-48" width="96" height="94" rx="14" fill="#f9e3dc" stroke="#2a1d14" stroke-width="2.5"/><g transform="translate(-150 2)">'+ic+'</g>'+txt(52,10,t,25,BK3.cri)+'</g>'}

// ---- ป.วิ. 2 เล่ม: เข้าฉากแบบใหม่ ----
function puff(x,y,p){if(p<0||p>.7)return '';var e=eo(p/.7),o='';[[-1,0],[1,0],[-.6,-.4],[.6,-.4]].forEach(function(d){o+='<circle cx="'+(x+d[0]*60*e).toFixed(1)+'" cy="'+(y+d[1]*40*e-6).toFixed(1)+'" r="'+(10+10*e).toFixed(1)+'" fill="#fff" stroke="#2a1d14" stroke-width="2" opacity="'+(1-e).toFixed(2)+'"/>'});return o}
function twoBooks(lt,t0,t1){var o='<defs>'+RG('tbg','#fff6d8',.85)+'</defs><circle cx="640" cy="380" r="'+(200+80*eo(K((lt-t0)/1)))+'" fill="url(#tbg)" opacity="'+K((lt-t0)/.4).toFixed(2)+'"/><path d="M360 520h560v16H360z" fill="#6a4a2e" '+IKs+'/><path d="M360 536h560v8H360z" fill="#3a2418"/>';
 [[540,BK3.cpr,['ป.วิ.','แพ่ง'],t0,'คดีแพ่ง',-1],[740,BK3.crp,['ป.วิ.','อาญา'],t1,'คดีอาญา',1]].forEach(function(b){var p=lt-b[3];if(p<0)return;var q=K(p/.6),e=eo(q),x=b[0]+b[5]*420*(1-e),y=520-120*Math.sin(Math.PI*q)*(1-q*.3),rt=b[5]*28*(1-back(K(p/.75)));
  var land=p-.6,sq=land>=0?1-.08*Math.exp(-land*10)*Math.cos(land*30):1;
  o+='<ellipse cx="'+b[0]+'" cy="524" rx="'+(84*e)+'" ry="9" fill="#000" opacity="'+(.28*e).toFixed(2)+'"/>';
  o+='<g transform="translate('+x.toFixed(1)+' '+(land>=0?520:y).toFixed(1)+') rotate('+rt.toFixed(2)+') scale('+(2-sq).toFixed(3)+' '+sq.toFixed(3)+') translate('+(-b[0])+' -520)">'+bk(b[0],520,1.15,b[1],b[2])+'</g>';
  o+=puff(b[0],522,land);
  var tg=popS(p-.75,.4);if(tg>0)o+='<g transform="translate('+b[0]+' 212) scale('+tg.toFixed(3)+')"><rect x="-70" y="-20" width="140" height="40" rx="20" fill="'+b[1]+'" '+IKs+'/>'+txt(0,9,b[4],22,'#fff8e8')+'</g>';
  if(land>=0)o+=sparks(b[0],300,land,140)});
 var pl=lt-t1-.9;if(pl>=0){var a=eo(K(pl/.4));o+='<g opacity="'+a.toFixed(2)+'" transform="translate(640 '+(158-12*(1-a)).toFixed(1)+')"><rect x="-120" y="-24" width="240" height="48" rx="24" fill="#2a1d14"/>'+txt(0,9,'ขั้นตอนในศาล',24,'#f2c14e')+'</g>'}
 return o}

// ---- ไอคอนขั้นตอนในศาล (วาดใหม่) ----
PIC={sue:'<path d="M-24 -34h34l14 14v52h-48z" fill="#fffdf6" '+IKs+'/><path d="M10 -34v14h14" fill="#efe2cf" '+IKs+'/><path d="M-14 -16h18M-14 -6h26M-14 4h26M-14 14h16" stroke="#b9ad96" stroke-width="3" stroke-linecap="round"/><circle cx="-2" cy="24" r="0" /><g transform="translate(20 10) rotate(35)"><rect x="-6" y="-30" width="12" height="44" rx="3" fill="#2f5a8a" '+IKs+'/><path d="M-6 14l6 12 6-12z" fill="#f2c14e" '+IKs+'/></g><circle cx="-12" cy="-30" r="0"/>',
 wit:'<rect x="-30" y="12" width="60" height="26" rx="4" fill="#a8743f" '+IKs+'/><path d="M-30 18h60" stroke="#e6c46a" stroke-width="3"/><circle cx="0" cy="-16" r="14" fill="#f2c9a4" '+IKs+'/><path d="M-14 -22q14-14 28 0" fill="#3a2418"/><path d="M-20 14q2-16 20-16t20 16" fill="#5fcaa8" '+IKs+'/><path d="M16 4l10-30" stroke="#2a1d14" stroke-width="10" stroke-linecap="round"/><path d="M16 4l10-30" stroke="#f2c9a4" stroke-width="6" stroke-linecap="round"/><path d="M-26 -10q-10 -6 -6 -16M-34 -2q-12 0 -14 -8" stroke="#2a1d14" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
 jud:'<ellipse cx="-4" cy="26" rx="26" ry="8" fill="#6a4a2e" '+IKs+'/><g transform="translate(4 -6) rotate(-35)"><rect x="-26" y="-14" width="40" height="26" rx="6" fill="#a8743f" '+IKs+'/><rect x="-30" y="-14" width="8" height="26" rx="3" fill="#e6c46a" '+IKs+'/><rect x="10" y="-14" width="8" height="26" rx="3" fill="#e6c46a" '+IKs+'/><rect x="-4" y="10" width="8" height="34" rx="3" fill="#8a5a32" '+IKs+'/></g><path d="M-36 6q-6 -8 0 -16M30 -30q8 -2 12 6" stroke="#2a1d14" stroke-width="3" fill="none" stroke-linecap="round"/>',
 inv:'<path d="M-30 -10q30 -26 60 0v8h-60z" fill="#2f3f66" '+IKs+'/><rect x="-32" y="-4" width="64" height="9" rx="3" fill="#1f2a48" '+IKs+'/><path d="M0 -24l6 6-6 6-6-6z" fill="#f2c14e" '+IKs+'/><circle cx="-4" cy="20" r="14" fill="#dff1ff" stroke="#2a1d14" stroke-width="4"/><path d="M6 30l12 12" stroke="#2a1d14" stroke-width="8" stroke-linecap="round"/><path d="M6 30l12 12" stroke="#8a5a32" stroke-width="4" stroke-linecap="round"/><path d="M-10 16q4 -6 10 -4" stroke="#fff" stroke-width="3" fill="none"/>',
 pro:'<circle cx="-4" cy="-20" r="13" fill="#e8b890" '+IKs+'/><path d="M-17 -24q13 -14 26 0" fill="#2b1d14"/><path d="M-26 24q0-30 22-30t22 30z" fill="#3b3f4a" '+IKs+'/><path d="M-4 -6l-6 10 6 18 6-18z" fill="#fff" stroke="#2a1d14" stroke-width="2"/><path d="M-4 0v16" stroke="#8a2f2f" stroke-width="4"/><g transform="translate(20 14) rotate(-8)"><rect x="-12" y="-14" width="26" height="30" rx="3" fill="#e8c27a" '+IKs+'/><path d="M-6 -6h14M-6 2h14" stroke="#9a7a3a" stroke-width="2.5"/></g>'};
function node(x,y,ic,lab,c,p,small){var s=popS(p,.5);var o='';
 if(p>0&&p<.8){var e=eo(p/.8);o+='<circle cx="'+x+'" cy="'+y+'" r="'+(62+50*e)+'" fill="none" stroke="'+c+'" stroke-width="'+(8*(1-e)+1)+'" opacity="'+(1-e).toFixed(2)+'"/>'}
 o+='<g transform="translate('+x+' '+y+') scale('+Math.max(.02,s).toFixed(3)+')"><circle r="66" fill="#000" opacity=".15" transform="translate(4 6)"/><circle r="66" fill="'+c+'" '+IKs+'/><circle r="54" fill="#fff8e8" stroke="#2a1d14" stroke-width="2.5"/><path d="M-40 -26a50 50 0 0 1 44 -26" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round" opacity=".8"/><g transform="scale(1.05)">'+ic+'</g><rect x="-86" y="76" width="172" height="44" rx="14" fill="#2a1d14"/>'+txt(0,107,lab,small?22:26,'#fff8e8')+'</g>';
 if(p<.6)o+=sparks(x,y,p,90);return o}
