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
