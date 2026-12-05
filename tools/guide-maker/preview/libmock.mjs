// mock /api/lib/* จาก seed (สำหรับทดสอบหน้าคลังในเครื่อง)
import fs from 'node:fs'; import crypto from 'node:crypto';
export async function libMock(ROOT) {
  const { parseLaw, titleInfo, DOC_TYPES } = await import(ROOT + '/server/library/parse.js');
  const seed = JSON.parse(fs.readFileSync(ROOT + '/server/library/seed/krisdika-core-2021.json', 'utf8'));
  const laws = [];
  for (const it of seed.laws.slice(0, 14)) {
    const info = titleInfo(it.title); const p = parseLaw(it.text);
    const slug = `${info.docType}-${info.yearBE || 'x'}-${crypto.createHash('sha1').update(info.titleNorm).digest('hex').slice(0, 8)}`;
    const main = new Set(p.blocks.filter(b => b.main).map(b => b.id));
    const units = p.units.map((u, i) => ({ id: i + 1, ord: i + 1, kind: u.kind, main: main.has(u.block), block: u.block, level: u.level || null, number: u.number || null, key: u.key || null, heading: u.heading || null, body: u.body || '', notes: u.notes || [] }));
    laws.push({ slug, title: info.title, docType: info.docType, docTypeLabel: DOC_TYPES[info.docType], yearBE: info.yearBE, status: 'in_force', statusLabel: 'มีผลใช้บังคับ', topics: ['contract'], sections: units.filter(u => u.kind === 'section' && u.main).length, createdAt: '2026-11-01', p, units });
  }
  const card = l => { const { p, units, ...c } = l; return c; };
  return (u, res) => {
    const j = o => { res.setHeader('Content-Type', 'application/json'); res.end(JSON.stringify(o)); };
    const path = u.pathname.replace('/api/lib', ''); let m;
    if (path === '/meta') return j({ docTypes: DOC_TYPES, topics: { contract: 'สัญญา', labor: 'แรงงาน' }, statuses: { in_force: 'มีผลใช้บังคับ' } }), true;
    if (path === '/home') return j({ total: { laws: laws.length, verified: 2 }, latest: laws.slice(0, 8).map(card), popular: laws.slice(4, 12).map(card), docTypes: [{ key: 'act', label: 'พระราชบัญญัติ', n: 10 }], topics: [{ key: 'contract', label: 'สัญญา', n: 8 }, { key: 'labor', label: 'แรงงาน', n: 4 }] }), true;
    if (path === '/spotlight') { const l = laws[0], s = l.units.find(x => x.kind === 'section' && x.body.length > 120); return j({ slug: l.slug, title: l.title, status: l.status, statusLabel: l.statusLabel, number: s.number, key: s.key, body: s.body.slice(0, 400) }), true; }
    if (path === '/laws') return j({ total: laws.length, page: 1, pageSize: 24, items: laws.map(card) }), true;
    if (path === '/search') return j({ q: u.searchParams.get('q'), mode: 'text', words: [], items: [] }), true;
    if ((m = path.match(/^\/laws\/([^/]+)$/))) { const l = laws.find(x => x.slug === m[1]); if (!l) return false; return j({ ...card(l), versions: [{ id: 1, label: 'ฉบับรวมแก้ไข', sections: l.sections, quality: l.p.quality, annexes: [], source: { name: 'สำนักงานคณะกรรมการกฤษฎีกา', homepage: 'https://www.krisdika.go.th', license: 'public' }, importedAt: '2026-11-01' }], events: [] }), true; }
    if ((m = path.match(/^\/laws\/([^/]+)\/text$/))) { const l = laws.find(x => x.slug === m[1]); const from = +u.searchParams.get('from') || 0, lim = +u.searchParams.get('limit') || 150; const rows = l.units.filter(x => x.main && x.ord > from).slice(0, lim + 1); const more = rows.length > lim; if (more) rows.pop(); return j({ versionId: 1, preamble: from ? undefined : l.p.preamble, footnotes: {}, more, next: rows.length ? rows[rows.length - 1].ord : from, units: rows }), true; }
    if ((m = path.match(/^\/laws\/([^/]+)\/toc$/))) { const l = laws.find(x => x.slug === m[1]); return j({ versionId: 1, heads: l.units.filter(x => x.kind === 'heading' && x.main).map(x => ({ ord: x.ord, level: x.level, heading: x.heading })), keys: l.units.filter(x => x.kind === 'section' && x.main).map(x => [x.key, x.ord]), lastMain: l.units.length, annexFrom: null }), true; }
    return false;
  };
}
