/* แถบเมนูหลัก (คลังกฎหมาย · เรียนรู้ · ของฉัน) แบบแคปซูลเดียว — ตัวชี้สีส้มเลื่อนนุ่มเมื่อเปลี่ยนเมนู
   ใช้ทั้งหน้าเรียนรู้ (.gd-subnav) และคลังกฎหมาย (.lb-subnav) · ไม่แตะลิงก์/ระบบเดิม แค่จัดกลุ่ม ใส่ไอคอนชุดเดียว และเลื่อนตัวชี้ */
(() => {
  const nav = document.querySelector('.gd-subnav, .lb-subnav');
  if (!nav || nav.dataset.np) return; nav.dataset.np = '1';
  if (nav.classList.contains('np-tabs')) { // แบบแท็บ (เหมือนเมนูคอม) — เลื่อนแนบตัวที่เลือกให้อยู่ในจอ
    const go = () => nav.querySelector('a[aria-current="page"]')?.scrollIntoView({ block: 'nearest', inline: 'center' });
    setTimeout(go, 300); new MutationObserver(go).observe(nav, { subtree: true, attributes: true, attributeFilter: ['aria-current'] }); return; }
  const S = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"';
  const ICON = {
    lib: `<svg ${S}><path d="M3.5 9.5 12 4.5l8.5 5"/><path d="M5.5 10v7.5M9.8 10v7.5M14.2 10v7.5M18.5 10v7.5"/><path d="M3.5 19.5h17"/></svg>`,
    learn: `<svg ${S}><path d="M2.8 9.2 12 5l9.2 4.2L12 13.4z"/><path d="M6.5 11v4.2c1.6 1.4 3.5 2.1 5.5 2.1s3.9-.7 5.5-2.1V11"/><path d="M21.2 9.2v5"/></svg>`,
    mine: `<svg ${S}><path d="M7 4.5h10a1 1 0 0 1 1 1v14.2l-6-3.6-6 3.6V5.5a1 1 0 0 1 1-1z"/></svg>`,
  };
  const kind = h => /mine=|saved=1/.test(h) ? 'mine' : h.startsWith('/guide') ? 'learn' : 'lib';
  const links = [...nav.querySelectorAll(':scope > a')];
  if (links.length < 2) return;
  const seg = document.createElement('div'); seg.className = 'np-seg';
  const ind = document.createElement('i'); ind.className = 'np-ind'; ind.setAttribute('aria-hidden', 'true');
  seg.appendChild(ind);
  links.forEach(a => {
    a.querySelectorAll('.gd-nv-i, .lb-nv-i').forEach(x => x.remove());
    a.insertAdjacentHTML('afterbegin', `<span class="np-i" aria-hidden="true">${ICON[kind(a.getAttribute('href') || '')]}</span>`);
    a.classList.add('np-a'); seg.appendChild(a);
  });
  nav.insertBefore(seg, nav.firstChild);
  const cur = () => seg.querySelector('a[aria-current="page"]');
  let ready = false;
  const place = (a, anim) => {
    if (!a) { ind.style.opacity = '0'; return; }
    if (!anim) ind.style.transition = 'none';
    ind.style.opacity = '1'; ind.style.width = a.offsetWidth + 'px'; ind.style.transform = `translateX(${a.offsetLeft}px)`;
    if (!anim) { void ind.offsetWidth; ind.style.transition = ''; } else { seg.classList.remove('np-shine'); void seg.offsetWidth; seg.classList.add('np-shine'); }
    if (!ready) { ready = true; seg.classList.add('np-ready'); }
  };
  // เปิดหน้ามา: เลื่อนจากเมนูที่กดในหน้าก่อน (จำไว้ชั่วคราว) ไปเมนูปัจจุบัน
  let from = null; try { from = JSON.parse(sessionStorage.getItem('npFrom') || 'null'); sessionStorage.removeItem('npFrom'); } catch {}
  const init = () => {
    const a = cur();
    if (from && a && Date.now() - from.t < 8000) { ind.style.transition = 'none'; ind.style.opacity = '1'; ind.style.width = from.w + 'px'; ind.style.transform = `translateX(${from.l}px)`; void ind.offsetWidth; ind.style.transition = ''; ready = true; seg.classList.add('np-ready'); requestAnimationFrame(() => place(a, true)); }
    else place(a, false);
  };
  (document.fonts?.ready || Promise.resolve()).then(init); init();
  new MutationObserver(() => { seg.querySelectorAll('.np-out, .np-go').forEach(x => x.classList.remove('np-out', 'np-go')); place(cur(), true); }).observe(seg, { subtree: true, attributes: true, attributeFilter: ['aria-current'] });
  addEventListener('resize', () => place(cur(), false));
  addEventListener('pageshow', e => { if (e.persisted) { seg.querySelectorAll('.np-out, .np-go').forEach(x => x.classList.remove('np-out', 'np-go')); place(cur(), false); } });
  seg.addEventListener('click', e => {
    const a = e.target.closest('a.np-a'); if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return;
    const old = cur(); if (old) try { sessionStorage.setItem('npFrom', JSON.stringify({ l: old.offsetLeft, w: old.offsetWidth, t: Date.now() })); } catch {}
    place(a, true); if (old && old !== a) old.classList.add('np-out');
    seg.querySelectorAll('a.np-a').forEach(x => x.classList.toggle('np-go', x === a));
  });
})();
