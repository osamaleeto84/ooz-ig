// API tests on an in-memory PGlite database.
const assert = require('assert');
const { PGlite } = require('@electric-sql/pglite');
const db = require('../api/_db');
const { handle } = require('../api/index.js');
process.env.ADMIN_KEY = 'test-admin-key-123456';
const AK = { adminKey: process.env.ADMIN_KEY };
let ip = 0;
const call = (b, fresh) => handle(b, { ip: fresh ? 'ip' + (++ip) : 'same' });
const fails = async (b, code) => { try { await call(b, true); } catch (e) { assert.strictEqual(e.code, code, b.op + ': ' + e.code); return; } assert.fail(b.op + ' should fail with ' + code); };
(async () => {
  const pg = new PGlite();
  db.setDb(async (t, p) => (await pg.query(t, p)).rows);
  // public
  const cur = await call({ op: 'curriculum' });
  assert(cur.boards.cam && cur.boards.edx && cur.counts['s5/maths'].questions > 100);
  // trial bank: only the first unit
  const t = await call({ op: 'bank', board: 'cam', stage: 5, subject: 'maths' });
  assert.strictEqual(t.full, false);
  assert(t.bank.questions.length > 10 && t.bank.questions.every(x => x.unit === 'place'));
  assert.strictEqual(t.bank.exams.length, 0);
  assert(t.locked.units.includes('frac'));
  const none = await call({ op: 'bank', board: 'cam', stage: 7, subject: 'maths' });
  assert.strictEqual(none.ready, true); // every stage 1-9 now has a bank
  await fails({ op: 'bank', board: 'edx', stage: 5, subject: 'music' }, 'bad_request');
  // request -> approve -> login
  await fails({ op: 'requestAccount', name: 'Layla', contact: '+201000000000', board: 'cam', stage: 5 }, 'name');
  await fails({ op: 'requestAccount', name: 'Layla Ahmed', contact: '12', board: 'cam', stage: 5 }, 'contact');
  const rq = await call({ op: 'requestAccount', name: 'Layla Ahmed', contact: '+20 100 000 0000', email: 'l@x.com', country: 'Egypt', board: 'cam', stage: 5 }, true);
  assert((await call({ op: 'requestStatus', code: rq.code })).status === 'pending');
  await fails({ op: 'aRequests' }, 'bad_admin_key');
  await fails({ op: 'aRequests', adminKey: 'wrong-key-xxxxxxxx' }, 'bad_admin_key');
  const pend = await call({ op: 'aRequests', ...AK });
  assert.strictEqual(pend.list.length, 1);
  const acc = await call({ op: 'aApprove', id: pend.list[0].id, ...AK });
  assert(/^ig\d{5}$/.test(acc.username) && acc.password.length === 8);
  const st = await call({ op: 'requestStatus', code: rq.code });
  assert.strictEqual(st.status, 'approved'); assert.strictEqual(st.username, acc.username);
  await fails({ op: 'login', username: acc.username, password: 'nope' }, 'bad_login');
  const L = await call({ op: 'login', username: acc.username.toUpperCase(), password: acc.password, device: 'Pixel' }, true);
  assert(L.token && L.user.stage === 5 && L.user.mustChange && L.user.daysLeft >= 364);
  // full bank for own stage, trial for others
  const full = await call({ op: 'bank', board: 'cam', stage: 5, subject: 'maths', token: L.token });
  assert(full.full && full.bank.exams.length >= 1 && full.bank.questions.length === cur.counts['s5/maths'].questions);
  // one device: second login invalidates the first token
  const L2 = await call({ op: 'login', username: acc.username, password: acc.password }, true);
  await fails({ op: 'me', token: L.token }, 'session_replaced');
  assert((await call({ op: 'me', token: L2.token })).user.username === acc.username);
  // password change
  await fails({ op: 'changePassword', token: L2.token, old: 'x', password: 'newpass1' }, 'bad_password');
  await fails({ op: 'changePassword', token: L2.token, old: acc.password, password: '123' }, 'short_password');
  await call({ op: 'changePassword', token: L2.token, old: acc.password, password: 'newpass1' });
  assert.strictEqual((await call({ op: 'me', token: L2.token })).user.mustChange, false);
  // progress
  await call({ op: 'saveProgress', token: L2.token, data: { s5: { maths: { answered: 12 } } } });
  assert.strictEqual((await call({ op: 'loadProgress', token: L2.token })).data.s5.maths.answered, 12);
  // report
  await call({ op: 'report', token: L2.token, stage: 5, subject: 'maths', qid: 'm50001', text: 'Typo in option B' });
  await call({ op: 'report', stage: 5, subject: 'maths', qid: 'm50002', text: 'Anonymous report' });
  const reps = await call({ op: 'aReports', ...AK });
  assert.strictEqual(reps.list.length, 2);
  await call({ op: 'aResolve', id: reps.list[0].id, ...AK });
  assert.strictEqual((await call({ op: 'aReports', ...AK })).list.length, 1);
  // admin user updates
  const users = await call({ op: 'aUsers', q: 'layla', ...AK });
  const id = users.list[0].id;
  await call({ op: 'aUserUpdate', id, disabled: true, ...AK });
  await fails({ op: 'me', token: L2.token }, 'session_replaced');
  await fails({ op: 'login', username: acc.username, password: 'newpass1' }, 'disabled');
  await call({ op: 'aUserUpdate', id, disabled: false, extendDays: 30, stage: 6, ...AK });
  const rp = await call({ op: 'aUserUpdate', id, resetPassword: true, ...AK });
  const L3 = await call({ op: 'login', username: acc.username, password: rp.password }, true);
  assert.strictEqual(L3.user.stage, 6);
  assert(L3.user.daysLeft >= 394);
  const tr = await call({ op: 'bank', board: 'cam', stage: 5, subject: 'maths', token: L3.token });
  assert.strictEqual(tr.full, false, 'stage 6 account must not open stage 5 fully');
  // expired account gets the trial only
  await pg.query("update users set expires_at = now() - interval '1 day' where id=$1", [id]);
  await pg.query("update users set stage=5 where id=$1", [id]);
  assert.strictEqual((await call({ op: 'bank', board: 'cam', stage: 5, subject: 'maths', token: L3.token })).full, false);
  assert.strictEqual((await call({ op: 'me', token: L3.token })).user.expired, true);
  // reject + direct create
  const rq2 = await call({ op: 'requestAccount', name: 'Omar Ali', contact: '+971500000000', board: 'edx', stage: 8 }, true);
  const p2 = (await call({ op: 'aRequests', ...AK })).list[0];
  await call({ op: 'aReject', id: p2.id, note: 'Payment not received', ...AK });
  const s2 = await call({ op: 'requestStatus', code: rq2.code });
  assert(s2.status === 'rejected' && s2.note === 'Payment not received' && !s2.username);
  const c = await call({ op: 'aCreateUser', name: 'Test Student', board: 'edx', stage: 7, years: 0.5, ...AK });
  assert(c.username && c.password);
  // settings
  const S = await call({ op: 'aSaveSettings', settings: { whatsapp: '+20 155 348 3027', freeUnits: 2, price: { en: '$60 / year', ar: '60 دولاراً في السنة' } }, ...AK });
  assert.strictEqual(S.settings.whatsapp, '201553483027');
  const cfg = await call({ op: 'config' });
  assert(cfg.freeUnits === 2 && cfg.price.en === '$60 / year');
  const t2 = await call({ op: 'bank', board: 'cam', stage: 5, subject: 'maths' });
  assert(t2.bank.questions.some(x => x.unit === 'seq') && !t2.bank.questions.some(x => x.unit === 'muldiv'));
  const stats = await call({ op: 'aStats', ...AK });
  assert(stats.users === 2 && stats.pending === 0 && stats.reports === 1);
  // login brute-force limit
  const L4u = c.username;
  for (let i = 0; i < 8; i++) await fails({ op: 'login', username: L4u, password: 'bad' + i }, 'bad_login');
  await fails({ op: 'login', username: L4u, password: c.password }, 'too_many');
  await fails({ op: 'nothing' }, 'bad_op');
  console.log('api tests passed');
})().catch(e => { console.error(e); process.exit(1); });
