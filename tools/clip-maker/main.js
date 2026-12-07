// ===== EP1 v3: cartoon style =====
function plain(t){return t.replace(/<[^>]+>/g,'')}
var NAME={law:'ทนายความ',jud:'ผู้พิพากษา',pro:'อัยการ',off:'นิติกร'};
function icon(k,sz){return '<svg viewBox="0 0 40 40" width="'+sz+'" height="'+sz+'">'+IC[k].replace(/^<svg[^>]*>|<\/svg>$/g,'')+'</svg>'}
// ---------- mascot with talking face ----------
var COS={
 law:'<path d="M29 31L43 31L45 109L27 109Z M91 31L77 31L75 109L93 109Z" fill="#2f2c3a" stroke="'+INK+'" stroke-width="2.4" stroke-linejoin="round"/><path d="M55 34h4v11h-4zM61 34h4v11h-4z" fill="#fff" stroke="'+INK+'" stroke-width="1.6"/>',
 jud:'<path d="M29 31L43 31L45 109L27 109Z M91 31L77 31L75 109L93 109Z" fill="#4a3470" stroke="'+INK+'" stroke-width="2.4" stroke-linejoin="round"/><path d="M43 33L45 107M77 33L75 107" stroke="#f2c14e" stroke-width="2.4"/>',
 grad:''
};
var HAT={grad:'<path d="M44 20v9q16 7 32 0v-9" fill="#3a3448" stroke="'+INK+'" stroke-width="2.4"/><path d="M26 17L60 5L94 17L60 29Z" fill="#3a3448" stroke="'+INK+'" stroke-width="2.4" stroke-linejoin="round"/><path d="M88 18v15" stroke="#f2c14e" stroke-width="2.4"/><circle cx="88" cy="34" r="3" fill="#f2c14e" stroke="'+INK+'" stroke-width="1.4"/>'};
function mbody(arm,prop,cos,size){
 var s=VCMascot.svg((arm||'wave')+'+smile+'+(prop||'none')+'+bob',size);
 s=s.replace('<g class="vm-face">','<g style="display:none">');
 s=s.replace(/ class="[^"]*"/g,'');
 // insert costume + live face right before the hidden original face
 s=s.replace('<g style="display:none">',(COS[cos]||'')+'<g class="vf"></g><g style="display:none">');
 if(HAT[cos])s=s.replace(/<\/g><\/svg>$/,HAT[cos]+'</g></svg>');
 return s;
}
function face(eye,mouth,brow){
 var s='';
 if(eye==='closed')s+='<path d="M45 58q5 4 10 0M65 58q5 4 10 0" stroke="'+INK+'" stroke-width="2.6" fill="none" stroke-linecap="round"/>';
 else if(eye==='happy')s+='<path d="M45 60q5-7 10 0M65 60q5-7 10 0" stroke="'+INK+'" stroke-width="2.8" fill="none" stroke-linecap="round"/>';
 else s+='<ellipse cx="50" cy="58" rx="4.2" ry="5.4" fill="'+INK+'"/><ellipse cx="70" cy="58" rx="4.2" ry="5.4" fill="'+INK+'"/><circle cx="51.5" cy="56" r="1.6" fill="#fff"/><circle cx="71.5" cy="56" r="1.6" fill="#fff"/>';
 if(brow==='happy')s+='<path d="M45 49q5-4 10-1M65 48q5-3 10 1" stroke="'+INK+'" stroke-width="2.2" fill="none" stroke-linecap="round"/>';
 else if(brow==='firm')s+='<path d="M45 48l10 3M75 48l-10 3" stroke="'+INK+'" stroke-width="2.4" fill="none" stroke-linecap="round"/>';
 else if(brow==='worry')s+='<path d="M45 51l10-3M75 51l-10-3" stroke="'+INK+'" stroke-width="2.4" fill="none" stroke-linecap="round"/>';
 if(mouth===0)s+='<path d="M54 66q6 5 12 0" stroke="'+INK+'" stroke-width="2.4" fill="none" stroke-linecap="round"/>';
 else if(mouth===1)s+='<path d="M55 65q5 1 10 0q-1 6-5 6t-5-6z" fill="#c2453b" stroke="'+INK+'" stroke-width="2.2" stroke-linejoin="round"/>';
 else if(mouth===2)s+='<path d="M53 64q7 1 14 0q-1 10-7 10t-7-10z" fill="#c2453b" stroke="'+INK+'" stroke-width="2.2" stroke-linejoin="round"/><ellipse cx="60" cy="71" rx="3.6" ry="2" fill="#f4a7a0"/>';
 else if(mouth===3)s+='<ellipse cx="60" cy="68" rx="3.6" ry="4.4" fill="#c2453b" stroke="'+INK+'" stroke-width="2.2"/>';
 return s;
}
function mouthAt(text,tl){var P=plain(text);if(!P||tl<0.05)return 0;var i=Math.floor(tl*12);if(i>=P.length)return 0;var c=P[i];if(/[\s!?.,“”"…]/.test(c))return 0;var h=(i*7+c.charCodeAt(0))%6;return h<2?2:h<5?1:0}
// ---------- reveal kinds ----------
function R(b,d,k,html,style,u){return '<div class="rv k-'+(k||'pop')+'" data-b="'+b+'" data-d="'+(d||0)+'"'+(u!=null?' data-u="'+u+'"':'')+' style="'+(style||'')+'">'+html+'</div>'}
// in-world props
function chalkboard(x,y,w,h){return '<g>'+sh(x+w/2,y+h+14,w*.45,.12)+'<rect x="'+(x-14)+'" y="'+(y-14)+'" width="'+(w+28)+'" height="'+(h+28)+'" rx="10" fill="#b07a45" stroke="'+INK+'" stroke-width="4"/><rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="4" fill="#3f6b55" stroke="'+INK+'" stroke-width="3"/><rect x="'+(x+w*.6)+'" y="'+(y+h+2)+'" width="44" height="9" rx="3" fill="#fff" stroke="'+INK+'" stroke-width="2"/></g>'}
function easel(x,y,w,h){return '<g><path d="M'+(x+30)+' '+(y+h)+'L'+(x+10)+' '+(y+h+150)+'M'+(x+w-30)+' '+(y+h)+'L'+(x+w-10)+' '+(y+h+150)+'M'+(x+w/2)+' '+(y+h)+'v120" stroke="#a8744a" stroke-width="12" stroke-linecap="round"/><path d="M'+(x+30)+' '+(y+h)+'L'+(x+10)+' '+(y+h+150)+'M'+(x+w-30)+' '+(y+h)+'L'+(x+w-10)+' '+(y+h+150)+'" stroke="'+INK+'" stroke-width="3" fill="none" opacity=".5"/>'+sh(x+w/2,y+h+152,w*.42)+'<rect x="'+(x-6)+'" y="'+(y-10)+'" width="'+(w+12)+'" height="'+(h+16)+'" rx="8" fill="#e8dcc4" stroke="'+INK+'" stroke-width="4"/><rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="4" fill="#fffdf6" stroke="'+INK+'" stroke-width="3"/><rect x="'+(x-14)+'" y="'+(y-22)+'" width="'+(w+28)+'" height="22" rx="8" fill="#5a5f6a" stroke="'+INK+'" stroke-width="4"/></g>'}
function corkboard(x,y,w,h){return '<g>'+'<rect x="'+(x-12)+'" y="'+(y-12)+'" width="'+(w+24)+'" height="'+(h+24)+'" rx="10" fill="#a8744a" stroke="'+INK+'" stroke-width="4"/><rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" fill="#d9a86a" stroke="'+INK+'" stroke-width="3"/><g fill="#b98545" opacity=".5">'+[...Array(40)].map(function(_,i){return '<circle cx="'+(x+((i*97)%w))+'" cy="'+(y+((i*53)%h))+'" r="'+(2+i%3)+'"/>'}).join('')+'</g></g>'}
function woodsign(x,y,w,h){return '<g><rect x="'+(x+40)+'" y="'+(y+h-10)+'" width="20" height="'+(560-y-h+10)+'" fill="#8a5a32" stroke="'+INK+'" stroke-width="4"/><rect x="'+(x+w-60)+'" y="'+(y+h-10)+'" width="20" height="'+(560-y-h+10)+'" fill="#8a5a32" stroke="'+INK+'" stroke-width="4"/>'+sh(x+50,562,30)+sh(x+w-50,562,30)+'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="16" fill="#c98a52" stroke="'+INK+'" stroke-width="5"/>'+[1,2,3].map(function(i){return '<path d="M'+(x+12)+' '+(y+i*h/4)+'h'+(w-24)+'" stroke="#a86a3a" stroke-width="3" opacity=".6"/>'}).join('')+'<circle cx="'+(x+22)+'" cy="'+(y+22)+'" r="5" fill="#6a4a2a"/><circle cx="'+(x+w-22)+'" cy="'+(y+22)+'" r="5" fill="#6a4a2a"/><circle cx="'+(x+22)+'" cy="'+(y+h-22)+'" r="5" fill="#6a4a2a"/><circle cx="'+(x+w-22)+'" cy="'+(y+h-22)+'" r="5" fill="#6a4a2a"/></g>'}
function frameArt(x,y,k){return '<g transform="translate('+x+' '+y+')">'+'<rect x="-6" y="-6" width="122" height="132" rx="8" fill="#c98a52" stroke="'+INK+'" stroke-width="4"/><rect x="6" y="6" width="98" height="108" rx="4" fill="'+COL[k]+'" stroke="'+INK+'" stroke-width="3"/><g transform="translate(19 25) scale(1.8)">'+IC[k].replace(/^<svg[^>]*>|<\/svg>$/g,'')+'</g></g>'}
function note(x,y,w,h,c,txt,rot){return '<div class="ab note" style="left:'+x+'px;top:'+y+'px;width:'+w+'px;height:'+h+'px;background:'+c+';rotate:'+(rot||0)+'deg"><i class="pin"></i>'+txt+'</div>'}
var SC=[];
// ---------- S0 opening ----------
SC.push({m:{x:230,y:258,s:280,enter:'pop'},tr:'iris',beats:[
 {t:'สวัสดีครับ ผมน้องม้วน!',a:'wave',br:'happy',act:'wave',d:3},
 {t:'วันนี้มาคุยเรื่องอาชีพสายกฎหมายกัน',a:'point',br:'happy'}],html:
 svg('<defs>'+lg('k0','#bfe3ff','#fff1dc')+lg('g0','#a8dd9a','#86cc86')+'</defs><rect width="1280" height="720" fill="url(#k0)"/>'+cloud(120,120,1.1)+cloud(900,80,.8)+'<circle cx="1160" cy="110" r="56" fill="#fff3c4" stroke="'+INK+'" stroke-width="4"/>'+
 '<path d="M0 470q240-90 520-30t480-20t280 40V720H0z" fill="#cdeec0" stroke="'+INK+'" stroke-width="3"/><path d="M0 560q320-40 640 0t640-10V720H0z" fill="url(#g0)" stroke="'+INK+'" stroke-width="3"/>'+tree(90,560,.8)+'<g fill="#f39a8e" stroke="'+INK+'" stroke-width="2">'+[[560,600],[600,612],[1210,604],[460,640]].map(function(p){return '<circle cx="'+p[0]+'" cy="'+p[1]+'" r="7"/>'}).join('')+'</g>')+
 R(0,.5,'drop',svg(woodsign(640,130,560,300))+'<div class="ab wood" style="left:680px;top:168px;width:480px;text-align:center"><div style="font-size:30px">เส้นทางสู่ทนาย · ตอนที่ 1</div><div style="font-size:60px;line-height:1.25;margin-top:8px">4 อาชีพกฎหมาย<br>ต่างกันยังไง?</div></div>')+
 '<div class="ab" style="left:24px;top:20px;font-size:20px;color:#5a4630">ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย</div>'
});
// ---------- S1 hook room ----------
SC.push({m:{x:300,y:272,s:250},tr:'cut',beats:[
 {t:'เรียนกฎหมายจบแล้ว เป็นได้แค่ทนายหรือเปล่า?',a:'scratch',br:'worry',cam:'c'},
 {t:'ไม่ใช่ครับ!',a:'cheer',br:'happy',e:'happy',act:'hop',d:2.4},
 {t:'มี 4 อาชีพที่คนชอบสับสน',a:'point',br:'happy'},
 {t:'ดูจบแล้ว จะรู้ว่าตัวเองอยากไปทางไหน',a:'thumb',e:'happy'}],html:
 svg(room('r1','#ffe9d6','#ffd9c2','#e9b98a','#d9a070',540)+shelf(60,250,250)+lamp(560,110)+pool('r1',420,630,300)+plant(1200,560,.9)+['law','jud','pro','off'].map(function(k,i){return frameArt(700+i*140,110,k)}).join('')+vig('r1'))+
 ['law','jud','pro','off'].map(function(k,i){return R(2,.3+i*.35,'write','<span class="tag">'+NAME[k]+'</span>','left:'+(690+i*140)+'px;top:262px;width:130px;text-align:center')}).join('')+
 R(0,.3,'pop','<svg width="90" height="90" viewBox="-45 -45 90 90">'+qmark(0,0,1.1,'#ffd84d')+'</svg>','left:470px;top:200px',1)
});
// ---------- S2 crossroads ----------
SC.push({m:{x:170,y:300,s:240,cos:'grad'},tr:'iris',beats:[
 {t:'ทั้ง 4 อาชีพ เริ่มเหมือนกัน คือเรียนจบนิติศาสตร์',a:'cheer',e:'happy',br:'happy',act:'hop'},
 {t:'แต่หลังจากนั้น แยกทางกันเลย!',a:'point',br:'firm'}],html:
 svg('<defs>'+lg('k2','#d6ecff','#fff6e6')+lg('g2','#b5e2a4','#94d090')+'</defs><rect width="1280" height="720" fill="url(#k2)"/>'+cloud(300,90,.9)+cloud(1000,140,.7)+'<path d="M0 520q300-60 640-10t640 0V720H0z" fill="url(#g2)" stroke="'+INK+'" stroke-width="3"/>'+tree(1200,560,.9,'#5fb17a')+tree(560,540,.6)+
 '<rect x="882" y="110" width="22" height="460" rx="6" fill="#8a5a32" stroke="'+INK+'" stroke-width="4"/>'+sh(893,572,40)+'<circle cx="893" cy="104" r="14" fill="#f2c14e" stroke="'+INK+'" stroke-width="4"/>')+
 ['law','jud','pro','off'].map(function(k,i){var L=i%2===1;return R(1,.4+i*.4,'swing'+(L?'L':''),'<div class="arrow'+(L?' l':'')+'" style="background:'+COL[k]+'">'+icon(k,38)+'<span>'+NAME[k]+'</span></div>','left:'+(L?620:893)+'px;top:'+(140+i*92)+'px;transform-origin:'+(L?'100%':'0')+' 50%')}).join('')
});
// ---------- plate helper ----------
function plate(k,tag){return {plate:1,tr:'iris',beats:[{t:'',d:1.9}],html:
 svg('<rect width="1280" height="720" fill="'+COL[k]+'"/><g opacity=".25" fill="#fff">'+[...Array(16)].map(function(_,i){var a=i*Math.PI/8,b=a+Math.PI/16;return '<path d="M640 330L'+(640+1400*Math.cos(a))+' '+(330+1400*Math.sin(a))+'L'+(640+1400*Math.cos(b))+' '+(330+1400*Math.sin(b))+'z"/>'}).join('')+'</g>')+
 R(0,.1,'drop','<div class="plate"><span class="med" style="background:#fffaf0">'+icon(k,120)+'</span><b>'+NAME[k]+'</b><em>'+tag+'</em></div>','left:0;top:0;width:1280px')}}
SC.push(plate('law','อยู่ข้างลูกความ'));
// ---------- S3 lawyer ----------
SC.push({m:{x:150,y:252,s:250,cos:'law'},tr:'cut',beats:[
 {t:'ทนายความ ทำงานแทนลูกความ',a:'open',br:'happy'},
 {t:'ให้คำปรึกษา ร่างสัญญา ร่างคำฟ้อง และว่าความในศาล',a:'point',br:'happy'},
 {t:'จะว่าความในศาลได้ ต้องมีใบอนุญาตจากสภาทนายความ',a:'up',br:'firm'},
 {t:'ที่คนเรียกกันว่า “ตั๋วทนาย”',a:'thumb',e:'happy',br:'happy'}],html:
 svg(room('r3','#f3e4cf','#e9d3b4','#b9875a','#a0714a',520)+'<rect x="0" y="300" width="1280" height="220" fill="#c98a52" opacity=".5"/>'+[0,1,2,3,4,5,6,7].map(function(i){return '<rect x="'+(20+i*160)+'" y="320" width="130" height="180" rx="10" fill="none" stroke="#3a2a12" stroke-opacity=".22" stroke-width="4"/>'}).join('')+'<rect x="0" y="296" width="1280" height="14" fill="#a86a3a" stroke="#3a2a12" stroke-width="4"/>'+scales(640,190,.45)+pool('r3',360,600,300)+easel(800,110,400,340)+vig('r3'))+
 svg(person(500,560,.9,'#9cc7ff','#f7d2b0','#5a3a22',true,false,'worry'))+
 '<div class="ab page1" style="left:820px;top:130px;width:360px">'+[0,1,2,3].map(function(i){return R(1,.4+i*.65,'write','<span class="mk"><u>'+(i+1)+'</u>'+['ให้คำปรึกษา','ร่างสัญญา','ร่างคำฟ้อง','ว่าความในศาล'][i]+'</span>','position:relative;margin:10px 0 14px')}).join('')+'</div>'+
 R(2,.2,'flip','<div class="lic"><div class="lic-h">'+icon('law',54)+'<b>ใบอนุญาต<br>ว่าความ</b></div><div style="font-size:24px;margin-top:10px">ออกโดย สภาทนายความ</div><div style="font-size:22px;margin-top:6px;color:#7a5a32">(ต้องจบนิติศาสตร์ + ผ่านการสอบ)</div></div>','left:800px;top:110px;width:400px;height:340px;transform-origin:50% 0')+
 R(3,.3,'stamp','<span class="stamp">ตั๋วทนาย</span>','left:960px;top:330px')
});
// ---------- S4 two paths ----------
SC.push({m:{x:555,y:420,s:170},tr:'iris',beats:[
 {t:'ตั๋วทนาย มี 2 ทางหลัก',a:'open',br:'happy'},
 {t:'ทางแรก “ตั๋วรุ่น” สอบภาคทฤษฎีก่อน',a:'point',f:1,to:[330,360]},
 {t:'ผ่านแล้ว ฝึกงานในสำนักงานทนาย 6 เดือน แล้วสอบภาคปฏิบัติ',a:'up',f:1},
 {t:'ทางที่สอง “ตั๋วปี” ฝึกงานในสำนักงานทนายความครบ 1 ปี แล้วค่อยสอบ',a:'point',f:0,to:[780,360]},
 {t:'รายละเอียดแต่ละทาง เดี๋ยวมีตอนแยกครับ',a:'thumb',e:'happy',to:[555,420]}],html:
 svg('<defs>'+lg('k4','#bfe3ff','#fff1dc')+lg('g4','#a8dd9a','#7fc98a')+'</defs><rect width="1280" height="720" fill="url(#k4)"/>'+cloud(560,70,.8)+'<circle cx="640" cy="330" r="110" fill="#fff3c4" opacity=".8"/>'+
 '<path d="M0 400q200-70 420-20t460-10t400 30V720H0z" fill="#cdeec0" stroke="'+INK+'" stroke-width="3"/><path d="M0 460q300-50 640 0t640-20V720H0z" fill="url(#g4)"/>'+
 '<path d="M560 720L620 520Q640 470 600 450L330 360h-60l300 100q30 15 20 60L470 720z" fill="#f3e2c3" stroke="#3a2a12" stroke-width="4" stroke-linejoin="round"/><path d="M720 720L660 520Q640 470 680 450L950 360h60L710 460q-30 15-20 60L810 720z" fill="#f3e2c3" stroke="#3a2a12" stroke-width="4" stroke-linejoin="round"/>'+
 '<rect x="632" y="300" width="16" height="190" fill="#8a5a32" stroke="'+INK+'" stroke-width="4"/>'+sh(640,492,30))+
 '<div class="ab arrow l sm" style="left:470px;top:300px;background:#7fa2ff"><span>ตั๋วรุ่น</span></div><div class="ab arrow sm" style="left:640px;top:350px;background:#5fcaa8"><span>ตั๋วปี</span></div>'+
 [['สอบภาคทฤษฎี',1,0],['ฝึกงาน 6 เดือน',2,0],['สอบภาคปฏิบัติ',2,.7]].map(function(c,i){return R(c[1],.3+c[2],'drop','<div class="board"><u>'+(i+1)+'</u>'+c[0]+'</div>','left:'+(40+i*20)+'px;top:'+(120+i*96)+'px')}).join('')+
 [['ฝึกงานครบ 1 ปี',0],['แล้วค่อยสอบ',.8]].map(function(c,i){return R(3,.6+c[1],'drop','<div class="board g"><u>'+(i+1)+'</u>'+c[0]+'</div>','left:'+(930-i*20)+'px;top:'+(120+i*96)+'px')}).join('')
});
SC.push(plate('jud','เป็นกลาง ตัดสินคดี'));
// ---------- S5 judge ----------
SC.push({m:{x:225,y:216,s:210,cos:'jud'},tr:'iris',beats:[
 {t:'ผู้พิพากษา ไม่อยู่ข้างใคร',a:'cross',br:'firm'},
 {t:'ฟังทั้งสองฝ่าย แล้วตัดสินตามกฎหมาย',a:'open',br:'happy'},
 {t:'เส้นทางนี้ยาวที่สุด ต้องผ่าน 3 ด่าน',a:'point',br:'firm'},
 {t:'สนามสอบแยกตามวุฒิ แต่ละสนามมีเงื่อนไขอายุและประสบการณ์ต่างกัน',a:'up',br:'happy'}],html:
 svg('<defs>'+lg('w5','#e8e0ff','#d7cdf5')+lg('f5','#b98a64','#9a6e4c')+lg('cu','#9b7ad8','#7a5ab8')+'</defs><rect width="1280" height="720" fill="url(#w5)"/>'+
 '<path d="M130 0h400v40q-60 60-60 300h-280q0-240-60-300z" fill="url(#cu)" stroke="#3a2a12" stroke-width="4"/><circle cx="330" cy="150" r="80" fill="#fff" stroke="#3a2a12" stroke-width="4"/>'+scales(330,160,.42)+
 '<rect y="560" width="1280" height="160" fill="url(#f5)"/><rect y="560" width="1280" height="8" fill="#fff" opacity=".3"/>'+chalkboard(730,110,500,330))+
 '<div class="ab" style="left:760px;top:140px;width:450px">'+[['จบ ป.ตรี นิติศาสตร์','#ffe9a8'],['สอบเนติบัณฑิตให้ผ่าน','#bff0dc'],['สอบคัดเลือก<br>ผู้ช่วยผู้พิพากษา','#e3d4ff']].map(function(c,i){return R(2,.4+i*.8,'write','<span class="ck" style="color:'+c[1]+'"><u>'+(i+1)+'</u>'+c[0]+'</span>','position:relative;margin:8px 0 18px')}).join('')+'</div>'+
 R(0,0,'gavel',svg(gavel(0,0,.55,0)).replace('class="bg" viewBox="0 0 1280 720"','width="120" height="120" viewBox="-60 -50 120 120" style="overflow:visible"'),'left:470px;top:330px;transform-origin:60px 110px')+
 R(0,.55,'pop','<svg width="120" height="60" viewBox="0 0 120 60"><path d="M10 50l20-14M60 40V14M110 50l-20-14" stroke="#3a2a12" stroke-width="5" stroke-linecap="round"/></svg>','left:440px;top:356px')+
 svg('<rect x="60" y="420" width="560" height="34" rx="8" fill="#8a5a32" stroke="#3a2a12" stroke-width="4"/><rect x="80" y="454" width="520" height="140" fill="#a8744a" stroke="#3a2a12" stroke-width="4"/><rect x="250" y="484" width="180" height="70" rx="8" fill="#f2c14e" stroke="#3a2a12" stroke-width="4"/>'+person(110,700,.6,'#f39a8e','#f2c9a4','#3a2a12',false,false)+person(570,700,.6,'#7fa2ff','#e8b890','#7a4a2a',true,true))
});
SC.push(plate('pro','ทนายของแผ่นดิน'));
// ---------- S6 prosecutor ----------
SC.push({m:{x:830,y:300,s:230},tr:'iris',beats:[
 {t:'อัยการ ฟ้องคดีอาญาแทนรัฐ',a:'open',p:'clip',br:'firm'},
 {t:'คนชอบเรียกว่า “ทนายของแผ่นดิน”',a:'thumb',e:'happy',br:'happy',act:'hop'},
 {t:'เส้นทางคล้ายผู้พิพากษา ต้องได้เนติบัณฑิตก่อน',a:'point',f:1,br:'happy'},
 {t:'แล้วสอบคัดเลือกอัยการผู้ช่วย',a:'up',f:1,br:'firm'}],html:
 svg('<defs>'+lg('k6','#ffd2b8','#ffeedd')+lg('g6','#bfe2b0','#98d08e')+'</defs><rect width="1280" height="720" fill="url(#k6)"/>'+cloud(120,80,.7)+
 '<path d="M660 160L960 70L1260 160z" fill="#fffaf0" stroke="#3a2a12" stroke-width="5" stroke-linejoin="round"/><circle cx="960" cy="128" r="22" fill="#f2c14e" stroke="#3a2a12" stroke-width="4"/><rect x="660" y="160" width="600" height="24" fill="#fffaf0" stroke="#3a2a12" stroke-width="4"/>'+cols(700,200,500,6,92,52)+'<rect x="660" y="500" width="600" height="24" fill="#fffaf0" stroke="#3a2a12" stroke-width="4"/><path d="M620 524h680v22H620zM590 546h720v22H590z" fill="#efe4cf" stroke="#3a2a12" stroke-width="4"/><path d="M0 568h1280v152H0z" fill="url(#g6)"/>'+
 corkboard(70,120,500,330)+'<rect x="300" y="462" width="20" height="106" fill="#8a5a32" stroke="'+INK+'" stroke-width="4"/>'+sh(310,570,30))+
 [['จบ ป.ตรี<br>นิติศาสตร์','#fffaf0',2,.3,-3],['สอบ<br>เนติบัณฑิต','#fff3c4',2,1.0,2],['สอบคัดเลือก<br>อัยการผู้ช่วย','#ffe1dc',3,.4,-2]].map(function(c,i){return R(c[2],c[3],'pin',note(0,0,150,150,c[1],'<u>'+(i+1)+'</u>'+c[0],c[4]),'left:'+(95+i*162)+'px;top:'+(170+(i%2)*40)+'px')}).join('')
});
SC.push(plate('off','ฝ่ายกฎหมายในองค์กร'));
// ---------- S7 legal officer ----------
SC.push({m:{x:820,y:236,s:200},tr:'iris',beats:[
 {t:'นิติกร ทำงานกฎหมายในหน่วยงานรัฐหรือบริษัท',a:'open',br:'happy'},
 {t:'ตรวจสัญญา ร่างระเบียบ ดูเรื่องร้องเรียน',a:'point',f:1,br:'happy'},
 {t:'ส่วนใหญ่ ไม่ต้องว่าความในศาล',a:'palm',br:'happy',e:'happy'},
 {t:'ถ้าเป็นนิติกรของรัฐ ต้องสอบตามที่หน่วยงานประกาศรับ',a:'up',br:'firm'}],html:
 svg(room('r7','#dff3ec','#c8eadf','#c9b49a','#b39c80',540)+plant(1210,560,.8,'#7fa2ff')+pool('r7',900,600,300)+'<rect x="60" y="120" width="560" height="10" rx="5" fill="#fff" opacity=".5"/>')+
 [['ตรวจ<br>สัญญา','#fff0a0',1,.4,-4],['ร่าง<br>ระเบียบ','#ffc8d6',1,1.0,3],['ดูเรื่อง<br>ร้องเรียน','#c8e4ff',1,1.6,-2],['ไม่ค่อย<br>ขึ้นศาล','#c8f0d8',2,.4,4]].map(function(c,i){return R(c[2],c[3],'pin',note(0,0,140,130,c[1],c[0],c[4]),'left:'+(70+i*150)+'px;top:'+(150+(i%2)*30)+'px')}).join('')+
 R(3,.4,'pin','<div class="post"><b>ประกาศรับสมัคร</b><div>ตำแหน่ง นิติกร</div><small>สอบตามที่หน่วยงานกำหนด</small></div>','left:200px;top:340px;rotate:-2deg')+
 svg('<rect x="680" y="440" width="560" height="30" rx="8" fill="#e8a46a" stroke="#3a2a12" stroke-width="4"/><rect x="700" y="470" width="520" height="250" fill="#f2c08a" stroke="#3a2a12" stroke-width="4"/><path d="M1030 440l20-110h150l-20 110z" fill="#5a5f6a" stroke="#3a2a12" stroke-width="4" stroke-linejoin="round"/><path d="M1045 425l16-84h120l-16 84z" fill="#dff1ff"/>'+stack(720,426,5)+'<g transform="translate(990 426)"><rect x="-18" y="-30" width="36" height="30" rx="6" fill="#fff" stroke="#3a2a12" stroke-width="3.5"/><path d="M18-22q12 0 10 10t-10 6" stroke="#3a2a12" stroke-width="3.5" fill="none"/></g>')
});
// ---------- S8 recap chalkboard ----------
var TB=[['อยู่ข้าง<br>ลูกความ','ตัดสินคดี<br>อย่างเป็นกลาง','ฟ้องคดี<br>แทนรัฐ','ดูแลกฎหมาย<br>ให้องค์กร'],['ตั๋วทนาย','เนติบัณฑิต +<br>สอบผู้ช่วยฯ','เนติบัณฑิต +<br>สอบอัยการผู้ช่วย','สอบตามที่<br>หน่วยงานรับ']];
var CK=['#cfe0ff','#e6d8ff','#ffd6cf','#c8f3e2'];
SC.push({m:{x:1020,y:300,s:230},tr:'cut',beats:[
 {t:'สรุปง่าย ๆ ครับ',a:'open',br:'happy',d:2.6},
 {t:'ทนาย อยู่ข้างลูกความ',a:'point',f:1},
 {t:'ผู้พิพากษา ตัดสินคดี',a:'point',f:1},
 {t:'อัยการ ฟ้องคดีแทนรัฐ',a:'point',f:1},
 {t:'นิติกร ดูแลกฎหมายให้องค์กร',a:'thumb',e:'happy',br:'happy',f:0}],html:
 svg(room('r8','#fff0dc','#ffe4c8','#d9b08a','#c89a70',560)+chalkboard(50,50,940,470)+'<g stroke="#f6f2e6" stroke-opacity=".55" stroke-width="3" stroke-linecap="round"><path d="M80 150h880M80 330h880M230 70v430M412 70v430M594 70v430M776 70v430"/></g>')+
 '<div class="ab ck" style="left:80px;top:205px;width:150px;text-align:center;font-size:26px">บทบาท</div><div class="ab ck" style="left:80px;top:385px;width:150px;text-align:center;font-size:26px">ด่านหลัก</div>'+
 ['law','jud','pro','off'].map(function(k,i){var x=232+i*182;return R(i+1,0,'write','<span class="ck" style="color:'+CK[i]+';font-size:30px">'+NAME[k]+'</span>','left:'+x+'px;top:88px;width:180px;text-align:center')+R(i+1,.5,'write','<span class="ck" style="font-size:25px">'+TB[0][i]+'</span>','left:'+x+'px;top:186px;width:180px;text-align:center')+R(i+1,1.1,'write','<span class="ck" style="font-size:25px">'+TB[1][i]+'</span>','left:'+x+'px;top:366px;width:180px;text-align:center')}).join('')
});
// ---------- S9 outro ----------
SC.push({m:{x:130,y:262,s:270},tr:'iris',beats:[
 {t:'ตอนหน้า ไปดูกันว่าเรียนนิติศาสตร์ 4 ปี เรียนอะไรบ้าง',a:'point',br:'happy'},
 {t:'ระหว่างนี้ ลองอ่านกฎหมายจริงฟรีที่คลังกฎหมายของ Vellum ลิงก์อยู่ใต้คลิปครับ',a:'open',br:'happy'},
 {t:'แล้วเจอกันตอนหน้านะครับ บ๊ายบาย!',a:'wave',act:'wave',e:'happy',br:'happy',d:3.2}],html:
 svg('<defs>'+lg('k9','#ffd9c2','#fff1dc')+lg('g9','#a8dd9a','#86cc86')+'</defs><rect width="1280" height="720" fill="url(#k9)"/><circle cx="1000" cy="200" r="80" fill="#fff3c4" stroke="'+INK+'" stroke-width="4"/>'+cloud(300,100,.8)+'<path d="M0 560q320-40 640 0t640-10V720H0z" fill="url(#g9)" stroke="'+INK+'" stroke-width="3"/>'+woodsign(520,110,680,330))+
 R(0,.3,'write','<div class="wood" style="font-size:28px">ตอนหน้า · ตอนที่ 2</div><div class="wood" style="font-size:50px;line-height:1.3">เรียนนิติศาสตร์ 4 ปี<br>เรียนอะไรบ้าง?</div>','left:580px;top:150px;width:560px;text-align:center')+
 R(1,.4,'pop','<div class="libtag">'+icon('book',44)+'<span>Vellum คลังกฎหมาย<br><small>vellumcheck.com/library</small></span></div>','left:640px;top:350px')
});
// ---------- end card ----------
SC.push({plate:1,tr:'none',beats:[{t:'',d:2.6}],html:'<div class="ab end">'+'<div style="font-size:54px">Vellum คลิป</div><div style="font-size:24px;margin-top:18px;opacity:.85">ข้อมูลทั่วไปเพื่อการศึกษา ไม่ใช่คำปรึกษากฎหมาย<br>ขั้นตอนและคุณสมบัติ ให้ตรวจกับประกาศล่าสุดของสภาทนายความ<br>สำนักงานศาลยุติธรรม และสำนักงานอัยการสูงสุด</div></div>'});

// ---------- build ----------
var T=0,SFX=[];
SC.forEach(function(s,i){s.start=T;s.bs=[];s.beats.forEach(function(b){var n=plain(b.t).length;b.d=b.d||Math.min(8.5,Math.max(2.8,n/11+1.4));s.bs.push(T-s.start);T+=b.d});s.end=T});
var TOTAL=T;
var ink=document.getElementById('ink');
SC.forEach(function(s,i){var el=document.createElement('section');el.className='sc';el.style.zIndex=i+1;
 var h='<div class="cam">'+s.html;
 if(s.m)h+='<div class="m" style="left:'+s.m.x+'px;top:'+s.m.y+'px"><div class="mi"></div></div>';
 h+='</div>';el.innerHTML=h;ink.appendChild(el);s.el=el;s.cam=el.querySelector('.cam');s.rv=[].slice.call(el.querySelectorAll('.rv'));
 if(s.m){s.mEl=el.querySelector('.m');s.mi=el.querySelector('.mi');s.mk='';s.seed=i*1.37;
  // put mascot before foreground svgs that come after it in html? (mascot is appended last -> move behind elements flagged .fg)
  var fgs=[].slice.call(s.cam.children).filter(function(c){return c!==s.mEl});
 }
 s.beats.forEach(function(b,j){var at=s.start+s.bs[j];if(b.act==='hop')SFX.push([at+.05,'boing']);});
 s.rv.forEach(function(e){var b=+e.dataset.b,d=+e.dataset.d,k=e.className.match(/k-(\w+)/)[1];var at=s.start+s.bs[b]+d;SFX.push([at,{write:'chalk',pin:'pin',drop:'drop',stamp:'thump',gavel:'knock',flip:'flip',pop:'pop',swing:'swish',swingL:'swish'}[k]||'pop'])});
 if(s.plate&&i<SC.length-1)SFX.push([s.start+.1,'ding']);
 if(s.tr==='iris')SFX.push([s.end-.42,'iris']);
});
// mascot must sit behind foreground svgs: move .m right after the first child (background)
SC.forEach(function(s){if(!s.mEl)return;var cam=s.cam;var kids=[].slice.call(cam.children);var bgEl=kids[0];// keep order: bg, mascot, rest — except items listed before that are props in-world on the wall (rv): they stay above bg anyway
 // place mascot after all non-foreground; foreground = svg elements after index 0 that are plain svg (benches/desks/persons)
 var fg=kids.filter(function(c,ix){return ix>0&&c.tagName==='svg'});if(fg.length)cam.insertBefore(s.mEl,fg[0]);});
function K(x){return x<0?0:x>1?1:x}
function back(x){var c=1.7;x=K(x);return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}
function bounce(x){x=K(x);var n=7.5625,d=2.75;if(x<1/d)return n*x*x;if(x<2/d)return n*(x-=1.5/d)*x+.75;if(x<2.5/d)return n*(x-=2.25/d)*x+.9375;return n*(x-=2.625/d)*x+.984375}
function ease(x){x=K(x);return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2}
var SUB=document.getElementById('sub');
function seek(t0){
 var t=Math.floor(t0*12+1e-6)/12;var subTxt='';
 SC.forEach(function(s,i){
  var vis=t0>=s.start&&t0<s.end;
  if(!vis){s.el.style.visibility='hidden';return}
  s.el.style.visibility='visible';var lt=t-s.start,lt0=t0-s.start,D=s.end-s.start;
  // iris
  var prev=SC[i-1],cp='none';
  var ix=s.m?s.m.x+s.m.s/2:640,iy=s.m?s.m.y+s.m.s*.5:360;
  if(prev&&prev.tr==='iris'&&lt0<.42){cp='circle('+(1500*ease(lt0/.42))+'px at '+ix+'px '+iy+'px)'}
  if(s.tr==='iris'&&D-lt0<.42){var mx=s.curX!=null?s.curX:ix,my=s.curY!=null?s.curY:iy;cp='circle('+(1500*ease((D-lt0)/.42))+'px at '+mx+'px '+my+'px)'}
  s.el.style.clipPath=cp;
  var bi=0;for(var j=0;j<s.bs.length;j++)if(lt>=s.bs[j]-1e-6)bi=j;var B=s.beats[bi],bl=lt-s.bs[bi];
  if(B.t)subTxt=B.t;
  s.rv.forEach(function(e){var b=+e.dataset.b,d=+e.dataset.d,k=e.className.match(/k-(\w+)/)[1];var p=(lt-s.bs[b]-d);var on=b<=bi&&p>=0&&!(e.dataset.u&&bi>=+e.dataset.u);
   if(!on){e.style.opacity=0;return}e.style.opacity=1;var tr='',q;
   if(k==='pop'){q=p/.35;tr='scale('+(back(q))+')';e.style.opacity=K(q*3)}
   else if(k==='write'){q=K(p/.7);e.style.clipPath='inset(-20px '+(100-100*q)+'% -20px -10px)'}
   else if(k==='drop'){q=p/.6;tr='translateY('+(-260*(1-bounce(q)))+'px)'}
   else if(k==='swing'||k==='swingL'){q=p/.55;tr='rotate('+((k==='swing'?-1:1)*85*(1-back(q)))+'deg)'}
   else if(k==='flip'){q=p/.4;tr='scaleY('+K(back(q))+')'}
   else if(k==='pin'){q=p/.35;tr='translateY('+(-40*(1-back(q)))+'px) scale('+(1+.2*(1-K(q)))+')';e.style.opacity=K(q*3)}
   else if(k==='stamp'){q=p/.25;tr='rotate(-12deg) scale('+(q<1?2.4-1.4*q:1)+')';e.style.opacity=K(q*2)}
   else if(k==='gavel'){var a=p<.35?-55*(p/.35):p<.55?-55+55*((p-.35)/.2)*1:0;tr='rotate('+(p<.55?(p<.35?-55*ease(p/.35):-55*(1-ease((p-.35)/.2))):0)+'deg)'}
   e.style.transform=tr});
  if(s.m){
   // pose
   var key=(B.a||'wave')+'|'+(B.p||'none')+'|'+(s.m.cos||'');
   var wav=B.act==='wave'&&bl<2.0&&Math.floor(bl*5)%2===1;if(wav)key='up|'+(B.p||'none')+'|'+(s.m.cos||'');
   if(key!==s.mk){var kk=key.split('|');s.mi.innerHTML=mbody(kk[0],kk[1],kk[2],s.m.s);s.mk=key;s.vf=s.mi.querySelector('.vf')}
   var blink=((t+s.seed)%3.3)<.12;
   var eye=blink?'closed':(B.e||'open');
   var mo=mouthAt(B.t,bl);
   s.vf.innerHTML=face(eye,mo,B.br||'none');
   // position (walking)
   var x=s.m.x,y=s.m.y;for(var j2=0;j2<=bi;j2++){var bb=s.beats[j2];if(bb.to){var px=x,py=y;var q=j2<bi?1:K((lt-s.bs[j2])/.9);x=px+(bb.to[0]-px)*ease(q);y=py+(bb.to[1]-py)*ease(q);var walking=j2===bi&&q>0&&q<1}}
   var dy=0,sc=1,rot=0;
   if(walking)dy=-Math.abs(Math.sin(lt*Math.PI*4))*16;
   var enter=s.m.enter&&lt<.5?back(lt/.45):1;
   if(B.act==='hop'&&bl<.6)dy-=Math.sin(K(bl/.5)*Math.PI)*60;
   if(bl<.25&&bi>0)sc=1+.04*Math.sin(bl/.25*Math.PI);
   s.mEl.style.left=x+'px';s.mEl.style.top=y+'px';
   s.mEl.style.transform='translateY('+dy+'px) scale('+(sc*enter)+')';
   s.mi.style.transform=B.f?'scaleX(-1)':'none';
   s.curX=x+s.m.s/2;s.curY=y+s.m.s*.5;
   // camera
   if(B.cam==='c'){var hx=x+s.m.s/2,hy=y+s.m.s*.55;s.cam.style.transformOrigin=hx+'px '+hy+'px';s.cam.style.transform='scale(1.55)'}else s.cam.style.transform='none';
  }
 });
 SUB.innerHTML=subTxt?'<span>'+subTxt+'</span>':'';
}
window.CLIP={total:TOTAL,scenes:SC.map(function(s){return{start:s.start,end:s.end,beats:s.bs.map(function(b){return s.start+b})}}),sfx:SFX.sort(function(a,b){return a[0]-b[0]})};
seek(0);
