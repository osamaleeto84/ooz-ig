// The public screens must keep working when the database cannot be reached.
const assert = require('assert');
const db = require('../api/_db');
const { handle } = require('../api/index.js');
(async () => {
  db.setDb(async () => { throw new Error('database down'); });
  const cu = await handle({ op: 'curriculum' }); assert(cu.counts['s5/maths'].questions > 100);
  const c = await handle({ op: 'config' }); assert.strictEqual(c.freeUnits, 1);
  const b = await handle({ op: 'bank', board: 'cam', stage: 5, subject: 'maths' }); assert(b.ready && b.bank.questions.length > 10);
  // the 0.10 driver style: sql(text, params)
  db.reset(); let called = null; db.setDb(async (t, p) => { called = [t, p]; return [{ k: 'freeUnits', v: 2 }]; });
  const c2 = await handle({ op: 'config' }); assert.strictEqual(c2.freeUnits, 2);
  console.log('no-db test passed');
})().catch(e => { console.error(e); process.exit(1); });
