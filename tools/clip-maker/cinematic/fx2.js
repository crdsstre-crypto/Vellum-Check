// ===== v6: richer props, hands, inserts, one-shot effects =====
var SK='#f2c9a4',SKD='#d9a07a',SKL='#fbe1c6';
function star5(x,y,r,c,rot){var p='';for(var i=0;i<10;i++){var a=(i*36+rot)*Math.PI/180,rr=i%2?r*.45:r;p+=(i?'L':'M')+(x+rr*Math.sin(a)).toFixed(1)+' '+(y-rr*Math.cos(a)).toFixed(1)}return '<path d="'+p+'z" fill="'+c+'" stroke="#2a1d14" stroke-width="2" stroke-linejoin="round"/>'}
function burst(cx,cy,p,n,r,sz,cols,seed){if(p<0||p>1)return '';var e=1-Math.pow(1-p,3),o='';cols=cols||['#ffd84d','#ff8fa3','#7fd4ff','#fff','#ffb26b'];
 for(var i=0;i<n;i++){var a=i/n*Math.PI*2+(seed||0),d=r+(70+(i*29)%40)*e*sz,s=(12+(i%3)*4)*sz*(1-p*.75),x=cx+Math.cos(a)*d,y=cy+Math.sin(a)*d+16*p*p,c=cols[i%cols.length],op=(1-p*p).toFixed(2);
  o+=i%2?'<circle cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="'+(s*.42).toFixed(1)+'" fill="'+c+'" opacity="'+op+'"/>':'<g opacity="'+op+'">'+star5(x,y,s,c,i*30+p*80)+'</g>'}return o}
// capsule finger: from (x1,y1) base to (x2,y2) tip
function finger(x1,y1,x2,y2,w,nail){var d='M'+x1+' '+y1+'L'+x2+' '+y2;var a=Math.atan2(y2-y1,x2-x1),nx=x2-Math.cos(a)*w*.28,ny=y2-Math.sin(a)*w*.28;
 return '<path d="'+d+'" stroke="#2a1d14" stroke-width="'+(w+6)+'" stroke-linecap="round"/><path d="'+d+'" stroke="'+SK+'" stroke-width="'+w+'" stroke-linecap="round"/><path d="'+d+'" stroke="'+SKD+'" stroke-width="'+(w*.35)+'" stroke-linecap="round" opacity=".35" transform="translate(0 '+(w*.22)+')"/>'+
  (nail?'<ellipse cx="'+nx.toFixed(1)+'" cy="'+ny.toFixed(1)+'" rx="'+(w*.26)+'" ry="'+(w*.34)+'" fill="'+SKL+'" stroke="#c98f66" stroke-width="2" transform="rotate('+(a*180/Math.PI+90)+' '+nx.toFixed(1)+' '+ny.toFixed(1)+')"/>':'')}
// ---------- room ----------
function roomBg(night){var w1=night?'#2b3a57':'#f6e4cc',w2=night?'#1d2840':'#ecd2b2',fl=night?'#33304a':'#c99a72';
 var s='<defs>'+L('rw',[w1,w2])+L('rsky',night?['#0c1836','#2a3f72']:['#9fd2ff','#e8f6ff'])+RG('rbul','#ffcf6a',.9)+RG('rmoon','#fff6d0',.6)+'<pattern id="rstr" width="60" height="60" patternUnits="userSpaceOnUse"><rect width="30" height="60" fill="#fff" opacity="'+(night?.025:.12)+'"/></pattern></defs><rect width="1280" height="720" fill="url(#rw)"/><rect width="1280" height="560" fill="url(#rstr)"/>';
 // window
 s+='<rect x="760" y="70" width="380" height="300" rx="8" fill="url(#rsky)" '+IK+'/>';
 if(night){s+='<circle cx="1050" cy="140" r="90" fill="url(#rmoon)"/><circle cx="1050" cy="140" r="30" fill="#fff6d0"/>'+[...Array(14)].map(function(_,i){return '<circle cx="'+(780+((i*67)%340))+'" cy="'+(90+((i*41)%120))+'" r="'+(1.5+(i%3))+'" fill="#fff" opacity=".8"/>'}).join('')+'<g fill="#1a2747">'+[0,1,2,3,4,5,6].map(function(i){var h=50+((i*37)%70);return '<rect x="'+(770+i*54)+'" y="'+(370-h)+'" width="46" height="'+h+'"/>'}).join('')+'</g><g fill="#ffd98a">'+[...Array(26)].map(function(_,i){return '<rect x="'+(778+((i*53)%350))+'" y="'+(300+((i*29)%60))+'" width="7" height="9" opacity="'+(.5+(i%3)*.2)+'"/>'}).join('')+'</g>';}
 else s+='<circle cx="1060" cy="140" r="40" fill="#fff6d0" opacity=".9"/>'+cloud2(860,150,.5);
 s+='<path d="M950 70v300M760 220h380" stroke="'+(night?'#3b4a66':'#fffaf0')+'" stroke-width="10"/>';
 s+='<path d="M730 50h70q-14 170 10 340h-80zM1170 50h-70q14 170-10 340h80z" fill="'+(night?'#6a5a8e':'#f39a8e')+'" '+IK+'/><path d="M748 60q-6 150 6 320M1152 60q6 150-6 320" stroke="#fff" stroke-opacity=".18" stroke-width="8" fill="none"/>';
 // string lights over window
 var pts=[];for(var i=0;i<=12;i++){var x=720+i*40,y=50+Math.sin(i/12*Math.PI)*46;pts.push([x,y])}
 s+='<path d="M'+pts.map(function(p){return p.join(' ')}).join('L')+'" stroke="#2a1d14" stroke-width="2.5" fill="none"/>'+pts.slice(1,-1).map(function(p,i){var c=['#ffcf6a','#ff9f8a','#ffe8a0','#a8e0ff'][i%4];return (night?'<circle cx="'+p[0]+'" cy="'+(p[1]+12)+'" r="26" fill="url(#rbul)" opacity=".55"/>':'')+'<ellipse cx="'+p[0]+'" cy="'+(p[1]+12)+'" rx="7" ry="9" fill="'+c+'" stroke="#2a1d14" stroke-width="2"/>'}).join('');
 // shelf
 s+='<g transform="translate(90 260)">'+[0,1,2].map(function(r){return '<rect x="0" y="'+(r*90)+'" width="250" height="12" fill="#8a5a32" '+IK+'/>'+[0,1,2,3,4,5,6].map(function(i){return '<rect x="'+(14+i*32)+'" y="'+(r*90-64+(i%3)*6)+'" width="24" height="'+(64-(i%3)*6)+'" rx="3" fill="'+['#c0504a','#4a7ab0','#e0b040','#5a9a6a','#8a5aa0','#d07a50','#6a8ab0'][(i+r)%7]+'" opacity="'+(night?.75:1)+'" '+IK+'/><path d="M'+(19+i*32)+' '+(r*90-50+(i%3)*6)+'h14" stroke="#fff" stroke-opacity=".5" stroke-width="3"/>'}).join('')}).join('')+'</g>';
 // corkboard with polaroids + pennant
 s+='<rect x="400" y="110" width="250" height="180" rx="8" fill="#c99a62" '+IK+'/><rect x="412" y="122" width="226" height="156" fill="#d9ac72"/>'+
  [[430,140,-6,'#9fc3e0'],[500,136,4,'#f2b8a0'],[566,146,-3,'#bfe0b0']].map(function(p){return '<g transform="rotate('+p[2]+' '+(p[0]+30)+' '+(p[1]+36)+')"><rect x="'+p[0]+'" y="'+p[1]+'" width="60" height="72" fill="#fffdf6" '+IK+'/><rect x="'+(p[0]+6)+'" y="'+(p[1]+6)+'" width="48" height="46" fill="'+p[3]+'"/><circle cx="'+(p[0]+30)+'" cy="'+(p[1]+2)+'" r="5" fill="#e9534a" '+IK+'/></g>'}).join('')+
  '<path d="M430 236l110 18-110 18z" fill="#d9363e" '+IK+'/><text x="446" y="261" font-size="20" font-weight="700" fill="#fff" font-family="Loma">นิติฯ</text><rect x="566" y="226" width="56" height="44" fill="#fff3c4" '+IK+' transform="rotate(5 594 248)"/>';
 // floor
 s+='<rect y="560" width="1280" height="160" fill="'+fl+'"/>'+[0,1,2,3].map(function(i){return '<path d="M0 '+(590+i*36)+'H1280" stroke="#000" stroke-opacity=".08" stroke-width="2"/>'}).join('')+'<rect y="556" width="1280" height="10" fill="'+(night?'#4a4458':'#fffaf0')+'"/>';
 s+=night?'':'<path d="M760 370L1140 370L900 720L420 720Z" fill="#fff8e0" opacity=".28"/>';
 s+=plant(1230,600,.75,'#c96a4a','#5fa870');
 return s}
function deskFg(night,m){var s='<defs>'+L('dtop',night?['#7a5a3e','#5e4430']:['#c08a52','#a87440'])+'<linearGradient id="dlc'+(m?'m':'')+'" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe6a0" stop-opacity=".55"/><stop offset="1" stop-color="#ffe6a0" stop-opacity="0"/></linearGradient>'+RG('dglow'+(m?'m':''),'#ffd27a',night?.6:.25)+RG('lscr'+(m?'m':''),'#bfe0ff',.45)+'</defs>';
 s+='<path d="M70 470H770L810 528H30Z" fill="url(#dtop)" '+IK+'/><rect x="30" y="526" width="780" height="22" rx="4" fill="'+(night?'#4e3826':'#94642f')+'" '+IK+'/><rect x="56" y="548" width="728" height="200" fill="'+(night?'#47321f':'#8a5a2c')+'" '+IK+'/><rect x="560" y="566" width="200" height="60" rx="8" fill="none" stroke="#2a1d14" stroke-opacity=".5" stroke-width="3"/><circle cx="660" cy="596" r="6" fill="#d9b45a" '+IK+'/>';
 // lamp light
 s+='<ellipse cx="'+(m?250:330)+'" cy="500" rx="200" ry="40" fill="url(#dglow'+(m?'m':'')+')"/><path d="M'+(m?215:255)+' 382L'+(m?120:180)+' 500H'+(m?400:470)+'L'+(m?262:300)+' 372Z" fill="url(#dlc'+(m?'m':'')+')"/>';
 // lamp (articulated)
 var bx=m?100:140;s+='<ellipse cx="'+bx+'" cy="496" rx="48" ry="12" fill="#3e4a62" '+IK+'/><path d="M'+bx+' 490L'+(bx+40)+' 400L'+(bx+110)+' 360" stroke="#2a1d14" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M'+bx+' 490L'+(bx+40)+' 400L'+(bx+110)+' 360" stroke="#5a6a8a" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="'+(bx+40)+'" cy="400" r="9" fill="#d9b45a" '+IK+'/><circle cx="'+(bx+110)+'" cy="360" r="8" fill="#d9b45a" '+IK+'/>'+
  '<g transform="rotate(28 '+(bx+120)+' 362)"><path d="M'+(bx+100)+' 350h44l26 50h-96z" fill="#5a6a8a" '+IK+'/><path d="M'+(bx+80)+' 400h84" stroke="#2a1d14" stroke-width="3"/><ellipse cx="'+(bx+122)+'" cy="402" rx="30" ry="8" fill="#fff4c4"/></g>';
 if(!m){
  // books
  s+='<g transform="translate(330 470)"><rect x="0" y="-22" width="140" height="22" rx="3" fill="#4a7ab0" '+IK+'/><path d="M6 -16h128M6 -10h128" stroke="#fffdf6" stroke-width="2"/><rect x="8" y="-44" width="128" height="22" rx="3" fill="#c0504a" '+IK+'/><rect x="-4" y="-64" width="132" height="20" rx="3" fill="#2a1d14"/><rect x="0" y="-64" width="128" height="18" rx="3" fill="#e0b040" '+IK+'/><rect x="40" y="-60" width="50" height="10" rx="2" fill="#2a1d14" opacity=".55"/></g>';
  // admission brochure in lamp light
  s+='<g transform="translate(486 484) skewX(-18)"><path d="M0 0h120l6-34H6z" fill="#fffdf6" '+IK+'/><rect x="14" y="-28" width="40" height="8" fill="#d9363e"/><path d="M14 -14h90M14 -7h70" stroke="#b9ad96" stroke-width="3"/><circle cx="98" cy="-24" r="7" fill="#d9b45a" '+IK+'/></g>';
 } else {
  s+='<g transform="translate(470 470)"><rect x="0" y="-18" width="110" height="18" rx="3" fill="#4a7ab0" '+IK+'/><rect x="6" y="-36" width="100" height="18" rx="3" fill="#e0b040" '+IK+'/></g>';
 }
 // pen cup
 var px=m?510:300;if(!m){s+='<g transform="translate('+(px-30)+' 0)"></g>'}
 // laptop
 s+='<ellipse cx="690" cy="470" rx="170" ry="60" fill="url(#lscr'+(m?'m':'')+')"/><path d="M606 476h168l16 18H590z" fill="#8a93a6" '+IK+'/><path d="M616 476l10-96h128l10 96z" fill="#3e4458" '+IK+'/><path d="M628 466l8-76h108l8 76z" fill="#dfeeff"/><rect x="640" y="398" width="96" height="12" rx="3" fill="#7fa2ff"/><text x="645" y="408" font-size="10" font-weight="700" fill="#fff" font-family="Loma">เลือกคณะ</text>'+[0,1,2].map(function(i){return '<rect x="'+(642-i*1.5)+'" y="'+(418+i*15)+'" width="'+(98+i*3)+'" height="10" rx="3" fill="'+(i===1?'#ffe08a':'#fff')+'" stroke="#b9c8dc" stroke-width="1.5"/>'}).join('')+
  '<text x="652" y="442" font-size="9" font-weight="700" fill="#2a1d14" font-family="Loma">นิติศาสตร์ ?</text>';
 // mug
 s+='<g transform="translate('+(m?560:560)+' 0)"><path d="M-18 446h36l-4 34h-28z" fill="#f39a8e" '+IK+'/><path d="M18 452q14 0 12 12t-14 10" stroke="#2a1d14" stroke-width="4" fill="none"/><path d="M-8 436q-6-12 2-22M6 436q-6-12 2-22" stroke="#fff" stroke-width="3" stroke-opacity=".5" fill="none" stroke-linecap="round"/></g>';
 return s}
// ---------- inserts ----------
var MOM={outfit:'casual',hair:'bun',hairC:'#3a2a20',top:'#c9a0d0',skin:'#efc49c',expr:'happy'};
function phoneInsert(lt){var buzz=lt>1.3&&lt<1.75?Math.sin((lt-1.3)*80)*3*(1-(lt-1.3)/.45):0;var q=eo((lt-1.3)/.4);var typing=lt>.45&&lt<1.3;
 var o='<defs>'+L('phh',['#f6ecdf','#ead9c4'])+'<clipPath id="momclip"><circle cx="-102" cy="-249" r="24"/></clipPath></defs><g transform="translate('+(640+buzz)+' 392) rotate(-4)">';
 // palm + wrist behind phone
 o+='<path d="M-250 470Q-270 330 -190 250L120 250Q230 300 210 470Z" fill="'+SK+'" '+IK+'/><path d="M-280 470Q-280 400 -250 380L-120 470Z" fill="#f7f5ef" '+IK+'/>';
 // phone
 o+='<rect x="-162" y="-302" width="324" height="604" rx="44" fill="#1c2030" '+IK+'/><rect x="-148" y="-288" width="296" height="576" rx="34" fill="#f6f1ea"/><rect x="-40" y="-282" width="80" height="18" rx="9" fill="#1c2030"/>';
 o+='<path d="M-148 -250q0-38 34-38h228q34 0 34 38v40h-296z" fill="url(#phh)"/><path d="M-130 -249l-10 0 8-8M-140 -249l8 8" stroke="#8a7a6a" stroke-width="3" fill="none" stroke-linecap="round"/>';
 o+='<circle cx="-102" cy="-249" r="26" fill="#f2d4c4" '+IK+'/><g clip-path="url(#momclip)">'+human(Object.assign({},MOM,{x:-102,y:-249+700*.3+8,s:.3,lw:1.1,blink:lt%3<.1}))+'</g><circle cx="-102" cy="-249" r="24" fill="none" stroke="#2a1d14" stroke-width="3"/>';
 o+='<text x="-66" y="-252" font-size="26" font-weight="700" fill="#2a1d14" font-family="Loma">แม่</text><circle cx="-62" cy="-228" r="5" fill="#4cc46a"/><text x="-52" y="-222" font-size="15" fill="#6a8a6a" font-family="Loma">ออนไลน์</text>';
 o+='<text x="0" y="-180" font-size="17" fill="#9a8a7a" text-anchor="middle" font-family="Loma">วันนี้ 22:15</text>';
 o+='<g transform="translate(-132 -164)"><rect width="190" height="54" rx="20" fill="#fff" stroke="#e2d8cc" stroke-width="2"/><text x="16" y="35" font-size="22" fill="#2a1d14" font-family="Loma">กินข้าวยังลูก</text></g>';
 o+='<g transform="translate(-4 -98)"><rect width="136" height="86" rx="20" fill="#ffe08a" stroke="#e8c870" stroke-width="2"/><text x="120" y="34" font-size="22" fill="#2a1d14" text-anchor="end" font-family="Loma">กินแล้วค่ะ</text><text x="120" y="66" font-size="22" fill="#2a1d14" text-anchor="end" font-family="Loma">อ่านหนังสือ</text></g>';
 if(typing){o+='<g transform="translate(-132 4)"><rect width="84" height="46" rx="20" fill="#fff" stroke="#e2d8cc" stroke-width="2"/>'+[0,1,2].map(function(i){var b=Math.max(0,Math.sin((lt*7-i*.9)))*5;return '<circle cx="'+(22+i*20)+'" cy="'+(23-b)+'" r="5" fill="#b0a090"/>'}).join('')+'</g>'}
 if(lt>=1.3){o+='<g transform="translate(-132 '+(4+16*(1-q))+')" opacity="'+K(q*1.4)+'"><rect width="252" height="96" rx="20" fill="#fff" stroke="#e2d8cc" stroke-width="2"/><text x="16" y="38" font-size="22" font-weight="700" fill="#2a1d14" font-family="Loma">เรียนนิติฯ จบไป</text><text x="16" y="72" font-size="22" font-weight="700" fill="#2a1d14" font-family="Loma">เป็นทนายเหรอลูก?</text></g>'}
 o+='<rect x="-130" y="226" width="260" height="44" rx="22" fill="#fff" stroke="#e2d8cc" stroke-width="2"/><text x="-112" y="255" font-size="18" fill="#b0a090" font-family="Loma">พิมพ์ข้อความ…</text>';
 // fingers wrapping right edge
 o+=[[40,46],[88,48],[136,46],[180,40]].map(function(f){return '<path d="M206 '+(f[0]+6)+'L136 '+(f[0]+8)+'" stroke="#000" stroke-opacity=".18" stroke-width="'+f[1]+'" stroke-linecap="round"/>'+finger(210,f[0],134,f[0]+2,f[1],1)}).join('');
 // thumb on left edge
 o+=finger(-236,250,-142,120,58,1)+'<path d="M-214 216q14 6 22 -4" stroke="#c98f66" stroke-width="3" fill="none"/>';
 return o+'</g>'}
function licenseInsert(lt){var y=380+50*(1-eo(lt/.7));var o='<g transform="translate(640 '+y+') rotate(-3)">';
 o+='<path d="M-420 360Q-380 200 -300 150L-200 200Q-240 260 -260 360Z" fill="#1f1d24" '+IK+'/><path d="M420 360Q380 200 300 150L200 200Q240 260 260 360Z" fill="#1f1d24" '+IK+'/>';
 o+='<path d="M-330 190Q-330 120 -270 110L-180 150L-200 230Q-300 240 -330 190Z" fill="'+SK+'" '+IK+'/><path d="M330 190Q330 120 270 110L180 150L200 230Q300 240 330 190Z" fill="'+SK+'" '+IK+'/>';
 o+='<rect x="-300" y="-180" width="600" height="360" rx="16" fill="#f7efdc" '+IK+'/><rect x="-284" y="-164" width="568" height="328" rx="10" fill="none" stroke="#d9b45a" stroke-width="6"/><path d="M-300 -180h600v40h-600z" fill="#d9b45a" opacity=".25"/>'+
  '<circle cx="-200" cy="-70" r="58" fill="#d9b45a" '+IK+'/><circle cx="-200" cy="-70" r="46" fill="none" stroke="#fff3c4" stroke-width="3"/>'+scales(-200,-64,.22,'#6a4a2a')+'<text x="-118" y="-92" font-size="38" font-weight="700" fill="#2a1d14" font-family="Loma">ใบอนุญาต</text><text x="-118" y="-48" font-size="30" font-weight="700" fill="#2a1d14" font-family="Loma">ให้เป็นทนายความ</text>'+
  '<rect x="140" y="-110" width="110" height="140" rx="8" fill="#dfe6ee" '+IK+'/><circle cx="195" cy="-58" r="26" fill="#e8b890" '+IK+'/><path d="M171 -70q24-30 48 0" fill="#2b1d14"/><path d="M152 30q43-56 86 0z" fill="#1f1d24"/>'+
  '<path d="M-250 40h340M-250 80h300M-250 120h220" stroke="#c9bfa8" stroke-width="8" stroke-linecap="round"/><text x="140" y="80" font-size="20" fill="#7a6a5a" font-family="Loma">สภาทนายความ</text>'+
  '<g opacity="'+K((lt-.6)/.3)+'"><path d="M-120 180l-200 -90" stroke="#fff" stroke-width="40" opacity=".15"/></g>'+burst(140,-120,(lt-.7)/.8,8,60,.9,null,1);
 o+=finger(-250,170,-210,120,44,1)+finger(250,170,210,120,44,1);
 return o+'</g>'}
function gavelInsert(lt){var a,shake=0;if(lt<.45)a=-34*eo(lt/.45);else if(lt<.55)a=-34+40*((lt-.45)/.1);else a=6-6*eo((lt-.55)/.3);
 var imp=lt-.55;if(imp>0&&imp<.3)shake=Math.sin(imp*90)*10*(1-imp/.3);
 var o='<defs>'+RG('gvl','#fff3c4',.9)+L('gdesk',['#5a3a22','#3a2416'])+L('ghead',['#c98a52','#8a5a32','#6a4224'])+'</defs><g transform="translate('+shake+' '+(shake*.4)+')">';
 o+='<g opacity=".35">'+[...Array(10)].map(function(_,i){var an=-Math.PI/2+(i-4.5)*.22;return '<path d="M640 560L'+(640+Math.cos(an-.06)*900)+' '+(560+Math.sin(an-.06)*900)+'L'+(640+Math.cos(an+.06)*900)+' '+(560+Math.sin(an+.06)*900)+'z" fill="#ffe2a8"/>'}).join('')+'</g>';
 o+='<path d="M0 560H1280V720H0z" fill="url(#gdesk)"/><path d="M0 560H1280" stroke="#8a6a4a" stroke-width="6"/><path d="M0 600q300 10 640 0t640 6" stroke="#000" stroke-opacity=".15" stroke-width="3" fill="none"/>';
 // sound block
 var sq=imp>0&&imp<.15?Math.sin(imp/.15*Math.PI)*.08:0;
 o+='<g transform="translate(640 590) scale('+(1+sq)+' '+(1-sq)+')"><ellipse cx="0" cy="18" rx="190" ry="34" fill="#000" opacity=".35"/><ellipse cx="0" cy="0" rx="170" ry="38" fill="#6a4224" '+IK+'/><path d="M-170 0v-22a170 38 0 0 1 340 0v22" fill="#8a5a32" '+IK+'/><ellipse cx="0" cy="-22" rx="170" ry="38" fill="#a8744a" '+IK+'/><ellipse cx="0" cy="-22" rx="120" ry="24" fill="none" stroke="#c99a62" stroke-width="4"/></g>';
 // impact effects
 if(imp>0&&imp<.6){var p=imp/.6,e=eo(p);
  o+='<ellipse cx="640" cy="568" rx="'+(180+420*e)+'" ry="'+(40+90*e)+'" fill="none" stroke="#fff3c4" stroke-width="'+(14*(1-p))+'" opacity="'+(1-p)+'"/>';
  if(imp>.08)o+='<ellipse cx="640" cy="568" rx="'+(140+300*eo((imp-.08)/.5))+'" ry="'+(30+66*eo((imp-.08)/.5))+'" fill="none" stroke="#ffd84d" stroke-width="'+(8*(1-p))+'" opacity="'+(1-p)+'"/>';
  o+='<g stroke="#fff8e0" stroke-linecap="round" opacity="'+(1-p)+'">'+[...Array(16)].map(function(_,i){var an=Math.PI+i/15*Math.PI,r1=200+120*e,r2=r1+90*(1-p*.5);return '<path d="M'+(640+Math.cos(an)*r1)+' '+(560+Math.sin(an)*r1*.55)+'L'+(640+Math.cos(an)*r2)+' '+(560+Math.sin(an)*r2*.55)+'" stroke-width="'+(8*(1-p))+'"/>'}).join('')+'</g>';
  o+=[...Array(10)].map(function(_,i){var an=Math.PI+i/9*Math.PI,d=120+260*e,x=640+Math.cos(an)*d,y=560+Math.sin(an)*d*.5+160*p*p;return '<rect x="'+x+'" y="'+y+'" width="10" height="6" rx="2" fill="#c99a62" transform="rotate('+(i*40+p*300)+' '+x+' '+y+')" opacity="'+(1-p)+'"/>'}).join('');
  o+=burst(640,470,p,10,90,1.3,['#ffd84d','#fff','#ffb26b'],.3);
 }
 // gavel
 o+='<g transform="rotate('+a+' 1180 520)"><path d="M720 470L1200 520" stroke="#2a1d14" stroke-width="34" stroke-linecap="round"/><path d="M720 470L1200 520" stroke="#8a5a32" stroke-width="26" stroke-linecap="round"/><path d="M730 466L1190 514" stroke="#c99a62" stroke-width="6" stroke-linecap="round"/>'+[880,960,1040].map(function(x){return '<path d="M'+x+' '+(470+(x-720)*.104-15)+'v30" stroke="#5a3a22" stroke-width="5"/>'}).join('')+
  '<g transform="rotate(6 640 470)"><rect x="560" y="400" width="170" height="130" rx="30" fill="url(#ghead)" '+IK+'/><rect x="540" y="392" width="34" height="146" rx="12" fill="#6a4224" '+IK+'/><rect x="716" y="392" width="34" height="146" rx="12" fill="#6a4224" '+IK+'/><rect x="600" y="400" width="14" height="130" fill="#d9b45a" '+IK+'/><rect x="676" y="400" width="14" height="130" fill="#d9b45a" '+IK+'/><path d="M590 420h120" stroke="#fff" stroke-opacity=".3" stroke-width="10" stroke-linecap="round"/></g></g>';
 if(imp>0&&imp<.12)o+='<rect width="1280" height="720" fill="#fff8e0" opacity="'+(.6*(1-imp/.12))+'"/>';
 return o+'</g>'}
function contractInsert(lt){var q=eo((lt-.8)/1.3);var hx=-286+560*q;
 var o='<defs>'+L('cdesk',['#a8743e','#8a5a2c'])+'</defs><rect width="1280" height="720" fill="url(#cdesk)"/>'+[0,1,2,3,4,5].map(function(i){return '<path d="M0 '+(60+i*130)+'q400 20 1280 -10" stroke="#000" stroke-opacity=".07" stroke-width="4" fill="none"/>'}).join('')+'<rect x="1000" y="80" width="180" height="120" rx="10" fill="#fff3c4" '+IK+' transform="rotate(8 1090 140)"/><text x="1030" y="150" font-size="26" font-weight="700" fill="#2a1d14" font-family="Loma" transform="rotate(8 1090 140)">เช็กข้อ 7!</text>';
 o+='<g transform="translate(640 380) rotate(-4)"><rect x="-322" y="-292" width="660" height="620" rx="6" fill="#000" opacity=".18"/><rect x="-330" y="-300" width="660" height="620" rx="6" fill="#fffdf6" '+IK+'/><text x="-280" y="-230" font-size="34" font-weight="700" fill="#2a1d14" font-family="Loma">สัญญาจ้างบริการ</text>'+
 [0,1,2,3,4,5,6,7,8].map(function(i){var y=-170+i*48;return i===4?'<path d="M-290 '+(y-28)+'h'+(566*q)+'l4 6v28l-4 6h-'+(566*q)+'z" fill="#ffd84d" opacity=".9"/><text x="-280" y="'+y+'" font-size="28" font-weight="700" fill="#2a1d14" font-family="Loma">ข้อ 7 ผู้ว่าจ้างบอกเลิกได้ทันทีโดยไม่คืนเงิน</text>':'<path d="M-280 '+(y-10)+'h'+(i%3==2?380:540)+'" stroke="#d8cfba" stroke-width="12" stroke-linecap="round"/>'}).join('');
 // highlighter + realistic writing hand (pen frame: tip at 0,0 pen along +x)
 var S='fill="'+SK+'" stroke="#2a1d14" stroke-width="3" stroke-linejoin="round"';
 o+='<g transform="translate('+hx+' 0) rotate(-32) scale(1.15)">'+
  '<path d="M286 -46L380 -64L404 96L312 112Z" fill="#cfe3f2" stroke="#2a1d14" stroke-width="3" stroke-linejoin="round"/><path d="M290 -40L304 106" stroke="#a9c6dc" stroke-width="8"/>'+
  '<path d="M150 -62C192 -82 262 -72 300 -40L318 82C280 112 210 110 170 86C150 72 140 52 140 30Z" '+S+'/>'+
  '<path d="M200 -40C230 -50 262 -44 284 -30" stroke="'+SKD+'" stroke-width="4" fill="none" opacity=".6" stroke-linecap="round"/>'+
  '<path d="M96 14C96 42 130 54 152 44C172 36 170 20 160 8Z" '+S+'/><path d="M140 40C140 66 176 78 198 66C212 56 206 36 190 28Z" '+S+'/>'+
  '<path d="M0 0l-22 -12v24z" fill="#e8b020" stroke="#2a1d14" stroke-width="3" stroke-linejoin="round"/><rect x="0" y="-18" width="200" height="36" rx="8" fill="#ffd84d" stroke="#2a1d14" stroke-width="3"/><rect x="160" y="-18" width="56" height="36" rx="7" fill="#3a2a12" stroke="#2a1d14" stroke-width="3"/><path d="M10 -8h130" stroke="#fff" stroke-opacity=".55" stroke-width="5" stroke-linecap="round"/>'+
  '<path d="M180 -58C150 -50 102 -36 68 -28C50 -24 42 -12 50 -4C56 2 70 -2 86 -6C122 -14 160 -18 188 -22Z" '+S+'/>'+
  '<ellipse cx="62" cy="-17" rx="10" ry="6.5" fill="'+SKL+'" stroke="#c98f66" stroke-width="2" transform="rotate(-14 62 -17)"/><path d="M118 -34q4 8 0 16M150 -42q5 9 0 18" stroke="#c98f66" stroke-width="3" fill="none" stroke-linecap="round"/>'+
  '<path d="M196 62C164 58 122 40 94 22C80 14 74 4 82 -2C90 -6 102 0 112 6C142 22 178 30 204 34Z" '+S+'/>'+
  '<path d="M180 -58L206 -64L210 -18L184 -21Z" fill="'+SK+'"/><path d="M192 30L216 30L216 66L190 63Z" fill="'+SK+'"/>'+'<ellipse cx="88" cy="6" rx="9" ry="6" fill="'+SKL+'" stroke="#c98f66" stroke-width="2" transform="rotate(28 88 6)"/><path d="M150 40q8-6 18-4" stroke="#c98f66" stroke-width="3" fill="none" stroke-linecap="round"/>'+
  '<path d="M230 0q20 6 40 2M226 24q22 6 44 0" stroke="'+SKD+'" stroke-width="3" fill="none" opacity=".5" stroke-linecap="round"/></g>';
 return o+'</g>'}
