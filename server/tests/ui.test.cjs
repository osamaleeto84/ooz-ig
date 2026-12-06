// UI walk-through in Chromium at phone size, with screenshots in tests/shots/.
const { chromium } = require('playwright');
const assert = require('assert');
const fs = require('fs'), path = require('path');
const main = require('./dev-server.cjs');
const SH = path.join(__dirname, 'shots'); fs.mkdirSync(SH, { recursive: true });
(async () => {
  const { srv } = await main(8791);
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, locale: 'en-GB' });
  const errs = []; pg.on('pageerror', e => errs.push(e.message)); pg.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  const shot = n => pg.screenshot({ path: path.join(SH, n + '.png') });
  const click = async sel => { await pg.click(sel); await pg.waitForTimeout(250); };
  await pg.goto('http://localhost:8791/'); await pg.waitForTimeout(700); await shot('01-welcome');
  await click('[data-a=begin]'); await click('[data-a=pickStage][data-v="5"]'); await shot('02-choose');
  await click('[data-a=chosen]'); await pg.waitForTimeout(900); await shot('03-home');
  assert(await pg.isVisible('text=Mathematics'));
  await click('[data-a=openSub][data-v=maths]'); await pg.waitForTimeout(800); await shot('04-subject');
  await click('[data-a=unit][data-v=place]'); await pg.waitForTimeout(600); await shot('05-question');
  // answer every question: pick first option / type something, check, next
  for (let i = 0; i < 40; i++) {
    const done = await pg.$('.res-ring'); if (done) break;
    if (await pg.$('[data-a=pick]')) await click('[data-a=pick]');
    else if (await pg.$('[data-a=pickTf]')) await click('[data-a=pickTf]');
    else if (await pg.$('#tin')) { await pg.fill('#tin', '20000'); }
    else if (await pg.$('.fillq input')) { for (const el of await pg.$$('.fillq input')) await el.fill('20,000'); }
    else if (await pg.$('[data-a=oIn]')) { while (await pg.$('[data-a=oIn]')) await click('[data-a=oIn]'); }
    else if (await pg.$('[data-a=mL]')) { const n = (await pg.$$('[data-a=mL]')).length; for (let k = 0; k < n; k++) { await click(`[data-a=mL][data-v="${k}"]`); await click(`[data-a=mR]:not(.done)`); } }
    if (i === 0) await shot('06-selected');
    await click('[data-a=check]');
    if (await pg.$('[data-a=selfMark]')) await click('[data-a=selfMark]');
    if (i === 0) await shot('07-feedback');
    if (i === 1) await shot('07b-feedback');
    await click('[data-a=next]');
  }
  await pg.waitForTimeout(600); await shot('08-result');
  assert(await pg.$('.res-ring'), 'result screen');
  await pg.evaluate(() => window.D.back()); await pg.waitForTimeout(500);
  await click('[data-a=tab][data-v=mistakes]'); await shot('09-mistakes');
  await click('[data-a=tab][data-v=tests]'); await shot('10-tests-locked');
  await click('[data-a=tab][data-v=units]'); await click('[data-a=unit][data-v=frac]'); await pg.waitForTimeout(300); await shot('11-upsell');
  await click('[data-m=req]'); await pg.waitForTimeout(300);
  await pg.fill('#rn', 'Layla Ahmed'); await pg.fill('#rc', '+20 100 123 4567'); await pg.fill('#rco', 'Egypt'); await shot('12-request');
  await click('[data-a=sendReq]'); await pg.waitForTimeout(500); await shot('13-request-sent');
  // admin approves through the API
  const AK = process.env.ADMIN_KEY;
  const post = o => fetch('http://localhost:8791/api', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(o) }).then(r => r.json());
  const list = await post({ op: 'aRequests', adminKey: AK });
  const acc = await post({ op: 'aApprove', id: list.list[0].id, adminKey: AK });
  await click('[data-a=checkReq]'); await pg.waitForTimeout(400); await shot('14-approved');
  await click('[data-a=toLogin]'); await pg.fill('#lu', acc.username); await pg.fill('#lp', acc.password); await click('[data-a=doLogin]'); await pg.waitForTimeout(1200); await shot('15-home-signed-in');
  if (await pg.$('#p0')) { await pg.fill('#p0', acc.password); await pg.fill('#p1', 'mypass99'); await click('#psave'); await pg.waitForTimeout(500); }
  await click('[data-a=openSub][data-v=maths]'); await pg.waitForTimeout(700);
  await click('[data-a=tab][data-v=tests]'); await shot('16-tests-open');
  await click('[data-a=exam]'); await pg.waitForTimeout(500); await shot('17-exam');
  await pg.evaluate(() => window.D.back()); await pg.waitForTimeout(300); await shot('18-quit');
  await click('[data-m=leave]'); await pg.waitForTimeout(300);
  await pg.evaluate(() => window.D.back()); await pg.waitForTimeout(300);
  await click('[data-a=nav][data-v=progress]'); await pg.waitForTimeout(400); await shot('19-progress');
  await click('[data-a=nav][data-v=account]'); await pg.waitForTimeout(300); await shot('20-account');
  await click('[data-a=lang]'); await pg.waitForTimeout(300); await click('[data-a=nav][data-v=home]'); await pg.waitForTimeout(500); await shot('21-home-ar');
  await click('[data-a=openSub][data-v=maths]'); await pg.waitForTimeout(500); await click('[data-a=mix]'); await pg.waitForTimeout(500); await shot('22-question-ar');
  // offline screen
  await pg.evaluate(() => window.IGApp.go('offline')); await pg.waitForTimeout(400); await shot('23-offline');
  assert.deepStrictEqual(errs, [], 'console errors: ' + errs.join(' | '));
  await b.close(); srv.close();
  console.log('ui test passed');
})().catch(e => { console.error(e); process.exit(1); });
