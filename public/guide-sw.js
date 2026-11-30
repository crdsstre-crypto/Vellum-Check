/* Vellum เรียนรู้ — service worker (ขอบเขต /guide)
   - หน้า /guide และข้อมูล /api/guides/*: ขอจากเน็ตก่อน ถ้าไม่มีเน็ตใช้ฉบับที่เคยเปิดไว้ → อ่านเรื่องที่เคยเปิดได้ตอนออฟไลน์
   - ไฟล์ js/css/รูป: ใช้ของที่เก็บไว้ก่อน แล้วอัปเดตเบื้องหลัง
   ไม่เก็บอะไรที่เป็นข้อมูลส่วนตัว (ไม่แตะ /api อื่นนอกจากคู่มือ) */
const V = 'vg-1';
const PAGES = 'vg-pages-' + V, ASSETS = 'vg-assets-' + V;
self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(caches.open(PAGES).then(c => c.addAll(['/guide']).catch(() => {}))); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('vg-') && !k.endsWith(V)).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
const trim = async (name, max) => { const c = await caches.open(name); const ks = await c.keys(); for (let i = 0; i < ks.length - max; i++) await c.delete(ks[i]); };
self.addEventListener('fetch', e => {
  const r = e.request, u = new URL(r.url);
  if (r.method !== 'GET' || u.origin !== location.origin) return;
  const isPage = r.mode === 'navigate' && u.pathname.startsWith('/guide');
  const isData = u.pathname.startsWith('/api/guides');
  const isAsset = /^\/(guide[\w.-]*\.(js|css)|mascot\.(js|css)|lib\.css|og-guide-[\w-]+\.jpg|guide-icon-\d+\.png)$/.test(u.pathname) || u.pathname.startsWith('/guide-comic');
  if (isPage || isData) {
    e.respondWith(fetch(r).then(res => {
      if (res.ok) { const cp = res.clone(); caches.open(PAGES).then(c => c.put(isPage ? new Request(u.pathname) : r, cp)).then(() => trim(PAGES, 120)); }
      return res;
    }).catch(async () => (await caches.match(isPage ? new Request(u.pathname) : r)) || (isPage ? caches.match('/guide') : null)
      || new Response(JSON.stringify({ error: 'ไม่มีอินเทอร์เน็ต · เรื่องนี้ยังไม่เคยเปิดในเครื่องนี้' }), { status: 503, headers: { 'Content-Type': 'application/json; charset=utf-8' } })));
    return;
  }
  if (isAsset) {
    e.respondWith(caches.open(ASSETS).then(async c => {
      const hit = await c.match(r);
      const net = fetch(r).then(res => { if (res.ok) c.put(r, res.clone()).then(() => trim(ASSETS, 80)); return res; }).catch(() => hit);
      return hit || net;
    }));
  }
});
