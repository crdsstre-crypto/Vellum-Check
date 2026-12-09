// ===== human characters (drawn in code, cinematic proportions) =====
// local coords: feet at (0,0), head centre (0,-700). o.s = scale used to keep outline 3px.
var HC={ink:'#2a1d14'};
function human(o){
 var s=o.s||1,sw=((o.lw||3)/s).toFixed(2),I=HC.ink,sk=o.skin||'#f2c9a4',skS=o.skinS||'#d8a07a',hc=o.hairC||'#2b1d14',out=o.outfit||'student',ex=o.expr||'neutral';
 var A='stroke="'+I+'" stroke-width="'+sw+'" stroke-linejoin="round" stroke-linecap="round"';
 var top={student:'#f7f5ef',suit:o.jacket||'#2f3a56',robe:'#1f1d24',judge:'#2a1f30',office:o.top||'#cfe3f2',casual:o.top||'#8fb7a0'}[out];
 var g='<ellipse cx="0" cy="-4" rx="130" ry="18" fill="#000" opacity=".22"/>';
 // legs
 if(out==='student'||out==='office'&&o.skirt){g+='<path d="M-58 -230h34v190h-34zM24 -230h34v190h-34z" fill="'+sk+'" '+A+'/><path d="M-58 -96h34v56h-34zM24 -96h34v56h-34z" fill="#fff" '+A+'/>';}
 else g+='<path d="M-78 -345L-70 -24H-14L-6 -300H6L14 -24H70L78 -345Z" fill="'+(o.pants||'#2d3448')+'" '+A+'/>';
 g+='<ellipse cx="-44" cy="-16" rx="40" ry="16" fill="#1d1a1a" '+A+'/><ellipse cx="44" cy="-16" rx="40" ry="16" fill="#1d1a1a" '+A+'/>';
 if(out==='student')g+='<path d="M-94 -352L-124 -206H124L94 -352Z" fill="#2f3f66" '+A+'/><path d="M-50 -350l-14 140M0 -350v142M50 -350l14 140" stroke="#000" stroke-opacity=".18" stroke-width="'+(4/s*1.4)+'"/>';
 // neck
 g+='<path d="M-24 -630h48v52h-48z" fill="'+skS+'" '+A+'/><path d="M-22 -628h44v14q-22 12-44 0z" fill="#000" opacity=".12"/>';
 // torso
 var torso='M-108 -585Q-124 -470 -98 -330L98 -330Q124 -470 108 -585Q60 -608 0 -608Q-60 -608 -108 -585Z';
 if(out==='robe'||out==='judge'){
  g+='<path d="M-114 -588Q-156 -300 -146 -150L146 -150Q156 -300 114 -588Q60 -608 0 -608Q-60 -608 -114 -588Z" fill="'+top+'" '+A+'/>';
  if(out==='robe')g+='<path d="M-40 -602L-30 -150H30L40 -602Z" fill="#2f3a56" '+A+'/><path d="M-26 -604L0 -520L26 -604Z" fill="#fff" '+A+'/><path d="M-11 -596h9v46h-9zM2 -596h9v46h-9z" fill="#fff" '+A+'/>';
  else g+='<path d="M-40 -602L-30 -150M40 -602L30 -150" stroke="#d9b45a" stroke-width="'+(10/s>6?6:10/s*2)+'"/><path d="M-30 -604Q0 -560 30 -604" fill="#f7f5ef" '+A+'/>';
 }else{
  g+='<path d="'+torso+'" fill="'+top+'" '+A+'/>';
  if(out==='student')g+='<path d="M-34 -606L0 -556L34 -606" fill="#fff" '+A+'/><path d="M-9 -572h18l6 52-15 16-15-16z" fill="#2f3f66" '+A+'/><path d="M-98 -352h196" stroke="#2f3f66" stroke-width="'+(16)+'"/>';
  if(out==='suit')g+='<path d="M-34 -606L0 -470L34 -606Z" fill="#fff" '+A+'/><path d="M-9 -592h18l6 92-15 20-15-20z" fill="'+(o.tie||'#a8443c')+'" '+A+'/><path d="M-34 -606L-52 -520L0 -470M34 -606L52 -520L0 -470" fill="none" '+A+'/>';
  if(out==='office')g+='<path d="M-30 -606Q0 -570 30 -606" fill="#fff" '+A+'/><path d="M-36 -604L0 -486L36 -604" fill="none" stroke="#c0453b" stroke-width="'+(8)+'"/><rect x="-20" y="-490" width="40" height="52" rx="5" fill="#fff" '+A+'/><rect x="-12" y="-480" width="24" height="16" rx="3" fill="#9fc3e0"/>';
  if(out==='casual')g+='<path d="M-30 -606Q0 -570 30 -606" fill="none" '+A+'/>';
 }
 // arms
 var P={down:[[100,-570],[122,-462],[128,-356]],talk:[[100,-570],[140,-452],[150,-548]],hold:[[100,-570],[124,-468],[46,-462]],point:[[100,-570],[176,-524],[250,-506]],open:[[100,-570],[150,-470],[186,-430]],chin:[[100,-570],[120,-470],[40,-640]]};
 var L=P[o.armL||(o.pose==='hold'?'hold':o.pose==='open'?'open':'down')],R=P[o.armR||o.pose||'down'];
 var sleeve=(out==='robe'||out==='judge')?top:out==='suit'?top:top;var W=out==='robe'||out==='judge'?58:44;
 function arm(p,m){var a=p.map(function(q){return [q[0]*m,q[1]]});var d='M'+a[0]+'Q'+a[1]+' '+a[2];return '<path d="'+d+'" fill="none" stroke="'+I+'" stroke-width="'+(W+2*(o.lw||3)/s)+'" stroke-linecap="round"/><path d="'+d+'" fill="none" stroke="'+sleeve+'" stroke-width="'+W+'" stroke-linecap="round"/><circle cx="'+a[2][0]+'" cy="'+a[2][1]+'" r="22" fill="'+sk+'" '+A+'/>'}
 var propS='';
 if(o.prop==='file')propS='<g transform="translate(0 -470) rotate(-6)"><path d="M-80 -54h60l10 12h90v96h-160z" fill="#e8c27a" '+A+'/><path d="M-70 -30h140" stroke="#b8924a" stroke-width="'+(6)+'"/></g>';
 if(o.prop==='phone')propS='<g transform="translate(0 -480) rotate(8)"><rect x="-30" y="-56" width="60" height="112" rx="12" fill="#1e2230" '+A+'/><rect x="-24" y="-48" width="48" height="94" rx="7" fill="#9fc3ff"/></g>';
 if(o.prop==='paper')propS='<g transform="translate(0 -480) rotate(-4)"><rect x="-70" y="-90" width="140" height="180" rx="4" fill="#fffdf6" '+A+'/><path d="M-50 -60h100M-50 -36h100M-50 -12h70M-50 12h100" stroke="#b9ad96" stroke-width="'+(6)+'"/></g>';
 g+=arm(L,-1)+propS+arm(R,1);
 // head
 var hx=0,hy=-700;
 if(o.hair==='bob')g+='<path d="M-104 -700Q-112 -836 0 -836Q112 -836 104 -700L102 -612Q70 -596 54 -628H-54Q-70 -596 -102 -612Z" fill="'+hc+'" '+A+'/>';
 if(o.hair==='pony')g+='<path d="M60 -790Q170 -760 150 -600Q140 -560 120 -580Q140 -680 70 -740Z" fill="'+hc+'" '+A+'/>';
 if(o.hair==='bun')g+='<circle cx="0" cy="-836" r="38" fill="'+hc+'" '+A+'/>';
 g+='<ellipse cx="-86" cy="-694" rx="14" ry="22" fill="'+sk+'" '+A+'/><ellipse cx="86" cy="-694" rx="14" ry="22" fill="'+sk+'" '+A+'/>';
 g+='<path d="M-88 -720Q-90 -630 -40 -606Q0 -592 40 -606Q90 -630 88 -720Q86 -810 0 -810Q-86 -810 -88 -720Z" fill="'+sk+'" '+A+'/>';
 g+='<path d="M40 -800Q96 -740 84 -670Q76 -622 40 -608Q72 -660 66 -720Q62 -780 40 -800Z" fill="'+skS+'" opacity=".45"/><path d="M-86 -736Q0 -790 86 -736L86 -722Q0 -770 -86 -722Z" fill="'+skS+'" opacity=".4"/>';
 // eyes
 var gx=o.gaze||0,bl=o.blink;
 [-34,34].forEach(function(x){
  if(bl)g+='<path d="M'+(x-17)+' -703q17 9 34 0" fill="none" stroke="'+I+'" stroke-width="'+(sw*1.8)+'" stroke-linecap="round"/>';
  else g+='<ellipse cx="'+x+'" cy="-704" rx="17" ry="14" fill="#fff" '+A+'/><circle cx="'+(x+gx*5)+'" cy="-702" r="10" fill="#3b2a1e"/><circle cx="'+(x+gx*5)+'" cy="-702" r="5" fill="#111"/><circle cx="'+(x+gx*5+3.5)+'" cy="-707" r="3.4" fill="#fff"/><path d="M'+(x-19)+' -709q19-15 38 0" fill="none" stroke="'+I+'" stroke-width="'+(sw*1.6)+'" stroke-linecap="round"/><path d="M'+(x-12)+' -693q12 5 24 0" fill="none" stroke="'+I+'" stroke-opacity=".35" stroke-width="'+sw+'"/>'+(o.lash?'<path d="M'+(x+(x>0?18:-18))+' -710l'+(x>0?9:-9)+' -7M'+(x+(x>0?14:-14))+' -716l'+(x>0?6:-6)+' -9" stroke="'+I+'" stroke-width="'+(sw*1.3)+'" stroke-linecap="round"/>':'');
 });
 var B={neutral:['M-52 -742q18-8 36 0','M16 -742q18-8 36 0'],happy:['M-52 -748q18-10 36 0','M16 -748q18-10 36 0'],worry:['M-52 -738L-16 -752','M16 -752L52 -738'],firm:['M-52 -752L-16 -740','M16 -740L52 -752'],surprise:['M-52 -756q18-12 36 0','M16 -756q18-12 36 0']}[ex]||[];
 g+='<path d="'+B.join('')+'" fill="none" stroke="'+(o.browC||hc)+'" stroke-width="'+(sw*2.4)+'" stroke-linecap="round"/>';
 if(o.glasses)g+='<rect x="-60" y="-724" width="52" height="40" rx="10" fill="#fff" fill-opacity=".12" '+A+'/><rect x="8" y="-724" width="52" height="40" rx="10" fill="#fff" fill-opacity=".12" '+A+'/><path d="M-8 -706h16" '+A+'/>';
 g+='<path d="M2 -690q-9 16 4 21" fill="none" stroke="'+I+'" stroke-opacity=".55" stroke-width="'+sw+'" stroke-linecap="round"/>';
 var m=o.mouth|0;
 if(m===0)g+='<path d="'+({happy:'M-18 -655q18 15 36 0',worry:'M-14 -645q14-8 28 0',surprise:'M-8 -650q8-6 16 0q-8 8-16 0',firm:'M-14 -650h28'}[ex]||'M-15 -651q15 5 30 0')+'" fill="'+(ex==='surprise'?'#8a2f2a':'none')+'" '+A+'/>';
 else if(m===1)g+='<path d="M-15 -656q15-2 30 0q-2 15-15 15t-15-15z" fill="#8a2f2a" '+A+'/>';
 else g+='<path d="M-19 -659q19-3 38 0q-2 26-19 26t-19-26z" fill="#8a2f2a" '+A+'/><path d="M-15 -657h30v6h-30z" fill="#fff"/><ellipse cx="0" cy="-640" rx="9" ry="5" fill="#e88a8a"/>';
 g+='<ellipse cx="-54" cy="-668" rx="15" ry="8" fill="#f29a8a" opacity=".35"/><ellipse cx="54" cy="-668" rx="15" ry="8" fill="#f29a8a" opacity=".35"/>';
 // front hair
 var F={bob:'M-92 -716Q-84 -834 0 -832Q84 -834 94 -712Q70 -770 34 -772Q22 -744 -8 -760Q-40 -738 -92 -716Z',short:'M-90 -728Q-88 -842 0 -838Q88 -842 90 -728Q62 -784 0 -790Q-62 -784 -90 -728Z',side:'M-90 -716Q-92 -842 10 -838Q94 -832 90 -736Q40 -800 -24 -772Q-62 -756 -90 -716Z',bun:'M-88 -726Q-82 -832 0 -830Q82 -832 88 -726Q50 -800 0 -800Q-50 -800 -88 -726Z',pony:'M-90 -716Q-90 -840 6 -838Q92 -834 90 -730Q30 -790 -30 -770Q-64 -756 -90 -716Z'}[o.hair];
 if(F)g+='<path d="'+F+'" fill="'+hc+'" '+A+'/><path d="M-50 -800q40-20 90-6" fill="none" stroke="#fff" stroke-opacity=".18" stroke-width="'+(10)+'" stroke-linecap="round"/>';
 return '<g transform="translate('+o.x+' '+o.y+') scale('+s+')">'+g+'</g>';
}
