// เซิร์ฟเวอร์เช็กสัญญา
// หน้าที่: ล็อกอินผู้ใช้ ตัดเครดิตตามบัญชี เรียก AI ตรวจ quote แล้วส่งผลกลับ
// ไฟล์ที่เกี่ยวข้อง: db.js (ฐานข้อมูล), auth.js (บัญชี), credits.js (เครดิต), ai.js (AI)

import express from 'express';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { analyzeContract, answerFollowup, transcribeImage, explainClause, MAX_ITEMS_LIMIT, CONTRACT_TYPES, extractObligations, PROMPT_VERSION } from './ai.js';
import { guardResult, guardAny } from './guard.js';
import { detectHighValue } from './highvalue.js';
import { startRetention, runRetention, KEEP_DAYS } from './retention.js';
import { logCheckReceipt, findReceipt, ownsRef, REF_RE } from './receipt.js';
import { CATEGORIES as SUPPORT_CATEGORIES, RESPONSE_DAYS, createTicket, myTickets, listTickets, resolveTicket } from './support.js';
import { translateTexts, allowTranslate, MAX_TEXTS as TR_MAX_TEXTS, MAX_LEN as TR_MAX_LEN, MAX_TOTAL as TR_MAX_TOTAL } from './translate.js';
import { extractPdfText, extractDocxText } from './extract.js';
import { initDb, pool } from './db.js';
import {
  validateCredentials,
  registerUser,
  loginUser,
  startSession,
  endSession,
  getUserFromRequest,
  findOrCreateGoogleUser,
  setUserAvatar,
} from './auth.js';
import { saveInspection, listInspections, getInspection, listPayments, deleteAllInspections, deleteInspection, updateInspection } from './history.js';
import {
  googleConfigured, makeState, buildAuthUrl, readCookieValue, exchangeCodeForProfile, redirectUriFor, warmGoogle,
} from './googleAuth.js';
import {
  getCredits, reserveCredits, refundCredits,
  getVoiceCredits, reserveVoiceCredits, refundVoiceCredits,
} from './credits.js';
import { isBlocked, recordFailure, clearFailures } from './rateLimit.js';
import { buildSpokenSummary, synthesizeSpeech, synthesizeWithTimes, VOICE_CREDIT_COST, listVoices, pickVoice, voicePreview, voiceSource, warmPreviews, previewText } from './voice.js';
import { createPromptPayPayment, confirmAndCredit, getPaymentStatus, PACKAGES } from './payments.js';
import { logCheck, saveFeedback, adminStats, FEEDBACK_REASONS } from './stats.js';
import { getDaily, checkIn, redeem, buyItem } from './daily.js';
import { fastStatic, cacheHeader } from './fastStatic.js';
import { cleanPayload, createShare, getShare, deleteShare, SHARE_DAYS } from './share.js';
import { TERMS_VERSION, hasConsent, recordConsent } from './consent.js';
import { CASES as EVAL_CASES, startEval, getJob, lastJob } from './eval.js';
import { listReminders, addReminders, updateReminder, deleteReminder, cleanReminder, buildIcs, MAX_BATCH, MAX_REMINDERS } from './reminders.js';
import { mountLibrary, initLibrary } from './library/routes.js';   // Vellum Legal Library (คลังกฎหมาย) — แยกโฟลเดอร์ ไม่แตะระบบเดิม
import { mountCalc } from './calc.js';   // Vellum Legal Calculator: AI แยกข้อมูลจากข้อความ + อธิบายผล (/api/calc/*) · คำนวณจริงอยู่ที่ public/calc/engine.js

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const app = express();
const PORT = process.env.PORT || 3000;
const MAX_CHARS = 20000;

// อยู่หลัง proxy ของ Render จึงต้องบอก Express ให้รู้ว่าเป็น https (ใช้ตั้งคุกกี้แบบ Secure)
app.set('trust proxy', 1);
// ใช้โดเมนหลักโดเมนเดียว (vellumcheck.com): เข้าทาง onrender.com หรือ www → ย้ายไปโดเมนหลัก
// ล็อกอิน/คุกกี้จะได้อยู่ที่เดียว (ล็อกอินที่โดเมนหนึ่ง อีกโดเมนจะไม่เห็น) · ไม่ย้าย /api/* (webhook Omise, ล็อกอินที่ค้างอยู่) และ /healthz
// ปิดได้ด้วย env CANONICAL_HOST= (ว่าง)
const CANONICAL_HOST = (process.env.CANONICAL_HOST ?? 'vellumcheck.com').trim().toLowerCase();
app.use((req, res, next) => {
  if (!CANONICAL_HOST || (req.method !== 'GET' && req.method !== 'HEAD')) return next();
  const host = String(req.hostname || '').toLowerCase();
  if (!host || host === CANONICAL_HOST || host === 'localhost' || host === '127.0.0.1') return next();
  if (req.path.startsWith('/api/') || req.path === '/healthz') return next();
  if (host !== `www.${CANONICAL_HOST}` && !host.endsWith('.onrender.com')) return next();
  res.redirect(301, `https://${CANONICAL_HOST}${req.originalUrl}`);
});

// ไฟล์อัปโหลดส่งเป็น base64 ใน JSON จึงให้ /api/extract รับขนาดใหญ่กว่าเส้นทางอื่น
app.use((req, res, next) => (
  req.path === '/api/extract' ? express.json({ limit: '8mb' })
    : (req.path === '/api/lib/admin/upload' || req.path === '/api/lib/admin/preview') ? express.json({ limit: '12mb' })   // แอดมินวางข้อความกฎหมายทั้งฉบับ
    : express.json({ limit: '200kb' })
)(req, res, next));

// ---------- ตรวจผลจาก AI ----------
const LEVELS = new Set(['check_detail', 'caution', 'low']);
const URGENCIES = new Set(['before_sign', 'before_pay', 'before_deadline', 'monitor']);

// ภาระผูกพัน (v2): ใครต้องทำอะไร เมื่อไร — ตรวจทุกช่องก่อนเก็บ
const OB_KINDS = new Set(['pay', 'deliver', 'notice', 'do', 'dont']);
const OB_REPEATS = new Set(['none', 'monthly', 'yearly']);
function cleanObligations(raw, normSource) {
  const one = v => (typeof v === 'string' ? v.replace(/\s+/g, ' ').trim() : '');
  let parties = Array.isArray(raw?.parties) ? raw.parties.map(p => one(p).slice(0, 30)).filter(Boolean) : [];
  const list = (Array.isArray(raw?.obligations) ? raw.obligations : []).slice(0, 20).map(o => {
    const quote = one(o?.quote).slice(0, 300);
    const due = one(o?.due_date);
    const okDue = /^\d{4}-\d{2}-\d{2}$/.test(due) && !Number.isNaN(new Date(due + 'T00:00:00Z').getTime());
    const dom = Number.isInteger(o?.day_of_month) && o.day_of_month >= 1 && o.day_of_month <= 31 ? o.day_of_month : 0;
    return {
      party: one(o?.party).slice(0, 30),
      kind: OB_KINDS.has(o?.kind) ? o.kind : 'do',
      what: one(o?.what).slice(0, 80),
      amount: one(o?.amount).slice(0, 60),
      when: one(o?.when).slice(0, 80),
      repeat: OB_REPEATS.has(o?.repeat) ? o.repeat : 'none',
      due_date: okDue ? due : '',
      day_of_month: dom,
      quote,
      missing: !(quote.length > 0 && normSource.includes(squash(quote))),
    };
  }).filter(o => o.what);
  list.forEach(o => { if (o.party && !parties.includes(o.party)) parties.push(o.party); });
  return { parties: parties.slice(0, 4), obligations: list };
}

// ตัดช่องว่างทั้งหมดก่อนเทียบ เพื่อกันปัญหาการขึ้นบรรทัดใหม่ต่างกัน
const squash = s => s.replace(/\s+/g, '');
const str = v => (typeof v === 'string' ? v.slice(0, 1000) : '');

function cleanResult(raw, sourceText) {
  const normSource = squash(sourceText);
  const rawItems = Array.isArray(raw?.items) ? raw.items.slice(0, MAX_ITEMS_LIMIT) : [];

  const items = rawItems.map((it, i) => {
    const quote = str(it?.quote).trim();
    // ถ้า quote ไม่มีอยู่ในสัญญาจริง ให้ติดป้ายว่าไม่พบ ไม่เชื่อ AI อย่างเดียว
    const found = quote.length > 0 && normSource.includes(squash(quote));

    return {
      id: i + 1,
      level: LEVELS.has(it?.level) ? it.level : 'caution',
      title: str(it?.title),
      topic: str(it?.topic).slice(0, 30),
      quote,
      explanation: str(it?.explanation),
      reference: str(it?.reference),
      suggested_fix: str(it?.suggested_fix),
      how_to_negotiate: str(it?.how_to_negotiate),
      impact: str(it?.impact).slice(0, 300),
      urgency: URGENCIES.has(it?.urgency) ? it.urgency : 'monitor',
      urgency_note: str(it?.urgency_note).slice(0, 300),
      uncertainty: str(it?.uncertainty).slice(0, 300),
      missing: !found,
    };
  });

  const counts = { check_detail: 0, caution: 0, low: 0 };
  items.forEach(it => counts[it.level]++);

  return {
    summary: {
      job: str(raw?.summary?.job),
      money: str(raw?.summary?.money),
      time: str(raw?.summary?.time),
    },
    risk_counts: counts,
    items,
    detected_type: typeof raw?.detected_type === 'string' && CONTRACT_TYPES.has(raw.detected_type) ? raw.detected_type : 'unsure',
    missing_info: Array.isArray(raw?.missing_info)
      ? raw.missing_info.filter(x => typeof x === 'string').slice(0, 20)
      : [],
    ...cleanObligations(raw, normSource),
  };
}

// ---------- แอดมิน ----------
// อีเมลแอดมินตั้งได้ใน Render ด้วยตัวแปร ADMIN_EMAILS (คั่นด้วยจุลภาค) ถ้าไม่ตั้งจะใช้ค่าเริ่มต้นด้านล่าง
// อีเมลในระบบไม่ซ้ำกัน (UNIQUE) คนอื่นจึงสมัครด้วยอีเมลนี้ซ้ำไม่ได้
const ADMIN_EMAILS = new Set(
  (process.env.ADMIN_EMAILS || 'crdsstre@gmail.com').split(',').map(s => s.trim().toLowerCase()).filter(Boolean)
);
const isAdmin = user => !!user && ADMIN_EMAILS.has(String(user.email || '').toLowerCase());

// ---------- บัญชีผู้ใช้ ----------

// ผู้ใช้ที่ล็อกอินอยู่ (หรือ 401 ถ้ายังไม่ได้ล็อกอิน)
app.get('/api/me', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    res.json({
      email: user.email,
      credits: user.credits,
      avatar: user.avatar ?? null,
      voice_credits: await getVoiceCredits(user.id),
      is_admin: isAdmin(user),
    });
  } catch (err) {
    console.error('[me] failed:', err.message);
    res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }
});

// แอดมินเพิ่ม/ลดเครดิตให้บัญชีใดก็ได้ (ใส่อีเมล) — ยอดไม่ติดลบ และบันทึกประวัติไว้ในตาราง admin_grants
app.post('/api/admin/credits', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!isAdmin(user)) return res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' });
    const email = String(req.body?.email || user.email).trim().toLowerCase();
    const toInt = v => (Number.isInteger(Number(v)) ? Number(v) : NaN);
    const dCheck = toInt(req.body?.check ?? 0), dVoice = toInt(req.body?.voice ?? 0);
    if (!email || Number.isNaN(dCheck) || Number.isNaN(dVoice) || Math.abs(dCheck) > 1000 || Math.abs(dVoice) > 1000) {
      return res.status(400).json({ error: 'ใส่จำนวนเป็นเลขจำนวนเต็มระหว่าง -1000 ถึง 1000' });
    }
    if (!dCheck && !dVoice) return res.status(400).json({ error: 'ใส่จำนวนเครดิตที่ต้องการเพิ่มก่อน' });
    const { rows } = await pool.query(
      `UPDATE users SET credits = GREATEST(0, credits + $2), voice_credits = GREATEST(0, voice_credits + $3)
        WHERE email = $1 RETURNING id, email, credits, voice_credits`,
      [email, dCheck, dVoice]
    );
    if (!rows[0]) return res.status(404).json({ error: 'ไม่พบบัญชีอีเมลนี้' });
    await pool.query(
      'INSERT INTO admin_grants (admin_id, target_id, check_delta, voice_delta) VALUES ($1, $2, $3, $4)',
      [user.id, rows[0].id, dCheck, dVoice]
    ).catch(err => console.error('[admin] log failed:', err.message));
    console.log(`[admin] ${user.email} → ${rows[0].email}: check ${dCheck >= 0 ? '+' : ''}${dCheck}, voice ${dVoice >= 0 ? '+' : ''}${dVoice}`);
    res.json({ email: rows[0].email, credits: rows[0].credits, voice_credits: rows[0].voice_credits, self: rows[0].id === user.id });
  } catch (err) {
    console.error('[admin] credits failed:', err.message);
    res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }
});

// ----- ล็อกอินด้วย Google -----
const OAUTH_STATE_COOKIE = 'vc_oauth_state';
const CLEAR_STATE_COOKIE = `${OAUTH_STATE_COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`;

app.get('/api/auth/google', (req, res) => {
  if (!googleConfigured()) {
    return res.status(503).send('ยังไม่ได้ตั้งค่าการเข้าสู่ระบบด้วย Google');
  }
  // จำ state ไว้ได้ 3 อันล่าสุด: กดปุ่ม Google ซ้ำ / เปิดหลายแท็บ แล้วกลับมาที่แท็บเก่า ก็ยังเข้าได้
  const state = makeState();
  const prev = String(readCookieValue(req, OAUTH_STATE_COOKIE) || '').split('.').filter(Boolean).slice(-2);
  res.setHeader(
    'Set-Cookie',
    `${OAUTH_STATE_COOKIE}=${[...prev, state].join('.')}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=900`
  );
  warmGoogle();   // อุ่นการเชื่อมต่อไว้ระหว่างที่ผู้ใช้เลือกบัญชี
  res.redirect(buildAuthUrl(state, redirectUriFor(req)));
});

app.get('/api/auth/google/callback', async (req, res) => {
  const fail = async (why) => {
    console.warn('[google] login failed:', why, '· host', req.hostname);
    // ล็อกอินอยู่แล้ว (เช่น กดย้อนกลับ/รีเฟรชหน้านี้ซ้ำ) → ไม่ต้องขึ้นว่าไม่สำเร็จ
    try { if (await getUserFromRequest(req)) return res.redirect('/'); } catch {}
    if (why === 'cancelled') return res.redirect('/');
    // แนบรหัสสาเหตุสั้นๆ ไปด้วย (ไม่มีข้อมูลส่วนตัว) → หน้าเว็บบอกวิธีแก้ได้ตรงจุด และผู้ใช้แจ้งรหัสนี้ตอนติดต่อเราได้
    const w = String(why);
    const code = /state/.test(w) ? 'state' : /missing code/.test(w) ? 'code' : /token exchange|invalid_grant/.test(w) ? 'token'
      : /fetch failed|abort|timeout/i.test(w) ? 'net' : w.startsWith('no user') ? 'user' : w.startsWith('google:') ? 'google' : 'server';
    res.redirect('/?google=error&why=' + code);
  };
  try {
    const { code, state, error } = req.query;
    if (error) return fail(error === 'access_denied' ? 'cancelled' : 'google:' + error);
    const saved = String(readCookieValue(req, OAUTH_STATE_COOKIE) || '').split('.').filter(Boolean);
    if (typeof code !== 'string' || typeof state !== 'string') return fail('missing code/state');
    if (!saved.length) return fail('no state cookie');
    if (!saved.includes(state)) return fail('state mismatch');

    const t0 = Date.now();
    const profile = await exchangeCodeForProfile(code, redirectUriFor(req));   // ยิงซ้อนเองใน googleAuth.js ถ้าช้า
    const t1 = Date.now();
    // ฐานข้อมูลเพิ่งตื่น/สะดุดชั่วคราว หรือสร้างบัญชีชนกันพร้อมกัน (กดซ้ำ 2 แท็บ) → ลองอีกรอบก่อนบอกว่าไม่สำเร็จ
    let user = null;
    for (let i = 0; i < 2 && !user; i++) {
      try { user = await findOrCreateGoogleUser(profile); }
      catch (e) { if (i) throw e; console.warn('[google] db retry:', e.message); await new Promise(r => setTimeout(r, 800)); }
    }
    if (!user) return fail(profile.emailVerified ? 'no user' : 'no user (email not verified)');

    // startSession ตั้ง Set-Cookie ใหม่ จึงต้องล้างคุกกี้ state หลังจากนั้น
    try { await startSession(req, res, user.id); }
    catch (e) { console.warn('[google] session retry:', e.message); await new Promise(r => setTimeout(r, 800)); await startSession(req, res, user.id); }
    res.append('Set-Cookie', CLEAR_STATE_COOKIE);
    // ชื่อจาก Google ไว้ให้ฉากต้อนรับใช้ (อ่านได้จากหน้าเว็บ · หมดอายุใน 5 นาที · ไม่ใช้ยืนยันตัวตน)
    if (profile.name) res.append('Set-Cookie', `vc_gname=${encodeURIComponent(profile.name)}; Path=/; Max-Age=300; SameSite=Lax; Secure`);
    console.log(`[google] login ok · google ${t1 - t0}ms · db ${Date.now() - t1}ms`);
    res.redirect('/');
  } catch (err) {
    console.error('[google] failed:', err.message);
    fail('exception: ' + err.message);
  }
});

// ----- ประวัติการใช้งาน -----
app.get('/api/history/inspections', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    res.json({ items: await listInspections(user.id) });
  } catch (err) {
    console.error('[history] list inspections failed:', err.message);
    res.status(500).json({ error: 'โหลดประวัติไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.get('/api/history/inspections/:id', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const id = Number(req.params.id);
    if (!Number.isInteger(id) || id < 1) return res.status(400).json({ error: 'รหัสไม่ถูกต้อง' });
    const result = await getInspection(user.id, id);
    if (!result) return res.status(404).json({ error: 'ไม่พบรายการนี้' });
    res.json({ result });
  } catch (err) {
    console.error('[history] get inspection failed:', err.message);
    res.status(500).json({ error: 'โหลดผลตรวจไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// Command Center: สรุปทุกผลตรวจของบัญชี (เฉพาะระดับ/หัวข้อของประเด็น ไม่ส่งข้อความสัญญา) + วันสำคัญ ในคำขอเดียว
app.get('/api/history/overview', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const { rows } = await pool.query(
      `SELECT id, contract_type, created_at, title, pinned, result->>'detected_type' AS dt,
              CASE WHEN jsonb_typeof(result->'items') = 'array' THEN
                (SELECT coalesce(json_agg(json_build_object('level', e->>'level', 'title', left(e->>'title', 140), 'topic', left(e->>'topic', 60))), '[]'::json)
                   FROM jsonb_array_elements(result->'items') e)
              ELSE '[]'::json END AS items,
              CASE WHEN jsonb_typeof(result->'missing_info') = 'array' THEN jsonb_array_length(result->'missing_info') ELSE 0 END AS n_missing
         FROM inspections WHERE user_id = $1 ORDER BY created_at DESC, id DESC LIMIT 50`, [user.id]);
    const reminders = await listReminders(user.id).catch(() => []);
    res.json({ inspections: rows, reminders });
  } catch (err) {
    console.error('[history] overview failed:', err.message);
    res.status(500).json({ error: 'โหลดภาพรวมไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.get('/api/history/payments', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    res.json({ items: await listPayments(user.id) });
  } catch (err) {
    console.error('[history] list payments failed:', err.message);
    res.status(500).json({ error: 'โหลดประวัติไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// ----- ลบประวัติผลตรวจ -----
app.delete('/api/history/inspections', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const deleted = await deleteAllInspections(user.id);
    res.json({ ok: true, deleted });
  } catch (err) {
    console.error('[history] delete all failed:', err.message);
    res.status(500).json({ error: 'ลบประวัติไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.patch('/api/history/inspections/:id', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const id = Number(req.params.id);
    if (!Number.isInteger(id) || id < 1) return res.status(400).json({ error: 'รหัสไม่ถูกต้อง' });
    const body = req.body || {};
    const patch = {};
    if (typeof body.title === 'string' || body.title === null) patch.title = body.title;
    if (typeof body.pinned === 'boolean') patch.pinned = body.pinned;
    if (!Object.keys(patch).length) return res.status(400).json({ error: 'ไม่มีข้อมูลที่จะแก้ไข' });
    const n = await updateInspection(user.id, id, patch);
    if (!n) return res.status(404).json({ error: 'ไม่พบรายการนี้' });
    res.json({ ok: true });
  } catch (err) {
    console.error('[history] update failed:', err.message);
    res.status(500).json({ error: 'บันทึกไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.delete('/api/history/inspections/:id', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const id = Number(req.params.id);
    if (!Number.isInteger(id) || id < 1) return res.status(400).json({ error: 'รหัสไม่ถูกต้อง' });
    const deleted = await deleteInspection(user.id, id);
    if (!deleted) return res.status(404).json({ error: 'ไม่พบรายการนี้' });
    res.json({ ok: true });
  } catch (err) {
    console.error('[history] delete failed:', err.message);
    res.status(500).json({ error: 'ลบรายการไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// ----- ถามต่อจากผลตรวจ (ฟรี แต่จำกัดจำนวนต่อชั่วโมง เพราะมีต้นทุน AI) -----
const FOLLOWUP_PER_HOUR = 15;
const FOLLOWUP_MAX_Q = 300;
const followupHits = new Map(); // userId -> { count, resetAt }

// ----- ค่าเฉลี่ยคะแนนสุขภาพสัญญา (เทียบกับสัญญาประเภทเดียวกันที่ตรวจในเว็บ) -----
// คิดสูตรเดียวกับหน้าเว็บ (health.js): 100 − สำคัญ 15 − ควรระวัง 7 − เล็กน้อย 2 (ต่ำสุด 5) · ใช้เฉพาะตัวเลขรวม ไม่ส่งข้อมูลรายฉบับ
// แสดงเฉพาะกลุ่มที่มีอย่างน้อย 5 ฉบับ · จำผลไว้ 1 ชั่วโมง
let benchCache = null, benchAt = 0;
app.get('/api/bench', async (req, res) => {
  try {
    if (!benchCache || Date.now() - benchAt > 60 * 60 * 1000) {
      const { rows } = await pool.query(
        `SELECT contract_type, result->>'detected_type' AS dt, result->'items' AS items FROM inspections
          WHERE created_at > now() - interval '365 days' ORDER BY created_at DESC LIMIT 5000`);
      const W = { check_detail: 15, caution: 7, low: 2 }, acc = {}, all = { s: 0, n: 0 };
      for (const r of rows) {
        const items = Array.isArray(r.items) ? r.items : [];
        let sc = 100; for (const it of items) sc -= W[it && it.level] ?? 2;
        sc = items.length ? Math.max(5, sc) : 100;
        const t = r.contract_type && r.contract_type !== 'unsure' ? r.contract_type : (r.dt || 'other');
        (acc[t] = acc[t] || { s: 0, n: 0 }).s += sc; acc[t].n += 1; all.s += sc; all.n += 1;
      }
      const types = {};
      for (const [k, v] of Object.entries(acc)) if (v.n >= 5) types[k] = { avg: Math.round(v.s / v.n), n: v.n };
      benchCache = { all: all.n >= 5 ? { avg: Math.round(all.s / all.n), n: all.n } : null, types };
      benchAt = Date.now();
    }
    res.set('Cache-Control', 'public, max-age=600').json(benchCache);
  } catch (err) { console.error('[bench] failed:', err.message); res.json({ all: null, types: {} }); }
});

// ----- เสียงสรุป: รายการเสียงให้ลูกค้าเลือก + ตัวอย่างเสียง -----
app.get('/api/voices', async (req, res) => {
  try { const voices = (await listVoices()).map(v => ({ ...v, sample: previewText(v) })); res.json({ voices, source: voiceSource() }); warmPreviews(); }   // มีคนเปิดรายการเสียง = เตรียมตัวอย่างทุกเสียงไว้เลย
  catch (err) { console.error('[voice] list failed:', err.message); res.json({ voices: [] }); }
});
const previewHits = new Map();
app.get('/api/voices/:id/preview', async (req, res) => {
  try {
    const id = String(req.params.id || '');
    if (!(await listVoices()).some(v => v.id === id)) return res.status(404).end();
    const ip = req.ip || 'x', now = Date.now();
    let h = previewHits.get(ip); if (!h || h.resetAt <= now) h = { n: 0, resetAt: now + 10 * 60 * 1000 };
    if (h.n >= 40) return res.status(429).end();
    h.n += 1; previewHits.set(ip, h);
    if (previewHits.size > 5000) for (const [k, v] of previewHits) if (v.resetAt <= now) previewHits.delete(k);
    const buf = await voicePreview(id);
    // iPhone (Safari) ขอไฟล์เสียงเป็นช่วง ๆ (Range) ถ้าไม่ตอบแบบช่วง จะเล่นได้แค่นิดเดียวแล้วขึ้นผิดพลาด
    res.set('Content-Type', 'audio/mpeg').set('Accept-Ranges', 'bytes').set('Cache-Control', 'public, max-age=86400');
    const m = /^bytes=(\d*)-(\d*)$/.exec(String(req.headers.range || ''));
    if (m && (m[1] || m[2])) {
      let a = m[1] === '' ? Math.max(0, buf.length - Number(m[2])) : Number(m[1]);
      let b = m[1] !== '' && m[2] !== '' ? Math.min(Number(m[2]), buf.length - 1) : buf.length - 1;
      if (a >= buf.length || a > b) return res.status(416).set('Content-Range', `bytes */${buf.length}`).end();
      return res.status(206).set('Content-Range', `bytes ${a}-${b}/${buf.length}`).set('Content-Length', String(b - a + 1)).end(buf.subarray(a, b + 1));
    }
    res.set('Content-Length', String(buf.length)).end(buf);
  } catch (err) { console.error('[voice] preview failed:', err.message); res.status(502).end(); }
});

// ----- แปลข้อความหน้าเว็บที่ไม่มีในพจนานุกรม (โหมดภาษาอังกฤษ/จีน) -----
app.post('/api/translate', async (req, res) => {
  try {
    const lang = String(req.body?.lang || '');
    const texts = req.body?.texts;
    if (lang !== 'en' && lang !== 'zh') return res.status(400).json({ error: 'bad lang' });
    if (!Array.isArray(texts) || !texts.length || texts.length > TR_MAX_TEXTS) return res.status(400).json({ error: 'bad texts' });
    let total = 0;
    for (const t of texts) {
      if (typeof t !== 'string' || !t.trim() || t.length > TR_MAX_LEN || !/[\u0E00-\u0E7F]/.test(t)) return res.status(400).json({ error: 'bad text' });
      total += t.length;
    }
    if (total > TR_MAX_TOTAL) return res.status(400).json({ error: 'too long' });
    if (!allowTranslate(req.ip || 'x')) return res.status(429).json({ error: 'too many' });
    res.json({ out: await translateTexts(texts, lang) });
  } catch (err) {
    console.error('[translate] failed:', err.message);
    res.status(502).json({ error: 'translate failed' });
  }
});

// ----- อธิบายข้อความในสัญญา (เลือกข้อความ/กด "อธิบายข้อนี้") -----
// สมาชิก 40 ครั้ง/วัน · ยังไม่เข้าสู่ระบบ 5 ครั้ง/วันต่อ IP (ลองกับสัญญาตัวอย่าง) · ข้อความเดิมจำคำตอบไว้ ไม่เสียค่า AI ซ้ำ
const explainHits = new Map(), explainCache = new Map();
app.post('/api/explain', async (req, res) => {
  try {
    const text = typeof req.body?.text === 'string' ? req.body.text.replace(/\s+/g, ' ').trim() : '';
    if (text.length < 8) return res.status(400).json({ error: 'เลือกข้อความให้ยาวขึ้นอีกนิด' });
    if (text.length > 1200) return res.status(413).json({ error: 'ข้อความยาวเกินไป เลือกทีละข้อ (ไม่เกิน 1,200 ตัวอักษร)' });
    const lang = langOf(req), ck = lang + '\u0000' + text;
    if (explainCache.has(ck)) return res.json({ ...explainCache.get(ck), cached: true });
    const user = await getUserFromRequest(req).catch(() => null);
    const who = user ? 'u' + user.id : 'ip' + (req.ip || 'x'), cap = user ? 40 : 5, now = Date.now();
    let h = explainHits.get(who); if (!h || h.resetAt <= now) h = { n: 0, resetAt: now + 24 * 60 * 60 * 1000 };
    if (h.n >= cap) return res.status(429).json({ error: user ? 'วันนี้ใช้ครบ 40 ครั้งแล้ว ลองใหม่พรุ่งนี้' : 'ลองได้ 5 ครั้งต่อวัน เข้าสู่ระบบเพื่อใช้ได้มากขึ้น', login: !user });
    h.n += 1; explainHits.set(who, h);
    if (explainHits.size > 20000) for (const [k, v] of explainHits) if (v.resetAt <= now) explainHits.delete(k);
    let out;
    try { out = guardAny(await explainClause(text, lang)); }
    catch (e) { h.n -= 1; throw e; }   // AI ล้มเหลว = ไม่นับครั้ง
    if (explainCache.size > 3000) explainCache.delete(explainCache.keys().next().value);
    explainCache.set(ck, out);
    res.json({ ...out, left: cap - h.n });
  } catch (err) {
    console.error('[explain] failed:', err.message);
    res.status(502).json({ error: 'อธิบายไม่สำเร็จตอนนี้ ลองใหม่อีกครั้ง' });
  }
});

// ---------- ลิงก์แชร์ผลตรวจ (อ่านอย่างเดียว · อายุ 1/7/30 วัน · ปิดบังข้อมูลส่วนตัว) ----------
const shareHits = new Map();   // userId -> { n, resetAt } จำกัด 30 ลิงก์ต่อวัน
app.post('/api/share', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'เข้าสู่ระบบก่อนจึงจะสร้างลิงก์แชร์ได้', login: true });
    const now = Date.now();
    let h = shareHits.get(user.id); if (!h || h.resetAt <= now) h = { n: 0, resetAt: now + 24 * 60 * 60 * 1000 };
    if (h.n >= 30) return res.status(429).json({ error: 'วันนี้สร้างลิงก์ครบ 30 ลิงก์แล้ว ลองใหม่พรุ่งนี้' });
    const payload = cleanPayload(req.body?.result, { quotes: req.body?.quotes !== false, typeText: req.body?.typeText, title: req.body?.title });
    if (!payload || !payload.items.length) return res.status(400).json({ error: 'ไม่มีผลตรวจที่จะแชร์' });
    const out = await createShare(user.id, payload, req.body?.days);
    h.n += 1; shareHits.set(user.id, h);
    res.json({ id: out.id, url: `/s/${out.id}`, expiresAt: out.expiresAt, days: out.days });
  } catch (err) {
    console.error('[share] create failed:', err.message);
    res.status(500).json({ error: 'สร้างลิงก์ไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});
// ---------- การยอมรับข้อกำหนด (หลักฐานฝั่งเซิร์ฟเวอร์) ----------
app.get('/api/consent', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.json({ version: TERMS_VERSION, accepted: false });
    res.json({ version: TERMS_VERSION, accepted: await hasConsent(user.id) });
  } catch (err) {
    console.error('[consent] read failed:', err.message);
    res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }
});
app.post('/api/consent', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    if (req.body?.agree !== true) return res.status(400).json({ error: 'กรุณาติ๊กยอมรับก่อน' });
    const r = await recordConsent(user.id, { version: String(req.body?.version || ''), kind: req.body?.kind, ip: req.ip, userAgent: req.get('user-agent') });
    if (!r.ok) return res.status(409).json({ error: r.error, version: TERMS_VERSION });
    res.json({ ok: true, version: TERMS_VERSION });
  } catch (err) {
    console.error('[consent] save failed:', err.message);
    res.status(500).json({ error: 'บันทึกไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.get('/api/share/:id', async (req, res) => {
  try {
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('X-Robots-Tag', 'noindex');
    const s = await getShare(req.params.id);
    if (!s) return res.status(404).json({ error: 'ไม่พบลิงก์นี้ หรือเจ้าของยกเลิกแล้ว' });
    if (s.expired) return res.status(410).json({ error: 'ลิงก์นี้หมดอายุแล้ว' });
    res.json({ result: s.payload, createdAt: s.createdAt, expiresAt: s.expiresAt });
  } catch (err) {
    console.error('[share] get failed:', err.message);
    res.status(500).json({ error: 'เปิดลิงก์ไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});
app.delete('/api/share/:id', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const n = await deleteShare(user.id, String(req.params.id || ''));
    if (!n) return res.status(404).json({ error: 'ไม่พบลิงก์นี้' });
    res.json({ ok: true });
  } catch (err) {
    console.error('[share] delete failed:', err.message);
    res.status(500).json({ error: 'ยกเลิกลิงก์ไม่สำเร็จ' });
  }
});
// Vellum คลิป: หน้าคลิปสั้นแยกของตัวเอง (ข้อมูลคลิปใน public/clips.json)
app.get('/clips', (req, res) => {
  res.setHeader('Cache-Control', 'no-cache');
  res.sendFile(path.join(__dirname, '..', 'public', 'clips.html'));
});
// หน้าเปิดลิงก์แชร์
app.get('/s/:id', (req, res) => {
  res.setHeader('Cache-Control', 'no-cache');
  res.setHeader('X-Robots-Tag', 'noindex');
  res.sendFile(path.join(__dirname, '..', 'public', 'share.html'));
});

app.post('/api/followup', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });

    const question = typeof req.body?.question === 'string' ? req.body.question.trim() : '';
    if (!question) return res.status(400).json({ error: 'กรุณาพิมพ์คำถาม' });
    if (question.length > FOLLOWUP_MAX_Q) {
      return res.status(413).json({ error: `คำถามยาวเกิน ${FOLLOWUP_MAX_Q} ตัวอักษร` });
    }
    // ผลตรวจที่ส่งมา: ตัดให้เหลือเฉพาะฟิลด์ที่ใช้ และจำกัดขนาด
    const r = req.body?.result;
    if (!r || typeof r !== 'object' || !Array.isArray(r.items)) {
      return res.status(400).json({ error: 'ไม่พบผลตรวจที่จะอ้างอิง' });
    }
    const pick = v => (typeof v === 'string' ? v.slice(0, 1200) : '');
    const context = JSON.stringify({
      summary: { job: pick(r.summary?.job), money: pick(r.summary?.money), time: pick(r.summary?.time) },
      items: r.items.slice(0, MAX_ITEMS_LIMIT).map(it => ({
        level: pick(it?.level), title: pick(it?.title), quote: pick(it?.quote),
        explanation: pick(it?.explanation), reference: pick(it?.reference),
        suggested_fix: pick(it?.suggested_fix), how_to_negotiate: pick(it?.how_to_negotiate),
        impact: pick(it?.impact), uncertainty: pick(it?.uncertainty),
      })),
      missing_info: (Array.isArray(r.missing_info) ? r.missing_info : []).slice(0, 10).map(pick),
    });

    const now = Date.now();
    let hit = followupHits.get(user.id);
    if (!hit || hit.resetAt <= now) hit = { count: 0, resetAt: now + 60 * 60 * 1000 };
    if (hit.count >= FOLLOWUP_PER_HOUR) {
      return res.status(429).json({ error: 'ถามต่อได้ชั่วโมงละ ' + FOLLOWUP_PER_HOUR + ' ครั้ง รออีกสักครู่แล้วลองใหม่' });
    }
    hit.count += 1;
    followupHits.set(user.id, hit);

    try {
      const answer = guardAny(await answerFollowup(question, context, langOf(req)));
      res.json({ ok: true, answer });
    } catch (err) {
      hit.count -= 1; // ล้มเหลวไม่นับโควตา
      console.error('[followup] failed:', err.message);
      res.status(502).json({ error: 'ตอบไม่สำเร็จ ลองใหม่อีกครั้ง' });
    }
  } catch (err) {
    console.error('[followup] error:', err.message);
    res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }
});

// ----- รูปโปรไฟล์ -----
const AVATAR_PATTERN = /^data:image\/(jpeg|png|webp);base64,[A-Za-z0-9+/=]+$/;
const AVATAR_MAX_CHARS = 200000;

app.post('/api/me/avatar', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const image = req.body?.image;
    if (typeof image !== 'string' || image.length > AVATAR_MAX_CHARS || !AVATAR_PATTERN.test(image)) {
      return res.status(400).json({ error: 'รูปไม่ถูกต้องหรือใหญ่เกินไป' });
    }
    const avatar = await setUserAvatar(user.id, image);
    res.json({ avatar });
  } catch (err) {
    console.error('[avatar] save failed:', err.message);
    res.status(500).json({ error: 'บันทึกรูปไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.delete('/api/me/avatar', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    await setUserAvatar(user.id, null);
    res.json({ avatar: null });
  } catch (err) {
    console.error('[avatar] delete failed:', err.message);
    res.status(500).json({ error: 'ลบรูปไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.post('/api/signup', async (req, res) => {
  try {
    const { email, password } = req.body ?? {};
    const problem = validateCredentials(email, password);
    if (problem) return res.status(400).json({ error: problem });

    const user = await registerUser(email, password);
    if (!user) return res.status(409).json({ error: 'อีเมลนี้มีบัญชีอยู่แล้ว' });

    await startSession(req, res, user.id);
    res.status(201).json({ email: user.email, credits: user.credits });
  } catch (err) {
    console.error('[signup] failed:', err.message);
    res.status(500).json({ error: 'สมัครไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.post('/api/login', async (req, res) => {
  try {
    const { email, password } = req.body ?? {};
    if (typeof email !== 'string' || typeof password !== 'string') {
      return res.status(400).json({ error: 'กรุณากรอกอีเมลและรหัสผ่าน' });
    }

    // นับตามทั้งอีเมลและ IP ตรวจก่อนเทียบรหัสผ่าน เพื่อไม่ต้องเสียเวลา hash ตอนถูกบล็อก
    const emailKey = `email:${email.trim().toLowerCase().slice(0, 254)}`;
    const keys = [emailKey, `ip:${req.ip}`];
    if (isBlocked(keys)) {
      return res.status(429).json({
        error: 'ล็อกอินผิดหลายครั้ง กรุณารอ 15 นาทีแล้วลองใหม่',
      });
    }

    const user = await loginUser(email, password);
    if (!user) {
      recordFailure(keys);
      return res.status(401).json({ error: 'อีเมลหรือรหัสผ่านไม่ถูกต้อง' });
    }

    // ล็อกอินสำเร็จ ล้างการนับของอีเมลนี้ (การนับของ IP ยังคงอยู่)
    clearFailures([emailKey]);
    await startSession(req, res, user.id);
    res.json({ email: user.email, credits: user.credits });
  } catch (err) {
    console.error('[login] failed:', err.message);
    res.status(500).json({ error: 'เข้าสู่ระบบไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// สร้างรายการชำระเงิน PromptPay สำหรับเติมเครดิต (ต้องล็อกอินก่อน)
app.post('/api/payments/promptpay', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });

    const packageId = req.body?.packageId;
    if (typeof packageId !== 'string' || !PACKAGES[packageId]) {
      return res.status(400).json({ error: 'แพ็กเกจไม่ถูกต้อง' });
    }

    const payment = await createPromptPayPayment(user.id, packageId);
    res.json(payment);
  } catch (err) {
    // บันทึกเฉพาะข้อความผิดพลาด ห้ามบันทึกคีย์หรือข้อมูลการชำระ
    console.error('[payment] สร้างรายการ PromptPay ไม่สำเร็จ:', err.message);
    res.status(500).json({ error: 'สร้างรายการชำระเงินไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// ดูสถานะรายการชำระเงินของตัวเอง (หน้าเว็บถามทุกไม่กี่วินาทีระหว่างรอ)
app.get('/api/payments/:chargeId/status', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });

    const chargeId = req.params.chargeId;
    if (!/^chrg_[A-Za-z0-9_]{4,64}$/.test(chargeId)) {
      return res.status(400).json({ error: 'รหัสรายการไม่ถูกต้อง' });
    }

    const result = await getPaymentStatus(user.id, chargeId);
    if (!result) return res.status(404).json({ error: 'ไม่พบรายการนี้' });
    res.json(result);
  } catch (err) {
    console.error('[payment] ตรวจสถานะไม่สำเร็จ:', err.message);
    res.status(500).json({ error: 'ตรวจสอบสถานะไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// รับการแจ้งเหตุการณ์จาก Omise (ไม่ต้องล็อกอิน เพราะ Omise เป็นผู้เรียก)
// ความปลอดภัย: เราดึงสถานะการชำระจาก Omise ด้วยคีย์ลับเองทุกครั้ง จึงไม่เชื่อข้อมูลในคำขอนี้
app.post('/api/omise/webhook', async (req, res) => {
  const event = req.body ?? {};

  // สนใจเฉพาะเหตุการณ์ charge.complete ที่เกี่ยวกับ charge เท่านั้น เหตุการณ์อื่นตอบ 200 เพื่อไม่ให้ Omise ส่งซ้ำ
  if (event.key !== 'charge.complete' || event.data?.object !== 'charge' || typeof event.data?.id !== 'string') {
    return res.sendStatus(200);
  }

  try {
    const { result } = await confirmAndCredit(event.data.id);
    console.log(`[payment] webhook ${event.data.id}: ${result}`);
    res.sendStatus(200);
  } catch (err) {
    // ตอบ 500 เพื่อให้ Omise ลองส่งอีกครั้ง
    console.error('[payment] webhook ผิดพลาด:', err.message);
    res.sendStatus(500);
  }
});

app.post('/api/logout', async (req, res) => {
  try {
    await endSession(req, res);
    res.json({ ok: true });
  } catch (err) {
    console.error('[logout] failed:', err.message);
    res.status(500).json({ error: 'ออกจากระบบไม่สำเร็จ' });
  }
});

// ---------- ตรวจสัญญา (ต้องล็อกอิน) ----------
// ภาษาที่ผู้ใช้เลือกบนหน้าเว็บ (i18n.js ส่งมาเป็น header) → ให้ AI เขียนผลตรวจ/คำตอบเป็นภาษานั้น
function langOf(req) { const l = String(req.get('x-vc-lang') || '').toLowerCase(); return l === 'en' || l === 'zh' ? l : 'th'; }

app.post('/api/check', async (req, res) => {
  let user;
  try {
    user = await getUserFromRequest(req);
  } catch (err) {
    console.error('[check] session lookup failed:', err.message);
    return res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }
  if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อนตรวจสัญญา' });

  // ต้องยอมรับข้อกำหนดฉบับปัจจุบันก่อน (ตรวจก่อนหักเครดิต) · หน้าเว็บจะเปิดหน้าต่างให้ติ๊กแล้วส่งใหม่เอง
  try {
    if (!(await hasConsent(user.id))) {
      return res.status(428).json({ error: 'กรุณาอ่านและยอมรับข้อกำหนดก่อนตรวจสัญญา', needConsent: true, version: TERMS_VERSION });
    }
  } catch (err) {
    console.error('[consent] check failed:', err.message);
    return res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }

  const text = typeof req.body?.text === 'string' ? req.body.text.trim() : '';
  if (!text) return res.status(400).json({ error: 'กรุณาวางข้อความสัญญาก่อน' });
  if (text.length > MAX_CHARS) {
    return res.status(413).json({ error: `ข้อความยาวเกิน ${MAX_CHARS} ตัวอักษร` });
  }

  // สัญญามูลค่าสูง/ผลผูกพันสำคัญ: ต้องยืนยันว่าเข้าใจว่าควรให้ทนายตรวจ (ก่อนหักเครดิต) · หน้าเว็บเปิดหน้าต่างให้ติ๊กแล้วส่งใหม่เอง
  const highValue = detectHighValue(text);
  if (highValue.high) {
    if (req.body?.highAck !== true) {
      return res.status(409).json({ error: 'สัญญานี้มีมูลค่าสูงหรือมีผลผูกพันสำคัญ กรุณายืนยันก่อนตรวจ', needHighAck: true, highValue, version: TERMS_VERSION });
    }
    recordConsent(user.id, { version: TERMS_VERSION, kind: 'high_value', ip: req.ip, userAgent: req.get('user-agent') })
      .catch(e => console.error('[consent] high_value log failed:', e.message));
  }

  // ยอดแยกกัน: ตรวจ 1 ครั้งหักจากยอดตรวจ และถ้าขอเสียงหักจากยอดเสียงเพิ่ม
  const wantVoice = req.body?.voice === true;

  // ประเภทสัญญา: ค่าที่ไม่รู้จักหรือไม่ได้ส่งมาจะถือว่า "unsure" ไม่ทำให้คำขอล้มเหลว
  const contractType = CONTRACT_TYPES.has(req.body?.contractType) ? req.body.contractType : 'unsure';

  // 1) หักยอดตรวจก่อนเรียก AI
  let reserved;
  try {
    reserved = await reserveCredits(user.id, 1);
  } catch (err) {
    console.error('[credits] reserve failed:', err.message);
    return res.status(500).json({ error: 'ระบบเครดิตมีปัญหา ลองใหม่อีกครั้ง' });
  }
  if (!reserved) {
    const credits = await getCredits(user.id).catch(() => 0);
    return res.status(402).json({ error: 'พร้อมตรวจครั้งถัดไปเมื่อคุณต้องการ ดูแพ็กเกจเพื่อเพิ่มสิทธิ์ได้', credits });
  }

  // 2) ถ้าขอเสียง หักยอดเสียง ถ้าไม่พอให้คืนยอดตรวจที่หักไปแล้ว
  if (wantVoice) {
    let voiceOk;
    try {
      voiceOk = await reserveVoiceCredits(user.id, VOICE_CREDIT_COST);
    } catch (err) {
      console.error('[credits] voice reserve failed:', err.message);
      await refundCredits(user.id, 1).catch(() => {});
      return res.status(500).json({ error: 'ระบบเครดิตมีปัญหา ลองใหม่อีกครั้ง' });
    }
    if (!voiceOk) {
      await refundCredits(user.id, 1).catch(() => {});
      const credits = await getCredits(user.id).catch(() => null);
      const voiceCredits = await getVoiceCredits(user.id).catch(() => null);
      return res.status(402).json({ error: 'เครดิตเสียงสรุปไม่พอ กรุณาซื้อแพ็กสรุปเสียง', credits, voiceCredits });
    }
  }

  // 3) เรียก AI ถ้าล้มเหลวคืนยอดทั้งหมดที่หักไป
  let result;
  try {
    // ตรวจหลัก + ภาระผูกพัน เรียกพร้อมกัน · ภาระผูกพันล้มเหลวไม่ทำให้การตรวจล้มเหลว
    const [raw, ob] = await Promise.all([
      analyzeContract(text, contractType, langOf(req)),
      extractObligations(text, langOf(req)).catch(e => { console.error('[obligations] failed:', e.message); return null; }),
    ]);
    result = guardResult(cleanResult({ ...raw, parties: ob?.parties, obligations: ob?.obligations }, text));
    if (highValue.high) result.high_value = { amount: highValue.amount, reasons: highValue.reasons };
  } catch (err) {
    console.error('[check] failed:', err.message);
    await refundCredits(user.id, 1).catch(e => console.error('[credits] refund failed:', e.message));
    if (wantVoice) {
      await refundVoiceCredits(user.id, VOICE_CREDIT_COST).catch(e => console.error('[credits] voice refund failed:', e.message));
    }
    const credits = await getCredits(user.id).catch(() => null);
    const voiceCredits = await getVoiceCredits(user.id).catch(() => null);
    return res.status(502).json({
      error: 'เกิดข้อผิดพลาดระหว่างตรวจสัญญา ยอดถูกคืนแล้ว ลองใหม่อีกครั้ง',
      credits,
      voiceCredits,
    });
  }

  // 4) สร้างเสียงสรุป ถ้าล้มเหลวคืนเฉพาะยอดเสียง ผลการตรวจยังส่งให้ตามปกติ
  let audio = null, audioText = '', audioAlign = null;
  let voiceError = null;
  if (wantVoice) {
    try {
      audioText = buildSpokenSummary(result);
      const sp = await synthesizeWithTimes(audioText, await pickVoice(String(req.body?.voiceId || '')));
      audio = sp.audio; audioAlign = sp.align;
    } catch (err) {
      console.error('[voice] failed:', err.message);
      await refundVoiceCredits(user.id, VOICE_CREDIT_COST)
        .catch(e => console.error('[credits] voice refund failed:', e.message));
      voiceError = 'สร้างเสียงสรุปไม่สำเร็จ ยอดเสียงถูกคืนแล้ว';
    }
  }

  const credits = await getCredits(user.id).catch(() => null);
  const voiceCredits = await getVoiceCredits(user.id).catch(() => null);
  // บันทึกผลตรวจไว้ดูย้อนหลัง ถ้าบันทึกไม่สำเร็จไม่กระทบผลที่ส่งให้ผู้ใช้ (รอเพื่อส่ง id กลับไปผูกความเห็น)
  // ผู้ใช้เลือก "ไม่บันทึกประวัติ" ได้ — ไม่เก็บผลตรวจไว้ในบัญชีเลย (ใบรับรองยังออกให้ แต่เก็บแค่ hash)
  const noSave = req.body?.noSave === true;
  const inspectionId = noSave ? null : await saveInspection(user.id, contractType, result)
    .catch(e => { console.error('[history] save failed:', e.message); return null; });
  const receipt = await logCheckReceipt(user.id, contractType, result, { terms: TERMS_VERSION, prompt: PROMPT_VERSION, saved: !!inspectionId });
  result.receipt = receipt;
  if (inspectionId) pool.query('UPDATE inspections SET result = jsonb_set(result, \'{receipt}\', $2::jsonb) WHERE id = $1', [inspectionId, JSON.stringify(receipt)]).catch(() => {});
  res.json({ ok: true, result, receipt, noSave, credits, voiceCredits, audio, audioText: audio ? audioText : '', audioAlign: audio ? audioAlign : null, voiceError, inspectionId });
});

// ---------- แจ้งปัญหา / ขอคืนเครดิต ----------
const supportHits = new Map();
app.get('/api/support', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    const base = { categories: SUPPORT_CATEGORIES, responseDays: RESPONSE_DAYS, keepDays: KEEP_DAYS };
    if (!user) return res.json({ ...base, tickets: [] });
    res.json({ ...base, tickets: await myTickets(user.id) });
  } catch (err) { console.error('[support] list failed:', err.message); res.status(500).json({ error: 'โหลดไม่สำเร็จ' }); }
});
app.post('/api/support', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน เพื่อให้ทีมงานตอบกลับทางอีเมลได้' });
    const now = Date.now(), h = supportHits.get(user.id);
    if (h && h.resetAt > now && h.count >= 5) return res.status(429).json({ error: 'ส่งบ่อยเกินไป ลองใหม่ในอีกหนึ่งชั่วโมง' });
    supportHits.set(user.id, h && h.resetAt > now ? { count: h.count + 1, resetAt: h.resetAt } : { count: 1, resetAt: now + 3600e3 });
    let ref = String(req.body?.ref || '').trim().toUpperCase();
    if (ref && !(await ownsRef(user.id, ref).catch(() => false))) ref = '';   // แนบได้เฉพาะรหัสของตัวเอง
    const out = await createTicket(user, { category: req.body?.category, message: req.body?.message, ref });
    if (out.error) return res.status(out.status || 400).json({ error: out.error });
    res.json(out);
  } catch (err) { console.error('[support] create failed:', err.message); res.status(500).json({ error: 'ส่งไม่สำเร็จ ลองใหม่อีกครั้ง' }); }
});
app.get('/api/admin/support', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!isAdmin(user)) return res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' });
    res.json({ tickets: await listTickets(String(req.query.status || 'open')), categories: SUPPORT_CATEGORIES, responseDays: RESPONSE_DAYS });
  } catch (err) { console.error('[support] admin list failed:', err.message); res.status(500).json({ error: 'โหลดไม่สำเร็จ' }); }
});
app.post('/api/admin/support/:id/resolve', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!isAdmin(user)) return res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' });
    const id = Number(req.params.id);
    if (!Number.isInteger(id) || id < 1) return res.status(400).json({ error: 'รหัสเรื่องไม่ถูกต้อง' });
    const out = await resolveTicket(id, { note: req.body?.note, refund: req.body?.refund });
    if (out.error) return res.status(out.status || 400).json({ error: out.error });
    console.log(`[support] ${user.email} ปิดเรื่อง #${id}${out.refunded ? ' คืน ' + out.refunded + ' เครดิต' : ''}`);
    res.json(out);
  } catch (err) { console.error('[support] resolve failed:', err.message); res.status(500).json({ error: 'บันทึกไม่สำเร็จ' }); }
});
app.get('/api/admin/receipt/:ref', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!isAdmin(user)) return res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' });
    const ref = String(req.params.ref || '').toUpperCase();
    if (!REF_RE.test(ref)) return res.status(400).json({ error: 'รูปแบบรหัสไม่ถูกต้อง' });
    const r = await findReceipt(ref);
    if (!r) return res.status(404).json({ error: 'ไม่พบรหัสนี้' });
    res.json(r);
  } catch (err) { console.error('[receipt] find failed:', err.message); res.status(500).json({ error: 'ค้นไม่สำเร็จ' }); }
});

// ---------- ความเห็นต่อผลตรวจ ----------
const feedbackHits = new Map(); // userId -> { count, resetAt } กันส่งรัว
app.get('/api/feedback/reasons', (req, res) => res.json(FEEDBACK_REASONS));
app.post('/api/feedback', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const now = Date.now(), h = feedbackHits.get(user.id);
    if (h && h.resetAt > now && h.count >= 30) return res.status(429).json({ error: 'ส่งความเห็นบ่อยเกินไป ลองใหม่ภายหลัง' });
    feedbackHits.set(user.id, h && h.resetAt > now ? { count: h.count + 1, resetAt: h.resetAt } : { count: 1, resetAt: now + 3600e3 });
    const b = req.body || {};
    const r = await saveFeedback(user.id, { inspectionId: Number(b.inspectionId), rating: Number(b.rating), reasons: b.reasons, note: b.note });
    if (r.error) return res.status(r.status || 400).json({ error: r.error });
    res.json({ ok: true });
  } catch (err) {
    console.error('[feedback] failed:', err.message);
    res.status(500).json({ error: 'ส่งความเห็นไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// ---------- สถิติสำหรับแอดมิน ----------
// ---------- ชุดทดสอบความแม่นยำ AI (แอดมินเท่านั้น · เรียก AI จริง มีค่า API) ----------
async function adminOnly(req, res) {
  const user = await getUserFromRequest(req);
  if (!user) { res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' }); return null; }
  if (!isAdmin(user)) { res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' }); return null; }
  return user;
}
app.post('/api/admin/eval', async (req, res) => {
  try {
    if (!(await adminOnly(req, res))) return;
    const only = Array.isArray(req.body?.only) ? req.body.only.filter(x => typeof x === 'string').slice(0, 50) : null;
    const job = startEval({ only });
    res.json({ id: job.id, status: job.status, total: job.total });
  } catch (err) {
    console.error('[eval] start failed:', err.message);
    res.status(500).json({ error: 'เริ่มทดสอบไม่สำเร็จ' });
  }
});
app.get('/api/admin/eval', async (req, res) => {
  try {
    if (!(await adminOnly(req, res))) return;
    const job = req.query.id ? getJob(String(req.query.id)) : lastJob();
    res.json({ cases: EVAL_CASES.map(c => ({ id: c.id, name: c.name })), job });
  } catch (err) {
    console.error('[eval] read failed:', err.message);
    res.status(500).json({ error: 'โหลดผลทดสอบไม่สำเร็จ' });
  }
});

app.get('/api/admin/stats', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'ยังไม่ได้เข้าสู่ระบบ' });
    if (!isAdmin(user)) return res.status(403).json({ error: 'บัญชีนี้ไม่มีสิทธิ์แอดมิน' });
    res.json(await adminStats(Number(req.query.days) || 30));
  } catch (err) {
    console.error('[admin] stats failed:', err.message);
    res.status(500).json({ error: 'โหลดสถิติไม่สำเร็จ' });
  }
});

// ---------- อัปโหลดไฟล์ ----------
const EXTRACT_MAX_BYTES = 5 * 1024 * 1024;
const IMAGE_TYPES = { jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp' };

app.post('/api/extract', async (req, res) => {
  let user;
  try {
    user = await getUserFromRequest(req);
  } catch (err) {
    console.error('[extract] session lookup failed:', err.message);
    return res.status(500).json({ error: 'ระบบมีปัญหา ลองใหม่อีกครั้ง' });
  }
  if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อนอัปโหลดไฟล์' });

  const name = typeof req.body?.name === 'string' ? req.body.name : '';
  const ext = name.includes('.') ? name.split('.').pop().toLowerCase() : '';
  const isPdf = ext === 'pdf';
  const isDocx = ext === 'docx';
  const imageType = IMAGE_TYPES[ext];
  if (!isPdf && !isDocx && !imageType) {
    return res.status(400).json({ error: 'รองรับไฟล์ PDF, Word (.docx) และรูปภาพ JPG, PNG, WEBP' });
  }

  const data = typeof req.body?.data === 'string' ? req.body.data.replace(/^data:[^,]*,/, '') : '';
  const buffer = Buffer.from(data, 'base64');
  if (buffer.length === 0) return res.status(400).json({ error: 'ไม่พบไฟล์' });
  if (buffer.length > EXTRACT_MAX_BYTES) {
    return res.status(413).json({ error: 'ไฟล์ต้องมีขนาดไม่เกิน 5 MB' });
  }

  // รูปภาพใช้ AI อ่าน จึงหักเครดิตตรวจ 1 ครั้ง และคืนถ้าอ่านไม่สำเร็จ
  let reserved = false;
  let text = '';
  try {
    if (isPdf) {
      text = await extractPdfText(buffer);
    } else if (isDocx) {
      text = await extractDocxText(buffer);
    } else {
      reserved = await reserveCredits(user.id, 1);
      if (!reserved) {
        const credits = await getCredits(user.id).catch(() => 0);
        return res.status(402).json({ error: 'พร้อมตรวจครั้งถัดไปเมื่อคุณต้องการ ดูแพ็กเกจเพื่อเพิ่มสิทธิ์ได้', credits });
      }
      text = await transcribeImage(buffer.toString('base64'), imageType);
    }
  } catch (err) {
    console.error('[extract] failed:', err.message);
    if (reserved) await refundCredits(user.id, 1).catch(e => console.error('[credits] refund failed:', e.message));
    return res.status(502).json({ error: 'อ่านไฟล์ไม่สำเร็จ ลองใหม่อีกครั้ง หรือใช้ไฟล์อื่น' });
  }

  text = String(text || '').replace(/\r\n/g, '\n').trim();
  console.log(`[extract] ext=${ext} bytes=${buffer.length} chars=${text.length}`);
  if (!text) {
    if (reserved) await refundCredits(user.id, 1).catch(() => {});
    const hint = isPdf
      ? 'ไฟล์ PDF นี้ไม่มีข้อความให้อ่าน (อาจเป็นไฟล์สแกนเป็นภาพ) ลองใช้ไฟล์ที่พิมพ์จากระบบ หรือถ่ายรูปแทน'
      : isDocx
        ? 'ไฟล์ Word นี้ไม่มีข้อความให้อ่าน ลองบันทึกใหม่เป็น .docx หรือคัดลอกข้อความมาวางแทน'
        : 'AI อ่านข้อความจากรูปนี้ไม่ได้ ลองถ่ายใหม่ให้ชัดและเห็นเนื้อหาครบทั้งหน้า';
    return res.status(422).json({ error: hint });
  }
  if (text.length > MAX_CHARS) {
    if (reserved) await refundCredits(user.id, 1).catch(() => {});
    return res.status(413).json({ error: `ข้อความในไฟล์ยาวเกิน ${MAX_CHARS} ตัวอักษร` });
  }

  const credits = await getCredits(user.id).catch(() => null);
  const voiceCredits = await getVoiceCredits(user.id).catch(() => null);
  res.json({ ok: true, text, credits, voiceCredits });
});

// ---------- เช็กอินรายวัน + แต้มแลกเครดิต (server/daily.js) ----------
app.get('/api/daily', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    res.json(await getDaily(user.id));
  } catch (err) {
    console.error('[daily] get failed:', err.message);
    res.status(500).json({ error: 'โหลดข้อมูลเช็กอินไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.post('/api/daily/checkin', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    res.json(await checkIn(user.id));
  } catch (err) {
    console.error('[daily] checkin failed:', err.message);
    res.status(500).json({ error: 'เช็กอินไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.post('/api/daily/redeem', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const r = await redeem(user.id);
    if (!r.ok) return res.status(400).json(r);
    res.json(r);
  } catch (err) {
    console.error('[daily] redeem failed:', err.message);
    res.status(500).json({ error: 'แลกแต้มไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

const buyHits = new Map();
app.post('/api/daily/buy', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const now = Date.now(), h = buyHits.get(user.id);
    if (h && h.resetAt > now && h.count >= 20) return res.status(429).json({ error: 'กดถี่เกินไป รอสักครู่นะ' });
    buyHits.set(user.id, h && h.resetAt > now ? { count: h.count + 1, resetAt: h.resetAt } : { count: 1, resetAt: now + 60e3 });
    const r = await buyItem(user.id, String(req.body?.item || ''));
    if (!r.ok) return res.status(400).json(r);
    res.json(r);
  } catch (err) {
    console.error('[daily] buy failed:', err.message);
    res.status(500).json({ error: 'ซื้อไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// ---------- แจ้งเตือนวันสำคัญในสัญญา ----------
app.get('/api/reminders', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    res.json({ items: await listReminders(user.id) });
  } catch (err) {
    console.error('[reminders] list failed:', err.message);
    res.status(500).json({ error: 'โหลดรายการแจ้งเตือนไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.post('/api/reminders', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const raw = Array.isArray(req.body?.items) ? req.body.items : [];
    if (!raw.length) return res.status(400).json({ error: 'ไม่มีรายการที่จะบันทึก' });
    if (raw.length > MAX_BATCH) return res.status(400).json({ error: `บันทึกได้ครั้งละไม่เกิน ${MAX_BATCH} รายการ` });
    const items = raw.map(cleanReminder);
    if (items.some(x => !x)) return res.status(400).json({ error: 'มีรายการที่ชื่อหรือวันที่ไม่ถูกต้อง' });
    const r = await addReminders(user.id, items);
    if (r.full) return res.status(409).json({ error: `เก็บแจ้งเตือนได้สูงสุด ${MAX_REMINDERS} รายการ ลบรายการเก่าก่อนนะครับ` });
    res.json({ ok: true, items: r.items });
  } catch (err) {
    console.error('[reminders] add failed:', err.message);
    res.status(500).json({ error: 'บันทึกไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.patch('/api/reminders/:id', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const id = Number(req.params.id);
    if (!Number.isInteger(id) || id < 1) return res.status(400).json({ error: 'รหัสไม่ถูกต้อง' });
    const body = req.body || {}, patch = {};
    if (typeof body.done === 'boolean') patch.done = body.done;
    if (body.title !== undefined || body.dueDate !== undefined) {
      const c = cleanReminder({ title: body.title ?? 'x', dueDate: body.dueDate ?? '2000-01-01' });
      if (!c) return res.status(400).json({ error: 'ชื่อหรือวันที่ไม่ถูกต้อง' });
      if (body.title !== undefined) patch.title = c.title;
      if (body.dueDate !== undefined) patch.dueDate = c.dueDate;
    }
    const item = await updateReminder(user.id, id, patch);
    if (!item) return res.status(404).json({ error: 'ไม่พบรายการนี้' });
    res.json({ ok: true, item });
  } catch (err) {
    console.error('[reminders] update failed:', err.message);
    res.status(500).json({ error: 'บันทึกไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

app.delete('/api/reminders/:id', async (req, res) => {
  try {
    const user = await getUserFromRequest(req);
    if (!user) return res.status(401).json({ error: 'กรุณาเข้าสู่ระบบก่อน' });
    const id = Number(req.params.id);
    if (!Number.isInteger(id) || id < 1) return res.status(400).json({ error: 'รหัสไม่ถูกต้อง' });
    if (!(await deleteReminder(user.id, id))) return res.status(404).json({ error: 'ไม่พบรายการนี้' });
    res.json({ ok: true });
  } catch (err) {
    console.error('[reminders] delete failed:', err.message);
    res.status(500).json({ error: 'ลบไม่สำเร็จ ลองใหม่อีกครั้ง' });
  }
});

// ไฟล์ปฏิทิน: หน้าเว็บส่งฟอร์ม (field "events" = JSON) แล้ว iPhone/คอมเปิดหน้าต่างเพิ่มลงปฏิทินเอง
// ไม่ต้องเข้าสู่ระบบ (ใช้กับผลตัวอย่างได้) ไม่บันทึกอะไรในเซิร์ฟเวอร์
app.post('/api/ics', express.urlencoded({ extended: false, limit: '40kb' }), (req, res) => {
  let raw;
  try { raw = JSON.parse(String(req.body?.events || '[]')); } catch { raw = null; }
  const items = Array.isArray(raw) ? raw.slice(0, 50).map(x => {
    const c = cleanReminder(x);
    if (c && Number.isInteger(x.id) && x.id > 0) c.id = x.id;
    return c;
  }).filter(Boolean) : [];
  if (!items.length) return res.status(400).type('text/plain; charset=utf-8').send('ไม่มีวันที่ที่ใช้ได้');
  res.setHeader('Content-Type', 'text/calendar; charset=utf-8');
  res.setHeader('Content-Disposition', `attachment; filename="vellum-${items.length === 1 ? items[0].dueDate : 'reminders'}.ics"`);
  res.setHeader('Cache-Control', 'no-store');
  res.send(buildIcs(items, req.hostname || 'vellum-check'));
});

// ---------- คลังกฎหมาย (/api/lib/*, /library) ----------
mountLibrary(app, { pool, getUserFromRequest, isAdmin });

// ---------- เครื่องคำนวณสิทธิตามกฎหมาย (/api/calc/*) — AI ฟรีจำกัดครั้งต่อวัน ----------
mountCalc(app, { getUserFromRequest });

// ---------- หน้าเว็บ ----------
// ไฟล์หน้าเว็บให้เบราว์เซอร์ตรวจกับเซิร์ฟเวอร์ทุกครั้ง เพื่อไม่ให้ค้างเวอร์ชันเก่าในมือถือ
// คลิปวิดีโอ (public/videos/<ชื่อคลิป>/) แคชนาน 30 วัน — ถ้าแก้คลิป ให้เปลี่ยนชื่อโฟลเดอร์เป็นเวอร์ชันใหม่ (เช่น clip-intro-v2)
app.use('/videos', express.static(path.join(__dirname, '..', 'public', 'videos'), {
  maxAge: '30d',
  immutable: true,
}));
// ไฟล์ข้อความ (js/css/html/svg) ส่งแบบบีบอัด brotli/gzip ผ่าน fastStatic · ไฟล์อื่น (รูป ฟอนต์) ใช้ express.static เหมือนเดิม
// แคช: ไฟล์ที่เรียกพร้อม ?v= เก็บในเบราว์เซอร์ 30 วัน · ไฟล์ที่ไม่มี ?v= (เช่นหน้าแรก) ตรวจกับเซิร์ฟเวอร์ทุกครั้ง
// จุดเช็กว่าเซิร์ฟเวอร์ตื่นอยู่ (ไม่แตะฐานข้อมูล) — ใช้กับบริการ ping กันเซิร์ฟเวอร์ฟรีของ Render หลับ
app.get('/healthz', (req, res) => { res.setHeader('Cache-Control', 'no-store'); res.type('text/plain').send('ok'); });
app.use(fastStatic(path.join(__dirname, '..', 'public')));
app.use(express.static(path.join(__dirname, '..', 'public'), {
  setHeaders: (res) => res.setHeader('Cache-Control', cacheHeader(res.req)),
}));

// เริ่มรับคำขอหลังเชื่อมฐานข้อมูลและสร้างตารางสำเร็จเท่านั้น
// ฐานข้อมูลอาจตื่นช้าตอน deploy → ลองใหม่สูงสุด 6 ครั้ง (รอ 5, 10, 15, 20, 25 วิ) ก่อนยอมแพ้
async function initDbWithRetry(max = 6) {
  for (let i = 1; ; i++) {
    try { return await initDb(); }
    catch (err) {
      if (i >= max) throw err;
      console.error(`[startup] เชื่อมฐานข้อมูลไม่สำเร็จ (ครั้งที่ ${i}/${max}): ${err.message} — ลองใหม่ใน ${i * 5} วิ`);
      await new Promise(r => setTimeout(r, i * 5000));
    }
  }
}
initDbWithRetry()
  .then(() => {
    app.listen(PORT, () => {
      console.log(`[เช็กสัญญา] server running on port ${PORT}`);
      // เครื่องเพิ่งเปิด (แพ็กเกจฟรี CPU น้อย): รอ 90 วินาทีก่อนเตรียมตัวอย่างเสียง — เดิมเริ่มใน 3 วินาทีและยิงทุกเสียงพร้อมกัน
      // แย่งการเชื่อมต่อฐานข้อมูล/เน็ตจนคนที่ล็อกอิน Google ช่วงนั้นหมดเวลา (fetch failed · timeout exceeded when trying to connect)
      setTimeout(() => warmPreviews(true), 90 * 1000);
      setTimeout(startRetention, 120 * 1000);       // ลบผลตรวจที่เก่าเกิน 90 วันอัตโนมัติ (เลื่อนไม่ให้ชนช่วงเครื่องเพิ่งเปิด)
      setTimeout(() => initLibrary(pool), 15 * 1000); // คลังกฎหมาย: สร้างตาราง lib_* (ล้มเหลวก็ไม่กระทบส่วนอื่น)
    });
  })
  .catch(err => {
    console.error('[startup] เริ่มฐานข้อมูลไม่สำเร็จ:', err.message);
    process.exit(1);
  });
