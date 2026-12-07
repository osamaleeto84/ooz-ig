// IGCSE walk-through: choose the IGCSE level, see its subjects, switch Core/Extended.
const { chromium } = require('playwright');
const assert = require('assert');
const fs = require('fs'), path = require('path');
const main = require('./dev-server.cjs');
const SH = path.join(__dirname, 'shots'); fs.mkdirSync(SH, { recursive: true });
(async () => {
  const { srv } = await main(8793);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, locale: 'en-GB' });
  const errs = []; pg.on('pageerror', e => errs.push(e.message));
  const shot = n => pg.screenshot({ path: path.join(SH, n + '.png') });
  const click = async sel => { await pg.click(sel); await pg.waitForTimeout(300); };
  await pg.goto('http://localhost:8793/'); await pg.waitForTimeout(700);
  await click('[data-a=begin]'); await click('[data-a=pickStage][data-v="10"]'); await shot('30-igcse-choose');
  await click('[data-a=chosen]'); await pg.waitForTimeout(900); await shot('31-igcse-home');
  const n = await pg.$$eval('[data-a=openSub]', els => els.length); assert.strictEqual(n, 21);
  await click('[data-a=nav][data-v=subjects]'); await pg.waitForTimeout(500); await shot('34-subjects-tab');
  assert.strictEqual(await pg.$$eval('.list [data-a=openSub]', els => els.length), 21);
  await click('[data-a=openSub][data-v=physics]'); await pg.waitForTimeout(900); await shot('32-igcse-physics-ext');
  const extN = await pg.$eval('.s-hero .meta', e => e.textContent);
  await click('[data-a=setTier][data-v=core]'); await pg.waitForTimeout(900); await shot('33-igcse-physics-core');
  const coreN = await pg.$eval('.s-hero .meta', e => e.textContent);
  assert.notStrictEqual(extN, coreN, 'core count should differ');
  assert.deepStrictEqual(errs, []);
  console.log('igcse test passed', extN, '|', coreN);
  await b.close(); srv.close();
})().catch(e => { console.error(e); process.exit(1); });
