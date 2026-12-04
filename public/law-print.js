// ฉบับจัดพิมพ์โดย Vellum: จัดหน้าตัวบทจากคลัง (ต้นทางกฤษฎีกา) ให้บันทึกเป็น PDF ด้วยเบราว์เซอร์
// ไม่ใช่เอกสารทางราชการ · ไม่ใส่ตราราชการ · ระบุวันที่ตรวจและลิงก์ฉบับจริงทุกหน้า
(() => {
  const q = new URLSearchParams(location.search), slug = q.get('slug') || '', secQ = (q.get('sec') || '').trim();
  const $doc = document.getElementById('lp-doc'), $go = document.getElementById('lp-go'), $hint = document.getElementById('lp-hint');
  const TH = '๐๑๒๓๔๕๖๗๘๙', toTh = s => String(s).replace(/[0-9]/g, d => TH[d]), toAr = s => String(s).replace(/[๐-๙]/g, d => TH.indexOf(d));
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const thDate = d => { try { return toTh(new Date(d).toLocaleDateString('th-TH', { day: 'numeric', month: 'long', year: 'numeric' })); } catch { return ''; } };
  const get = async u => { const r = await fetch(u, { credentials: 'same-origin' }); if (!r.ok) throw new Error(r.status); return r.json(); };
  const ios = /iPhone|iPad|iPod/i.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (ios) $hint.textContent = 'กดปุ่ม → ไอคอนแชร์ด้านบน → “บันทึกไปยังไฟล์”';
  const fail = m => { $doc.innerHTML = `<p class="lp-wait">${esc(m)}</p>`; $go.textContent = 'ทำไม่ได้'; };
  if (!/^[\w\-฀-๿%.]{1,200}$/.test(slug)) return fail('ลิงก์ไม่ครบ · กลับไปเปิดจากหน้ากฎหมายอีกครั้ง');

  (async () => {
    let law;
    try { law = await get('/api/lib/laws/' + encodeURIComponent(slug)); } catch { return fail('ไม่พบกฎหมายนี้ในคลัง'); }
    const units = []; let from = 0, footnotes = {}, guard = 0;
    try {
      for (;;) {
        const t = await get(`/api/lib/laws/${encodeURIComponent(slug)}/text?limit=400&from=${from}`);
        units.push(...(t.units || [])); Object.assign(footnotes, t.footnotes || {});
        if (!t.more || ++guard > 30) break; from = t.next;
      }
    } catch { return fail('โหลดตัวบทไม่สำเร็จ ลองใหม่อีกครั้ง'); }
    const key = secQ ? toAr(secQ).replace(/^มาตรา\s*/, '').trim() : '';
    const body = key ? units.filter(u => u.kind === 'section' && String(u.key ?? u.number_key) === key).slice(0, 1) : units;
    if (key && !body.length) return fail('ไม่พบมาตรานี้ในคลัง');
    let docs = null;
    try { docs = await get('/api/lib/docs?law=' + encodeURIComponent(law.title) + (key ? '&sec=' + encodeURIComponent(key) : '')); } catch {}
    const v = (law.versions || [])[0] || {};
    const con = docs && docs.docs.find(d => d.kind === 'consolidated');
    const srcUrl = con ? con.url : (v.sourceUrl || 'https://www.krisdika.go.th/');
    const checked = v.importedAt ? thDate(v.importedAt) : '—';
    const current = !!v.isCurrent;
    const og = docs && docs.docs.find(d => d.kind === 'original'), ams = docs ? docs.docs.filter(d => d.kind === 'amendment') : [];

    // เชิงอรรถที่ใช้จริงในส่วนที่พิมพ์ → เรียงเลขใหม่ ๑, ๒, ๓ ...
    const used = new Map();
    const mark = s => esc(String(s)).replace(/\[([๐-๙0-9]+)\]/g, (_, n) => { const k = toAr(n); if (!footnotes[k]) return ''; if (!used.has(k)) used.set(k, used.size + 1); return `<sup class="lp-fn">${toTh(used.get(k))}</sup>`; });
    const paras = s => String(s || '').split(/\n+/).map(x => x.trim()).filter(Boolean).map(x => `<p${/^\([๐-๙0-9]+\)/.test(x) ? ' class="lp-it"' : ''}>${mark(x)}</p>`).join('');
    const content = body.map(u => u.kind === 'heading'
      ? `<h3 class="lp-h lv-${esc(u.level || '')}">${mark(u.heading)}</h3>`
      : `<section class="lp-s"><h4>${mark(u.number + (u.notes || []).filter(n => !new RegExp('\\[(' + n + '|' + toTh(n) + ')\\]').test(u.body || '')).map(n => `[${n}]`).join(''))}</h4>${paras(u.body)}</section>`).join('');
    const title = law.title + (key ? ` · ${body[0].number}` : '');
    document.title = `${title} (ฉบับจัดพิมพ์โดย Vellum)`;
    const gz = g => g ? `ราชกิจจานุเบกษา เล่ม ${toTh(g.volume)} ${esc(g.section || '')} หน้า ${toTh(g.page)}${g.date ? ' · ' + thDate(g.date) : ''}` : '';

    $doc.innerHTML = `
      <div class="lp-run" aria-hidden="true"><span>ฉบับจัดพิมพ์โดย Vellum · ไม่ใช่เอกสารทางราชการ · ตรวจกับต้นฉบับกฤษฎีกาเมื่อ ${esc(checked)}</span><span>ฉบับจริง: ${esc(srcUrl)}</span></div>
      <header class="lp-head">
        <p class="lp-brand"><span class="lp-v">V</span>Vellum <small>ฉบับจัดพิมพ์จากตัวบทของสำนักงานคณะกรรมการกฤษฎีกา</small></p>
        <h1>${esc(law.title)}</h1>
        ${key ? `<p class="lp-sub">เฉพาะ${esc(body[0].number)}</p>` : ''}
        <div class="lp-warn"><b>ไม่ใช่เอกสารทางราชการ</b> Vellum จัดหน้าใหม่ให้อ่านง่ายจากตัวบทฉบับรวมของกฤษฎีกา ถ้อยคำตามต้นฉบับ แต่การจัดหน้าและเลขเชิงอรรถเป็นของ Vellum · ก่อนใช้อ้างอิงทางกฎหมาย โปรดตรวจกับฉบับจริงที่ลิงก์ด้านล่าง</div>
        <dl class="lp-meta">
          <div><dt>ตรวจกับต้นฉบับเมื่อ</dt><dd>${esc(checked)}</dd></div>
          <div><dt>สถานะ</dt><dd>${current ? 'ยืนยันแล้วว่าเป็นฉบับปัจจุบัน' : 'นำเข้าจากกฤษฎีกา · ยังไม่มีผู้ยืนยันว่าเป็นฉบับปัจจุบัน'}</dd></div>
          ${og && og.gazette ? `<div><dt>ประกาศครั้งแรก</dt><dd>${gz(og.gazette)}</dd></div>` : ''}
          <div><dt>ฉบับแก้ไขที่รวมแล้ว</dt><dd>${ams.length ? `${toTh(ams.length)} ฉบับ · ล่าสุด ${esc(ams[ams.length - 1].title)}` : 'ไม่พบในเชิงอรรถ'}</dd></div>
          <div><dt>ฉบับจริง</dt><dd class="lp-url">${esc(srcUrl)}</dd></div>
          <div><dt>จัดพิมพ์เมื่อ</dt><dd>${esc(thDate(new Date()))}</dd></div>
        </dl>
      </header>
      <article class="lp-body">${content}</article>
      ${used.size ? `<section class="lp-notes"><h3>เชิงอรรถ <small>ตามต้นฉบับกฤษฎีกา · เรียงเลขใหม่สำหรับฉบับนี้</small></h3><ol>${[...used].map(([k]) => `<li>${esc(footnotes[k])}</li>`).join('')}</ol></section>` : ''}
      ${!key ? '<p class="lp-end">พิมพ์เฉพาะตัวบทหลัก · ไม่รวมบทเฉพาะกาลของฉบับแก้ไขและบัญชีท้าย ดูได้ที่ฉบับจริง</p>' : ''}
      <footer class="lp-foot">Vellum ไม่ได้รับรองความถูกต้องแทนหน่วยงานราชการ · เอกสารนี้ไม่ใช่คำปรึกษากฎหมาย</footer>`;
    $go.disabled = false; $go.textContent = '⬇ บันทึกเป็น PDF';
    $go.addEventListener('click', () => window.print());
    if (q.get('auto') === '1') setTimeout(() => window.print(), 400);
  })();
})();
