/* Vellum Legal Library — หน้าเว็บคลังกฎหมาย (หน้าเดียว เปลี่ยนมุมมองด้วย history API)
   มุมมอง: หน้าแรก /library · รายการ /library?browse=1 · อ่าน /library/<slug> · แอดมิน /library/admin
   ข้อความกฎหมายทั้งหมดมาจากฐานข้อมูล ใส่ลงหน้าเว็บด้วย textContent / esc() เสมอ */
(() => {
  'use strict';

  // 💡 เคล็ดลับจากน้องม้วน (แทนการ์ดคลิปซ้ำ ๆ) — เปลี่ยนทุกวัน กดดูข้อถัดไปได้ · คลิปวิธีใช้ยังเปิดได้จากปุ่มเล็ก
  const TIPS = [
    ['point+smile+mag+bob', 'พิมพ์เป็นภาษาคนก็ค้นเจอ', 'ลองพิมพ์ว่า “นายจ้างไม่จ่ายโอที” แทนชื่อกฎหมาย ระบบจะหาทั้งคู่มือและมาตราที่เกี่ยวข้อง'],
    ['wave+star+pen+hop', 'กระโดดไปมาตราที่ต้องการ', 'พิมพ์ “มาตรา 575” หรือ “ม.118” ในช่องค้นหา จะพาไปยังมาตรานั้นทันที'],
    ['thumb+laugh+clip+sway', 'ไฮไลต์และจดโน้ตได้', 'ในหน้าอ่าน แตะเลขมาตรา แล้วเลือก บันทึก · ไฮไลต์ · โน้ต เก็บไว้ในเครื่องคุณเท่านั้น'],
    ['open+relief+cup+breathe', 'อ่านสบายตาแบบที่ชอบ', 'กด “ปรับการอ่าน” เพื่อขยายตัวอักษร เปลี่ยนพื้นหลังเป็นกระดาษ เขียวอ่อน หรือมืด'],
    ['chin+think+phone+peek', 'อ่านต่อจากครั้งก่อน', 'คลังจำตำแหน่งที่อ่านล่าสุดไว้ กลับมาหน้าแรกจะมีปุ่มอ่านต่อให้'],
    ['cheer+wink+shield+hop', 'ทุกฉบับบอกที่มา', 'ดูแหล่งข้อมูลและวันที่ได้ใต้ชื่อกฎหมาย ก่อนนำไปใช้จริงควรตรวจกับราชกิจจานุเบกษา'],
    ['palm+smile+money+lean', 'มีคู่มือภาษาง่ายประกบ', 'กฎหมายที่มีป้าย 📘 คู่มือ แปลว่ามีเรื่องจริงอธิบายแบบภาษาคน กดอ่านต่อได้เลย'],
  ];
  function tipCard() {
    try { if (localStorage.getItem('lbTipHide') === new Date().toISOString().slice(0, 10)) return ''; } catch {}
    const i = Math.floor(Date.now() / 864e5) % TIPS.length;
    return `<section class="lb-tip" data-tip="${i}" aria-label="เคล็ดลับการใช้คลังกฎหมาย"><div class="lb-tip-m" aria-hidden="true">${window.VCMascot ? VCMascot.svg(TIPS[i][0], 62) : ''}</div>
      <div class="lb-tip-t"><small>💡 เคล็ดลับวันนี้ <span data-tipn>${i + 1}/${TIPS.length}</span></small><b data-tipb>${TIPS[i][1]}</b><p data-tipp>${TIPS[i][2]}</p>
      <div class="lb-tip-a"><button type="button" class="lb-tip-next">เคล็ดลับถัดไป →</button><button type="button" class="lb-tip-vid gd-intro-go" data-vid="/guide-media/library-howto3" data-vtitle="ใช้คลังกฎหมายยังไง?" data-vdesc="ค้นหามาตรา เปิดอ่านตัวบทจริง และจัดการคลังความรู้ของคุณเอง ใน 30 วินาที" data-vlen="30 วินาที" data-chapters='[[0,"เริ่มต้น"],[4.4,"ค้นหาด้วยคำที่สงสัย"],[9.4,"เลือกดูตามหมวด"],[13.4,"อ่านตัวบท · สารบัญ"],[18.4,"ปรับตัวอักษร · บันทึก"],[24.2,"เริ่มใช้งาน"]]' data-vnote="ภาพในคลิปเป็นตัวอย่างจากคลัง · ก่อนนำไปใช้ควรตรวจกับราชกิจจานุเบกษา" aria-label="ดูคลิปวิธีใช้คลังกฎหมาย 30 วินาที">▶ ดูคลิป 30 วิ</button></div></div>
      <button type="button" class="lb-tip-x" aria-label="ซ่อนเคล็ดลับวันนี้">✕</button></section>`;
  }
  document.addEventListener('click', e => {
    const card = e.target.closest?.('.lb-tip'); if (!card) return;
    if (e.target.closest('.lb-tip-x')) { try { localStorage.setItem('lbTipHide', new Date().toISOString().slice(0, 10)); } catch {} card.remove(); return; }
    if (e.target.closest('.lb-tip-next')) {
      const i = (Number(card.dataset.tip) + 1) % TIPS.length; card.dataset.tip = i;
      card.querySelector('[data-tipb]').textContent = TIPS[i][1]; card.querySelector('[data-tipp]').textContent = TIPS[i][2]; card.querySelector('[data-tipn]').textContent = `${i + 1}/${TIPS.length}`;
      if (window.VCMascot) card.querySelector('.lb-tip-m').innerHTML = VCMascot.svg(TIPS[i][0], 62);
      card.classList.remove('is-flip'); void card.offsetWidth; card.classList.add('is-flip');
    }
  });

  // ---------- โหมดกลางวัน/กลางคืน (ใช้ค่าเดียวกับหน้าเรียนรู้: localStorage gdTheme + คลาส gd-dark) ----------
  (() => {
    const mq = matchMedia('(prefers-color-scheme: dark)');
    const get = () => { try { return localStorage.getItem('gdTheme'); } catch { return null; } };
    let mem = null, last = 0; // mem = ค่าที่เลือกล่าสุด (ใช้ได้แม้เบราว์เซอร์บล็อก localStorage)
    const want = () => { if (mem !== null) return mem; const v = get(); return v ? v === 'dark' : mq.matches; };
    const nav = document.querySelector('.lb-subnav'); let btn = null;
    const apply = () => {
      const d = want(); document.documentElement.classList.toggle('gd-dark', d);
      document.querySelector('meta[name="theme-color"]')?.setAttribute('content', d ? '#08101C' : '#0E1A2B');
      if (btn) { btn.classList.toggle('is-dark', d); btn.innerHTML = `<span class="gd-th-ic" aria-hidden="true">${d ? '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6"/></svg>' : '<svg viewBox="0 0 24 24"><path d="M20 14.6A8.2 8.2 0 0 1 9.4 4a8.2 8.2 0 1 0 10.6 10.6z"/></svg>'}</span><span class="gd-th-l">${d ? 'โหมดสว่าง' : 'โหมดมืด'}</span>`; btn.setAttribute('aria-label', d ? 'เปลี่ยนเป็นโหมดสว่าง' : 'เปลี่ยนเป็นโหมดมืด'); }
    };
    if (nav) {
      btn = document.createElement('button'); btn.type = 'button'; btn.className = 'gd-theme';
      btn.addEventListener('click', () => { const now = Date.now(); if (now - last < 450) return; last = now; mem = !want(); try { localStorage.setItem('gdTheme', mem ? 'dark' : 'light'); } catch {} const R = document.documentElement, still = matchMedia('(prefers-reduced-motion: reduce)').matches; if (!still && document.startViewTransition) document.startViewTransition(apply); else { if (!still) { R.classList.add('lb-xfade'); setTimeout(() => R.classList.remove('lb-xfade'), 450); } apply(); } document.dispatchEvent(new CustomEvent('gd-theme-toggle', { detail: { dark: want() } })); });
      nav.appendChild(btn);
      // จอใหญ่: แถบเมนูรองถูกซ่อน → ย้ายปุ่มไปไว้ในเมนูหัวเว็บ (ก่อนปุ่มตรวจสัญญา)
      const wide = matchMedia('(min-width: 821px)'), top = document.querySelector('.lb-topnav');
      const place = () => { if (wide.matches && top) top.insertBefore(btn, top.querySelector('.lb-back')); else nav.appendChild(btn); };
      wide.addEventListener?.('change', place); place();
    }
    mq.addEventListener?.('change', apply);
    apply();
  })();

  // คลิปแนะนำวิธีใช้ (การ์ด .gd-intro บนหน้าแรก) — เปิดเป็นหน้าต่างเล่นวิดีโอ
  document.addEventListener('click', e => {
    const x = e.target.closest?.('.gd-intro-x[data-hide]');
    if (x) { try { localStorage.setItem(x.dataset.hide, '1'); } catch {} x.closest('.gd-intro')?.remove(); return; }
    const go = e.target.closest?.('.gd-intro-go[data-vid]'); if (!go || !window.VPlayer) return;
    const src = go.dataset.vid; let chapters = []; try { chapters = JSON.parse(go.dataset.chapters || '[]'); } catch {}
    VPlayer.open({ src: src + '.mp4', poster: src + '.jpg', title: go.dataset.vtitle || 'คลิปแนะนำ', desc: go.dataset.vdesc || '', length: go.dataset.vlen || '', kicker: 'คู่มือการใช้งาน', note: go.dataset.vnote || '', chapters });
  });

  // iOS: หลังคีย์บอร์ดปิด หน้าจออาจเลื่อนค้างจนหัวเว็บโดนตัด → จัดหน้ากลับที่เดิมครั้งเดียว (ไม่ขยับหัวเว็บระหว่างเลื่อน)
  (() => {
    const vv = window.visualViewport; if (!vv) return;
    document.addEventListener('focusout', e => { if (!e.target?.matches?.('input,textarea')) return; setTimeout(() => { if (vv.offsetTop > 1 && vv.scale <= 1.01 && !document.activeElement?.matches?.('input,textarea')) window.scrollTo(window.scrollX, window.scrollY); }, 350); });
  })();
  const $main = document.getElementById('main');
  const TH = '๐๑๒๓๔๕๖๗๘๙';
  const toTh = s => String(s).replace(/[0-9]/g, d => TH[d]);
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const MONTHS = ['ม.ค.', 'ก.พ.', 'มี.ค.', 'เม.ย.', 'พ.ค.', 'มิ.ย.', 'ก.ค.', 'ส.ค.', 'ก.ย.', 'ต.ค.', 'พ.ย.', 'ธ.ค.'];
  const thDate = d => { if (!d) return 'ไม่ทราบ'; const x = new Date(d); if (isNaN(x)) return 'ไม่ทราบ'; return `${x.getUTCDate()} ${MONTHS[x.getUTCMonth()]} ${x.getUTCFullYear() + 543}`; };
  const keyId = k => 's-' + String(k).replace(/[^0-9a-zก-๙-]+/gi, '-');
  let me = null, meta = null, viewToken = 0, cur = null;

  async function api(path, opts = {}) {
    const res = await fetch('/api/lib' + path, { credentials: 'same-origin', headers: opts.body ? { 'Content-Type': 'application/json' } : {}, ...opts });
    let data = null; try { data = await res.json(); } catch {}
    if (!res.ok) throw Object.assign(new Error(data?.error || 'โหลดข้อมูลไม่สำเร็จ'), { status: res.status });
    return data;
  }
  const status = (s, label) => `<span class="lb-st ${esc(s)}">${esc(label || '')}</span>`;
  const lawRow = l => { const [, c, i] = bookOf(l.title); return `<li class="lb-row lb-brow" style="--bk:${c}"><a href="/library/${esc(l.slug)}" data-nav data-lt="${esc(l.title)}">
      <span class="lb-brow-sp" aria-hidden="true"></span><span class="lb-brow-i" aria-hidden="true">${i}</span>
      <span class="lb-brow-b"><span class="lb-row-t">${esc(l.title.replace(/\s*\(ฉบับ.*$/, ''))}</span>
      <span class="lb-row-m"><span class="m-type">${esc(l.docTypeLabel)}</span>${l.yearBE ? `<span class="m-year">พ.ศ. ${toTh(l.yearBE)}</span>` : ''}${l.sections != null ? `<span class="m-sec">${toTh(l.sections)} มาตรา</span>` : ''}<span class="lb-brow-g" hidden></span></span></span>
      ${status(l.status, l.statusLabel)}<em class="lb-brow-go" aria-hidden="true">›</em></a></li>`; };
  // ป้าย "📘 คู่มือ N เรื่อง" บนรายการกฎหมาย
  let lawCounts = null;
  const lkey = t => String(t || '').replace(/[๐-๙]/g, d => TH.indexOf(d)).replace(/\(.*?\)/g, '').replace(/พุทธศักราช/g, 'พ.ศ.').replace(/\s*พ\.ศ\.\s*\d{4}.*$/, '').replace(/[\s"“”]+/g, '');
  async function markCounts(root) {
    if (!lawCounts) { try { const r = await fetch('/api/guides/law-counts', { credentials: 'same-origin' }); lawCounts = (await r.json()).counts || {}; } catch { lawCounts = {}; } }
    (root || document).querySelectorAll('a[data-lt]').forEach(a => { const n = lawCounts[lkey(a.dataset.lt)]; const g = a.querySelector('.lb-brow-g'); if (n && g) { g.hidden = false; g.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.8 9.2 12 5l9.2 4.2L12 13.4z"/><path d="M6.5 11v4.2c1.6 1.4 3.5 2.1 5.5 2.1s3.9-.7 5.5-2.1V11"/></svg>คู่มือภาษาง่าย ${toTh(n.toLocaleString('en-US'))} เรื่อง`; } });
  }
  const skRows = n => Array.from({ length: n }, () => '<li class="lb-row" style="padding:14px 4px"><span class="sk" style="height:14px;width:70%"></span><span class="sk" style="height:10px;width:35%;margin-top:8px"></span></li>').join('');
  const errBox = (e, retry = true) => `<div class="lb-band" role="alert"><div><b>${esc(e.message)}</b>${retry ? '<br><button class="lb-btn" data-retry style="margin-top:8px">ลองอีกครั้ง</button>' : ''}</div></div>`;


  // ---------- ของฉัน: บันทึก/ไฮไลต์/โน้ต/อ่านต่อ เก็บในเครื่องนี้ (ไม่ต้องเข้าสู่ระบบ) ----------
  const STORE_KEY = 'vl_store_v1';
  const store = (() => {
    let d; try { d = JSON.parse(localStorage.getItem(STORE_KEY) || '{}'); } catch { d = {}; }
    d.laws = d.laws || {}; d.secs = d.secs || {};
    const save = () => { try { localStorage.setItem(STORE_KEY, JSON.stringify(d)); } catch {} };
    return {
      d, save,
      law: slug => d.laws[slug],
      sec: (slug, key) => d.secs[slug + '#' + key],
      upSec(slug, key, info, fn) { const k = slug + '#' + key; const x = d.secs[k] || { slug, key, hl: [] }; Object.assign(x, info); fn(x); x.at = Date.now();
        if (!x.saved && !(x.hl && x.hl.length) && !x.note) delete d.secs[k]; else d.secs[k] = x; save(); return d.secs[k]; },
      toggleLaw(slug, title) { if (d.laws[slug]?.saved) delete d.laws[slug]; else d.laws[slug] = { slug, title, saved: true, at: Date.now() }; save(); return !!d.laws[slug]; },
      setLast(slug, title, key, number) { d.last = { slug, title, key, number, at: Date.now() }; save(); },
    };
  })();
  const ALIAS = [[/^(ป\.?\s*พ\.?\s*พ\.?|ปพพ)/, 'แพ่งและพาณิชย์'], [/^(ป\.?\s*วิ\.?\s*พ\.?|ปวิพ)/, 'วิธีพิจารณาความแพ่ง'], [/^(ป\.?\s*อ\.?|ปอ)(?![ก-๙])/, 'ประมวลกฎหมายอาญา'], [/^(ป\.?\s*วิ\.?\s*อ\.?|ปวิอ)/, 'วิธีพิจารณาความอาญา']];
  // แยก "ชื่อกฎหมาย + มาตรา N" ออกจากคำค้น
  function parseQuery(q) {
    const t = q.replace(/[๐-๙]/g, d => TH.indexOf(d)).replace(/\s+/g, ' ').trim();
    const m = t.match(/(?:มาตรา|ม\.)\s*(\d{1,4}(?:\s*\/\s*\d{1,3})?(?:\s*(?:ทวิ|ตรี|จัตวา))?)\s*$/);
    let name = m ? t.slice(0, m.index).trim() : t, sec = m ? m[1].replace(/\s*\/\s*/, '/').replace(/\s+/, ' ') : '';
    for (const [re, full] of ALIAS) if (re.test(name)) { name = full; break; }
    return { name, sec };
  }
  let toastT = 0;
  function toast(msg) {
    let el = document.querySelector('.lb-toast'); if (!el) { el = document.createElement('div'); el.className = 'lb-toast'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
    el.textContent = msg; el.classList.add('on'); clearTimeout(toastT); toastT = setTimeout(() => el.classList.remove('on'), 2200);
  }
  // หมวด: สี อีโมจิ และตัวอย่างเรื่องในชีวิตจริง
  const TOPIC_LOOK = {
    property: ['#2E8B57', '🏠', 'ซื้อบ้าน เช่าห้อง คอนโด ที่ดิน'], court: ['#5B4BA8', '🏛️', 'ฟ้องศาล ไกล่เกลี่ย บังคับคดี'], contract: ['#8A5A1E', '📜', 'ยืมเงิน ค้ำประกัน ผิดสัญญา'],
    finance: ['#7A3E9D', '💳', 'ดอกเบี้ย ประกันชีวิต ล้มละลาย'], business: ['#D9731A', '🏪', 'เปิดร้าน จดบริษัท แข่งขันทางการค้า'], labor: ['#2F6FB5', '💼', 'เลิกจ้าง โอที ลาคลอด ประกันสังคม'],
    consumer: ['#E0503C', '🛒', 'ของชำรุด โฆษณาเกินจริง ขอคืนเงิน'], ip: ['#1F8A8A', '💡', 'ลิขสิทธิ์ เครื่องหมายการค้า สิทธิบัตร'], digital: ['#3567C9', '💻', 'ธุรกรรมออนไลน์ ลายเซ็นอิเล็กทรอนิกส์'],
    public: ['#B23A48', '⚖️', 'สิทธิพื้นฐาน ความผิดอาญา'], tax: ['#3C6E47', '🧾', 'ภาษีเงินได้ VAT ภาษีที่ดิน'],
  };
  const TOPIC_IC = {
    contract: '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>', consumer: '<path d="M5 8h14l-1.5 11h-11z"/><path d="M9 8a3 3 0 0 1 6 0"/>',
    labor: '<rect x="4" y="7" width="16" height="12" rx="2"/><path d="M9 7V5h6v2"/>', property: '<path d="M4 11l8-6 8 6v9H4z"/><path d="M10 20v-5h4v5"/>',
    ip: '<path d="M12 3a6 6 0 0 0-3.5 10.9V17h7v-3.1A6 6 0 0 0 12 3z"/><path d="M9.5 20h5"/>', court: '<path d="M12 4v16M5 8h14M7 8l-3 6a3 3 0 0 0 6 0zM17 8l-3 6a3 3 0 0 0 6 0z"/>',
    finance: '<circle cx="12" cy="12" r="8"/><path d="M14.5 9.5c-.5-1-1.5-1.5-2.5-1.5-1.5 0-2.5.8-2.5 2s1 1.7 2.5 2 2.5.8 2.5 2-1 2-2.5 2c-1 0-2-.5-2.5-1.5M12 6.5v11"/>',
    business: '<path d="M4 20V9l5 3V9l5 3V5h6v15z"/>', digital: '<rect x="4" y="5" width="16" height="11" rx="1.5"/><path d="M9 20h6M12 16v4"/>',
    public: '<path d="M12 3l8 4v2H4V7zM6 10v7M10 10v7M14 10v7M18 10v7M4 20h16"/>', tax: '<path d="M6 3h12v18l-3-2-3 2-3-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
  };
  const agoTh = t => { const m = Math.round((Date.now() - t) / 60000); return m < 1 ? 'เมื่อสักครู่' : m < 60 ? `${toTh(m)} นาทีที่แล้ว` : m < 1440 ? `${toTh(Math.round(m / 60))} ชั่วโมงที่แล้ว` : m < 2880 ? 'เมื่อวาน' : `${toTh(Math.round(m / 1440))} วันที่แล้ว`; };
  const ic = (d, cls = '') => `<svg class="lb-ic ${cls}" viewBox="0 0 24 24" aria-hidden="true">${d}</svg>`;

  // ---------- ดรอปดาวน์สวย (แทนหน้าตา <select> เดิม แต่ยังใช้ select ตัวจริงเก็บค่า) ----------
  const FS_IC = { type: '📜', topic: '🗂️', status: '🟢', sort: '↕️' };
  const FS_ST = { in_force: '#23946B', amended: '#D9731A', repealed: '#B23A48' };
  function fancySelect(sel) {
    const name = sel.name, wrap = document.createElement('div');
    wrap.className = 'lb-fs'; sel.parentNode.insertBefore(wrap, sel); wrap.appendChild(sel); sel.tabIndex = -1; sel.setAttribute('aria-hidden', 'true');
    const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'lb-fs-b'; btn.setAttribute('aria-haspopup', 'listbox'); btn.setAttribute('aria-expanded', 'false'); btn.setAttribute('aria-label', sel.getAttribute('aria-label') || name);
    wrap.appendChild(btn);
    const optIc = o => { if (name === 'topic' && o.value) { const lk = TOPIC_LOOK[o.value]; return lk ? `<i style="--tc:${lk[0]}">${lk[1]}</i>` : '<i>📘</i>'; }
      if (name === 'status' && o.value) return `<i class="dot" style="--tc:${FS_ST[o.value] || '#64748B'}"></i>`; return ''; };
    const paint = () => { const o = sel.options[sel.selectedIndex]; btn.innerHTML = `<span class="ic" aria-hidden="true">${FS_IC[name] || '▾'}</span><span class="t">${esc(o ? o.text : '')}</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>`; wrap.classList.toggle('set', !!sel.value); };
    paint();
    let pop = null;
    const close = (focus) => { if (!pop) return; pop.remove(); pop = null; btn.setAttribute('aria-expanded', 'false'); document.body.classList.remove('lb-fs-lock'); document.removeEventListener('pointerdown', outside, true); if (focus) btn.focus(); };
    const outside = e => { if (pop && !pop.contains(e.target) && !btn.contains(e.target)) close(); };
    const pick = i => { sel.selectedIndex = i; paint(); close(true); sel.dispatchEvent(new Event('change', { bubbles: true })); };
    const open = () => {
      if (pop) return close();
      document.querySelectorAll('.lb-fs-pop').forEach(x => x.remove());
      const mob = matchMedia('(max-width: 600px)').matches;
      pop = document.createElement('div'); pop.className = 'lb-fs-pop' + (mob ? ' sheet' : '');
      pop.innerHTML = (mob ? `<div class="lb-fs-bg" data-x></div>` : '') + `<div class="lb-fs-box" role="listbox" aria-label="${esc(btn.getAttribute('aria-label'))}">${mob ? `<div class="lb-fs-h"><b>${esc(btn.getAttribute('aria-label'))}</b><button type="button" data-x aria-label="ปิด">✕</button></div>` : ''}<div class="lb-fs-l">` +
        [...sel.options].map((o, i) => `<button type="button" role="option" data-i="${i}" aria-selected="${i === sel.selectedIndex}" class="${i === sel.selectedIndex ? 'on' : ''}">${optIc(o)}<span>${esc(o.text)}</span>${i === sel.selectedIndex ? '<em aria-hidden="true">✓</em>' : ''}</button>`).join('') + '</div></div>';
      (mob ? document.body : wrap).appendChild(pop);
      if (mob) document.body.classList.add('lb-fs-lock');
      btn.setAttribute('aria-expanded', 'true');
      pop.addEventListener('click', e => { if (e.target.closest('[data-x]')) return close(true); const b = e.target.closest('[data-i]'); if (b) pick(+b.dataset.i); });
      pop.addEventListener('keydown', e => { const items = [...pop.querySelectorAll('[data-i]')], k = items.indexOf(document.activeElement);
        if (e.key === 'Escape') { e.preventDefault(); close(true); } else if (e.key === 'ArrowDown') { e.preventDefault(); (items[k + 1] || items[0]).focus(); } else if (e.key === 'ArrowUp') { e.preventDefault(); (items[k - 1] || items[items.length - 1]).focus(); } else if (e.key === 'Tab') close(); });
      const cur = pop.querySelector('.on') || pop.querySelector('[data-i]'); if (mob) cur.scrollIntoView({ block: 'center' }); else { cur.focus({ preventScroll: true }); cur.scrollIntoView({ block: 'nearest' }); }
      setTimeout(() => document.addEventListener('pointerdown', outside, true), 0);
    };
    btn.addEventListener('click', open);
    btn.addEventListener('keydown', e => { if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); open(); } });
  }

  // ---------- ตัวเปลี่ยนหน้า ----------
  function go(url, replace) { history[replace ? 'replaceState' : 'pushState']({}, '', url); route(); }
  document.addEventListener('click', e => {
    const a = e.target.closest('a[data-nav]');
    if (!a || e.metaKey || e.ctrlKey || e.shiftKey || a.target) return;
    e.preventDefault(); go(a.getAttribute('href'));
  });
  addEventListener('popstate', () => {
    const u = new URL(location.href), parts = u.pathname.replace(/\/+$/, '').split('/');
    if (parts[2] && parts[2] !== 'admin' && cur?.hashGo && cur.tok === viewToken && decodeURIComponent(parts[2]) === cur.slug) { cur.hashGo(u.hash.slice(1)); return; }
    route();
  });
  $main.addEventListener('click', e => { if (e.target.closest('[data-retry]')) route(); });

  // ไอคอนเมนู (เข้าชุดกับหน้าเรียนรู้)
  (() => { const I = { '/library': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H9v16H5.5A1.5 1.5 0 0 1 4 18.5z" class="a"/><path d="M9 4h4v16H9z"/><path d="m14.2 5.3 3.3-.9 2.8 14.9-3.3.9z"/></svg>', '/library?browse=1': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="2" class="a"/><rect x="13" y="4" width="7" height="7" rx="2"/><rect x="4" y="13" width="7" height="7" rx="2"/><rect x="13" y="13" width="7" height="7" rx="2"/></svg>', '/library?saved=1': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 4h10a1 1 0 0 1 1 1v15l-6-3.5L6 20V5a1 1 0 0 1 1-1z" class="a"/></svg>', '/guide': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2.5 9.5 12 5l9.5 4.5L12 14z" class="a"/><path d="M6.5 11.6v4.2c1.4 1.5 3.3 2.2 5.5 2.2s4.1-.7 5.5-2.2v-4.2M21.5 9.5v5"/></svg>', '/library/admin': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14.5 5.5a4 4 0 0 0-5 5L4 16l4 4 5.5-5.5a4 4 0 0 0 5-5L16 12l-4-4z" class="a"/></svg>', '/': '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6.5 3.5h7l4 4v12a1 1 0 0 1-1 1h-10a1 1 0 0 1-1-1v-15a1 1 0 0 1 1-1z" class="a"/><path d="M13.5 3.5v4h4M9 12h6M9 15.5h6"/></svg>' };
    document.querySelectorAll('.lb-topnav a, .lb-subnav a').forEach(a => { const i = I[a.getAttribute('href')]; if (i && !a.querySelector('.lb-nv-i')) a.insertAdjacentHTML('afterbegin', `<span class="lb-nv-i" aria-hidden="true">${i}</span> `); }); })();
  function markNav(which) {
    document.querySelectorAll('.lb-topnav a, .lb-subnav a').forEach(a => a.removeAttribute('aria-current'));
    const sel = { home: '.lb-topnav a[href="/library"]', browse: '.lb-topnav a[href="/library?browse=1"]', saved: '.lb-topnav a[href="/library?saved=1"]', admin: '.lb-admin-link' }[which];
    if (sel) document.querySelector(sel)?.setAttribute('aria-current', 'page');
    const h = { home: '/library', browse: '/library?browse=1', saved: '/library?saved=1', admin: '/library/admin' }[which] || '/library';
    if (h) document.querySelector(`.lb-subnav a[href="${h}"]`)?.setAttribute('aria-current', 'page');
  }

  function route() {
    const u = new URL(location.href), parts = u.pathname.replace(/\/+$/, '').split('/');
    const tok = ++viewToken;
    document.documentElement.classList.remove('lb-focus');
    window.scrollTo(0, 0);
    if (parts[2] === 'admin') { markNav('admin'); return viewAdmin(tok); }
    if (parts[2]) { markNav(''); return viewLaw(tok, decodeURIComponent(parts[2]), u.hash.slice(1)); }
    if (u.searchParams.has('saved')) { markNav('saved'); return viewSaved(tok); }
    if (u.searchParams.has('q') && !u.searchParams.has('browse')) { markNav(''); return viewSearch(tok, u.searchParams.get('q')); }
    if (u.searchParams.has('browse') || u.searchParams.has('q') || u.searchParams.has('type') || u.searchParams.has('topic')) { markNav('browse'); return viewBrowse(tok, u.searchParams); }
    markNav('home'); return viewHome(tok);
  }

  // ---------- หน้าแรก ----------
  const searchForm = (val = '', big = true) => `
    <form class="lb-search${big ? ' big' : ''}" role="search" data-search>
      <label for="q" class="lb-skip">ค้นหากฎหมาย</label>
      ${ic('<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>', 'lb-search-ic')}
      <input id="q" name="q" type="search" value="${esc(val)}" placeholder="${big ? 'เล่าปัญหาของคุณ เช่น นายจ้างไม่จ่ายโอที' : 'เล่าปัญหา หรือพิมพ์ชื่อกฎหมาย/มาตรา'}" autocomplete="off" maxlength="100" enterkeyhint="search">
      <button type="submit"><span>ค้นหา</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></svg></button>
    </form>`;
  const bindSearch = () => $main.querySelectorAll('[data-search]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault(); const q = f.q.value.trim(); if (q) go('/library?q=' + encodeURIComponent(q));
  }));
  const lawCard = l => `<a class="lb-card" href="/library/${esc(l.slug)}" data-nav>
      <span class="lb-card-t">${esc(l.title)}</span>
      <span class="lb-card-m">${esc(l.docTypeLabel)}${l.sections != null ? ` · ${toTh(l.sections)} มาตรา` : ''}</span>
      ${status(l.status, l.statusLabel)}</a>`;
  // การ์ดกฎหมายแบบ "หนังสือบนชั้น" สีตามเนื้อหา
  const BOOK = [[/ไซเบอร์|คอมพิวเตอร์|อิเล็กทรอนิกส์|ข้อมูลส่วนบุคคล|เทคโนโลยี|ดิจิทัล/, '#3567C9', '💻'], [/สถานพยาบาล|การแพทย์|ยา |สาธารณสุข|โรคติดต่อ/, '#0F8B8D', '🏥'], [/รถยนต์|จราจร|ขนส่ง|ผู้ประสบภัยจากรถ/, '#C2571A', '🚗'], [/ครอบครัว|ทะเบียนราษฎร|มรดก|ผู้สูงอายุ|เด็ก/, '#C2477A', '👪'], [/ฟอกเงิน|ยาเสพติด|อาวุธ/, '#8B2E3C', '🚔'], [/นำเที่ยว|ท่องเที่ยว|โรงแรม/, '#1F8A6E', '✈️'], [/รัฐธรรมนูญ|เลือกตั้ง|ข้าราชการ|เจ้าหน้าที่|ปกครอง/, '#4A4E8C', '🏛️'],[/แรงงาน|ประกันสังคม|เงินทดแทน|กองทุนสำรอง/, '#2F6FB5', '💼'], [/ที่ดิน|อาคาร|หอพัก|เช่า|จัดสรร/, '#2E8B57', '🏠'], [/อาญา|อาชญากรรม/, '#B23A48', '⚖️'], [/แพ่งและพาณิชย์/, '#8A5A1E', '📜'],
    [/วิธีพิจารณา|ศาล|ไกล่เกลี่ย|อนุญาโต/, '#5B4BA8', '🏛️'], [/ล้มละลาย|สถาบันการเงิน|ดอกเบี้ย|ทวงถาม|หลักประกัน|ประกันวินาศภัย|ประกันชีวิต/, '#7A3E9D', '💳'], [/ผู้บริโภค|อาหาร|เครื่องสำอาง|ขายตรง/, '#D9731A', '🛒'], [/ลิขสิทธิ์|เครื่องหมายการค้า|สิทธิบัตร/, '#1F8A8A', '©️'], [/รัษฎากร|ภาษี|บัญชี/, '#3C6E47', '🧾']];
  const bookOf = t => BOOK.find(b => b[0].test(t)) || [null, '#4A5A73', '📘'];
  const bookCard = l => { const [, c, i] = bookOf(l.title); return `<a class="lb-book has-th" href="/library/${esc(l.slug)}" data-nav data-lt="${esc(l.title)}" style="--bk:${c}"><i class="lb-pat" aria-hidden="true"></i>${(() => { const k = artKey(l); return `<span class="lb-thumb has-th lb-thumb-art" aria-hidden="true" style="--ac:${ART_C[k]}"><svg viewBox="0 0 120 100">${TOPIC_ART[k]}</svg></span>`; })()}<span class="lb-book-sp" aria-hidden="true"></span><span class="lb-book-i" aria-hidden="true">${TOPIC_IC[(l.topics || [])[0]] ? `<svg viewBox="0 0 24 24">${TOPIC_IC[l.topics[0]]}</svg>` : i}</span>
      <span class="lb-book-t">${esc(l.title.replace(/\s*\(.*$/, '').replace(/^พระราชบัญญัติ/, 'พ.ร.บ. ').replace(/^พระราชกำหนด/, 'พ.ร.ก. ').replace(/\s+/g, ' '))}</span><span class="lb-book-m"><span class="m-type">${esc(l.docTypeLabel)}</span>${l.sections != null ? `<span class="m-sec">${toTh(l.sections)} มาตรา</span>` : ''}</span>${status(l.status, l.statusLabel)}</a>`; };
  // 🖼 ภาพประกอบจากฉากคู่มือที่อ้างกฎหมายฉบับนั้น (โหลดทีหลัง ไม่บล็อกหน้า)
  let scenesP = null;
  const loadJs = src => new Promise(r => { const t = document.createElement('script'); t.src = src; t.onload = t.onerror = () => r(); document.head.appendChild(t); });
  async function loadThumbs(root, tok) {
    const as = [...root.querySelectorAll('.lb-shelf a[data-lt], .lb-lx a[data-lt]')]; if (!as.length) return;
    const laws = [...new Set(as.map(a => a.dataset.lt))];
    let m; try { m = (await (await fetch('/api/guides/law-scenes?laws=' + encodeURIComponent(laws.join('|')))).json()).scenes || {}; } catch { return; }
    if (tok !== viewToken || !Object.keys(m).length) return;
    window.VCCards = window.VCCards || (o => window.VCScenes?.add(o));
    if (!window.VCScenes) await (scenesP ||= loadJs('/guide-scenes.js?v=102'));
    if (!window.VCScenes) return;
    await Promise.all([...new Set(Object.values(m).filter(x => !VCScenes.names.includes(x.scene)).map(x => x.slug))].map(sl => loadJs('/guide-cards/' + encodeURIComponent(sl) + '.card.js')));
    if (tok !== viewToken) return;
    as.forEach((a, i) => { const x = m[a.dataset.lt]; if (!x) return; const svg = VCScenes.svg(x.scene, 'lt' + i); if (!svg) return;
      const slot = a.querySelector('.lb-brow-i'); if (!slot || a.querySelector('.lb-thumb')) return; // การ์ดใช้บ่อย: ใช้ภาพประจำหมวดโทนเดียวกับธีม ไม่ใช้ฉากพาสเทล slot.innerHTML = svg; slot.classList.remove('lb-thumb-art'); slot.classList.add('has-th'); a.classList.add('has-th');
          if (slot.classList.contains('lb-thumb')) { const amb = VCScenes.svg(x.scene, 'la' + i); if (amb) a.insertAdjacentHTML('afterbegin', `<span class="lb-amb" aria-hidden="true">${amb}</span>`); } });
  }
  // 🎨 ภาพประกอบประจำหมวด (วาดเอง · viewBox 120×100) ใช้ในการ์ดเด่น/กลาง/กว้าง
  const SH = '<ellipse cx="60" cy="92" rx="40" ry="5" fill="#000" opacity=".22"/>';
  const TOPIC_ART = {
    property: SH + '<path d="M22 50 60 20l38 30v40H22z" fill="#F4E7D3"/><path d="M14 54 60 16l46 38-6 6-40-33-40 33z" fill="#E0663F"/><path d="M60 16l46 38-6 6-40-33z" fill="#000" opacity=".12"/><rect x="50" y="62" width="20" height="28" rx="2" fill="#8A5A36"/><circle cx="66" cy="77" r="1.8" fill="#F5C04A"/><rect x="28" y="58" width="16" height="14" rx="1.5" fill="#9FD3EE" stroke="#fff" stroke-width="2"/><rect x="76" y="58" width="16" height="14" rx="1.5" fill="#9FD3EE" stroke="#fff" stroke-width="2"/><rect x="80" y="24" width="8" height="16" fill="#B84A2E"/><g transform="translate(92 70) rotate(-20)"><circle r="6" fill="none" stroke="#F5C04A" stroke-width="3"/><path d="M5 2h14M14 2v5M18 2v4" stroke="#F5C04A" stroke-width="3" stroke-linecap="round"/></g>',
    business: SH + '<rect x="20" y="40" width="80" height="50" rx="3" fill="#F4E7D3"/><path d="M16 26h88l-4 18H20z" fill="#2E6FB5"/>' + [0, 1, 2, 3, 4, 5, 6, 7].map(i => `<path d="M${18 + i * 11} 44h11v4q-5.5 5-11 0z" fill="${i % 2 ? '#fff' : '#E0663F'}"/>`).join('') + '<rect x="28" y="56" width="30" height="22" rx="2" fill="#9FD3EE" stroke="#fff" stroke-width="2"/><rect x="66" y="56" width="22" height="34" rx="2" fill="#8A5A36"/><rect x="40" y="16" width="40" height="12" rx="3" fill="#F5C04A"/><path d="M48 22h24" stroke="#8A5A36" stroke-width="2.4" stroke-linecap="round"/>',
    consumer: SH + '<path d="M30 38h60l-6 52H36z" fill="#E0663F"/><path d="M30 38h60l-2 12H32z" fill="#000" opacity=".12"/><path d="M45 44V32a15 15 0 0 1 30 0v12" fill="none" stroke="#8A3A22" stroke-width="4" stroke-linecap="round"/><g transform="translate(78 62) rotate(14)"><path d="M0 0h22l6 9-6 9H0z" fill="#F5C04A"/><circle cx="20" cy="9" r="2.2" fill="#fff"/><path d="M5 9h9" stroke="#8A5A36" stroke-width="2"/></g><path d="M44 66l8 8 16-16" fill="none" stroke="#fff" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
    court: SH + '<rect x="56" y="22" width="8" height="62" rx="2" fill="#C99A3A"/><rect x="38" y="82" width="44" height="8" rx="3" fill="#B0852E"/><path d="M22 34h76" stroke="#C99A3A" stroke-width="5" stroke-linecap="round"/><circle cx="60" cy="22" r="7" fill="#F5C04A"/><path d="M28 36 18 62h20zM92 36 82 62h20z" fill="none" stroke="#B0852E" stroke-width="2"/><path d="M14 62a14 6 0 0 0 28 0z" fill="#F5C04A"/><path d="M78 62a14 6 0 0 0 28 0z" fill="#F5C04A"/>',
    contract: SH + '<g transform="rotate(-6 60 55)"><rect x="30" y="16" width="56" height="72" rx="4" fill="#fff"/><path d="M40 30h36M40 40h36M40 50h28M40 60h32" stroke="#C9D3E0" stroke-width="3" stroke-linecap="round"/><path d="M40 74q6-8 10 0t10-2" fill="none" stroke="#2E6FB5" stroke-width="2.4" stroke-linecap="round"/></g><circle cx="84" cy="70" r="12" fill="#D9473B"/><circle cx="84" cy="70" r="7" fill="none" stroke="#fff" stroke-width="2" opacity=".7"/><g transform="translate(92 26) rotate(40)"><rect x="-4" y="0" width="8" height="40" rx="2" fill="#F5C04A"/><path d="M-4 40l4 9 4-9z" fill="#3A3A44"/></g>',
    public: SH + '<path d="M16 34 60 14l44 20z" fill="#E8DCC6"/><rect x="18" y="34" width="84" height="6" fill="#D6C7A8"/>' + [26, 44, 62, 80].map(x => `<rect x="${x}" y="42" width="10" height="38" fill="#F4ECDC"/><rect x="${x - 2}" y="40" width="14" height="4" fill="#D6C7A8"/>`).join('') + '<rect x="14" y="80" width="92" height="10" rx="2" fill="#C9B48E"/><circle cx="60" cy="26" r="4" fill="#C99A3A"/>',
    finance: SH + [0, 1, 2, 3].map(i => `<ellipse cx="42" cy="${84 - i * 9}" rx="20" ry="6" fill="${i % 2 ? '#E7B23C' : '#F5C04A'}"/><rect x="22" y="${78 - i * 9}" width="40" height="6" fill="${i % 2 ? '#E7B23C' : '#F5C04A'}"/>`).join('') + '<ellipse cx="42" cy="51" rx="20" ry="6" fill="#FFD976"/><g transform="translate(64 34) rotate(12)"><rect width="44" height="28" rx="4" fill="#7A57C8"/><rect y="7" width="44" height="6" fill="#3A2A6A"/><rect x="6" y="18" width="12" height="5" rx="1" fill="#F5C04A"/></g>',
    labor: SH + '<rect x="24" y="40" width="72" height="48" rx="6" fill="#8A5A36"/><rect x="24" y="40" width="72" height="16" rx="6" fill="#A06A40"/><path d="M48 40v-8a4 4 0 0 1 4-4h16a4 4 0 0 1 4 4v8" fill="none" stroke="#6A4428" stroke-width="5"/><rect x="54" y="52" width="12" height="9" rx="2" fill="#F5C04A"/><path d="M76 24a14 12 0 0 1 28 0v3H76z" fill="#F5C04A"/><rect x="72" y="26" width="36" height="5" rx="2.5" fill="#E7A21F"/>',
    digital: SH + '<rect x="24" y="24" width="72" height="48" rx="5" fill="#2A3A55"/><rect x="29" y="29" width="62" height="38" rx="2" fill="#5FB3E8"/><path d="M16 74h88l-6 10H22z" fill="#C9D3E0"/><rect x="50" y="40" width="20" height="16" rx="3" fill="#F5C04A"/><path d="M54 40v-4a6 6 0 0 1 12 0v4" fill="none" stroke="#F5C04A" stroke-width="3"/><circle cx="60" cy="48" r="2.4" fill="#2A3A55"/>',
    ip: SH + '<path d="M60 14a24 24 0 0 0-14 43.5V68h28V57.5A24 24 0 0 0 60 14z" fill="#FFD976"/><path d="M60 14a24 24 0 0 1 14 43.5V68H64z" fill="#F5C04A"/><rect x="47" y="70" width="26" height="6" rx="2" fill="#9AA6B8"/><rect x="50" y="78" width="20" height="6" rx="2" fill="#7E8A9C"/><text x="60" y="47" text-anchor="middle" font-size="20" font-weight="800" fill="#B87A12">©</text><path d="M28 30l-8-4M92 30l8-4M24 50h-9M96 50h9" stroke="#F5C04A" stroke-width="3" stroke-linecap="round"/>',
    tax: SH + '<path d="M32 14h46v72l-6-4-6 4-6-4-6 4-6-4-6 4-6-4-4 4z" fill="#fff"/><path d="M40 28h30M40 38h30M40 48h20" stroke="#C9D3E0" stroke-width="3" stroke-linecap="round"/><text x="68" y="68" text-anchor="end" font-size="14" font-weight="800" fill="#2E8A5A">฿</text><rect x="70" y="46" width="32" height="42" rx="5" fill="#3A8A64"/><rect x="75" y="51" width="22" height="9" rx="2" fill="#CFF0DE"/>' + [0, 1, 2].map(r => [0, 1, 2].map(c => `<rect x="${75 + c * 8}" y="${64 + r * 7}" width="6" height="5" rx="1" fill="#fff" opacity=".85"/>`).join('')).join(''),
  };
  const ART_C = { property: '#E0663F', business: '#2E6FB5', consumer: '#E0663F', court: '#C99A3A', contract: '#7A57C8', public: '#B0852E', finance: '#7A57C8', labor: '#A06A40', digital: '#2E8FC8', ip: '#E7A21F', tax: '#3A8A64' };
  const ART_RX = [[/แรงงาน|ลูกจ้าง|ประกันสังคม|เงินทดแทน/, 'labor'], [/ศาล|วิธีพิจารณา|อนุญาโต|ล้มละลาย/, 'court'], [/อาคารชุด|ที่ดิน|จัดสรร|เช่า|ผังเมือง|ควบคุมอาคาร/, 'property'], [/ผู้บริโภค|ขายตรง|สินค้า|ราคา/, 'consumer'],
    [/คอมพิวเตอร์|ไซเบอร์|ข้อมูลส่วนบุคคล|อิเล็กทรอนิกส์|ดิจิทัล/, 'digital'], [/ลิขสิทธิ์|เครื่องหมาย|สิทธิบัตร/, 'ip'], [/ภาษี|ประมวลรัษฎากร|สรรพากร/, 'tax'], [/ประกัน|ธนาคาร|สถาบันการเงิน|ดอกเบี้ย|หลักทรัพย์|เงินกู้/, 'finance'],
    [/บริษัท|ห้างหุ้นส่วน|การค้า|พาณิชย์|ทะเบียน/, 'business'], [/แพ่ง|สัญญา/, 'contract'], [/สาธารณสุข|ปกครอง|อาญา|รัฐธรรมนูญ|ราชการ/, 'public']];
  const artKey = l => ART_RX.find(([r]) => r.test(l.title || ''))?.[1] || (l.topics || []).find(k => TOPIC_ART[k]) || 'contract';
  async function viewHome(tok) {
    document.title = 'คลังกฎหมาย · Vellum Legal Library';
    const last = store.d.last, nSaved = Object.keys(store.d.laws).length + Object.values(store.d.secs).filter(x => x.saved).length,
      nHl = Object.values(store.d.secs).reduce((n, x) => n + (x.hl?.length || 0), 0), nNote = Object.values(store.d.secs).filter(x => x.note).length;
    $main.innerHTML = `
      <section class="lb-hero3">
        <div class="lb-hero3-t">
          <p class="lb-eyebrow3"><span class="lb-nv-i" aria-hidden="true"><svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H9v16H5.5A1.5 1.5 0 0 1 4 18.5z" class="a"/><path d="M9 4h4v16H9z"/><path d="m14.2 5.3 3.3-.9 2.8 14.9-3.3.9z"/></svg></span>คลังกฎหมาย Vellum</p>
          <h1>มีปัญหาเรื่องอะไร?<span>เล่ามาเป็นภาษาคนได้เลย</span></h1>
          <p class="lb-hero3-s">เราหาให้ทั้ง <b>คู่มือภาษาง่าย</b> และ <b>มาตราจริง</b> ที่เกี่ยวข้อง · หรือพิมพ์ชื่อกฎหมาย/เลขมาตราก็ได้</p>
          ${searchForm()}
          <div class="lb-try3">${[['<rect x="3.5" y="7" width="17" height="10" rx="2.5"/><circle cx="12" cy="12" r="2.3"/>', 'นายจ้างไม่จ่ายโอที'], ['<path d="M4 11 12 4.5 20 11M6.5 9.5V19h11V9.5"/><path d="M10.5 19v-5h3v5"/>', 'เจ้าของหอไม่คืนเงินประกัน'], ['<path d="M12 3.5 20 7v5.2c0 4.3-3.3 7.4-8 8.8-4.7-1.4-8-4.5-8-8.8V7z"/><path d="M12 8.5v4M12 15.6v.1"/>', 'โดนหลอกโอนเงิน'], ['<path d="M3.5 12.5 7 9l3 1.5 3-2.5 3.5.5 4 3.5-4 4-2-1.5-2 1.5-2.5-2-2.5 1.5z"/>', 'เพื่อนยืมเงินไม่คืน'], ['<path d="M3.5 4.5h2.2l2 10.5h10l1.8-7.5H7"/><circle cx="9.5" cy="19" r="1.3"/><circle cx="16.5" cy="19" r="1.3"/>', 'ซื้อของออนไลน์ได้ของปลอม'], ['<path d="M12 4v15M7 19h10M5 8h14M5 8l-2.5 5.5a2.5 2.5 0 0 0 5 0zM19 8l-2.5 5.5a2.5 2.5 0 0 0 5 0z"/>', 'ปพพ มาตรา 420']].map(([i, x]) => `<a href="/library?q=${encodeURIComponent(x)}" data-nav><svg class="lb-try-i" viewBox="0 0 24 24" aria-hidden="true">${i}</svg>${esc(x)}</a>`).join('')}</div>
          <button type="button" class="lb-explore" onclick="document.getElementById('lb-topics')?.scrollIntoView({behavior:'smooth',block:'start'})"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/></svg>สำรวจหมวดหมู่</button>
        </div>
        <div class="lb-hero3-m" aria-hidden="true">${window.VCMascot ? VCMascot.svg('point+smile+mag+bob', 170) : ''}<span class="lb-bub">พิมพ์มาได้เลย<br>เดี๋ยวช่วยหาให้!</span></div>
      </section>
      <div class="lb-kpi" data-kpi aria-label="ภาพรวมคลังกฎหมาย"><div class="lb-kpi-i is-or"><span class="lb-kpi-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5c2.7-1 5.4-1 8 .8 2.6-1.8 5.3-1.8 8-.8V19c-2.7-1-5.4-1-8 .8-2.6-1.8-5.3-1.8-8-.8zM12 6.3v13.5"/></svg></span><b data-k1>–</b><small>ฉบับในคลัง</small></div><div class="lb-kpi-i is-bl"><span class="lb-kpi-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.8"/><rect x="13" y="4" width="7" height="7" rx="1.8"/><rect x="4" y="13" width="7" height="7" rx="1.8"/><rect x="13" y="13" width="7" height="7" rx="1.8"/></svg></span><b data-k2>–</b><small>หมวดกฎหมาย</small></div><div class="lb-kpi-i is-ok"><span class="lb-kpi-ic"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5 19 6v5.5c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6z"/><path d="m8.8 12 2.2 2.2 4.3-4.5"/></svg></span><b data-k3>–</b><small>ยืนยันที่มาแล้ว</small><i class="lb-kpi-bar" aria-hidden="true"><i data-kb></i></i></div></div>
      ${tipCard()}
      <div class="lb-trust lb-feat" data-trust>
        <div class="lb-f lb-f-gold"><span class="lb-f-art" aria-hidden="true"><i class="lb-f-halo"></i><svg viewBox="0 0 72 72" class="lb-f-svg"><defs><linearGradient id="fgG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE7A8"/><stop offset=".45" stop-color="#F5BE4C"/><stop offset="1" stop-color="#C98410"/></linearGradient><linearGradient id="fgD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#F4E6D1"/></linearGradient></defs><ellipse cx="38" cy="64" rx="20" ry="3.4" fill="rgba(150,90,20,.18)"/><g transform="rotate(-10 18 34)"><rect x="6" y="18" width="22" height="30" rx="3.5" fill="url(#fgD)" stroke="#E9CFA6"/><path d="M10.5 25h13M10.5 29.5h13M10.5 34h9" stroke="#D4B88E" stroke-width="1.6" stroke-linecap="round"/></g><path d="M38 12v44" stroke="url(#fgG)" stroke-width="4" stroke-linecap="round"/><path d="M22 20h32" stroke="url(#fgG)" stroke-width="3.6" stroke-linecap="round"/><circle cx="38" cy="12" r="4" fill="url(#fgG)"/><path d="M24 21 17.5 36M24 21l6.5 15M52 21l-6.5 15M52 21l6.5 15" stroke="#C98410" stroke-width="1.3"/><path d="M15.5 36h17a8.5 5.5 0 0 1-17 0zM43.5 36h17a8.5 5.5 0 0 1-17 0z" fill="url(#fgG)"/><path d="M27 58h22a3 3 0 0 0-3-4H30a3 3 0 0 0-3 4z" fill="url(#fgG)"/><path d="M36.3 14v40" stroke="#fff" stroke-opacity=".55" stroke-width="1.2" stroke-linecap="round"/></svg></span><span class="lb-f-t"><b data-n>—</b><em>ฉบับในคลัง</em><small>ตัวบทจากกฤษฎีกา</small></span></div>
        <div class="lb-f lb-f-mint"><span class="lb-f-art" aria-hidden="true"><i class="lb-f-halo"></i><svg viewBox="0 0 72 72" class="lb-f-svg"><defs><linearGradient id="fsG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8FE3B8"/><stop offset=".5" stop-color="#2FB57A"/><stop offset="1" stop-color="#178257"/></linearGradient><linearGradient id="fsD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#E3F3EA"/></linearGradient></defs><ellipse cx="34" cy="64" rx="19" ry="3.4" fill="rgba(20,110,70,.18)"/><g transform="rotate(10 54 34)"><rect x="42" y="18" width="22" height="30" rx="3.5" fill="url(#fsD)" stroke="#BFE3CF"/><path d="M46.5 25h13M46.5 29.5h13M46.5 34h9" stroke="#9CCFB3" stroke-width="1.6" stroke-linecap="round"/><circle cx="57" cy="41.5" r="3" fill="none" stroke="#2FB57A" stroke-width="1.5"/></g><path d="M33 8 52 15v13.5c0 13-8.3 22-19 26.5-10.7-4.5-19-13.5-19-26.5V15z" fill="url(#fsG)"/><path d="M33 13.5 47 18.6v10c0 9.8-6 16.6-14 20.4-8-3.8-14-10.6-14-20.4v-10z" fill="#fff" fill-opacity=".18"/><path d="m24.5 30.5 6 6 11.5-12" fill="none" stroke="#fff" stroke-width="4.4" stroke-linecap="round" stroke-linejoin="round"/><path d="M19 17.5c3-1.4 6-2.4 9-3.3" stroke="#fff" stroke-opacity=".6" stroke-width="2" stroke-linecap="round"/></svg></span><span class="lb-f-t"><b>ทุกฉบับ</b><em>บอกที่มา</em><small>ระบุแหล่งและวันที่</small></span></div>
        <div class="lb-legend" aria-label="ความหมายของสถานะ">
          <span class="lb-st in_force">มีผลใช้บังคับ</span><span class="lb-st not_yet_in_force">ยังไม่ถึงวันใช้</span><span class="lb-st repealed">ถูกยกเลิก</span><span class="lb-st unverified">ยังไม่ยืนยัน</span>
        </div>
      </div>
      <div data-learn></div>
      ${last || nSaved || nHl || nNote ? `<div class="lb-mine">
        ${last ? `<a class="lb-resume" href="/library/${esc(last.slug)}#${esc(keyId(last.key))}" data-nav>
          <span class="lb-rs-ic" aria-hidden="true">${ic('<path d="M4 5.5C6.5 4.3 9.3 4.3 12 6c2.7-1.7 5.5-1.7 8-.5V19c-2.5-1.2-5.3-1.2-8 .5-2.7-1.7-5.5-1.7-8-.5z"/><path d="M12 6v13.5"/>')}</span>
          <span class="lb-rs-t"><small>อ่านต่อจากครั้งก่อน${last.at ? ` · ${esc(agoTh(last.at))}` : ''}</small><b data-lt></b>${last.number ? '<em data-ln></em>' : ''}</span><i aria-hidden="true">${ic('<path d="m10 7 5 5-5 5"/>')}</i></a>` : ''}
        ${nSaved || nHl || nNote ? `<a class="lb-resume alt" href="/library?saved=1" data-nav>
          <span class="lb-rs-ic" aria-hidden="true">${ic('<path d="M7 3.5h10a1 1 0 0 1 1 1V21l-6-4-6 4V4.5a1 1 0 0 1 1-1z"/>')}</span>
          <span class="lb-rs-t"><small>บันทึกของฉัน</small><span class="lb-rs-n">${[[nSaved, 'บันทึก'], [nHl, 'ไฮไลต์'], [nNote, 'โน้ต']].map(([n, t]) => `<span${n ? '' : ' class="z"'}><b>${toTh(n)}</b>${t}</span>`).join('')}</span></span><i aria-hidden="true">${ic('<path d="m10 7 5 5-5 5"/>')}</i></a>` : ''}
      </div>` : ''}
      <section class="lb-sec lb-sec-x"><h2>กฎหมายที่ใช้บ่อย <small>เรียงตามความนิยม</small></h2><div class="lb-cards lb-shelf" data-popular>${'<span class="sk" style="height:108px"></span>'.repeat(4)}</div></section>
      <section class="lb-sec lb-sec-x" id="lb-topics"><h2>เลือกตามหมวด <small data-tn></small></h2><div class="lb-topics2 lb-tx" data-topics></div></section>
      <section class="lb-sec lb-sec-x"><h2>ประเภทกฎหมาย</h2><div class="lb-quick lb-seg" data-types role="tablist" aria-label="ประเภทกฎหมาย"></div></section>
      <section class="lb-sec lb-sec-x"><h2>เพิ่มเข้าคลังล่าสุด <a class="lb-more" href="/library?browse=1" data-nav>ดูทั้งหมด ›</a></h2><ul class="lb-list lb-lx" data-latest>${skRows(5)}</ul></section>`;
    if (last) { $main.querySelector('[data-lt]').textContent = last.title; const ln = $main.querySelector('[data-ln]'); if (ln) ln.textContent = last.number; }
    bindSearch();
    if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) { const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' }); $main.querySelectorAll('.lb-sec, .lb-kpi, .lb-mine').forEach(el => { el.classList.add('lb-rv'); io.observe(el); }); }
    // การ์ด "เรียนรู้" — แสดงเมื่อมีคู่มือที่เผยแพร่แล้ว (แอดมินเห็นฉบับร่างด้วย)
    fetch('/api/guides', { credentials: 'same-origin' }).then(r => r.ok ? r.json() : null).then(g => {
      const box = $main.querySelector('[data-learn]');
      if (tok !== viewToken || !box || !g?.items?.length) return;
      box.innerHTML = `<a class="lb-learn" href="/guide"><span class="lb-learn-ic" aria-hidden="true">📘</span><span class="t"><b>ไม่ถนัดอ่านตัวบท? เรียนรู้แบบภาษาง่าย</b>
        <small>${esc(g.items.slice(0, 3).map(x => x.title).join(' · '))}</small></span><i aria-hidden="true">›</i></a>`;
    }).catch(() => {});
    try {
      const d = await api('/home');
      if (tok !== viewToken) return;
      const q = sel => $main.querySelector(sel);
      q('[data-n]').textContent = toTh(d.total.laws);
      { const cnt = (el, to) => { if (!el) return; const t0 = performance.now(), run = t => { const k = Math.min(1, (t - t0) / 800); el.textContent = toTh(Math.round(to * (1 - Math.pow(1 - k, 3)))); if (k < 1) requestAnimationFrame(run); }; matchMedia('(prefers-reduced-motion: reduce)').matches ? el.textContent = toTh(to) : requestAnimationFrame(run); };
        cnt(q('[data-k1]'), +d.total.laws || 0); cnt(q('[data-k2]'), d.topics.length); cnt(q('[data-k3]'), +d.total.verified || 0); const kb = q('[data-kb]'); if (kb) requestAnimationFrame(() => { kb.style.width = Math.round(100 * (+d.total.verified || 0) / Math.max(1, +d.total.laws || 0)) + '%'; }); }
      const TYPE_IC = { act: '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M10 12h5M10 16h5"/>', code: '<path d="M5 4.5h11a3 3 0 0 1 3 3V20H8a3 3 0 0 1-3-3z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>', royal_ordinance: '<path d="M12 3l2.5 5 5.5.8-4 3.9.9 5.5L12 15.6 7.1 18.2 8 12.7 4 8.8 9.5 8z"/>', constitution: '<path d="M12 3l8 4v2H4V7zM6 10v7M10 10v7M14 10v7M18 10v7M4 20h16"/>' };
      const allN = d.docTypes.reduce((a, t) => a + (t.n || 0), 0);
      q('[data-types]').innerHTML = `<a class="lb-chip on" href="/library?browse=1" data-nav role="tab" aria-selected="true"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4" y="4" width="7" height="7" rx="1.6"/><rect x="13" y="4" width="7" height="7" rx="1.6"/><rect x="4" y="13" width="7" height="7" rx="1.6"/><rect x="13" y="13" width="7" height="7" rx="1.6"/></svg>ทั้งหมด<span class="n">${toTh(allN)}</span></a>`
        + d.docTypes.map(t => `<a class="lb-chip" href="/library?type=${esc(t.key)}" data-nav role="tab" aria-selected="false"><svg viewBox="0 0 24 24" aria-hidden="true">${TYPE_IC[t.key] || TYPE_IC.act}</svg>${esc(t.label)}<span class="n">${toTh(t.n)}</span></a>`).join('');
      q('[data-types]').addEventListener('click', e => { const a = e.target.closest('.lb-chip'); if (!a) return; q('[data-types]').querySelectorAll('.lb-chip').forEach(x => { x.classList.toggle('on', x === a); x.setAttribute('aria-selected', String(x === a)); }); });
      // หมวด: เรียงตามจำนวน → หมวดใหญ่สุดเป็นการ์ดเด่นเต็มแถว · ที่เหลือ 2 คอลัมน์ · ถ้าเหลือเศษ ใบสุดท้ายกว้างเต็มแถว
      const tps = [...d.topics].sort((a, b) => (b.n || 0) - (a.n || 0));
      const tIc = k => `<svg viewBox="0 0 24 24" aria-hidden="true">${TOPIC_IC[k] || TOPIC_IC.contract}</svg>`;
      q('[data-tn]').textContent = tps.length ? `${toTh(tps.length)} หมวด` : '';
      // Bento: [0] เด่น · [1,2] กลาง · [3] กว้าง · ที่เหลือกะทัดรัด (ถ้าเหลือเศษ ใบท้ายกว้าง) — สีประจำหมวดใช้แค่ไอคอน/ลายจาง
      // จอคอม: เด่น 2×2 + กลาง 2 ใบ (สูง 2 แถว) แล้วที่เหลือเรียงแถวละ 4 ใบเท่ากัน · แถวสุดท้ายถ้าไม่เต็มให้ใบท้ายขยายเติมเต็ม (ไม่มีใบโดดยาวเต็มจอ)
      const dSpan = i => { const R = tps.length - 3, r = R % 4, j = i - 3; if (i < 3 || !r || j < R - r) return ''; const p = j - (R - r); return r === 1 ? '4' : r === 2 ? '2' : (p === 0 ? '2' : '1'); };
      const nC = Math.max(0, tps.length - 4), lastWide = nC % 2 === 1; const tTot = tps.reduce((x, t) => x + (t.n || 0), 0) || 1, tMax = tps[0]?.n || 1;
      q('[data-topics]').innerHTML = tps.length ? tps.map((t, i) => { const [c, , ex] = TOPIC_LOOK[t.key] || ['#4A5A73', '📘', ''];
        const k = i === 0 ? 'feat' : i <= 2 ? 'med' : i === 3 || (lastWide && i === tps.length - 1) ? 'wide' : 'cmp';
        const art = TOPIC_ART[t.key] ? `<span class="lb-tc-art" aria-hidden="true"><svg viewBox="0 0 120 100">${TOPIC_ART[t.key]}</svg></span>` : '';
        return `<a class="lb-topic3 lb-tc lb-b-${k}${art ? ' has-art' : ''}" href="/library?topic=${esc(t.key)}" data-nav data-ds="${dSpan(i)}" style="--tc:${c};--i:${i}">${art}<span class="lb-tc-wm" aria-hidden="true">${tIc(t.key)}</span><span class="lb-tc-ic">${tIc(t.key)}</span><span class="lb-topic3-b"><b>${esc(t.label)}</b>${ex ? `<small>${esc(ex)}</small>` : ''}<span class="lb-tc-meta"><span class="lb-topic3-n">${toTh(t.n)} ฉบับ</span>${k === 'feat' ? `<em class="lb-tc-pct">${toTh(Math.round(t.n * 100 / tTot))}% ของคลัง</em>` : ''}</span><span class="lb-tc-bar" aria-hidden="true"><i style="--w:${Math.max(6, Math.round(t.n * 100 / tMax))}%"></i></span></span>${k === 'feat' ? '<span class="lb-tc-go">สำรวจหมวดนี้ <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M13 6.5l5.5 5.5-5.5 5.5"/></svg></span>' : '<i class="lb-tc-chev" aria-hidden="true"></i>'}</a>`; }).join('') : '<p class="lb-empty">ยังไม่มีหมวดหมู่</p>';
      { const box = q('[data-topics]'), more = tps.length - 4; let open = false; try { open = localStorage.getItem('lbTopicsOpen') === '1'; } catch {}
        if (more > 1) { box.classList.toggle('lb-tx-cut', !open);
          const b = document.createElement('button'); b.type = 'button'; b.className = 'lb-tx-more';
          const paint = () => { const o = !box.classList.contains('lb-tx-cut'); b.setAttribute('aria-expanded', String(o)); b.innerHTML = (o ? 'ย่อหมวดหมู่' : `ดูอีก ${toTh(more)} หมวด`) + '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'; };
          b.onclick = () => { const o = box.classList.toggle('lb-tx-cut'); try { localStorage.setItem('lbTopicsOpen', o ? '' : '1'); } catch {} paint(); if (o) box.scrollIntoView({ behavior: 'smooth', block: 'start' }); };
          paint(); box.after(b); } }
      q('[data-popular]').innerHTML = d.popular.length ? d.popular.slice(0, 8).map(bookCard).join('') : '<p class="lb-empty">คลังยังว่าง</p>';
      setTimeout(() => markCounts($main), 0);
      setTimeout(() => loadThumbs($main, tok), 120);
      q('[data-latest]').innerHTML = d.latest.length ? d.latest.map(l => { const at = +new Date(l.createdAt || 0), fresh = at && Date.now() - at < 7 * 864e5; return lawRow(l).replace(/(<span class="lb-row-t">)พระราชบัญญัติ\s*/, '$1พ.ร.บ. ').replace(/(<span class="lb-row-t">)พระราชกำหนด\s*/, '$1พ.ร.ก. ').replace('<span class="lb-brow-g"', (at ? `<span class="m-add${fresh ? ' is-new' : ''}">${fresh ? 'ใหม่ · ' : ''}เพิ่ม ${esc(agoTh(at))}</span>` : '') + '<span class="lb-brow-g"'); }).join('') : '<li class="lb-empty">คลังยังว่าง แอดมินนำเข้าข้อมูลได้ที่หน้า "จัดการข้อมูล"</li>';
    } catch (e) { if (tok === viewToken) $main.querySelector('[data-latest]').innerHTML = `<li>${errBox(e)}</li>`; }
  }

  // ---------- ผลการค้นหา: ชื่อกฎหมาย + มาตราที่ตรง + คำในเนื้อหา ----------
  function markWords(text, words, q) {
    let h = esc(text); const list = [q.replace(/\s+/g, ''), ...(words || [])].filter(w => w && w.length > 1).sort((x, y) => y.length - x.length);
    for (const w of list) { const re = new RegExp(esc(w).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'g'); if (re.test(h)) { h = h.replace(re, m => `<mark>${m}</mark>`); break; } }
    return h;
  }
  async function askGuides(tok, q) {
    const box = $main.querySelector('[data-ask]'); if (!box) return;
    box.innerHTML = `<section class="lb-ask"><div class="lb-ask-h"><span class="lb-ask-m" aria-hidden="true">${window.VCMascot ? VCMascot.svg('inspect', 56) : '🔎'}</span><div><b>กำลังหาคำตอบให้…</b></div></div><span class="sk" style="height:70px"></span></section>`;
    let d; try { const r = await fetch('/api/guides/ask?q=' + encodeURIComponent(q), { credentials: 'same-origin' }); d = await r.json(); } catch { box.innerHTML = ''; return; }
    if (tok !== viewToken) return;
    if (!d.guides?.length) { box.innerHTML = ''; return; }
    const short = t => t.replace(/\s*\(.*$/, '').replace(/^พระราชบัญญัติ/, 'พ.ร.บ.').replace(/^พระราชกำหนด/, 'พ.ร.ก.').replace(/^ประมวลกฎหมายแพ่งและพาณิชย์$/, 'ป.พ.พ.').replace(/^ประมวลกฎหมายอาญา$/, 'ป.อ.').replace(/\s*พ\.ศ\..*$/, '');
    box.innerHTML = `<section class="lb-ask">
      <div class="lb-ask-h"><span class="lb-ask-m" aria-hidden="true">${window.VCMascot ? VCMascot.svg('happy', 56) : '😊'}</span><div><b>น่าจะเป็นเรื่องนี้</b>${d.terms?.length ? `<small>เข้าใจว่าคุณถามเรื่อง: ${d.terms.slice(0, 4).map(esc).join(' · ')}</small>` : ''}</div></div>
      <div class="lb-ask-g">${d.guides.slice(0, 4).map((g, i) => `<a class="lb-ask-c${i ? '' : ' top'}" href="/guide/${esc(g.slug)}"><small>${esc(g.categoryIcon || '📘')} คู่มือภาษาง่าย · ${esc(g.category)}</small><b>${esc(g.title)}</b><span>อ่านคู่มือ ›</span></a>`).join('')}</div>
      ${d.secs?.length ? `<div class="lb-ask-s"><span>⚖️ มาตราที่คู่มือเหล่านี้อ้าง:</span>${d.secs.map(x => `<a href="/library?q=${encodeURIComponent(short(x.law) + ' มาตรา ' + x.sec)}" data-nav>${esc(short(x.law))} ม.${esc(toTh(x.sec))}</a>`).join('')}</div>` : ''}
      ${d.total > 4 ? `<a class="lb-ask-more" href="/guide?q=${encodeURIComponent(q)}">ดูคู่มือที่เกี่ยวข้องเพิ่มเติม ›</a>` : ''}</section>`;
  }
  async function viewSearch(tok, q) {
    document.title = q + ' · ค้นหา · คลังกฎหมาย';
    const pq = parseQuery(q);
    $main.innerHTML = `${searchForm(q, false)}
      <div class="lb-res" data-res><div data-best></div><div data-ask></div>
        <section class="lb-sec"><h2>กฎหมายที่ชื่อตรง <small data-c1></small></h2><ul class="lb-list" data-laws>${skRows(3)}</ul></section>
        <section class="lb-sec"><h2 data-h2>มาตราที่เกี่ยวข้อง <small data-c2></small></h2><div class="lb-hits" data-hits>${'<span class="sk" style="height:96px;margin-bottom:10px"></span>'.repeat(3)}</div></section>
      </div>`;
    bindSearch();
    const qs = sel => $main.querySelector(sel);
    const lawsP = pq.name ? api('/laws?q=' + encodeURIComponent(pq.name)).catch(e => ({ err: e })) : Promise.resolve({ items: [], total: 0 });
    const hitsP = api('/search?q=' + encodeURIComponent(pq.sec ? 'มาตรา ' + pq.sec : q)).catch(e => ({ err: e }));
    if (!pq.sec) askGuides(tok, q);
    const [laws, hits] = await Promise.all([lawsP, hitsP]);
    if (tok !== viewToken) return;
    // ตรงที่สุด: ชื่อกฎหมาย + มาตรา → เปิดไปที่มาตรานั้นเลย
    if (pq.sec && pq.name && laws.items?.length) {
      const l = laws.items[0];
      qs('[data-best]').innerHTML = `<a class="lb-best" href="/library/${esc(l.slug)}#${esc(keyId(pq.sec))}" data-nav><small>ตรงที่สุด</small><b></b><span>มาตรา ${esc(toTh(pq.sec))} ›</span></a>`;
      qs('[data-best] b').textContent = l.title;
    }
    if (laws.err) qs('[data-laws]').innerHTML = `<li>${errBox(laws.err)}</li>`;
    else { qs('[data-c1]').textContent = toTh(laws.total || 0) + ' ฉบับ'; setTimeout(() => markCounts($main), 0); qs('[data-laws]').innerHTML = laws.items.length ? laws.items.slice(0, 8).map(lawRow).join('') : '<li class="lb-empty">ไม่มีกฎหมายที่ชื่อตรงกับคำค้น</li>'; }
    if (hits.err) { qs('[data-hits]').innerHTML = errBox(hits.err); return; }
    // ค้น "ชื่อ + มาตรา": เหลือเฉพาะมาตราของกฎหมายที่ชื่อตรง (ถ้ามี)
    if (pq.sec && pq.name && laws.items?.length) { const ok = new Set(laws.items.map(l => l.slug)); const f = hits.items.filter(h => ok.has(h.slug)); if (f.length) hits.items = f; }
    if (hits.mode === 'section') qs('[data-h2]').firstChild.textContent = `มาตรา ${toTh(pq.sec)} ในกฎหมายแต่ละฉบับ `;
    qs('[data-c2]').textContent = hits.items.length ? toTh(hits.items.length) + (hits.items.length >= 40 ? '+' : '') + ' มาตรา' : '';
    qs('[data-hits]').innerHTML = hits.items.length ? hits.items.map(h => `<a class="lb-hit" href="/library/${esc(h.slug)}#${esc(keyId(h.key))}" data-nav>
        <span class="lb-hit-h"><b>${esc(h.number)}</b><span>${esc(h.title)}</span>${status(h.status, h.statusLabel)}</span>
        <span class="lb-hit-b">${markWords(h.excerpt, hits.words, q)}</span></a>`).join('')
      : `<p class="lb-empty">ไม่พบมาตราที่มีคำนี้ ลองใช้คำที่สั้นลง หรือค้นเป็นเลขมาตรา เช่น "มาตรา 420"</p>`;
  }

  // ---------- บันทึกของฉัน ----------
  function viewSaved(tok) {
    document.title = 'บันทึกของฉัน · คลังกฎหมาย';
    const laws = Object.values(store.d.laws).sort((a, b) => b.at - a.at), secs = Object.values(store.d.secs).sort((a, b) => b.at - a.at);
    const card = x => `<li class="lb-sv" data-k="${esc(x.slug + '#' + x.key)}"><a href="/library/${esc(x.slug)}#${esc(keyId(x.key))}" data-nav>
        <span class="lb-sv-h"><b>${esc(toTh(x.num || ''))}</b><span>${esc(x.title || '')}</span></span>
        ${x.hl?.length ? `<span class="lb-sv-q">${x.hl.map(h => `<mark class="c${esc(h.c)}">${esc(h.t || '')}</mark>`).join(' … ')}</span>` : ''}
        ${x.note ? `<span class="lb-sv-n">${esc(x.note)}</span>` : ''}
        <span class="lb-sv-tag">${x.saved ? '★ บันทึก' : ''}${x.hl?.length ? ` · ไฮไลต์ ${toTh(x.hl.length)}` : ''}${x.note ? ' · โน้ต' : ''}</span></a></li>`;
    let gS = 0, gQ = 0; try { gS = (JSON.parse(localStorage.getItem('gdSaved') || '[]') || []).length; gQ = (JSON.parse(localStorage.getItem('gdQs') || '[]') || []).length; } catch {}
    const nHl = secs.reduce((n, x) => n + (x.hl?.length || 0), 0), nNote = secs.filter(x => x.note).length;
    const M = (m, z) => window.VCMascot ? VCMascot.svg(m, z) : '';
    const empty = (mood, title, steps) => `<div class="lb-mempty"><span aria-hidden="true">${M(mood, 84)}</span><div><b>${title}</b><ol>${steps.map(t => `<li>${t}</li>`).join('')}</ol></div></div>`;
    $main.innerHTML = `<div class="lb-browse-h2 lb-mine-h"><span class="lb-browse-m" aria-hidden="true">${M('happy', 72)}</span>
        <div><h1>ของฉันในคลังกฎหมาย</h1><p>กฎหมาย มาตรา ไฮไลต์ และโน้ตที่คุณเก็บไว้ · อยู่ในเครื่องนี้เท่านั้น ไม่ต้องล็อกอิน</p></div></div>
      <div class="lb-mstat">
        <div style="--tc:#2F6FB5"><span>📚</span><b>${(laws.length)}</b><small>กฎหมายที่บันทึก</small></div>
        <div style="--tc:#D9731A"><span>⭐</span><b>${(secs.filter(x => x.saved).length)}</b><small>มาตราที่บันทึก</small></div>
        <div style="--tc:#C99512"><span>🖍️</span><b>${(nHl)}</b><small>ไฮไลต์</small></div>
        <div style="--tc:#23946B"><span>📝</span><b>${(nNote)}</b><small>โน้ต</small></div>
        <a href="/guide?mine=saved" style="--tc:#7A3E9D"><span>🎓</span><b>${(gS + gQ)}</b><small>จากหน้าเรียนรู้ ›</small></a>
      </div>
      <section class="lb-sec"><h2>📚 กฎหมายที่บันทึก <small>${toTh(laws.length)}</small></h2>
        ${laws.length ? `<ul class="lb-list">${laws.map(l => lawRow({ slug: l.slug, title: l.title, docTypeLabel: 'บันทึกเมื่อ ' + thDate(l.at) })).join('')}</ul>`
          : empty('curious', 'ยังไม่มีกฎหมายที่บันทึก', ['เปิดกฎหมายที่สนใจจาก <a href="/library?browse=1" data-nav>ชั้นหนังสือ</a>', 'กดปุ่ม <b>☆ บันทึกกฎหมายนี้</b> ใต้ชื่อกฎหมาย', 'กลับมาเปิดจากหน้านี้ได้ทุกเมื่อ'])}</section>
      <section class="lb-sec"><h2>⭐ มาตรา ไฮไลต์ และโน้ต <small>${toTh(secs.length)}</small></h2>
        ${secs.length ? `<ul class="lb-svs">${secs.map(card).join('')}</ul>`
          : empty('point+smile+pen+bob', 'ยังไม่มีมาตราที่เก็บไว้', ['แตะ<b>เลขมาตรา</b>ในหน้าอ่านกฎหมาย', 'เลือก <b>บันทึก</b> · <b>ไฮไลต์</b> ข้อความ · หรือเขียน <b>โน้ต</b>', 'ทุกอย่างจะมารวมอยู่ตรงนี้'])}</section>
      <p class="lb-mine-tip"><i aria-hidden="true"></i><span><b>เก็บไว้ในเครื่องนี้เท่านั้น</b>ล้างข้อมูลเบราว์เซอร์หรือเปลี่ยนเครื่องแล้ว ของที่บันทึกไว้จะหายไป</span></p>`;
  }

  // ---------- รายการทั้งหมด ----------
  async function viewBrowse(tok, sp) {
    document.title = 'กฎหมายทั้งหมด · คลังกฎหมาย';
    if (!meta) { try { meta = await api('/meta'); } catch (e) { $main.innerHTML = errBox(e); return; } }
    const cur = k => sp.get(k) || '';
    const opt = (obj, val, all) => `<option value="">${all}</option>` + Object.entries(obj).map(([k, v]) => `<option value="${esc(k)}"${k === val ? ' selected' : ''}>${esc(v)}</option>`).join('');
    $main.innerHTML = `
      <div class="lb-browse-h2"><span class="lb-browse-m" aria-hidden="true">${window.VCMascot ? VCMascot.svg('wave', 72) : '📚'}</span>
        <div><h1>ชั้นหนังสือกฎหมาย</h1><p>หยิบฉบับที่ต้องการ · ป้าย <b>📘</b> บอกว่ามีคู่มือภาษาง่ายอธิบายกี่เรื่อง</p></div><span class="lb-count" data-count></span></div>
      <form class="lb-filters" data-f>
        <input name="q" type="search" placeholder="🔎 ค้นชื่อกฎหมาย เช่น แรงงาน หอพัก" value="${esc(cur('q'))}" maxlength="100" aria-label="ค้นชื่อกฎหมาย">
        <select name="type" aria-label="ประเภท">${opt(meta.docTypes, cur('type'), 'ทุกประเภท')}</select>
        <select name="topic" aria-label="หมวดหมู่">${opt(meta.topics, cur('topic'), 'ทุกหมวด')}</select>
        <select name="status" aria-label="สถานะ">${opt(meta.statuses, cur('status'), 'ทุกสถานะ')}</select>
        <select name="sort" aria-label="เรียงตาม"><option value="">เพิ่มล่าสุด</option><option value="title"${cur('sort') === 'title' ? ' selected' : ''}>ชื่อ ก–ฮ</option><option value="year"${cur('sort') === 'year' ? ' selected' : ''}>ปีใหม่–เก่า</option></select>
      </form>
      <ul class="lb-list" data-list>${skRows(8)}</ul>
      <div class="lb-pager" data-pager></div>`;
    const f = $main.querySelector('[data-f]');
    f.querySelectorAll('select').forEach(fancySelect);
    const apply = () => {
      const p = new URLSearchParams({ browse: '1' });
      for (const [k, v] of new FormData(f)) if (String(v).trim()) p.set(k, String(v).trim());
      go('/library?' + p.toString(), true);
    };
    f.addEventListener('change', apply);
    f.addEventListener('submit', e => { e.preventDefault(); apply(); });
    try {
      const qs = new URLSearchParams(); for (const k of ['q', 'type', 'topic', 'status', 'sort', 'page']) if (cur(k)) qs.set(k, cur(k));
      const d = await api('/laws?' + qs);
      if (tok !== viewToken) return;
      $main.querySelector('[data-count]').textContent = `พบ ${toTh(d.total)} ฉบับ`;
      setTimeout(() => markCounts($main), 0);
      $main.querySelector('[data-list]').innerHTML = d.items.length ? d.items.map(lawRow).join('')
        : `<li class="lb-empty">ไม่พบกฎหมายที่ตรงกับเงื่อนไข ลองลดตัวกรองหรือค้นด้วยคำที่สั้นลง${cur('q') ? ' (ตอนนี้ค้นได้เฉพาะชื่อกฎหมาย)' : ''}</li>`;
      const pages = Math.ceil(d.total / d.pageSize);
      if (pages > 1) {
        const link = n => { const p = new URLSearchParams(sp); p.set('page', n); return '/library?' + p; };
        $main.querySelector('[data-pager]').innerHTML = `${d.page > 1 ? `<a class="lb-btn" href="${esc(link(d.page - 1))}" data-nav>ก่อนหน้า</a>` : ''}
          <span class="lb-count" style="align-self:center">หน้า ${toTh(d.page)} / ${toTh(pages)}</span>
          ${d.page < pages ? `<a class="lb-btn" href="${esc(link(d.page + 1))}" data-nav>ถัดไป</a>` : ''}`;
      }
    } catch (e) { if (tok === viewToken) $main.querySelector('[data-list]').innerHTML = `<li>${errBox(e)}</li>`; }
  }

  // ---------- หน้าอ่านกฎหมาย ----------
  async function viewLaw(tok, slug, hash) {
    $main.innerHTML = `<div class="lb-crumb"><a href="/library" data-nav>คลังกฎหมาย</a></div><span class="sk" style="height:34px;width:60%"></span><span class="sk" style="height:14px;width:30%;margin-top:14px"></span>`;
    let law, toc;
    try { [law, toc] = await Promise.all([api('/laws/' + encodeURIComponent(slug)), api('/laws/' + encodeURIComponent(slug) + '/toc')]); }
    catch (e) { if (tok === viewToken) $main.innerHTML = e.status === 404 ? `<div class="lb-band"><div><b>ไม่พบกฎหมายนี้ในคลัง</b><br><a href="/library?browse=1" data-nav>ดูกฎหมายทั้งหมด</a></div></div>` : errBox(e); return; }
    if (tok !== viewToken) return;
    document.title = law.title + ' · คลังกฎหมาย';
    api('/laws/' + encodeURIComponent(slug) + '/view', { method: 'POST' }).catch(() => {});
    const v = law.versions[0];
    const current = law.versions.find(x => x.isCurrent);
    const verifiedNote = law.status !== 'unverified'
      ? `<b>สถานะ: ${esc(law.statusLabel)}</b> · ยืนยันเมื่อ ${thDate(law.statusVerifiedAt)}${law.statusEvidence ? ` · <a href="${esc(law.statusEvidence)}" target="_blank" rel="noopener">หลักฐาน</a>` : ''}`
      : `<b>ยังไม่ยืนยันสถานะและยังไม่ยืนยันว่าเป็นฉบับปัจจุบัน</b><br>ข้อความนี้มาจาก${esc(v?.source?.name || 'แหล่งข้อมูล')}${v?.source?.collectedAt ? ` รวบรวมเมื่อ ${thDate(v.source.collectedAt)}` : ''} อาจไม่รวมการแก้ไขหลังจากนั้น ตรวจกับราชกิจจานุเบกษาก่อนใช้อ้างอิง`;
    $main.innerHTML = `
      <div class="lb-crumb"><a href="/library" data-nav>คลังกฎหมาย</a> / <a href="/library?type=${esc(law.docType)}" data-nav>${esc(law.docTypeLabel)}</a></div>
      <header class="lb-law-h">
        <h1></h1>
        <div class="lb-law-meta">${status(law.status, law.statusLabel)}${law.yearBE ? `<span>พ.ศ. ${toTh(law.yearBE)}</span>` : ''}<span>${toTh(v?.sections ?? 0)} มาตรา</span>${current ? '<span>ฉบับนี้ยืนยันแล้วว่าเป็นฉบับปัจจุบัน</span>' : ''}</div>
        <div class="lb-band"><div>${verifiedNote}</div></div>
      </header>
        <div class="lb-acts" data-acts>
          <button type="button" class="lb-btn lb-tocbtn" data-tocbtn>${ic('<path d="M4 6h16M4 12h16M4 18h10"/>')}สารบัญ</button>
          <form class="lb-jump" data-jump><label for="jump">ไปที่มาตรา</label><input id="jump" name="n" inputmode="numeric" placeholder="420" maxlength="12" autocomplete="off"><button type="submit" aria-label="ไป">${ic('<path d="M9 6l6 6-6 6"/>')}</button></form>
          <button type="button" class="lb-btn lb-findbtn" data-findbtn aria-expanded="false" aria-label="ค้นในฉบับนี้">${ic('<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>')}<span>ค้นในฉบับนี้</span></button>
          <button type="button" class="lb-btn lb-aabtn" data-aabtn aria-expanded="false" aria-label="ปรับการอ่าน"><b>Aa</b><span>ปรับการอ่าน</span></button>
          <button type="button" class="lb-btn lb-savelaw" data-savelaw aria-pressed="false">${ic('<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8-5.2-2.8-5.2 2.8 1-5.8-4.3-4.1 5.9-.9z"/>')}<span>บันทึกกฎหมายนี้</span></button>
        </div>
      <div class="lb-reader">
        <nav class="lb-toc" aria-label="สารบัญ" data-tocnav><div class="lb-toc-h"><h2>สารบัญ</h2><button type="button" class="lb-toc-x" data-tocx aria-label="ปิดสารบัญ">×</button></div><ol data-toc></ol></nav>
        <article class="lb-text" data-text><span class="sk" style="height:16px;width:90%"></span></article>
        <aside class="lb-aside" data-aside></aside>
      </div>`;
    $main.querySelector('.lb-law-h h1').textContent = law.title;
    { const [, bc, bi] = bookOf(law.title), hd = $main.querySelector('.lb-law-h'); hd.classList.add('lb-cover'); hd.style.setProperty('--bk', bc);
      hd.insertAdjacentHTML('afterbegin', `<span class="lb-cover-sp" aria-hidden="true"></span><span class="lb-cover-i" aria-hidden="true">${bi}</span>`); }
    lawSpy(tok);
    $main.querySelector('[data-acts]')?.insertAdjacentHTML('afterbegin', `<span class="lb-acts-t" aria-hidden="true"><i>${bookOf(law.title)[2]}</i>${esc(law.title.replace(/\s*\(.*$/, ''))}</span>`);
    cur = { slug, title: law.title, law, v };
    renderAside(law, v);
    loadGuides(tok, law);
    const sv = $main.querySelector('[data-savelaw]');
    const paintSave = () => { const on = !!store.law(slug)?.saved; sv.setAttribute('aria-pressed', on); sv.querySelector('span').textContent = on ? 'บันทึกแล้ว' : 'บันทึกกฎหมายนี้'; };
    paintSave();
    readTools(tok); applyRead();
    if (!document.querySelector('.lb-focus-x')) { const fx = document.createElement('button'); fx.type = 'button'; fx.className = 'lb-focus-x'; fx.textContent = '✕ ออกจากโหมดโฟกัส'; fx.onclick = () => { const r = RS.get(); r.fo = false; RS.set(r); applyRead(); }; document.body.appendChild(fx); }
    sv.addEventListener('click', () => { toast(store.toggleLaw(slug, law.title) ? 'บันทึกกฎหมายนี้แล้ว · ดูได้ที่ "บันทึกของฉัน"' : 'เอาออกจากบันทึกแล้ว'); paintSave(); });
    const navEl = $main.querySelector('[data-tocnav]');
    const sheet = on => { navEl.classList.toggle('open', on); document.body.classList.toggle('lb-lock', on); };
    $main.querySelector('[data-tocbtn]').addEventListener('click', () => sheet(true));
    $main.querySelector('[data-tocx]').addEventListener('click', () => sheet(false));
    navEl.addEventListener('click', e => { if (e.target === navEl) sheet(false); });
    // สารบัญ
    const tocEl = $main.querySelector('[data-toc]');
    tocEl.innerHTML = toc.heads.length ? toc.heads.map(h => `<li><a href="#h-${h.ord}" class="l-${esc(h.level || '')}" data-ord="${h.ord}"></a></li>`).join('') : '<li class="lb-empty" style="padding:4px 8px">ฉบับนี้ไม่มีการแบ่งหมวด</li>';
    tocEl.querySelectorAll('a').forEach((a, i) => { a.textContent = toc.heads[i].heading; });
    prettyToc(tocEl, law.title); arabize(tocEl);
    const keyOrd = new Map(toc.keys);
    { const nums = toc.keys.map(([k]) => String(k)).filter(k => /^\d+$/.test(k)).map(Number); cur.secRange = nums.length ? [Math.min(...nums), Math.max(...nums)] : null;
      const ji = $main.querySelector('#jump'); if (ji) ji.placeholder = (innerWidth <= 760 ? 'ม. ' : '') + (cur.secRange ? `${cur.secRange[0]}–${cur.secRange[1]}` : 'เลขมาตรา'); }
    cur.ensureOrd = ord => ensure(ord);
    sum30Basic(law, v, toc);
    // Back/Forward ภายในกฎหมายฉบับเดิม: เลื่อนไปมาตราตามประวัติ ไม่ต้องโหลดหน้าใหม่
    cur.tok = tok;
    cur.hashGo = async hash => {
      const sm = matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
      if (!hash) { window.scrollTo({ top: 0, behavior: sm }); return; }
      const ord = hash.startsWith('h-') ? Number(hash.slice(2)) : [...keyOrd].find(([k]) => keyId(k) === hash)?.[1];
      if (ord || ord === 0) await ensure(ord);
      const el = document.getElementById(hash); if (!el) return;
      el.scrollIntoView({ block: 'start', behavior: sm });
      if (el.classList.contains('lb-s')) { el.classList.add('hit'); setTimeout(() => el.classList.remove('hit'), 1400); }
    };
    cur.jump = async (key, from) => {
      const ord = keyOrd.get(key); if (!ord && ord !== 0) { toast('ไม่พบมาตรา ' + toTh(key) + ' ในฉบับนี้'); return; }
      await ensure(ord); const el = document.getElementById(keyId(key)); if (!el) return;
      const back = from?.closest('.lb-s');
      history.pushState({}, '', '#' + el.id); el.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      el.classList.add('hit'); setTimeout(() => el.classList.remove('hit'), 1800);
      if (back && back !== el) { document.querySelector('.lb-xback')?.remove(); const b = document.createElement('button'); b.type = 'button'; b.className = 'lb-xback'; b.textContent = '↩ กลับไป ' + (back.dataset.num || 'มาตราเดิม'); b.onclick = () => { back.scrollIntoView({ block: 'start', behavior: 'smooth' }); b.remove(); }; document.body.appendChild(b); setTimeout(() => b.remove(), 12000); }
    };

    // เนื้อหา: โหลดทีละชุด และโหลดเพิ่มจนถึงมาตราที่ลิงก์มา
    const textEl = $main.querySelector('[data-text]');
    let next = 0, more = true, loading = null, first = true;
    const loadMore = async () => {
      if (loading) return loading;
      loading = (async () => {
        const d = await api(`/laws/${encodeURIComponent(slug)}/text?v=${toc.versionId}&from=${next}&limit=300`);
        if (tok !== viewToken) return;
        if (first) { textEl.innerHTML = ''; first = false; if (d.preamble) renderPreamble(textEl, d.preamble); }
        textEl.querySelector('.lb-loadmore')?.remove();
        renderUnits(textEl, d.units, d.footnotes);
        next = d.next; more = d.more;
        if (more) { const b = document.createElement('button'); b.className = 'lb-btn lb-loadmore'; b.textContent = 'โหลดมาตราถัดไป'; b.onclick = () => loadMore(); textEl.appendChild(b); }
        else if (toc.annexFrom) addAnnexButton(textEl, slug, toc.versionId);
      })().finally(() => { loading = null; });
      return loading;
    };
    cur.loadAll = async () => { let n = 0; while (more && tok === viewToken && n++ < 80) await loadMore(); };
    const ensure = async (ord) => { let n = 0; while (more && next <= ord && tok === viewToken && n++ < 60) { if (n === 2) toast('กำลังโหลดเนื้อหาส่วนนี้…'); await loadMore(); } };
    try {
      await loadMore();
      if (hash) {
        const want = hash.startsWith('h-') ? Number(hash.slice(2)) : [...keyOrd].find(([k]) => keyId(k) === hash)?.[1];
        if (want) { await ensure(want); document.getElementById(hash)?.scrollIntoView({ block: 'start' }); }
      }
    } catch (e) { textEl.innerHTML = errBox(e); }
    const smooth = () => matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth';
    $main.querySelector('[data-jump]').addEventListener('submit', async e => {
      e.preventDefault();
      const raw = e.target.n.value.replace(/[๐-๙]/g, d => TH.indexOf(d)).replace(/^\s*(มาตรา|ม\.)\s*/, '').replace(/\s*\/\s*/, '/').replace(/\s+/g, ' ').trim();
      const ord = keyOrd.get(raw);
      if (!ord) { toast('ไม่พบมาตรา ' + toTh(raw || '?') + ' ในฉบับนี้' + (cur.secRange ? ` · ฉบับนี้มีมาตรา ${toTh(cur.secRange[0])}–${toTh(cur.secRange[1])}` : '')); return; }
      await ensure(ord); const el = document.getElementById(keyId(raw));
      if (el) { history.replaceState({}, '', '#' + el.id); el.scrollIntoView({ block: 'start', behavior: smooth() }); el.classList.add('hit'); setTimeout(() => el.classList.remove('hit'), 1600); }
      e.target.n.blur();
    });
    let posT = 0;
    const pio = new IntersectionObserver(es => {
      const top = es.filter(x => x.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top)[0];
      if (!top) return; clearTimeout(posT);
      posT = setTimeout(() => { if (tok === viewToken) store.setLast(slug, law.title, top.target.dataset.key, top.target.dataset.num); }, 900);
    }, { rootMargin: '-130px 0px -60% 0px' });
    new MutationObserver(() => textEl.querySelectorAll('.lb-s:not([data-po])').forEach(x => { x.dataset.po = 1; pio.observe(x); })).observe(textEl, { childList: true, subtree: true });
    tocEl.addEventListener('click', async e => {
      const a = e.target.closest('a[data-ord]'); if (!a) return;
      e.preventDefault(); sheet(false); const ord = Number(a.dataset.ord);
      await ensure(ord); history.replaceState({}, '', '#h-' + ord);
      const hEl = document.getElementById('h-' + ord) || [...textEl.querySelectorAll('.lb-head')].find(h => Number(h.id.slice(2)) >= ord);
      if (!hEl) { toast('ไม่พบหัวข้อนี้ในเนื้อหา'); return; }
      hEl.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
      hEl.classList.add('hit'); setTimeout(() => hEl.classList.remove('hit'), 1600);
    });
    // เลื่อนอ่านต่อ: ใกล้ล่างสุดแล้วโหลดเพิ่มเอง
    const io = new IntersectionObserver(es => { if (es.some(x => x.isIntersecting) && more) loadMore().catch(() => {}); }, { rootMargin: '800px' });
    const watch = () => { const b = textEl.querySelector('.lb-loadmore'); if (b) io.observe(b); };
    new MutationObserver(watch).observe(textEl, { childList: true });
    watch();
  }

  function renderPreamble(el, text) {
    const p = document.createElement('div'); p.className = 'lb-preamble'; p.textContent = text.replace(/\[[๐-๙0-9]+\]/g, '');
    el.appendChild(p);
    p.dataset.label = 'คำปรารภ';
    if (text.length > 160) {
      p.classList.add('clamp');
      const b = document.createElement('button'); b.className = 'lb-btn lb-more-pre'; b.textContent = 'อ่านคำปรารภทั้งหมด';
      b.onclick = () => { p.classList.remove('clamp'); b.remove(); };
      el.appendChild(b);
    }
  }

  function fnButton(n, text) {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'lb-fn'; b.innerHTML = `<span class="fn-l">เชิงอรรถ</span><span class="fn-n">${toTh(n)}</span>`; b.dataset.fn = text; b.setAttribute('aria-label', 'เชิงอรรถ ' + n); b.setAttribute('aria-expanded', 'false');
    return b;
  }
  // ข้อความมาตรา: แทนเครื่องหมายเชิงอรรถ [๑๒] ด้วยปุ่มเล็ก กดแล้วแสดงเชิงอรรถจากต้นฉบับ
  function bodyNode(text, footnotes) {
    const div = document.createElement('div'); div.className = 'lb-s-b';
    // แยกบรรทัด: อนุมาตรา (๑) (ก) เยื้องเป็นข้อ · วรรคเว้นระยะ · คง "\n" ไว้ท้ายบรรทัด ไฮไลต์เดิมจึงตำแหน่งไม่เลื่อน
    const lines = String(text).split('\n');
    let p = null;
    lines.forEach((ln, i) => {
      if (!ln.trim() && p) { p.appendChild(document.createTextNode('\n' + ln)); return; }
      p = document.createElement('p'); p.className = 'lb-ln';
      const t = ln.trimStart();
      if (/^\([๐-๙0-9]+(\/[๐-๙0-9]+)?\)/.test(t)) p.classList.add('it');
      else if (/^\([ก-ฮ]\)/.test(t)) p.classList.add('it2');
      else if (i) p.classList.add('vk');
      const re = /\[([๐-๙0-9]+)\]/g; let last = 0, m;
      while ((m = re.exec(ln))) {
        addXref(p, ln.slice(last, m.index));
        const n = m[1].replace(/[๐-๙]/g, d => TH.indexOf(d));
        if (footnotes[n]) { const sup = document.createElement('sup'); sup.appendChild(fnButton(n, footnotes[n])); p.appendChild(sup); }
        last = re.lastIndex;
      }
      addXref(p, ln.slice(last));
      if (i < lines.length - 1) p.appendChild(document.createTextNode('\n'));
      div.appendChild(p);
    });
    return div;
  }

  // "มาตรา ๔๗" ในตัวบท → ลิงก์ไปมาตรานั้นในฉบับเดียวกัน (ข้ามเมื่อตามด้วย "แห่ง…" ซึ่งเป็นกฎหมายอื่น)
  const XREF = /มาตรา\s*([๐-๙0-9]+(?:\s*\/\s*[๐-๙0-9]+)?)(\s*(?:ทวิ|ตรี|จัตวา|เบญจ|ฉ|สัตต|อัฏฐ|นว|ทศ)(?![ก-๙]))?/g;
  function addXref(div, t) {
    let last = 0, m;
    XREF.lastIndex = 0;
    while ((m = XREF.exec(t))) {
      const after = t.slice(XREF.lastIndex, XREF.lastIndex + 40);
      if (/^\s*(?:วรรค[ก-๙]*\s*)?(?:\([๐-๙0-9]+\)\s*)?แห่ง(?!นี้)/.test(after)) continue;
      const key = (m[1].replace(/[๐-๙]/g, d => TH.indexOf(d)).replace(/\s+/g, '') + (m[2] ? ' ' + m[2].trim() : ''));
      div.appendChild(document.createTextNode(t.slice(last, m.index)));
      const a = document.createElement('a'); a.className = 'lb-xref'; a.href = '#' + keyId(key); a.dataset.xref = key; a.textContent = m[0];
      div.appendChild(a); last = XREF.lastIndex;
    }
    div.appendChild(document.createTextNode(t.slice(last)));
  }
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-xref]'); if (!a || !cur?.jump) return;
    e.preventDefault(); cur.jump(a.dataset.xref, a);
  });
  // เชิงอรรถแบบมีโครงสร้าง: "มาตรา ๗ แก้ไขเพิ่มเติมโดย<ชื่อกฎหมาย> พ.ศ. ๒๕๖๔" → ป้ายประเภท + ชื่อกฎหมาย + ปี
  function fnBody(t) {
    const m = String(t).match(/^(.*?)(แก้ไขเพิ่มเติมโดย|เพิ่มเติมโดย|เพิ่มโดย|ยกเลิกโดย)\s*(.+?)(?:\s*พ\.ศ\.\s*([๐-๙0-9]{4}))?\s*$/);
    if (!m) return `<p>${esc(t)}</p>`;
    const k = /ยกเลิก/.test(m[2]) ? 'rm' : /แก้ไข/.test(m[2]) ? 'ed' : 'add', lab = { rm: 'ยกเลิกโดย', ed: 'แก้ไขโดย', add: 'เพิ่มโดย' }[k];
    return `<div class="fnp-s">${m[1].trim() ? `<small>${esc(m[1].trim())}</small>` : ''}<div class="fnp-r"><em class="fnp-k ${k}">${lab}</em><b>${esc(m[3].trim())}</b>${m[4] ? `<span class="fnp-y">พ.ศ. ${esc(m[4])}</span>` : ''}</div></div>`;
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('button.lb-fn'); if (!b) return;
    const host = b.closest('.lb-s')?.querySelector('.lb-s-b'); if (!host) return;
    const open = host.nextElementSibling?.classList.contains('lb-fnpop') ? host.nextElementSibling : null;
    const fid = (b.querySelector('.fn-n') || b).textContent;
    if (open && open.dataset.for === fid) { open.remove(); b.setAttribute('aria-expanded', 'false'); return; }
    open?.remove();
    const p = document.createElement('div'); p.className = 'lb-fnpop'; p.dataset.for = fid;
    const amend = /แก้ไขเพิ่มเติมโดย|เพิ่มโดย|ยกเลิกโดย/.test(b.dataset.fn || '');
    p.innerHTML = `<div class="fnp-h"><i aria-hidden="true"></i><b>เชิงอรรถ ${esc(fid)}</b>${amend ? '<span>ประวัติการแก้ไข</span>' : ''}<button type="button" class="fnp-x" aria-label="ปิดเชิงอรรถ">×</button></div>${fnBody(b.dataset.fn || '')}`;
    p.querySelector('.fnp-x').onclick = () => { p.remove(); b.setAttribute('aria-expanded', 'false'); };
    host.after(p); b.setAttribute('aria-expanded', 'true');
  });

  // สารบัญสวย: แยก "หมวด ๕" เป็นป้ายเลข + ชื่อ, รวมหัวที่ถูกตัดเป็น 2 บรรทัด (หมวด ๑ / บททั่วไป), ไอคอนบทพิเศษ
  function prettyToc(tocEl, title) {
    const [, bc] = bookOf(title); tocEl.closest('.lb-toc')?.style.setProperty('--bk', bc);
    const AR = t => String(t).replace(/[๐-๙]/g, d => TH.indexOf(d)).replace(/\s+/g, '');
    const RE = /^(ภาค|บรรพ|ลักษณะ|หมวด|ส่วนที่|ส่วน)\s*([๐-๙0-9]+(?:\s*\/\s*[๐-๙0-9]+)?)\s*(.*)$/;
    const ORDER = ['ภาค', 'บรรพ', 'ลักษณะ', 'หมวด', 'ส่วน'];
    const SPECIAL = [[/กำหนดโทษ/, '⚖️'], [/เฉพาะกาล/, '⏳'], [/นิยาม|บทวิเคราะห์ศัพท์/, '🔤'], [/ท้าย|บัญชี|อัตรา/, '📎']];
    const as = [...tocEl.querySelectorAll('a')];
    const rows = [];
    as.forEach((a, i) => {
      if (a.dataset.merged) return;
      const t = a.textContent.trim(), m = RE.exec(t);
      // หัวปลอมจากคำปรารภ เช่น "บรรพ ๑ และ ๒ ที่ได้ตรวจชำระใหม่" → ซ่อน
      if (m && /^(และ|ถึง|,|ที่ได้)/.test(m[3].trim())) { a.closest('li').hidden = true; return; }
      if (m) {
        let name = m[3].trim(); const nx = as[i + 1];
        if (!name && nx && !RE.test(nx.textContent.trim())) { name = nx.textContent.trim(); nx.dataset.merged = '1'; nx.closest('li').hidden = true; }
        rows.push({ a, type: m[1] === 'ส่วนที่' ? 'ส่วน' : m[1], no: AR(m[2]), name: name || `${m[1]} ${AR(m[2])}` });
      } else rows.push({ a, type: '', no: '', name: t, icon: (SPECIAL.find(x => x[0].test(t)) || [, ''])[1] });
    });
    const present = ORDER.filter(o => rows.some(r => r.type === o));
    const top = present.length > 2 ? present[0] : null;   // ระดับบนสุดใช้เป็นหัวกลุ่ม เมื่อกฎหมายมีหลายชั้น
    rows.forEach(r => {
      const li = r.a.closest('li'); li.className = '';
      if (r.type && r.type === top) {
        li.className = 'tg';
        r.a.innerHTML = `<small>${esc(r.type)} ${esc(r.no)}</small><span>${esc(r.name)}</span>`;
        return;
      }
      const depth = r.type ? present.filter(o => o !== top).indexOf(r.type) : 0;
      li.className = 'td' + Math.max(0, depth);
      const lbl = (r.type === 'ส่วน' ? 'ส่วนที่' : r.type) + ' ' + r.no;
      r.a.innerHTML = r.type
        ? (depth === 0 ? `<span class="tn" aria-hidden="true">${esc(r.no)}</span><span class="tt"><small>${esc(lbl)}</small>${esc(r.name)}</span>`
          : `<span class="tl">${esc(r.type === 'ส่วน' ? 'ส่วนที่' : r.type)} ${esc(r.no)}</span><span class="tt">${esc(r.name)}</span>`)
        : `<span class="tn ti">${r.icon || '•'}</span><span class="tt">${esc(r.name)}</span>`;
    });
    // รูปสติกเกอร์ประจำหมวด เลือกจากคำในชื่อหมวด
    const ART = [[/นิติบุคคล|บริษัท|ห้างหุ้นส่วน|สมาคม|มูลนิธิ/, 'org'], [/บุคคล|ผู้เยาว์|ไร้ความสามารถ/, 'person'], [/มรดก|พินัยกรรม|ทายาท/, 'heir'], [/สมรส|ครอบครัว|บิดา|มารดา|บุตร|หมั้น/, 'family'],
      [/อายุความ|ระยะเวลา|เวลา/, 'time'], [/หนี้|เงิน|มัดจำ|เบี้ยปรับ|ดอกเบี้ย|ชำระ|ค้ำประกัน|จำนอง|จำนำ|ภาษี/, 'money'], [/ทรัพย์|ที่ดิน|กรรมสิทธิ์|ครอบครอง|ภาระจำยอม|เช่า/, 'prop'],
      [/สัญญา|ซื้อขาย|แลกเปลี่ยน|ให้|ยืม|ฝาก|จ้าง|ตัวแทน|นายหน้า|ประนีประนอม|ผู้ขาย|ผู้ซื้อ|โอนสิทธิ/, 'deal'], [/นิติกรรม|เอกสาร|แบบ|หนังสือ|เจตนา|โมฆ/, 'doc'], [/ความผิด|โทษ|ละเมิด|ศาล|คดี|พิจารณา/, 'law']];
    tocEl.querySelectorAll('li.td1').forEach(li => { const t = li.querySelector('.tt')?.textContent || ''; li.dataset.art = (ART.find(([r]) => r.test(t)) || [, 'star'])[1]; });
    // พับเก็บ: หัวข้อย่อย (หมวด/ส่วนที่) อยู่ใต้หัวข้อหลัก กดลูกศรเพื่อเปิด · หัวข้อที่กำลังอ่านเปิดเอง
    [...tocEl.children].forEach(li => {
      if (!li.classList.contains('td0')) return;
      const kids = []; let n = li.nextElementSibling;
      while (n && (n.classList.contains('td1') || n.classList.contains('td2') || n.hidden)) { kids.push(n); n = n.nextElementSibling; }
      const vis = kids.filter(k => !k.hidden); if (!vis.length) return;
      const ul = document.createElement('ol'); ul.className = 'tsub'; kids.forEach(k => ul.appendChild(k));
      li.classList.add('hasSub'); li.appendChild(ul);
      const bt = document.createElement('button'); bt.type = 'button'; bt.className = 'tx'; bt.setAttribute('aria-label', 'เปิด/ปิดหัวข้อย่อย'); bt.setAttribute('aria-expanded', 'false');
      bt.innerHTML = `<span>${vis.length}</span><i aria-hidden="true">›</i>`;
      bt.addEventListener('click', e => { e.preventDefault(); e.stopPropagation(); const o = !li.classList.contains('open'); li.classList.toggle('open', o); bt.setAttribute('aria-expanded', String(o)); });
      li.querySelector(':scope > a').after(bt);
    });
    const h = tocEl.closest('.lb-toc')?.querySelector('.lb-toc-h h2'); if (h) h.innerHTML = `สารบัญ <small>${rows.length} หัวข้อ</small>`;
  }


  // ---------- ปรับการอ่าน (Aa) + ค้นในฉบับนี้ ----------
  const RS = { get() { try { return JSON.parse(localStorage.getItem('lbRead') || '{}') || {}; } catch { return {}; } }, set(v) { try { localStorage.setItem('lbRead', JSON.stringify(v)); } catch {} } };
  const SIZES = [14.5, 16, 17.5, 19, 20.5, 22, 24], LHS = [1.8, 2.1], BGS = ['', 'warm', 'green', 'dark'];
  const rsz = r => (r.s == null ? 2 : r.s > 3 && r.v !== 2 ? r.s : r.v === 2 ? r.s : [0, 2, 4, 5][r.s] ?? 2);   // ค่าเก่า (4 ระดับ) → 7 ระดับ
  const rbg = r => (r.w === true ? 'warm' : BGS.includes(r.w) ? r.w : '');
  function applyRead() { const r = RS.get(), el = document.documentElement; el.style.setProperty('--rf', SIZES[rsz(r)] + 'px'); el.style.setProperty('--rlh', LHS[r.l ?? 1]); el.classList.toggle('lb-sans', r.f === 'sans');
    BGS.slice(1).forEach(b => el.classList.toggle('lb-bg-' + b, rbg(r) === b)); el.classList.toggle('lb-warm', false); el.classList.toggle('lb-focus', !!r.fo && !!document.querySelector('.lb-reader')); el.classList.toggle('lb-ar', r.d === 'ar'); }
  // เลขไทย → อารบิก (เฉพาะในเนื้อหา/สารบัญ · ความยาวเท่าเดิม ไฮไลต์จึงไม่เลื่อน)
  function arabize(root) { if (RS.get().d !== 'ar' || !root) return; const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); let n; while ((n = w.nextNode())) if (/[๐-๙]/.test(n.data)) n.data = n.data.replace(/[๐-๙]/g, d => TH.indexOf(d)); }
  applyRead();
  addEventListener('keydown', e => { if (e.key === 'Escape' && document.documentElement.classList.contains('lb-focus')) { const r = RS.get(); r.fo = false; RS.set(r); applyRead(); } });
  function readTools(tok) {
    const acts = $main.querySelector('[data-acts]'); if (!acts) return;
    // แผงปรับการอ่าน
    const aa = acts.querySelector('[data-aabtn]');
    aa.addEventListener('click', e => {
      e.stopPropagation();
      let pn = acts.querySelector('.lb-aa'); if (pn) { pn.remove(); aa.setAttribute('aria-expanded', 'false'); return; }
      pn = document.createElement('div'); pn.className = 'lb-aa'; pn.setAttribute('role', 'dialog');
      const paint = () => { const r = RS.get();
        const BGC = { '': ['#FFFFFF', '#14202E'], warm: ['#FBF4E4', '#3A2F22'], green: ['#EEF5E9', '#23301F'], dark: ['#141B26', '#D8DEE7'] }[rbg(r)];
        pn.innerHTML = `<div class="lb-aa-h"><b><i class="lb-aa-hi" aria-hidden="true">Aa</i>ปรับการอ่าน<small>ตั้งครั้งเดียว ใช้กับทุกฉบับ</small></b><button type="button" class="lb-aa-x" data-close aria-label="ปิด">✕</button></div>
          <div class="lb-aa-pv2 ${r.f === 'sans' ? 'sans' : ''}" style="background:${BGC[0]};color:${BGC[1]};line-height:${LHS[r.l ?? 1]}"><small style="color:${rbg(r) === 'dark' ? '#F2A65A' : '#D9731A'}">มาตรา ${r.d === 'ar' ? '118' : '๑๑๘'}</small><span style="font-size:${SIZES[rsz(r)]}px">นายจ้างต้องจ่ายค่าชดเชยให้แก่ลูกจ้างซึ่งเลิกจ้าง</span></div>
          <section class="lb-aa-g"><div class="lb-aa-gh"><span class="ai c1"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18l5-12 5 12M5.8 14h6.4M15 18v-5.5a2.5 2.5 0 0 1 5 0V18M15 15h5"/></svg></span>ขนาดตัวอักษร<b>${rsz(r) + 1}/${SIZES.length}</b></div>
            <div class="lb-aa-sl"><button type="button" class="lb-aa-st" data-step="-1" aria-label="เล็กลง">ก−</button><input type="range" min="0" max="${SIZES.length - 1}" step="1" value="${rsz(r)}" aria-label="ขนาดตัวอักษร" style="--p:${rsz(r) / (SIZES.length - 1) * 100}%"><button type="button" class="lb-aa-st big" data-step="1" aria-label="ใหญ่ขึ้น">ก+</button></div></section>
          <section class="lb-aa-g two"><div><div class="lb-aa-gh"><span class="ai c2"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v18M8 7l4-4 4 4M8 17l4 4 4-4"/></svg></span>ระยะบรรทัด</div><div class="lb-seg"><button type="button" data-l="0" aria-pressed="${(r.l ?? 1) === 0}">กระชับ</button><button type="button" data-l="1" aria-pressed="${(r.l ?? 1) === 1}">โปร่ง</button></div></div>
            <div><div class="lb-aa-gh"><span class="ai c3"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20l4-1 11-11-3-3L5 16z"/><path d="M14 6l3 3"/></svg></span>ตัวอักษร</div><div class="lb-seg"><button type="button" data-f="serif" aria-pressed="${r.f !== 'sans'}" class="ff-serif">หนังสือ</button><button type="button" data-f="sans" aria-pressed="${r.f === 'sans'}" class="ff-sans">เว็บ</button></div></div></section>
          <section class="lb-aa-g"><div class="lb-aa-gh"><span class="ai c4"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a9 9 0 1 0 0 18c1.2 0 1.6-1 1-2-.7-1.2.2-2.5 1.6-2.5H17a4 4 0 0 0 4-4C21 7 17 3 12 3z"/><circle cx="7.5" cy="11" r="1.2" fill="currentColor"/><circle cx="10.5" cy="7.2" r="1.2" fill="currentColor"/><circle cx="15" cy="7.5" r="1.2" fill="currentColor"/></svg></span>พื้นหลัง</div><div class="lb-bgs2">${[['', 'ขาว', '#fff', '#14202E'], ['warm', 'กระดาษ', '#FBF4E4', '#3A2F22'], ['green', 'เขียวอ่อน', '#EEF5E9', '#23301F'], ['dark', 'มืด', '#141B26', '#D8DEE7']].map(([k, t, c, f]) => `<button type="button" data-w="${k}" aria-pressed="${rbg(r) === k}"><i style="background:${c};color:${f}">กข</i>${t}</button>`).join('')}</div></section>
          <section class="lb-aa-g two"><div><div class="lb-aa-gh"><span class="ai c5"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M5 9l2-1.5V16M5 16h4M12 9.5a2 2 0 1 1 3 1.7L12 16h4"/></svg></span>ตัวเลข</div><div class="lb-seg"><button type="button" data-d="th" aria-pressed="${r.d !== 'ar'}">๑๒๓</button><button type="button" data-d="ar" aria-pressed="${r.d === 'ar'}">123</button></div></div>
            <div><div class="lb-aa-gh"><span class="ai c6"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="8"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1" fill="currentColor"/></svg></span>โหมดโฟกัส</div><button type="button" class="lb-sw" data-fo aria-pressed="${!!r.fo}" aria-label="โหมดโฟกัส"><i></i></button></div></section>
          <button type="button" class="lb-aa-reset"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12a8 8 0 1 0 2.3-5.6M4 4v4h4"/></svg>คืนค่าเริ่มต้น</button>`; };
      paint();
      pn.addEventListener('click', e2 => { e2.stopPropagation(); const b = e2.target.closest('button'); if (!b) return; const r = RS.get();
        if (b.hasAttribute('data-close')) { pn.remove(); aa.setAttribute('aria-expanded', 'false'); return; }
        if (b.dataset.step) { r.s = Math.max(0, Math.min(SIZES.length - 1, rsz(r) + +b.dataset.step)); r.v = 2; RS.set(r); applyRead(); paint(); return; }
        const prevD = r.d;
        if (b.dataset.l) r.l = +b.dataset.l; if (b.dataset.f) r.f = b.dataset.f; if (b.dataset.w != null) r.w = b.dataset.w; if (b.dataset.d) r.d = b.dataset.d; if (b.hasAttribute('data-fo')) r.fo = !r.fo;
        if (b.classList.contains('lb-aa-reset')) { RS.set({}); if (prevD === 'ar') return location.reload(); } else RS.set(r);
        applyRead(); paint();
        if (b.dataset.d && b.dataset.d !== (prevD || 'th')) { if (r.d === 'ar') { arabize($main.querySelector('[data-text]')); arabize($main.querySelector('.lb-toc')); } else location.reload(); } });
      pn.addEventListener('input', e2 => { if (e2.target.type !== 'range') return; const r = RS.get(); r.s = +e2.target.value; r.v = 2; RS.set(r); applyRead(); pn.querySelector('.lb-aa-gh b').textContent = `${r.s + 1}/${SIZES.length}`; e2.target.style.setProperty('--p', r.s / (SIZES.length - 1) * 100 + '%'); pn.querySelector('.lb-aa-pv2 span').style.fontSize = SIZES[r.s] + 'px'; });
      acts.appendChild(pn); aa.setAttribute('aria-expanded', 'true');
      const off = ev => { if (!pn.contains(ev.target) && ev.target !== aa) { pn.remove(); aa.setAttribute('aria-expanded', 'false'); document.removeEventListener('click', off); } };
      setTimeout(() => document.addEventListener('click', off));
    });
    // ค้นในฉบับนี้
    const fb = acts.querySelector('[data-findbtn]');
    fb.addEventListener('click', () => {
      let bar = acts.querySelector('.lb-find'); if (bar) { bar.querySelector('input').focus(); return; }
      bar = document.createElement('form'); bar.className = 'lb-find'; bar.setAttribute('role', 'search');
      bar.innerHTML = `<input type="search" placeholder="ค้นคำในฉบับนี้ เช่น ค่าชดเชย" maxlength="60" aria-label="ค้นคำในฉบับนี้"><span class="lb-find-n" aria-live="polite"></span><button type="button" data-p aria-label="ก่อนหน้า">↑</button><button type="button" data-n aria-label="ถัดไป">↓</button><button type="button" data-x aria-label="ปิดการค้น">✕</button>`;
      acts.appendChild(bar); fb.setAttribute('aria-expanded', 'true');
      const inp = bar.querySelector('input'), cnt = bar.querySelector('.lb-find-n'); inp.focus();
      let hits = [], k = -1, tq = 0, ticket = 0;
      const clear = () => { $main.querySelectorAll('mark.lb-fm').forEach(m => { const p = m.parentNode; m.replaceWith(...m.childNodes); p.normalize(); }); hits = []; k = -1; };
      const go = d => { if (!hits.length) return; hits[k]?.classList.remove('cur'); k = (k + d + hits.length) % hits.length; const h = hits[k]; h.classList.add('cur'); h.scrollIntoView({ block: 'center', behavior: 'smooth' }); cnt.textContent = `${k + 1} / ${hits.length}`; };
      const run = async () => {
        const q = inp.value.trim(), my = ++ticket; clear();
        if (q.length < 2) { cnt.textContent = ''; return; }
        cnt.textContent = 'กำลังค้น…';
        await cur.loadAll?.(); if (my !== ticket || tok !== viewToken) return;
        const alt = s2 => s2.replace(/[0-9]/g, d => TH[d]), arab = s2 => s2.replace(/[๐-๙]/g, d => TH.indexOf(d));
        const forms = [...new Set([q, alt(q), arab(q)])].map(x => x.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
        const re = new RegExp(forms.join('|'), 'g');
        for (const b of $main.querySelectorAll('[data-text] .lb-s-b')) {
          for (const t of textNodes(b)) {
            const str = t.data; re.lastIndex = 0; let m, last = 0, frag = null;
            while ((m = re.exec(str))) { frag = frag || document.createDocumentFragment(); frag.append(str.slice(last, m.index)); const mk = document.createElement('mark'); mk.className = 'lb-fm'; mk.textContent = m[0]; frag.append(mk); last = re.lastIndex; if (!m[0].length) break; }
            if (frag) { frag.append(str.slice(last)); t.replaceWith(frag); }
          }
        }
        hits = [...$main.querySelectorAll('mark.lb-fm')];
        if (!hits.length) { cnt.textContent = 'ไม่พบ'; return; }
        k = -1; go(1);
      };
      inp.addEventListener('input', () => { clearTimeout(tq); tq = setTimeout(run, 350); });
      bar.addEventListener('submit', e => { e.preventDefault(); go(1); });
      inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); go(e.shiftKey ? -1 : 1); } if (e.key === 'Escape') bar.querySelector('[data-x]').click(); });
      bar.querySelector('[data-n]').onclick = () => go(1); bar.querySelector('[data-p]').onclick = () => go(-1);
      bar.querySelector('[data-x]').onclick = () => { ticket++; clear(); bar.remove(); fb.setAttribute('aria-expanded', 'false'); };
    });
  }

  // หน้าอ่านกฎหมาย: แถบความคืบหน้าบนจอ + ไฮไลต์หัวข้อในสารบัญตามที่อ่าน
  function lawSpy(tok) {
    document.querySelector('.lb-rprog')?.remove();
    const bar = document.createElement('div'); bar.className = 'lb-rprog'; bar.innerHTML = '<i></i>'; document.body.appendChild(bar);
    let raf = 0, lastOn = null;
    const calc = () => {
      raf = 0;
      if (tok !== viewToken || !document.body.contains($main.querySelector('[data-text]'))) { bar.remove(); removeEventListener('scroll', on); return; }
      const t = $main.querySelector('[data-text]').getBoundingClientRect(), p = Math.max(0, Math.min(1, -t.top / Math.max(1, t.height - innerHeight * 0.7)));
      bar.firstChild.style.width = (p * 100).toFixed(1) + '%';
      const hs = [...$main.querySelectorAll('.lb-head')]; let k = null; for (const h of hs) { if (h.getBoundingClientRect().top < 140) k = h.id; else break; }
      let onA = null; $main.querySelectorAll('.lb-toc a[data-ord]').forEach(a => { const on = 'h-' + a.dataset.ord === k; a.classList.toggle('on', on); if (on) onA = a; });
      if (onA && onA !== lastOn) { const pl = onA.closest('.tsub')?.closest('li.hasSub'); $main.querySelectorAll('.lb-toc li.hasSub.cur').forEach(x => x.classList.remove('cur')); if (pl) { pl.classList.add('open', 'cur'); pl.querySelector('.tx')?.setAttribute('aria-expanded', 'true'); } lastOn = onA; const box = onA.closest('.lb-toc'); if (box && box.scrollHeight > box.clientHeight) { const r = onA.getBoundingClientRect(), b = box.getBoundingClientRect(); if (r.top < b.top + 40 || r.bottom > b.bottom - 40) box.scrollTo({ top: onA.offsetTop - box.clientHeight / 2, behavior: 'smooth' }); } }
      const cv = $main.querySelector('.lb-cover'); if (cv) $main.querySelector('[data-acts]')?.classList.toggle('stuck', cv.getBoundingClientRect().bottom < 70);
    };
    const on = () => { if (!raf) raf = requestAnimationFrame(calc); };
    addEventListener('scroll', on, { passive: true });
  }

  // ---------- สรุปฉบับนี้ (แบบพื้นฐาน ใช้เมื่อยังไม่มีคู่มือภาษาง่าย): ทางลัดจากสารบัญ ----------
  function sum30Basic(law, v, toc) {
    const head = $main.querySelector('.lb-law-h'); if (!head || $main.querySelector('.lb-sum30')) return;
    const heads = (toc.heads || []).filter(h => !/^(ภาค|บรรพ|ลักษณะ|หมวด)\s*[๐-๙0-9]+\s*(และ|ถึง|,)/.test(h.heading || ''));
    const lv = heads.length ? heads[0].level : null, tops = heads.filter(h => h.level === lv);
    const find = re => heads.find(h => re.test(h.heading || ''));
    const keys = (toc.keys || []).map(([k]) => String(k)); const first = keys.find(k => /^\d+$/.test(k));
    const short = t => { t = String(t || '').replace(/\s+/g, ' ').trim(); return t.length > 42 ? t.slice(0, 42) + '…' : t; };
    const hl = (h, ic, label, k) => h ? `<li class="q-${k}"><a href="#h-${h.ord}" data-hord="${h.ord}"><i aria-hidden="true">${ic}</i><span><b>${label}</b>${short(h.heading) !== label ? `<small>${esc(short(h.heading))}</small>` : ''}</span></a></li>` : '';
    const QI = { play: '<svg viewBox="0 0 40 40"><circle cx="20" cy="20" r="15" fill="#FFF7EC" stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"/><circle cx="20" cy="20" r="12.5" fill="#F29A3E"/><path d="M16.8 14l9.4 6-9.4 6z" fill="#fff"/><path d="M31 7l1 2.4 2.4 1-2.4 1-1 2.4-1-2.4-2.4-1 2.4-1z" fill="#FFD45E"/><ellipse cx="14" cy="13" rx="4" ry="2" fill="#fff" opacity=".35" transform="rotate(-30 14 13)"/></svg>', book: '<svg viewBox="0 0 40 40"><path d="M20 11c-4-3-9-3-14-2v21c5-1 10-1 14 2 4-3 9-3 14-2V9c-5-1-10-1-14 2z" fill="#4AA3DF" stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"/><path d="M20 11c-4-3-9-3-14-2v21c5-1 10-1 14 2z" fill="#E9F5FD"/><path d="M20 11v21" stroke="#2E7FB5" stroke-width="1.4"/><path d="M9.5 14c3-.5 6 0 8 1M9.5 18c3-.5 6 0 8 1M9.5 22c3-.5 6 0 8 1" stroke="#9CCBEB" stroke-width="1.4" stroke-linecap="round" fill="none"/></svg>', warn: '<svg viewBox="0 0 40 40"><path d="M20 5.5L35.5 33h-31z" fill="#FFC93C" stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"/><path d="M20 5.5L35.5 33h-31z" fill="none" stroke="#D9473B" stroke-width="2.6" stroke-linejoin="round"/><rect x="18.4" y="14" width="3.2" height="10" rx="1.6" fill="#3A2412"/><circle cx="20" cy="28" r="1.9" fill="#3A2412"/></svg>', glass: '<svg viewBox="0 0 40 40"><rect x="9" y="5" width="22" height="4" rx="2" fill="#7C83F5" stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"/><rect x="9" y="31" width="22" height="4" rx="2" fill="#7C83F5" stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"/><path d="M12 9h16c0 7-6 8-6 11s6 4 6 11H12c0-7 6-8 6-11s-6-4-6-11z" fill="#EEF0FF" stroke="#fff" stroke-width="2.4" paint-order="stroke" stroke-linejoin="round"/><path d="M12 9h16c0 7-6 8-6 11s6 4 6 11H12c0-7 6-8 6-11s-6-4-6-11z" fill="none" stroke="#5F67E0" stroke-width="1.4" stroke-linejoin="round"/><path d="M15 12h10c-1 3-5 4-5 6-0-2-4-3-5-6z" fill="#F2A04A"/><path d="M14.5 30c1-3 5-4 5.5-6 .5 2 4.5 3 5.5 6z" fill="#F2A04A"/></svg>' };
    const quick = [first ? `<li class="q-play"><a href="#${esc(keyId(first))}" data-xref="${esc(first)}"><i aria-hidden="true">${QI.play}</i><span><b>เริ่มอ่านมาตราแรก</b><small>ข้ามคำปรารภไปที่ตัวบทเลย</small></span></a></li>` : '',
      hl(find(/นิยาม/), QI.book, 'คำนิยาม', 'book'), hl(find(/โทษ/), QI.warn, 'บทกำหนดโทษ', 'warn'), hl(find(/เฉพาะกาล/), QI.glass, 'บทเฉพาะกาล', 'glass')].join('');
    const stat = [`${esc(law.docTypeLabel || '')}`, law.yearBE ? `พ.ศ. ${toTh(law.yearBE)}` : '', `${toTh(v?.sections ?? keys.length)} มาตรา`, tops.length ? `${toTh(tops.length)} ${esc(String(tops[0].heading || '').split(/\s/)[0] || 'หมวด')}` : ''].filter(Boolean);
    head.insertAdjacentHTML('afterend', `<section class="lb-sum30 basic"><div class="lb-sum30-h"><span aria-hidden="true">${window.VCMascot ? VCMascot.svg('point+smile+clip', 54) : '⚡'}</span><div><b>ฉบับนี้ใน 30 วินาที</b><small>${stat.join(' · ')}</small></div></div>
      <div class="lb-sum30-g">${tops.length ? `<div><small>เนื้อหาหลักของฉบับนี้</small><ol class="lb-sum30-tops">${tops.slice(0, 6).map(h => `<li><a href="#h-${h.ord}" data-hord="${h.ord}">${esc(short(h.heading))}</a></li>`).join('')}${tops.length > 6 ? `<li class="more">และอีก ${toTh(tops.length - 6)} ส่วน · ดูในสารบัญ</li>` : ''}</ol></div>` : ''}
      <div><small>ทางลัด</small><ul class="lb-sum30-q">${quick}</ul></div></div>
      <p class="lb-sum30-note">ยังไม่มีคู่มือภาษาง่ายที่อธิบายฉบับนี้ · สรุปนี้จัดจากสารบัญของตัวบท</p></section>`);
    const box = $main.querySelector('.lb-sum30.basic'); arabize(box);
    box.addEventListener('click', async e => { const a = e.target.closest('[data-hord]'); if (!a) return; e.preventDefault(); const ord = +a.dataset.hord;
      await cur.ensureOrd?.(ord); const el = document.getElementById('h-' + ord); if (el) { history.replaceState({}, '', '#h-' + ord); el.scrollIntoView({ block: 'start', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); } });
  }

  // ---------- คู่มือภาษาง่ายที่อธิบายกฎหมาย/มาตรานี้ (จากหน้าเรียนรู้) ----------
  const sk = k => String(k || '').replace(/[๐-๙]/g, d => TH.indexOf(d)).replace(/^\s*(มาตรา|ม\.)\s*/, '').replace(/\s+/g, '');
  async function loadGuides(tok, law) {
    let d; try { const r = await fetch('/api/guides/by-law?law=' + encodeURIComponent(law.title), { credentials: 'same-origin' }); d = await r.json(); } catch { return; }
    if (tok !== viewToken || !d || !d.total) return;
    cur.gsecs = d.secs;
    const head = $main.querySelector('.lb-law-h');
    // สรุปฉบับนี้ใน 30 วินาที: ใช้กับเรื่องอะไร (จากหมวดของคู่มือ) + มาตราที่คู่มืออ้างบ่อยสุด
    { const cats = {}, cIc = {}; d.guides.forEach(g => { cats[g.category] = (cats[g.category] || 0) + 1; cIc[g.category] = cIc[g.category] || g.categoryIcon || '📘'; });
      const top = Object.entries(d.secs).sort((a, b) => b[1] - a[1]).slice(0, 5), mx = top.length ? top[0][1] : 1;
      const nSec = Object.keys(d.secs).length, cl = (t, n) => t.length > n ? t.slice(0, n) + '…' : t;
      $main.querySelector('.lb-sum30.basic')?.remove();
      head?.insertAdjacentHTML('afterend', `<section class="lb-sum30 lb-s30" aria-label="สรุปฉบับนี้ใน 30 วินาที">
        <div class="lb-s30-h"><span class="lb-s30-m" aria-hidden="true">${window.VCMascot ? VCMascot.svg('point+smile+clip', 58) : '⚡'}</span>
          <div class="lb-s30-t"><b>สรุปฉบับนี้ใน 30 วินาที</b><small>จากคู่มือภาษาง่ายที่อ้างกฎหมายฉบับนี้</small></div>
          <a class="lb-s30-all" href="#lb-gbox" data-gall><svg class="lb-bk" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H19v16H7.5A2.5 2.5 0 0 0 5 20.5z" fill="#4F8EF7"/><path d="M5 20.5A2.5 2.5 0 0 1 7.5 18H19v3H7.5A1 1 0 0 1 5 20.5z" fill="#EAF2FF"/><path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H9v16H7.5A2.5 2.5 0 0 0 5 20.5z" fill="#2F6FD8"/><path d="M12 2h4v7l-2-1.4L12 9z" fill="#F2A04A"/></svg><b>${toTh(d.total.toLocaleString('en-US'))}</b><span>คู่มือ</span></a></div>
        <div class="lb-s30-g">
          <div class="lb-s30-col"><h3><i aria-hidden="true" class="c1"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M15.5 8.5l-2 5-5 2 2-5z" fill="currentColor"/></svg></i>คนมักเจอกฎหมายนี้ในเรื่อง</h3>
            <div class="lb-s30-cats">${Object.entries(cats).sort((a, b) => b[1] - a[1]).slice(0, 4).map(([c, n]) => `<span><i aria-hidden="true">${esc(cIc[c])}</i>${esc(c)}<em>${toTh(n)}</em></span>`).join('')}</div>
            <h3><i aria-hidden="true" class="c2"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6M10 21h4M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0 0 12 3z"/></svg></i>ตัวอย่างเรื่องจริง</h3>
            <div class="lb-s30-ex">${d.guides.slice(0, 2).map(g => `<a href="/guide/${esc(g.slug)}"><i aria-hidden="true">${esc(g.categoryIcon || '📘')}</i><span>${esc(cl(g.title, 70))}</span><em aria-hidden="true">›</em></a>`).join('')}</div></div>
          <div class="lb-s30-col"><h3><i aria-hidden="true" class="c3"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/></svg></i>มาตราที่ควรอ่านก่อน<small>ถูกอ้างบ่อยสุด จาก ${toTh(nSec.toLocaleString('en-US'))} มาตราที่มีคู่มือ</small></h3>
            <ol class="lb-s30-top">${top.map(([k, n], i) => `<li><a href="#${esc(keyId(k))}" data-xref="${esc(k)}"><span class="r">${i + 1}</span><span class="k">มาตรา ${esc(toTh(k))}</span><span class="bar" aria-hidden="true"><i style="width:${Math.max(8, n / mx * 100).toFixed(0)}%"></i></span><span class="n"><b>${toTh(n)}</b><small>เรื่อง</small></span></a></li>`).join('')}</ol></div>
        </div></section>`);
      $main.querySelector('[data-gall]')?.addEventListener('click', e => { const b = document.getElementById('lb-gbox'); if (b) { e.preventDefault(); b.scrollIntoView({ behavior: 'smooth', block: 'start' }); } }); }
    const aside = $main.querySelector('[data-aside]');
    aside?.insertAdjacentHTML('afterbegin', `<section class="lb-box lb-gbox" id="lb-gbox"><h2>📘 ใช้กับเรื่องอะไรในชีวิตจริง</h2>
      <p class="lb-gbox-s">คู่มือภาษาง่ายที่อ้างกฎหมายนี้บ่อยที่สุด</p>
      <ol>${d.guides.map(g => `<li><a href="/guide/${esc(g.slug)}"><span aria-hidden="true">${esc(g.categoryIcon || '📘')}</span><span>${esc(g.title)}</span></a></li>`).join('')}</ol>
      ${d.total > d.guides.length ? `<a class="lb-gbox-all" href="/guide?q=${encodeURIComponent(law.title.replace(/\s*\(.*$/, '').replace(/\s*(พ\.ศ\.|พุทธศักราช).*$/, ''))}">ดูคู่มือทั้งหมด ${toTh(d.total.toLocaleString('en-US'))} เรื่อง ›</a>` : ''}</section>`);
    $main.querySelectorAll('.lb-s').forEach(gChip);
  }
  function gChip(sEl) {
    if (sEl.querySelector('.lb-gchip')) return;
    const n = cur?.gsecs?.[sk(sEl.dataset.key)]; if (!n) return;
    const b = document.createElement('button'); b.type = 'button'; b.className = 'lb-gchip'; b.dataset.gsec = sk(sEl.dataset.key);
    b.title = `มีคู่มือภาษาง่าย ${n} เรื่องอธิบายมาตรานี้`; b.setAttribute('aria-label', b.title);
    b.innerHTML = `<svg class="lb-bk" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H19v16H7.5A2.5 2.5 0 0 0 5 20.5z" fill="#4F8EF7"/><path d="M5 20.5A2.5 2.5 0 0 1 7.5 18H19v3H7.5A1 1 0 0 1 5 20.5z" fill="#EAF2FF"/><path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H9v16H7.5A2.5 2.5 0 0 0 5 20.5z" fill="#2F6FD8"/><path d="M12 2h4v7l-2-1.4L12 9z" fill="#F2A04A"/><path d="M11 12.5h5" stroke="#fff" stroke-width="1.4" stroke-linecap="round" opacity=".8"/></svg><span>${toTh(n)}</span>`;
    b.addEventListener('click', e => { e.stopPropagation(); gPop(b); });
    sEl.querySelector('.lb-s-g')?.appendChild(b);
  }
  async function gPop(btn) {
    document.querySelector('.lb-gpop')?.remove();
    const pop = document.createElement('div'); pop.className = 'lb-gpop'; pop.setAttribute('role', 'dialog');
    const num = btn.closest('.lb-s')?.dataset.num || ('มาตรา ' + btn.dataset.gsec);
    pop.innerHTML = `<div class="lb-gpop-h"><b><svg class="lb-bk" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H19v16H7.5A2.5 2.5 0 0 0 5 20.5z" fill="#4F8EF7"/><path d="M5 20.5A2.5 2.5 0 0 1 7.5 18H19v3H7.5A1 1 0 0 1 5 20.5z" fill="#EAF2FF"/><path d="M5 4.5A2.5 2.5 0 0 1 7.5 2H9v16H7.5A2.5 2.5 0 0 0 5 20.5z" fill="#2F6FD8"/><path d="M12 2h4v7l-2-1.4L12 9z" fill="#F2A04A"/><path d="M11 12.5h5" stroke="#fff" stroke-width="1.4" stroke-linecap="round" opacity=".8"/></svg><span>${esc(num)} ใช้กับเรื่องเหล่านี้</span></b><button type="button" aria-label="ปิด">×</button></div><div class="lb-gpop-b"><span class="sk" style="height:14px;width:80%"></span><span class="sk" style="height:14px;width:60%;margin-top:8px"></span></div>`;
    const g0 = btn.closest('.lb-s-g'); if (g0) g0.after(pop); else btn.closest('.lb-s').appendChild(pop); // แสดงใต้หัวมาตรา ตรงกับปุ่มที่กด
    const close = () => { pop.remove(); document.removeEventListener('click', out, true); };
    const out = e => { if (!pop.contains(e.target) && e.target !== btn) close(); };
    setTimeout(() => document.addEventListener('click', out, true));
    pop.querySelector('button').onclick = close;
    try {
      const r = await fetch(`/api/guides/by-law?law=${encodeURIComponent(cur.title)}&sec=${encodeURIComponent(btn.dataset.gsec)}`, { credentials: 'same-origin' });
      const d = await r.json();
      pop.querySelector('.lb-gpop-b').innerHTML = (d.items || []).length ? `<ul>${d.items.slice(0, 12).map(x => `<li><a href="/guide/${esc(x.slug)}#${esc(x.id)}"><small>${esc(x.categoryIcon || '')} ${esc(x.title.length > 70 ? x.title.slice(0, 70) + '…' : x.title)}</small>${x.q ? `<span>${esc(x.q)}</span>` : ''}</a></li>`).join('')}</ul>${d.items.length > 12 ? `<p class="lb-gpop-more">และอีก ${toTh(d.items.length - 12)} ข้อ</p>` : ''}` : '<p>ยังไม่มีคู่มือที่เปิดให้อ่าน</p>';
    } catch { pop.querySelector('.lb-gpop-b').innerHTML = '<p>โหลดไม่สำเร็จ ลองอีกครั้ง</p>'; }
  }

  function renderUnits(el, units, footnotes) {
    const frag = document.createDocumentFragment();
    for (const u of units) {
      if (u.kind === 'heading') {
        if (/^(ภาค|บรรพ|ลักษณะ|หมวด)\s*[๐-๙0-9]+\s*(และ|ถึง|,)/.test(u.heading || '')) continue;   // หัวปลอมจากคำปรารภ
        const h = document.createElement('h2'); h.className = 'lb-head l-' + (u.level || ''); h.id = 'h-' + u.ord;
        { const hm = /^((?:หมวด|ส่วนที่|ภาค|บรรพ|ลักษณะ)\s*[๐-๙0-9]+(?:\s*(?:ทวิ|ตรี|จัตวา))?)\s*(.*)$/.exec(String(u.heading || '').trim());
          if (hm && hm[2]) { const k = document.createElement('span'); k.className = 'lb-hk'; k.textContent = hm[1]; const t = document.createElement('span'); t.className = 'lb-ht'; t.textContent = hm[2]; h.append(k, t); }
          else { const t = document.createElement('span'); t.className = 'lb-ht'; t.textContent = u.heading; h.append(t); } }
        frag.appendChild(h); continue;
      }
      const s = document.createElement('section'); s.className = 'lb-s'; s.id = keyId(u.key || u.ord);
      const a = document.createElement('a'); a.className = 'lb-s-n'; a.href = '#' + s.id;
      const num = (u.number || '').replace(/^มาตรา\s*/, '').replace(/\s*ถึงมาตรา\s*/, '–');
      a.innerHTML = '<small>มาตรา</small>'; a.appendChild(document.createTextNode(num));
      a.setAttribute('aria-label', (u.number || '') + ' (ลิงก์ไปมาตรานี้)');
      const g = document.createElement('div'); g.className = 'lb-s-g'; g.appendChild(a);
      // เชิงอรรถที่ติดกับหัวมาตรา (เช่น "แก้ไขเพิ่มเติมโดย…") แสดงใต้เลขมาตรา
      const fnHead = (u.notes || []).filter(n => footnotes[n] && !new RegExp('\\[(' + n + '|' + toTh(n) + ')\\]').test(u.body));
      if (fnHead.length) { const sup = document.createElement('sup'); fnHead.forEach(n => sup.appendChild(fnButton(n, footnotes[n]))); g.appendChild(sup); }
      s.append(g, bodyNode(u.body, footnotes));
      s.dataset.key = u.key || u.ord; s.dataset.num = u.number || '';
      if (cur && u.main !== false) decorate(s);
      if (cur?.gsecs) gChip(s);
      frag.appendChild(s);
    }
    arabize(frag);
    el.appendChild(frag);
  }

  function addAnnexButton(el, slug, vid) {
    const b = document.createElement('button'); b.className = 'lb-btn lb-loadmore'; b.textContent = 'แสดงบทบัญญัติของกฎหมายที่แก้ไขเพิ่มเติม (บทเฉพาะกาล)';
    b.onclick = async () => {
      b.disabled = true;
      try {
        const box = document.createElement('div'); box.className = 'lb-annex';
        let from = 0, more = true;
        while (more) { const d = await api(`/laws/${encodeURIComponent(slug)}/text?v=${vid}&annex=only&from=${from}&limit=400`); renderAnnex(box, d.units, d.footnotes); from = d.next; more = d.more; }
        b.replaceWith(box);
      } catch (e) { b.disabled = false; b.textContent = e.message; }
    };
    el.appendChild(b);
  }
  function renderAnnex(box, units, fns) {
    let lastBlock = box.dataset.block;
    for (const u of units) {
      if (String(u.block) !== lastBlock) {
        lastBlock = String(u.block);
        const h = document.createElement('h3'); h.className = 'lb-annex-h'; h.textContent = 'บทบัญญัติท้ายฉบับ (ชุดที่ ' + toTh(u.block) + ')'; box.appendChild(h);
      }
      renderUnits(box, [u], fns);
    }
    box.dataset.block = lastBlock;
  }


  // มือถือ: แตะปุ่ม ⋯ มุมขวาหัวมาตรา = เปิดเครื่องมือมาตรา (เหมือนแตะเลขมาตรา)
  document.addEventListener('click', e => { const g = e.target.closest('.lb-text .lb-s-g'); if (!g || e.target.closest('a,button') || innerWidth > 760) return; g.querySelector('.lb-s-n')?.click(); });
  // ---------- เครื่องมือต่อมาตรา: แตะเลขมาตรา → บันทึก · ไฮไลต์ · โน้ต · คัดลอกพร้อมอ้างอิง · ลิงก์ ----------
  const HL = [['1', 'เหลือง'], ['2', 'เขียว'], ['3', 'ชมพู']];
  // ตำแหน่งตัวอักษรในข้อความมาตรา (ไม่นับเลขเชิงอรรถ)
  function textNodes(b) { const out = []; const w = document.createTreeWalker(b, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement.closest('sup,.lb-fnpop') ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT }); let n; while ((n = w.nextNode())) out.push(n); return out; }
  function offsetOf(b, node, off) { let n = 0; for (const t of textNodes(b)) { if (t === node) return n + off; n += t.data.length; } return -1; }
  function paintHL(sEl) {
    const b = sEl.querySelector('.lb-s-b'); if (!b) return;
    b.querySelectorAll('mark.hl').forEach(m => m.replaceWith(...m.childNodes)); b.normalize();
    const x = store.sec(cur.slug, sEl.dataset.key); if (!x?.hl?.length) return;
    [...x.hl].sort((p, q) => q.s - p.s).forEach((h, idx) => {
      let pos = 0;
      for (const t of textNodes(b)) {
        const L = t.data.length, a = Math.max(h.s, pos), z = Math.min(h.e, pos + L);
        if (a < z) { const r = document.createRange(); r.setStart(t, a - pos); r.setEnd(t, z - pos); const m = document.createElement('mark'); m.className = 'hl c' + h.c; m.dataset.hs = h.s; r.surroundContents(m); }
        pos += L;
      }
    });
  }
  function paintSec(sEl) {
    const x = store.sec(cur.slug, sEl.dataset.key);
    sEl.classList.toggle('saved', !!x?.saved);
    let n = sEl.querySelector(':scope > .lb-note');
    if (x?.note) { if (!n) { n = document.createElement('div'); n.className = 'lb-note'; sEl.appendChild(n); } n.textContent = x.note; } else n?.remove();
  }
  function decorate(sEl) { if (!store.sec(cur.slug, sEl.dataset.key)) return; paintHL(sEl); paintSec(sEl); }
  const secInfo = sEl => ({ title: cur.title, num: sEl.dataset.num });
  function cite(sEl) {
    const b = sEl.querySelector('.lb-s-b').cloneNode(true); b.querySelectorAll('sup').forEach(x => x.remove());
    const v = cur.v, unv = cur.law.status === 'unverified';
    return `${cur.title} ${sEl.dataset.num}\n${b.textContent.trim()}\n\nที่มา: ${v?.source?.name || 'แหล่งข้อมูลต้นฉบับ'}${v?.source?.collectedAt ? ` (รวบรวมเมื่อ ${thDate(v.source.collectedAt)})` : ''} ผ่าน Vellum คลังกฎหมาย ${location.origin}/library/${cur.slug}#${sEl.id}`
      + (unv ? '\nหมายเหตุ: ยังไม่ยืนยันว่าเป็นฉบับปัจจุบัน ตรวจกับราชกิจจานุเบกษาก่อนอ้างอิง' : `\nสถานะ: ${cur.law.statusLabel}`);
  }
  async function copy(text) { try { await navigator.clipboard.writeText(text); return true; } catch { const t = document.createElement('textarea'); t.value = text; document.body.appendChild(t); t.select(); let ok = false; try { ok = document.execCommand('copy'); } catch {} t.remove(); return ok; } }
  function closeBar() { document.querySelectorAll('.lb-bar').forEach(x => x.remove()); document.querySelectorAll('.lb-s.act').forEach(x => x.classList.remove('act')); }
  function openBar(sEl) {
    const was = sEl.querySelector(':scope > .lb-bar'); closeBar(); if (was) return;
    const x = store.sec(cur.slug, sEl.dataset.key) || {};
    const bar = document.createElement('div'); bar.className = 'lb-bar'; bar.setAttribute('role', 'toolbar'); bar.setAttribute('aria-label', 'เครื่องมือ ' + sEl.dataset.num);
    bar.innerHTML = `<button type="button" data-a="save" aria-pressed="${!!x.saved}">${ic('<path d="M6 3h12v18l-6-4-6 4z"/>')}${x.saved ? 'บันทึกแล้ว' : 'บันทึก'}</button>
      <button type="button" data-a="hl">${ic('<path d="M4 20h7M14.5 4.5l5 5L10 19H5v-5z"/>')}ไฮไลต์ทั้งมาตรา</button>
      <button type="button" data-a="note">${ic('<path d="M5 4h14v12l-4 4H5z"/><path d="M15 20v-4h4"/>')}${x.note ? 'แก้โน้ต' : 'โน้ต'}</button>
      <button type="button" data-a="copy">${ic('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/>')}คัดลอกพร้อมอ้างอิง</button>
      <button type="button" data-a="link">${ic('<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>')}ลิงก์</button>
      <p class="lb-bar-tip">หรือลากเลือกข้อความในมาตราเพื่อไฮไลต์เฉพาะช่วง</p>`;
    sEl.querySelector('.lb-s-b').after(bar); sEl.classList.add('act');
    bar.addEventListener('click', async e => {
      const a = e.target.closest('button[data-a]')?.dataset.a; if (!a) return;
      const key = sEl.dataset.key;
      if (a === 'save') { const r = store.upSec(cur.slug, key, secInfo(sEl), y => { y.saved = !y.saved; }); paintSec(sEl); toast(r?.saved ? 'บันทึก' + sEl.dataset.num + 'แล้ว' : 'เอาออกจากบันทึกแล้ว'); closeBar(); }
      if (a === 'hl') { const L = textNodes(sEl.querySelector('.lb-s-b')).reduce((n, t) => n + t.data.length, 0);
        store.upSec(cur.slug, key, secInfo(sEl), y => { y.hl = (y.hl || []).filter(h => !(h.s === 0 && h.e === L)); y.hl.push({ s: 0, e: L, c: '1', t: sEl.querySelector('.lb-s-b').textContent.slice(0, 80) }); });
        paintHL(sEl); toast('ไฮไลต์ทั้งมาตราแล้ว · แตะที่ไฮไลต์เพื่อลบ'); closeBar(); }
      if (a === 'note') { bar.innerHTML = `<form class="lb-noteform"><label for="nt">โน้ตส่วนตัว · ${esc(sEl.dataset.num)}</label><textarea id="nt" maxlength="600" rows="3" placeholder="เช่น ใช้กับข้อ 5 ในสัญญาเช่า"></textarea>
          <div><button type="submit" class="lb-btn primary">บันทึกโน้ต</button>${x.note ? ' <button type="button" class="lb-btn" data-del>ลบโน้ต</button>' : ''} <button type="button" class="lb-btn" data-cancel>ยกเลิก</button></div></form>`;
        const f = bar.querySelector('form'); f.querySelector('textarea').value = x.note || ''; f.querySelector('textarea').focus();
        f.addEventListener('submit', ev => { ev.preventDefault(); store.upSec(cur.slug, key, secInfo(sEl), y => { y.note = f.querySelector('textarea').value.trim(); }); paintSec(sEl); closeBar(); toast('บันทึกโน้ตแล้ว'); });
        f.querySelector('[data-cancel]').onclick = closeBar;
        const del = f.querySelector('[data-del]'); if (del) del.onclick = () => { store.upSec(cur.slug, key, {}, y => { y.note = ''; }); paintSec(sEl); closeBar(); toast('ลบโน้ตแล้ว'); };
      }
      if (a === 'copy') { toast(await copy(cite(sEl)) ? 'คัดลอก' + sEl.dataset.num + 'พร้อมที่มาแล้ว' : 'คัดลอกไม่สำเร็จ'); closeBar(); }
      if (a === 'link') { history.replaceState({}, '', '#' + sEl.id); toast(await copy(location.href) ? 'คัดลอกลิงก์มาตรานี้แล้ว' : 'คัดลอกไม่สำเร็จ'); closeBar(); }
    });
  }
  // แตะเลขมาตรา = เปิดเครื่องมือ · แตะไฮไลต์ = ลบ · เลือกข้อความ = ปุ่มไฮไลต์ลอย
  document.addEventListener('click', e => {
    const n = e.target.closest('.lb-text .lb-s-n'); if (n && cur) { e.preventDefault(); openBar(n.closest('.lb-s')); return; }
    const m = e.target.closest('.lb-text mark.hl'); if (m && cur && !getSelection().toString()) {
      const sEl = m.closest('.lb-s'), hs = Number(m.dataset.hs);
      store.upSec(cur.slug, sEl.dataset.key, {}, y => { y.hl = (y.hl || []).filter(h => h.s !== hs); }); paintHL(sEl); toast('ลบไฮไลต์แล้ว');
    }
  });
  let pop = null;
  const hidePop = () => { pop?.remove(); pop = null; };
  document.addEventListener('selectionchange', () => { if (pop && !getSelection().toString()) setTimeout(() => { if (!getSelection().toString()) hidePop(); }, 150); });
  const showPop = () => {
    const sel = getSelection(); if (!cur || !sel.rangeCount || sel.isCollapsed) return;
    const r = sel.getRangeAt(0), b1 = r.startContainer.parentElement?.closest('.lb-text .lb-s-b'), b2 = r.endContainer.parentElement?.closest('.lb-text .lb-s-b');
    if (!b1 || b1 !== b2) return;
    const s0 = offsetOf(b1, r.startContainer, r.startOffset), e0 = offsetOf(b1, r.endContainer, r.endOffset);
    if (s0 < 0 || e0 <= s0) return;
    hidePop(); pop = document.createElement('div'); pop.className = 'lb-pop';
    pop.innerHTML = '<span>ไฮไลต์</span>' + HL.map(([c, t]) => `<button type="button" class="c${c}" data-c="${c}" aria-label="ไฮไลต์สี${t}"></button>`).join('');
    const rc = r.getBoundingClientRect(); pop.style.left = Math.max(8, Math.min(innerWidth - 190, rc.left + rc.width / 2 - 90)) + 'px'; pop.style.top = (rc.top + scrollY - 48) + 'px';
    document.body.appendChild(pop);
    pop.addEventListener('pointerdown', ev => ev.preventDefault());
    pop.addEventListener('click', ev => {
      const c = ev.target.closest('[data-c]')?.dataset.c; if (!c) return;
      const sEl = b1.closest('.lb-s'), text = sel.toString().trim().slice(0, 160);
      store.upSec(cur.slug, sEl.dataset.key, secInfo(sEl), y => { y.hl = (y.hl || []).filter(h => h.e <= s0 || h.s >= e0); y.hl.push({ s: s0, e: e0, c, t: text }); });
      sel.removeAllRanges(); hidePop(); paintHL(sEl); toast('ไฮไลต์แล้ว · ดูรวมได้ที่ "บันทึกของฉัน"');
    });
  };
  document.addEventListener('mouseup', () => setTimeout(showPop, 10));
  document.addEventListener('touchend', () => setTimeout(showPop, 350));

  function renderAside(law, v) {
    const el = $main.querySelector('[data-aside]');
    const ev = law.events || [];
    const src = v?.source || {};
    el.innerHTML = `
      <section class="lb-box"><h2>แหล่งที่มา</h2>
        <dl>
          <dt>ข้อมูลจาก</dt><dd data-src></dd>
          <dt>รวบรวมเมื่อ</dt><dd>${thDate(src.collectedAt)}</dd>
          <dt>สิทธิการใช้</dt><dd data-lic></dd>
          ${v?.sourceUrl ? `<dt>ต้นฉบับ</dt><dd><a href="${esc(v.sourceUrl)}" target="_blank" rel="noopener">เปิดหน้าต้นฉบับ</a></dd>` : ''}
          <dt>PDF</dt><dd><a href="/law-print.html?slug=${encodeURIComponent(law.slug || cur.slug)}">⬇ ฉบับจัดพิมพ์โดย Vellum</a><br><small style="color:var(--ink-3)">ไม่ใช่เอกสารทางราชการ · ระบุวันที่ตรวจและลิงก์ฉบับจริง</small></dd>
          ${v?.gazette ? `<dt>ราชกิจจาฯ</dt><dd><span data-gaz></span><br><small style="color:var(--ink-3)">อ้างอิงแรกที่พบในเอกสาร</small></dd>` : ''}
        </dl>
        ${v?.quality?.gaps ? `<p style="margin-top:10px">เลขมาตราในข้อมูลชุดนี้ขาดช่วง ${toTh(v.quality.gaps)} เลข ตรวจกับต้นฉบับก่อนอ้างอิง</p>` : ''}
      </section>
      ${ev.length ? '' : '<!--'}<section class="lb-box"><h2>ประวัติการประกาศและแก้ไข</h2>
        ${ev.length ? `<ol class="lb-tl">${ev.map((e, i) => `<li class="${esc(e.kind)}"><time>${thDate(e.date)}</time><span data-ev="${i}"></span></li>`).join('')}</ol>
          <p style="margin-top:6px;font-size:13px">ดึงจากเชิงอรรถในข้อมูลต้นฉบับ ยังไม่ได้ตรวจยืนยัน</p>` : '<p>ยังไม่มีข้อมูล</p>'}
      </section>${ev.length ? '' : '-->'}`;
    el.querySelector('[data-src]').textContent = src.name || '—';
    el.querySelector('[data-lic]').textContent = src.license || '—';
    if (v?.gazette) el.querySelector('[data-gaz]').textContent = v.gazette;
    el.querySelectorAll('[data-ev]').forEach(s => { const e = ev[Number(s.dataset.ev)]; s.textContent = e.title + (e.gazette ? ' · ' + e.gazette : ''); });
  }

  // ---------- แอดมิน: ยืนยันสถานะ ----------
  const EVIDENCE_URL = 'https://www.ocs.go.th/searchlaw';
  const needsVerify = l => l.status === 'unverified' || !l.is_current_verified;
  // รุ่นล่าสุดเป็นฉบับรวมกฤษฎีกาที่คัดลอกปี ๒๕๖๙ (ชุดเตรียมไว้) และยังไม่ยืนยัน — ไม่รวมชุดแกนปี ๒๕๖๔ ที่ข้อความอาจเก่า
  const freshKrisdika = l => needsVerify(l) && /คัดลอกเมื่อ .*256[9-9]|คัดลอกเมื่อ .*257/.test(l.version_label || '');
  const autoNote = l => {
    const asOf = /ข้อมูล ณ ([^)]+)\)/.exec(l.version_label || '');
    const am = l.latest_amend ? String(l.latest_amend).replace(/\s+/g, ' ').slice(0, 160) : '';
    return (`ฉบับรวมกฤษฎีกา${asOf ? ' ณ ' + asOf[1] : ''}` + (am ? ` · แก้ไขล่าสุด: ${am}` : '')).slice(0, 500);
  };

  // ---------- แอดมิน: นำเข้าจาก PDF ----------
  const normTitle = t => String(t || '').replace(/[๐-๙]/g, c => TH.indexOf(c)).replace(/พุทธศักราช/g, 'พ.ศ.').replace(/[\s"“”]+/g, '').toLowerCase();
  const baseTitle = t => normTitle(t).replace(/พ\.ศ\.\d{4}.*$/, '');
  let pdfLib = null;
  async function loadPdf() {
    if (pdfLib) return pdfLib;
    const [pdfjs, conv] = await Promise.all([import('/pdfjs-6.2.108.min.mjs'), import('/pdf2law.js?v=3')]);
    pdfjs.GlobalWorkerOptions.workerSrc = '/pdfjs-6.2.108.worker.min.mjs';
    return (pdfLib = { pdfjs, conv });
  }
  function pdfBatch(box, d, tok) {
    const rowsEl = box.querySelector('[data-pdfrows]'), goEl = box.querySelector('[data-pdfgo]'), sumEl = box.querySelector('[data-pdfsum]'), dateEl = box.querySelector('[data-pdfdate]');
    dateEl.value = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10);
    let rows = [], busy = false;
    const matchLaw = title => {
      const n = normTitle(title), b = baseTitle(title);
      return d.laws.find(l => normTitle(l.title) === n) || (d.laws.filter(l => baseTitle(l.title) === b).length === 1 ? d.laws.find(l => baseTitle(l.title) === b) : null);
    };
    const LABEL = { wait: 'รอคิว', conv: 'กำลังแปลง', check: 'กำลังตรวจ', ok: 'พร้อมนำเข้า', warn: 'ควรดูก่อน', bad: 'นำเข้าไม่ได้', imp: 'กำลังนำเข้า', done: 'นำเข้าแล้ว' };
    const draw = () => {
      rowsEl.innerHTML = rows.map((r, i) => `<div class="lb-pdfrow ${r.state}" data-i="${i}">
        <label class="lb-pdfck"><input type="checkbox" ${r.pick ? 'checked' : ''} ${['ok', 'warn'].includes(r.state) && !busy ? '' : 'disabled'} aria-label="เลือกไฟล์นี้"></label>
        <div class="lb-pdfmain">
          <div class="lb-pdfst"><b>${LABEL[r.state]}</b>${r.progress ? ` · ${esc(r.progress)}` : ''}</div>
          <textarea class="lb-pdft" rows="2" placeholder="ชื่อกฎหมาย" ${r.text && !busy && r.state !== 'done' ? '' : 'disabled'} aria-label="ชื่อกฎหมาย (แก้ได้)">${esc(r.title || '')}</textarea>
          <div class="lb-count">${esc(r.file.name)}${r.info ? ' · ' + r.info : ''}</div>
          ${r.notes?.length ? `<ul class="lb-warn">${r.notes.map(n => `<li>${n}</li>`).join('')}</ul>` : ''}
        </div></div>`).join('');
      const picked = rows.filter(r => r.pick && ['ok', 'warn'].includes(r.state));
      const working = rows.some(r => ['wait', 'conv', 'check'].includes(r.state));
      sumEl.textContent = rows.length ? `${toTh(rows.length)} ไฟล์ · พร้อม ${toTh(rows.filter(r => r.state === 'ok').length)} · ควรดู ${toTh(rows.filter(r => r.state === 'warn').length)} · ไม่ได้ ${toTh(rows.filter(r => r.state === 'bad').length)}` : '';
      goEl.innerHTML = rows.length && !working ? `<button type="button" class="lb-btn primary" data-pdfimp ${picked.length && !busy ? '' : 'disabled'}>นำเข้า ${toTh(picked.length)} ฉบับที่เลือก</button> <span class="lb-msg" data-pdfmsg></span>` : '';
    };
    async function check(r) {
      r.state = 'check'; r.progress = ''; draw();
      let p;
      try { p = await api('/admin/preview', { method: 'POST', body: JSON.stringify({ title: r.title, text: r.text }) }); }
      catch (e) { r.state = 'bad'; r.notes = [esc(e.message)]; draw(); return; }
      const q = p.quality, notes = [];
      let state = 'ok';
      if (!q.mainSections) { state = 'bad'; notes.push('หามาตราไม่เจอ ไฟล์นี้อาจไม่ใช่ฉบับรวมของกฤษฎีกา'); }
      if (r.bad) { state = 'bad'; notes.push(`มีตัวอักษรที่แปลงไม่ได้ ${toTh(r.bad)} ตัว ส่งไฟล์นี้ให้ผู้พัฒนาตรวจ`); }
      if (q.gaps) { if (state === 'ok') state = 'warn'; notes.push(`เลขมาตราขาดช่วง ${toTh(q.gaps)} จุด (${esc(q.gapList.slice(0, 4).join(', '))})`); }
      if (p.existing?.mainSections && q.mainSections < p.existing.mainSections * 0.9) { if (state === 'ok') state = 'warn'; notes.push(`มาตราน้อยกว่าฉบับเดิมในคลังมาก (${toTh(q.mainSections)} จาก ${toTh(p.existing.mainSections)})`); }
      if (p.duplicateOf) { if (state === 'ok') state = 'warn'; notes.push('ข้อความตรงกับฉบับในคลังทุกตัวอักษร นำเข้าแล้วจะแค่เติมประวัติการแก้ไข'); }
      const am = p.latestAmendments.length ? p.latestAmendments[p.latestAmendments.length - 1].title : '';
      r.info = `${toTh(q.mainSections)} มาตรา (${esc(toTh(q.first || '-'))}–${esc(toTh(q.last || '-'))}) · ${p.existing ? 'ฉบับใหม่ของกฎหมายเดิม' : '<b>กฎหมายใหม่</b>'}${am ? ' · แก้ไขล่าสุด: ' + esc(toTh(am.slice(0, 90))) : ''}`;
      r.state = state; r.notes = notes; r.pick = state === 'ok'; r.existing = p.existing;
      draw();
    }
    async function convert(r) {
      r.state = 'conv'; draw();
      try {
        const { pdfjs, conv } = await loadPdf();
        const data = new Uint8Array(await r.file.arrayBuffer());
        const out = await conv.pdfToLawText(pdfjs, data, (i, n) => { r.progress = `หน้า ${toTh(i)}/${toTh(n)}`; if (i % 5 === 0 || i === n) draw(); });
        r.text = out.text; r.bad = out.badGlyphs;
        const m = matchLaw(out.title);
        r.title = m ? m.title : out.title;
      } catch (e) { r.state = 'bad'; r.progress = ''; r.notes = ['แปลง PDF ไม่สำเร็จ: ' + esc(e.message || e)]; draw(); return; }
      await check(r);
    }
    box.querySelector('[data-pdffile]').addEventListener('change', async e => {
      const files = [...e.target.files].filter(f => /\.pdf$/i.test(f.name) || f.type === 'application/pdf');
      e.target.value = '';
      if (!files.length || busy) return;
      const fresh = files.map(file => ({ file, state: 'wait', pick: false }));
      rows = rows.filter(r => r.state !== 'done').concat(fresh); draw();
      for (const r of fresh) { if (tok !== viewToken) return; await convert(r); }
    });
    rowsEl.addEventListener('change', e => {
      const row = e.target.closest('.lb-pdfrow'); if (!row) return;
      const r = rows[Number(row.dataset.i)];
      if (e.target.type === 'checkbox') { r.pick = e.target.checked; draw(); }
      else if (e.target.classList.contains('lb-pdft')) { r.title = e.target.value.trim(); if (r.title) check(r); }
    });
    goEl.addEventListener('click', async e => {
      if (!e.target.closest('[data-pdfimp]') || busy) return;
      const list = rows.filter(r => r.pick && ['ok', 'warn'].includes(r.state));
      if (!list.length) return;
      busy = true; list.forEach(r => { r.state = 'imp'; }); draw();
      const msg = () => goEl.querySelector('[data-pdfmsg]');
      const label = 'ฉบับรวมแก้ไข (ข้อมูล ณ ' + thDate(dateEl.value) + ')';
      const source = { name: 'สำนักงานคณะกรรมการกฤษฎีกา (ระบบค้นหากฎหมาย)', homepage: 'https://www.ocs.go.th/searchlaw', license: 'ไม่มีลิขสิทธิ์ตามมาตรา 7 พ.ร.บ.ลิขสิทธิ์ พ.ศ. 2537', note: 'แอดมินอัปโหลด PDF ฉบับรวมแก้ไข แปลงเป็นข้อความในเบราว์เซอร์' };
      // แบ่งเป็นชุด: ไม่เกิน 20 ฉบับ และไม่เกินราว 9 MB ต่อคำขอ
      const chunks = []; let cur = [], size = 0;
      for (const r of list) { const n = r.text.length * 3; if (cur.length && (cur.length >= 20 || size + n > 9e6)) { chunks.push(cur); cur = []; size = 0; } cur.push(r); size += n; }
      if (cur.length) chunks.push(cur);
      try {
        for (let c = 0; c < chunks.length; c++) {
          if (msg()) msg().textContent = `ชุดที่ ${toTh(c + 1)}/${toTh(chunks.length)} กำลังนำเข้า…`;
          const { jobId } = await api('/admin/upload', { method: 'POST', body: JSON.stringify({ source, laws: chunks[c].map(r => ({ title: r.existing ? r.existing.title : r.title, text: r.text, label })) }) });
          let j = {};
          for (;;) {
            await new Promise(res => setTimeout(res, 1500));
            j = await api('/admin/jobs/' + jobId).catch(() => j);
            if (msg() && j.total) msg().textContent = `ชุดที่ ${toTh(c + 1)}/${toTh(chunks.length)} · ${toTh(j.done)}/${toTh(j.total)} ฉบับ`;
            if (j.status === 'done' || j.status === 'failed') break;
          }
          chunks[c].forEach(r => { r.state = 'done'; r.pick = false; });
          if (j.log?.length) chunks[c][0].notes = (chunks[c][0].notes || []).concat(j.log.slice(-5).map(esc));
          draw();
        }
        busy = false; draw();
        if (msg()) { msg().className = 'lb-msg ok'; msg().textContent = 'นำเข้าเสร็จแล้ว · อย่าลืมยืนยันสถานะในตารางด้านล่าง'; }
        setTimeout(() => tok === viewToken && route(), 2500);
      } catch (err) {
        busy = false; list.filter(r => r.state === 'imp').forEach(r => { r.state = 'ok'; r.pick = true; }); draw();
        if (msg()) { msg().className = 'lb-msg err'; msg().textContent = err.message; }
      }
    });
  }

  // ---------- แอดมิน ----------
  async function viewAdmin(tok) {
    document.title = 'จัดการข้อมูล · คลังกฎหมาย';
    if (!me?.is_admin) { $main.innerHTML = `<div class="lb-band"><div><b>หน้านี้สำหรับแอดมิน</b><br>เข้าสู่ระบบด้วยบัญชีแอดมินที่ <a href="/">หน้าหลัก</a> แล้วกลับมาที่นี่</div></div>`; return; }
    $main.innerHTML = `<div class="lb-adm"><h1>จัดการข้อมูลคลังกฎหมาย</h1><p class="lb-count">ทุกฉบับที่นำเข้าเริ่มที่สถานะ "ยังไม่ยืนยัน" จนกว่าจะแนบหลักฐานและยืนยัน</p><div data-adm><span class="sk" style="height:120px"></span></div></div>`;
    let d;
    try { d = await api('/admin/overview'); } catch (e) { $main.querySelector('[data-adm]').innerHTML = errBox(e); return; }
    if (tok !== viewToken) return;
    const job = d.jobs[0];
    $main.querySelector('[data-adm]').innerHTML = `
      <section class="lb-box"><h2 style="margin:0 0 6px;font-size:16px">นำเข้าชุดแกน (${'กฎหมายเกี่ยวกับสัญญา ๓๓ ฉบับ'})</h2>
        <p>ข้อมูลจากเว็บไซต์สำนักงานคณะกรรมการกฤษฎีกา รวบรวมโดยโครงการ PyThaiNLP เมื่อ ๒๐ มิ.ย. ๒๕๖๔ (CC0) นำเข้าซ้ำได้ ระบบข้ามฉบับที่มีอยู่แล้ว</p>
        <button class="lb-btn primary" data-seed ${d.running ? 'disabled' : ''}>นำเข้าชุดแกน</button>
        <div data-job></div>
      </section>
      <section class="lb-box"><h2 style="margin:0 0 6px;font-size:16px">นำเข้าฉบับรวมกฤษฎีกาที่เตรียมไว้ (๒๕ ฉบับ)</h2>
        <p>จราจรทางบก · เช็ค · การสาธารณสุข · ราคาสินค้า · แอลกอฮอล์ · ยา · มอก. · ชั่งตวงวัด · ภาษีป้าย · การพนัน · สินทรัพย์ดิจิทัล · ฟอกเงิน · ทะเบียนราษฎร · คุ้มครองเด็ก · สถาบันครอบครัว · จัดหางาน · ข้อสัญญาไม่เป็นธรรม · เงินทดแทน · กองทุนสำรองเลี้ยงชีพ · PDPA · ทวงถามหนี้ · คนต่างด้าว · อาชญากรรมเทคโนโลยี และรุ่นปัจจุบันของคุ้มครองแรงงานกับประมวลรัษฎากร — ฉบับที่ข้อความตรงกับในคลังจะข้าม ฉบับเดิมที่ข้อความใหม่กว่าจะเพิ่มเป็นรุ่นใหม่ ไม่ลบรุ่นเก่า ทุกฉบับเริ่มที่สถานะ "ยังไม่ยืนยัน"</p>
        <button class="lb-btn primary" data-extra ${d.running ? 'disabled' : ''}>นำเข้า ๒๕ ฉบับ</button>
      </section>
      <section class="lb-box lb-upd" data-pdfbox>
        <h2>นำเข้าจาก PDF กฤษฎีกา <small>หลายไฟล์พร้อมกัน</small></h2>
        <ol class="lb-steps"><li>เปิดฉบับ "รวมแก้ไขล่าสุด" ในระบบค้นหากฎหมายของกฤษฎีกา แล้วสั่งพิมพ์/แชร์เป็น PDF</li><li>เลือกไฟล์ PDF ได้ครั้งละหลายไฟล์ ระบบแปลงในเครื่องนี้ แล้วตรวจให้ทีละไฟล์</li><li>ติ๊กเฉพาะแถวที่ต้องการ แล้วกดนำเข้า (แถวสีเขียวติ๊กไว้ให้แล้ว)</li></ol>
        <div class="lb-updform">
          <label>ข้อมูล ณ วันที่ (วันที่ดาวน์โหลดจากกฤษฎีกา) <input type="date" data-pdfdate></label>
          <div class="lb-updrow"><label class="lb-btn lb-file">เลือกไฟล์ PDF<input type="file" accept="application/pdf,.pdf" multiple hidden data-pdffile></label><span class="lb-count" data-pdfsum></span></div>
          <div class="lb-pdfrows" data-pdfrows></div>
          <div data-pdfgo></div>
        </div>
      </section>
      <section class="lb-box lb-upd" data-upd>
        <h2>อัปเดตตัวบทเป็นฉบับปัจจุบัน <small>ทีละฉบับ</small></h2>
        <ol class="lb-steps"><li>เปิดฉบับ "รวมแก้ไขล่าสุด" ของกฎหมายนั้นจากระบบค้นหากฎหมายของสำนักงานคณะกรรมการกฤษฎีกา</li><li>คัดลอกข้อความทั้งฉบับ (รวมเชิงอรรถท้ายเอกสาร) มาวางด้านล่าง หรือเลือกไฟล์ .txt</li><li>กด "ตรวจก่อนนำเข้า" ดูว่าระบบแบ่งมาตราถูก แล้วจึงนำเข้า</li></ol>
        <form class="lb-updform" data-updf>
          <label>กฎหมาย <select name="law"><option value="">— เลือกฉบับที่มีในคลัง —</option>${d.laws.map((l, i) => `<option value="${i}">${esc(l.title)}</option>`).join('')}<option value="new">+ กฎหมายใหม่ (พิมพ์ชื่อเอง)</option></select></label>
          <label data-newt hidden>ชื่อกฎหมาย (ตามราชกิจจานุเบกษา) <input name="title" maxlength="400" placeholder="เช่น พระราชบัญญัติคุ้มครองแรงงาน พ.ศ. 2541"></label>
          <label>ข้อมูล ณ วันที่ (วันที่คัดลอกจากแหล่ง) <input name="asOf" type="date" required></label>
          <label>ข้อความทั้งฉบับ <textarea name="text" rows="7" placeholder="วางข้อความฉบับรวมแก้ไขที่นี่"></textarea></label>
          <div class="lb-updrow"><label class="lb-btn lb-file">เลือกไฟล์ .txt<input type="file" accept=".txt,text/plain" hidden data-file></label><span class="lb-count" data-len></span></div>
          <p class="lb-src">แหล่งที่มา: สำนักงานคณะกรรมการกฤษฎีกา · ตัวบทกฎหมายไม่มีลิขสิทธิ์ตามมาตรา ๗ พ.ร.บ.ลิขสิทธิ์ พ.ศ. ๒๕๓๗ · <b>ห้ามคัดลอกจากเว็บเอกชนหรือหนังสือที่เรียบเรียงเอง</b></p>
          <div><button type="submit" class="lb-btn">ตรวจก่อนนำเข้า</button></div>
          <div data-pv></div>
        </form>
      </section>
      <section class="lb-box"><h2 style="margin:0 0 10px;font-size:16px">กฎหมายในคลัง (${toTh(d.laws.length)})</h2>
        <div class="lb-bulk" data-bulk>
          <div class="lb-bulk-top"><b data-bcount>เลือก ๐ ฉบับ</b>
            <button type="button" class="lb-btn" data-bpick>เลือกที่ยังไม่ยืนยัน (${toTh(d.laws.filter(needsVerify).length)})</button>
            <button type="button" class="lb-btn" data-bfresh>เลือกฉบับกฤษฎีกาที่เพิ่งนำเข้า (${toTh(d.laws.filter(freshKrisdika).length)})</button>
            <button type="button" class="lb-btn" data-bclear>ล้าง</button></div>
          <form class="lb-verify" data-bform hidden>
            <label>สถานะ <select name="status">${Object.entries(d.statuses).map(([k, v]) => `<option value="${k}"${k === 'in_force' ? ' selected' : ''}>${esc(v)}</option>`).join('')}</select></label>
            <label>ลิงก์หลักฐาน (ใส่ให้อัตโนมัติ) <input name="evidenceUrl" type="url" value="${EVIDENCE_URL}"></label>
            <label><input type="checkbox" name="current" checked> ข้อความในคลังตรงกับฉบับปัจจุบันตามหลักฐาน</label>
            <p class="lb-count">บันทึกจะเขียนให้อัตโนมัติทีละฉบับ เช่น "ฉบับรวมกฤษฎีกา ณ ๒๒ พ.ย. ๒๕๖๙ · แก้ไขล่าสุด: …"</p>
            <div><button class="lb-btn primary" data-bgo>ยืนยันสถานะที่เลือก</button> <span class="lb-msg" data-bmsg></span></div>
          </form>
        </div>
        <div style="overflow:auto"><table class="lb-tbl"><thead><tr><th></th><th>ชื่อ</th><th>มาตรา</th><th>สถานะ</th><th></th></tr></thead><tbody data-laws></tbody></table></div>
      </section>`;
    const tbody = $main.querySelector('[data-laws]');
    tbody.innerHTML = d.laws.map((l, i) => {
      const q = l.quality || {};
      return `<tr data-i="${i}"><td class="lb-ckcell"><input type="checkbox" data-ck aria-label="เลือกฉบับนี้"></td><td><a href="/library/${esc(l.slug)}" data-nav data-t></a>${q.gaps ? `<div class="flag">เลขมาตราขาดช่วง ${toTh(q.gaps)}: ${esc((q.gapList || []).slice(0, 4).join(', '))}</div>` : ''}</td>
        <td>${toTh(q.mainSections ?? 0)}</td><td>${status(l.status, d.statuses[l.status])}${l.is_current_verified ? '<div class="lb-count">ฉบับปัจจุบัน ✓</div>' : ''}</td>
        <td><button class="lb-btn" data-open>ยืนยันสถานะ</button></td></tr>`;
    }).join('') || '<tr><td colspan="5" class="lb-empty">ยังไม่มีข้อมูล กด "นำเข้าชุดแกน"</td></tr>';
    tbody.querySelectorAll('[data-t]').forEach(a => { a.textContent = d.laws[Number(a.closest('tr').dataset.i)].title; });
    tbody.addEventListener('click', e => {
      const btn = e.target.closest('[data-open]'); if (!btn) return;
      const tr = btn.closest('tr'), l = d.laws[Number(tr.dataset.i)];
      if (tr.nextElementSibling?.classList.contains('lb-vrow')) { tr.nextElementSibling.remove(); return; }
      const row = document.createElement('tr'); row.className = 'lb-vrow';
      row.innerHTML = `<td colspan="5"><form class="lb-verify">
        <label>สถานะ <select name="status">${Object.entries(d.statuses).map(([k, v]) => `<option value="${k}"${k === l.status ? ' selected' : ''}>${esc(v)}</option>`).join('')}</select></label>
        <label>ลิงก์หลักฐานจากแหล่งทางการ (ราชกิจจานุเบกษา / กฤษฎีกา) <input name="evidenceUrl" type="url" placeholder="https://" value="${esc(l.status_evidence_url || EVIDENCE_URL)}"></label>
        <label><input type="checkbox" name="current" ${l.is_current_verified || needsVerify(l) ? 'checked' : ''}> ข้อความฉบับนี้ตรงกับฉบับปัจจุบันตามหลักฐาน</label>
        <label>บันทึก (เขียนให้อัตโนมัติ แก้ได้) <input name="note" maxlength="500" value="${esc(l.status_note || autoNote(l))}"></label>
        <div><button class="lb-btn primary">บันทึกการยืนยัน</button> <span class="lb-msg" data-msg></span></div></form></td>`;
      tr.after(row);
      row.querySelector('form').addEventListener('submit', async ev => {
        ev.preventDefault(); const f = ev.target, msg = row.querySelector('[data-msg]');
        msg.className = 'lb-msg'; msg.textContent = 'กำลังบันทึก…';
        try {
          await api(`/admin/laws/${l.id}/verify`, { method: 'POST', body: JSON.stringify({ status: f.status.value, evidenceUrl: f.evidenceUrl.value.trim(), note: f.note.value, currentVersionId: f.current.checked ? l.version_id : 0 }) });
          msg.className = 'lb-msg ok'; msg.textContent = 'บันทึกแล้ว'; setTimeout(() => route(), 700);
        } catch (e2) { msg.className = 'lb-msg err'; msg.textContent = e2.message; }
      });
    });
    // ---- ยืนยันสถานะหลายฉบับ: ลิงก์หลักฐาน + บันทึกอัตโนมัติ ส่งทีละฉบับ ----
    const bulk = $main.querySelector('[data-bulk]'), bform = bulk.querySelector('[data-bform]');
    const picked = () => [...tbody.querySelectorAll('[data-ck]:checked')].map(c => d.laws[Number(c.closest('tr').dataset.i)]);
    const syncBulk = () => { const n = picked().length; bulk.querySelector('[data-bcount]').textContent = `เลือก ${toTh(n)} ฉบับ`; bform.hidden = !n; bform.querySelector('[data-bgo]').textContent = `ยืนยันสถานะ ${toTh(n)} ฉบับที่เลือก`; };
    tbody.addEventListener('change', e => { if (e.target.matches('[data-ck]')) syncBulk(); });
    bulk.querySelector('[data-bpick]').addEventListener('click', () => { tbody.querySelectorAll('tr[data-i]').forEach(tr => { const c = tr.querySelector('[data-ck]'); if (c) c.checked = needsVerify(d.laws[Number(tr.dataset.i)]); }); syncBulk(); });
    bulk.querySelector('[data-bfresh]').addEventListener('click', () => { tbody.querySelectorAll('tr[data-i]').forEach(tr => { const c = tr.querySelector('[data-ck]'); if (c) c.checked = freshKrisdika(d.laws[Number(tr.dataset.i)]); }); syncBulk(); });
    bulk.querySelector('[data-bclear]').addEventListener('click', () => { tbody.querySelectorAll('[data-ck]').forEach(c => { c.checked = false; }); syncBulk(); });
    bform.addEventListener('submit', async ev => {
      ev.preventDefault();
      const list = picked(), msg = bform.querySelector('[data-bmsg]'), btn = bform.querySelector('[data-bgo]');
      const ev2 = bform.evidenceUrl.value.trim(), st = bform.status.value, cur2 = bform.current.checked && st !== 'repealed' && st !== 'unverified';
      if (!list.length) return;
      btn.disabled = true; msg.className = 'lb-msg';
      let ok = 0; const fail = [];
      for (const l of list) {
        msg.textContent = `กำลังบันทึก ${toTh(ok + fail.length + 1)}/${toTh(list.length)}…`;
        try { await api(`/admin/laws/${l.id}/verify`, { method: 'POST', body: JSON.stringify({ status: st, evidenceUrl: ev2, note: autoNote(l), currentVersionId: cur2 ? l.version_id : 0 }) }); ok++; }
        catch (e2) { fail.push(`${l.title.slice(0, 40)}: ${e2.message}`); }
      }
      btn.disabled = false;
      msg.className = 'lb-msg ' + (fail.length ? 'err' : 'ok');
      msg.textContent = `บันทึกแล้ว ${toTh(ok)} ฉบับ` + (fail.length ? ` · ไม่สำเร็จ ${toTh(fail.length)}: ${fail.slice(0, 3).join(' / ')}` : '');
      if (!fail.length) setTimeout(() => tok === viewToken && route(), 900);
    });
    const jobEl = $main.querySelector('[data-job]');
    // ---- นำเข้าจาก PDF หลายไฟล์: แปลงในเบราว์เซอร์ (pdf.js) → ตรวจทีละไฟล์ (/admin/preview) → นำเข้าเป็นชุดละไม่เกิน 20 ฉบับ ----
    pdfBatch($main.querySelector('[data-pdfbox]'), d, tok);
    // ---- อัปเดตทีละฉบับ: ตรวจ (ไม่บันทึก) → นำเข้าเป็นฉบับใหม่ของกฎหมายเดิม ----
    const uf = $main.querySelector('[data-updf]'), pvEl = uf.querySelector('[data-pv]');
    uf.asOf.value = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10);
    const updTitle = () => uf.law.value === 'new' ? uf.title.value.trim() : (d.laws[Number(uf.law.value)]?.title || '');
    const showLen = () => { uf.querySelector('[data-len]').textContent = uf.text.value ? toTh(uf.text.value.length.toLocaleString()) + ' ตัวอักษร' : ''; pvEl.innerHTML = ''; };
    uf.law.addEventListener('change', () => { uf.querySelector('[data-newt]').hidden = uf.law.value !== 'new'; pvEl.innerHTML = ''; });
    uf.text.addEventListener('input', showLen);
    uf.querySelector('[data-file]').addEventListener('change', async e => { const f = e.target.files[0]; if (!f) return; uf.text.value = await f.text(); showLen(); });
    uf.addEventListener('submit', async e => {
      e.preventDefault();
      const title = updTitle(), text = uf.text.value;
      if (!title) { pvEl.innerHTML = '<p class="lb-msg err">เลือกกฎหมายหรือพิมพ์ชื่อก่อน</p>'; return; }
      if (text.trim().length < 50) { pvEl.innerHTML = '<p class="lb-msg err">ยังไม่ได้วางข้อความกฎหมาย</p>'; return; }
      pvEl.innerHTML = '<p class="lb-count">กำลังตรวจ…</p>';
      let r; try { r = await api('/admin/preview', { method: 'POST', body: JSON.stringify({ title, text }) }); } catch (err) { pvEl.innerHTML = `<p class="lb-msg err">${esc(err.message)}</p>`; return; }
      const q = r.quality, warn = [];
      if (r.duplicateOf) warn.push('ข้อความนี้ตรงกับฉบับที่มีในคลังแล้วทุกตัวอักษร จะไม่สร้างฉบับใหม่ · กดปุ่มด้านล่างเพื่อเติมประวัติการแก้ไขที่ตัวอ่านรุ่นก่อนหาไม่เจอ');
      if (!q.mainSections) warn.push('ระบบหามาตราไม่เจอ ข้อความอาจไม่ครบหรือรูปแบบไม่ตรง');
      if (q.gaps) warn.push(`เลขมาตราขาดช่วง ${toTh(q.gaps)} จุด (${esc(q.gapList.slice(0, 4).join(', '))}) อาจคัดลอกมาไม่ครบ`);
      if (r.existing?.mainSections && q.mainSections < r.existing.mainSections * 0.9) warn.push(`มีมาตราน้อยกว่าฉบับเดิมมาก (${toTh(q.mainSections)} จาก ${toTh(r.existing.mainSections)})`);
      if (uf.law.value !== 'new' && !r.existing) warn.push('ชื่อในระบบไม่ตรงกับฉบับเดิม จะถูกสร้างเป็นกฎหมายใหม่');
      const ok = q.mainSections > 0;
      pvEl.innerHTML = `<div class="lb-pvcard">
        <div class="lb-pvt">${r.existing ? `ฉบับใหม่ของ <b></b>` : `กฎหมายใหม่ <b></b>`}</div>
        <dl><dt>มาตราในตัวบทหลัก</dt><dd>${toTh(q.mainSections)} มาตรา (${esc(toTh(q.first || '-'))} – ${esc(toTh(q.last || '-'))})</dd>
          ${r.existing?.mainSections ? `<dt>ฉบับเดิมในคลัง</dt><dd>${toTh(r.existing.mainSections)} มาตรา</dd>` : ''}
          <dt>เชิงอรรถ</dt><dd>${toTh(q.footnotes)}</dd>
          <dt>แก้ไขล่าสุดที่เอกสารอ้างถึง</dt><dd>${r.latestAmendments.length ? r.latestAmendments.slice().reverse().map(a => `<div>${esc(toTh(a.title))}</div>`).join('') : 'ไม่พบ'}</dd></dl>
        ${warn.length ? `<ul class="lb-warn">${warn.map(w => `<li>${w}</li>`).join('')}</ul>` : '<p class="lb-msg ok">แบ่งมาตราได้ครบ ไม่พบเลขขาดช่วง</p>'}
        <p class="lb-count">นำเข้าแล้วสถานะยังเป็น "ยังไม่ยืนยัน" จนกว่าจะกดยืนยันพร้อมหลักฐาน · ฉบับเก่ายังเก็บไว้ในประวัติ</p>
        ${ok ? `<button type="button" class="lb-btn primary" data-go>${r.duplicateOf ? 'เติมประวัติการแก้ไข' : 'นำเข้าฉบับนี้'}</button>` : ''}</div>`;
      pvEl.querySelector('.lb-pvt b').textContent = r.existing ? r.existing.title : r.title;
      pvEl.querySelector('[data-go]')?.addEventListener('click', async ev => {
        ev.target.disabled = true;
        const label = 'ฉบับรวมแก้ไข (ข้อมูล ณ ' + thDate(uf.asOf.value) + ')';
        try {
          const j = await api('/admin/upload', { method: 'POST', body: JSON.stringify({
            source: { name: 'สำนักงานคณะกรรมการกฤษฎีกา (ระบบค้นหากฎหมาย)', homepage: 'https://www.ocs.go.th/searchlaw', license: 'ไม่มีลิขสิทธิ์ตามมาตรา 7 พ.ร.บ.ลิขสิทธิ์ พ.ศ. 2537', note: 'แอดมินคัดลอกฉบับรวมแก้ไขทีละฉบับ' },
            laws: [{ title: r.existing ? r.existing.title : title, text, label }] }) });
          jobEl.scrollIntoView({ block: 'center' }); pvEl.innerHTML = '<p class="lb-msg ok">เริ่มนำเข้าแล้ว ดูความคืบหน้าที่กล่องด้านบน</p>'; poll(j.jobId);
        } catch (err) { ev.target.disabled = false; pvEl.insertAdjacentHTML('beforeend', `<p class="lb-msg err">${esc(err.message)}</p>`); }
      });
    });
    const showJob = j => {
      if (!j) return;
      const pct = j.total ? Math.round(j.done / j.total * 100) : 0;
      jobEl.innerHTML = `<div class="lb-prog"><i style="width:${pct}%"></i></div>
        <div class="lb-count">งาน #${toTh(j.id)} · ${{ queued: 'รอคิว', running: 'กำลังนำเข้า', done: 'เสร็จแล้ว', failed: 'ไม่สำเร็จ' }[j.status]} · ${toTh(j.done)}/${toTh(j.total)} ฉบับ · ใหม่ ${toTh(j.added)} · ฉบับใหม่ของกฎหมายเดิม ${toTh(j.new_version)} · ซ้ำ ${toTh(j.duplicates)} · ต้องตรวจ ${toTh(j.flagged)}</div>
        ${j.log?.length ? `<ul class="lb-log">${j.log.slice(-30).map(x => `<li>${esc(x)}</li>`).join('')}</ul>` : ''}`;
    };
    showJob(job);
    const poll = async id => {
      while (tok === viewToken) {
        const j = await api('/admin/jobs/' + id).catch(() => null); showJob(j);
        if (!j || j.status === 'done' || j.status === 'failed') { if (j?.status === 'done') setTimeout(() => tok === viewToken && route(), 900); return; }
        await new Promise(r => setTimeout(r, 1200));
      }
    };
    if (d.running && job) poll(job.id);
    $main.querySelector('[data-extra]')?.addEventListener('click', async e => {
      e.target.disabled = true;
      try { const r = await api('/admin/import', { method: 'POST', body: JSON.stringify({ source: 'krisdika-extra' }) }); poll(r.jobId); jobEl.scrollIntoView?.({ block: 'center' }); }
      catch (err) { e.target.disabled = false; jobEl.innerHTML = `<p class="lb-msg err">${esc(err.message)}</p>`; }
    });
    $main.querySelector('[data-seed]').addEventListener('click', async e => {
      e.target.disabled = true;
      try { const r = await api('/admin/import', { method: 'POST', body: JSON.stringify({ source: 'seed' }) }); poll(r.jobId); }
      catch (err) { e.target.disabled = false; jobEl.innerHTML = `<p class="lb-msg err">${esc(err.message)}</p>`; }
    });
  }

  // ---------- เริ่ม ----------
  fetch('/api/me', { credentials: 'same-origin' }).then(r => r.ok ? r.json() : null).catch(() => null).then(m => {
    me = m; if (me?.is_admin) document.querySelectorAll('.lb-admin-link').forEach(x => { x.hidden = false; });
    route();
  });
})();
