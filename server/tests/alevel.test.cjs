// AS & A Level walk-through, new IGCSE subjects, and the full-screen layout on tablets and computers.
const { chromium } = require('playwright');
const assert = require('assert');
const fs = require('fs'), path = require('path');
const main = require('./dev-server.cjs');
const SH = path.join(__dirname, 'shots'); fs.mkdirSync(SH, { recursive: true });
(async () => {
  const { srv } = await main(8796);
  const b = await chromium.launch(); const errs = [];
  const open = async (w, h) => { const pg = await b.newPage({ viewport: { width: w, height: h }, locale: 'en-GB' }); pg.on('pageerror', e => errs.push(e.message)); return pg; };
  const click = async (pg, sel) => { await pg.click(sel); await pg.waitForTimeout(300); };
  // AS Level on a phone
  let pg = await open(390, 844);
  await pg.goto('http://localhost:8796/'); await pg.waitForTimeout(700);
  await click(pg, '[data-a=begin]');
  assert(await pg.isVisible('text=AS Level') && await pg.isVisible('text=A Level (A2)'), 'AS and A2 choices');
  await click(pg, '[data-a=pickStage][data-v="11"]'); await click(pg, '[data-a=chosen]'); await pg.waitForTimeout(900);
  assert.strictEqual(await pg.$$eval('[data-a=openSub]', els => els.length), 10);
  assert(await pg.isVisible('text=Further Mathematics'));
  await click(pg, '[data-a=openSub][data-v=furthermaths]'); await pg.waitForTimeout(800); await pg.screenshot({ path: path.join(SH, '40-as-further-maths.png') });
  await click(pg, '[data-a=unit]'); await pg.waitForTimeout(600); await pg.screenshot({ path: path.join(SH, '41-as-question.png') });
  await pg.close();
  // the API serves AS, A2 and the new IGCSE banks
  const post = o => fetch('http://localhost:8796/api', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(o) }).then(r => r.json());
  for (const [st, s] of [[11, 'physics'], [12, 'maths'], [12, 'accounting'], [10, 'arabic'], [10, 'french'], [10, 'islamic'], [10, 'combined']]) {
    const r = await post({ op: 'bank', board: 'cam', stage: st, subject: s });
    assert(r.ok !== false && (r.bank || r.units || r.questions), `bank s${st}/${s}: ${JSON.stringify(r).slice(0, 120)}`);
  }
  // tablet and computer: the app fills the window (no side bars)
  for (const [w, h, n] of [[820, 1180, 'ipad'], [1180, 820, 'ipad-land'], [1440, 900, 'desktop']]) {
    pg = await open(w, h);
    await pg.goto('http://localhost:8796/'); await pg.waitForTimeout(600);
    await click(pg, '[data-a=begin]'); await click(pg, '[data-a=pickStage][data-v="12"]'); await click(pg, '[data-a=chosen]'); await pg.waitForTimeout(900);
    const box = await pg.$eval('#app', el => { const r = el.getBoundingClientRect(); return [r.left, r.right, r.top, r.bottom]; });
    assert(box[0] <= 1 && box[1] >= w - 1 && box[3] >= h - 1, `${n}: #app fills the window ${box}`);
    await pg.screenshot({ path: path.join(SH, `42-a2-home-${n}.png`) });
    await pg.close();
  }
  assert.deepStrictEqual(errs, []);
  console.log('alevel test passed'); await b.close(); srv.close(); process.exit(0);
})();
