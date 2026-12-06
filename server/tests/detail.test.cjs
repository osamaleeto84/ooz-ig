// Unexpected errors: the admin gets the reason, a student does not.
const assert = require('assert');
const db = require('../api/_db');
const api = require('../api/index.js');
process.env.ADMIN_KEY = 'detail-admin-key-123456';
const call = body => new Promise(r => { const res = { setHeader() { }, status(c) { this.c = c; return this; }, json(o) { r({ c: this.c, o }); }, end() { r({}); } }; api({ method: 'POST', body, headers: {} }, res); });
(async () => {
  db.reset(); db.setDb(async () => { throw new Error('No database connection string was provided to `neon()`'); });
  const a = await call({ op: 'aStats', adminKey: process.env.ADMIN_KEY });
  assert(a.c === 500 && a.o.error === 'server' && /connection string/.test(a.o.detail));
  const s = await call({ op: 'requestAccount', name: 'A B', contact: '+201000000000', board: 'cam', stage: 5 });
  assert(s.o.error === 'server' && !s.o.detail);
  const w = await call({ op: 'aStats', adminKey: 'wrong-key-1234567' });
  assert(w.o.error === 'bad_admin_key' && !w.o.detail);
  console.log('detail test passed');
})().catch(e => { console.error(e); process.exit(1); });
