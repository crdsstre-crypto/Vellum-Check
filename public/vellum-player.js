/* Vellum Player — หน้าต่างเล่นคลิปแนะนำวิธีใช้ (ใช้ร่วมกันหน้าเรียนรู้ + คลังกฎหมาย)
   VPlayer.open({ src, poster, title, desc, kicker, note, chapters: [[วินาที, 'ชื่อช่วง'], ...] })
   มือถือ: เต็มจอ วิดีโอเป็นพระเอก · คอม/โน้ตบุ๊ก: การ์ดกลางจอ วิดีโอซ้าย ข้อมูล + ช่วงในคลิปขวา */
(function () {
  'use strict';
  const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const mmss = t => { t = Math.max(0, Math.floor(t || 0)); return String(Math.floor(t / 60)).padStart(2, '0') + ':' + String(t % 60).padStart(2, '0'); };
  const I = {
    play: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/></svg>',
    pause: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>',
    vol: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    mute: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path d="m16 9.5 5 5m0-5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    full: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4.5 9V4.5H9M15 4.5h4.5V9M19.5 15v4.5H15M9 19.5H4.5V15" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    replay: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12a7 7 0 1 0 2.1-5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M5 4.5V9h4.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    x: '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6.5 6.5 11 11m0-11-11 11" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>',
  };
  let cur = null;

  function open(o) {
    if (cur) cur.close();
    const prev = document.activeElement;
    const ch = (o.chapters || []).filter(c => Array.isArray(c) && isFinite(c[0]));
    const bg = document.createElement('div'); bg.className = 'vp-bg';
    bg.innerHTML = `<div class="vp" role="dialog" aria-modal="true" aria-labelledby="vp-t">
      <div class="vp-top"><span class="vp-brand"><i aria-hidden="true">V</i>Vellum<em>${esc(o.kicker || 'คู่มือการใช้งาน')}</em></span><button type="button" class="vp-x" aria-label="ปิดคลิป">${I.x}</button></div>
      <div class="vp-sw"><div class="vp-stage">
        <video playsinline preload="metadata" poster="${esc(o.poster || '')}" src="${esc(o.src)}"></video>
        <button type="button" class="vp-big" aria-label="เล่นคลิป">${I.play}</button>
        <div class="vp-ctl">
          <div class="vp-bar"><span class="vp-buf"></span><span class="vp-fill"></span><input type="range" class="vp-seek" min="0" max="1000" value="0" step="1" aria-label="ตำแหน่งในคลิป"></div>
          <div class="vp-row">
            <button type="button" class="vp-b vp-pp" aria-label="เล่น">${I.play}</button>
            <span class="vp-time" aria-live="off"><b class="vp-now">00:00</b> / <span class="vp-dur">--:--</span></span>
            <span class="vp-sp"></span>
            <button type="button" class="vp-b vp-mute" aria-label="ปิดเสียง">${I.vol}</button>
            <button type="button" class="vp-b vp-fs" aria-label="เต็มจอ">${I.full}</button>
          </div>
        </div>
      </div></div>
      <div class="vp-info">
        <div class="vp-meta"><span class="vp-badge">▶ คลิป <b class="vp-len">${esc(o.length || '')}</b></span><span class="vp-kick">${esc(o.kicker || 'คู่มือการใช้งาน')}</span></div>
        <h2 id="vp-t">${esc(o.title || '')}</h2>
        ${o.desc ? `<p class="vp-desc">${esc(o.desc)}</p>` : ''}
        ${ch.length ? `<div class="vp-chs"><p class="vp-chh">ในคลิปนี้</p><ol>${ch.map((c, i) => `<li><button type="button" data-t="${+c[0]}" data-i="${i}"><span class="vp-cht">${mmss(c[0])}</span><span class="vp-chn">${esc(c[1])}</span></button></li>`).join('')}</ol></div>` : ''}
        ${o.note ? `<p class="vp-note">${esc(o.note)}</p>` : ''}
      </div>
    </div>`;
    document.body.appendChild(bg); document.body.classList.add('vp-on');
    const $ = s => bg.querySelector(s);
    const v = $('video'), stage = $('.vp-stage'), seek = $('.vp-seek'), fill = $('.vp-fill'), buf = $('.vp-buf'), pp = $('.vp-pp'), big = $('.vp-big'), mute = $('.vp-mute');
    const chBtns = [...bg.querySelectorAll('.vp-chs button')];
    let raf = 0, hideT = 0, dragging = false;
    const paint = () => {
      const d = v.duration || 0, t = v.currentTime || 0, p = d ? t / d : 0;
      fill.style.transform = `scaleX(${p})`; if (!dragging) seek.value = Math.round(p * 1000);
      seek.setAttribute('aria-valuetext', `${mmss(t)} จาก ${mmss(d)}`);
      $('.vp-now').textContent = mmss(t);
      try { if (v.buffered.length && d) buf.style.transform = `scaleX(${v.buffered.end(v.buffered.length - 1) / d})`; } catch {}
      let k = -1; ch.forEach((c, i) => { if (t + 0.05 >= c[0]) k = i; }); chBtns.forEach((b, i) => b.classList.toggle('on', i === k));
    };
    const loop = () => { paint(); raf = v.paused ? 0 : requestAnimationFrame(loop); };
    const sync = () => {
      const playing = !v.paused && !v.ended;
      bg.classList.toggle('playing', playing); bg.classList.toggle('ended', v.ended);
      pp.innerHTML = playing ? I.pause : I.play; pp.setAttribute('aria-label', playing ? 'หยุดชั่วคราว' : 'เล่น');
      big.innerHTML = v.ended ? I.replay : I.play; big.setAttribute('aria-label', v.ended ? 'เล่นอีกครั้ง' : 'เล่นคลิป');
      if (playing && !raf) raf = requestAnimationFrame(loop);
      paint(); wake();
    };
    const toggle = () => { if (v.paused || v.ended) { v.play().catch(() => {}); } else v.pause(); };
    const wake = () => { bg.classList.add('ui'); clearTimeout(hideT); if (!v.paused) hideT = setTimeout(() => bg.classList.remove('ui'), 2600); };
    v.addEventListener('play', sync); v.addEventListener('pause', sync); v.addEventListener('ended', sync);
    v.addEventListener('loadedmetadata', () => { $('.vp-dur').textContent = mmss(v.duration); if (!o.length) $('.vp-len').textContent = Math.round(v.duration) + ' วินาที'; paint(); });
    v.addEventListener('progress', paint); v.addEventListener('timeupdate', () => { if (!raf) paint(); });
    v.addEventListener('volumechange', () => { mute.innerHTML = v.muted ? I.mute : I.vol; mute.setAttribute('aria-label', v.muted ? 'เปิดเสียง' : 'ปิดเสียง'); });
    v.addEventListener('click', toggle); big.addEventListener('click', toggle); pp.addEventListener('click', toggle);
    mute.addEventListener('click', () => { v.muted = !v.muted; });
    seek.addEventListener('input', () => { dragging = true; const d = v.duration || 0; v.currentTime = seek.value / 1000 * d; fill.style.transform = `scaleX(${seek.value / 1000})`; $('.vp-now').textContent = mmss(v.currentTime); });
    seek.addEventListener('change', () => { dragging = false; paint(); });
    $('.vp-fs').addEventListener('click', () => {
      if (document.fullscreenElement) return document.exitFullscreen?.();
      if (stage.requestFullscreen) stage.requestFullscreen().catch(() => v.webkitEnterFullscreen?.());
      else v.webkitEnterFullscreen?.();
    });
    chBtns.forEach(b => b.addEventListener('click', () => { v.currentTime = +b.dataset.t; if (v.paused) v.play().catch(() => {}); paint(); }));
    stage.addEventListener('pointermove', wake); stage.addEventListener('touchstart', wake, { passive: true });
    const close = () => {
      try { v.pause(); } catch {} cancelAnimationFrame(raf); clearTimeout(hideT);
      if (document.fullscreenElement) document.exitFullscreen?.().catch(() => {});
      bg.remove(); document.body.classList.remove('vp-on'); removeEventListener('keydown', key, true); cur = null; prev?.focus?.();
    };
    const key = e => {
      if (e.key === 'Escape') { e.preventDefault(); close(); return; }
      if (e.target.closest?.('.vp-chs button, .vp-x, .vp-b')) { if (e.key !== 'Tab') return; }
      if (e.key === ' ' || e.key === 'k') { if (e.target === seek && e.key !== ' ') return; e.preventDefault(); toggle(); }
      else if ((e.key === 'ArrowRight' || e.key === 'ArrowLeft') && e.target !== seek) { e.preventDefault(); v.currentTime = Math.max(0, Math.min(v.duration || 0, v.currentTime + (e.key === 'ArrowRight' ? 5 : -5))); paint(); }
      else if (e.key === 'm') { v.muted = !v.muted; }
      else if (e.key === 'Tab') { // วนโฟกัสอยู่ในหน้าต่าง
        const f = [...bg.querySelectorAll('button, input')].filter(x => x.offsetParent !== null);
        if (!f.length) return; const i = f.indexOf(document.activeElement);
        if (e.shiftKey && (i <= 0)) { e.preventDefault(); f[f.length - 1].focus(); } else if (!e.shiftKey && i === f.length - 1) { e.preventDefault(); f[0].focus(); }
      }
    };
    $('.vp-x').addEventListener('click', close);
    bg.addEventListener('click', e => { if (e.target === bg) close(); });
    addEventListener('keydown', key, true);
    cur = { close };
    sync(); $('.vp-x').focus({ preventScroll: true });
    v.play().catch(() => { sync(); });   // เปิดจากการแตะของผู้ใช้ → เล่นพร้อมเสียงได้ · ถ้าเบราว์เซอร์ไม่ยอม ปุ่มเล่นใหญ่รออยู่
    return cur;
  }
  window.VPlayer = { open };
})();
