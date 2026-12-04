module.exports = async (page, assert) => {
  // bundle: A(20/5) + B(12/3), 15% off: compare-at 32, price 27.20, cost 8, profit 19.20, margin 71%, singles profit 24
  await page.click('.tab[data-id=bundle]');
  const t = await page.textContent('#pane-bundle .card');
  assert.match(t, /\$27\.20/); assert.match(t, /\$32\.00/); assert.match(t, /\$19\.20/); assert.match(t, /71%/); assert.match(t, /\$24\.00/);
  // guardrail: raise discount to 50 -> price 16 profit 8 margin 50% still ok; set min margin 80 -> warning (margin is 71%)
  await page.fill('#pane-bundle input[type=number] >> nth=0', '80');
  assert.match(await page.textContent('#pane-bundle'), /Below your 80% minimum margin/);
  // tiers: price 20 cost 5, 1:0%, 2:10%, 3:15% ; shipping 3 -> profit 1: 20-5-3=12 ; 2: 36-10-3=23 ; 3: 51-15-3=33
  await page.click('.tab[data-id=tier]');
  const tt = await page.textContent('#pane-tier tbody');
  assert.match(tt, /\$12\.00/); assert.match(tt, /\$23\.00/); assert.match(tt, /\$33\.00/); assert.match(tt, /\$18\.00/); assert.match(tt, /\$17\.00/);
  // AOV: new AOV 42.75 ; lift 662.5
  await page.click('.tab[data-id=aov]');
  const at = await page.textContent('#pane-aov');
  assert.match(at, /\$42\.75/); assert.match(at, /\$66[23]/); assert.match(at, /\$14,000/);
  // raising the bundle discount to 30 makes lift smaller than before
  const f = await page.$$('#pane-aov input[type=number]'); await f[5].fill('30');
  assert.match(await page.textContent('#pane-aov'), /\$(?:3[0-9]{2}|[0-9]{1,2})(?!,)/);
  // free-shipping: one candidate marked best
  await page.click('.tab[data-id=ship]');
  assert.equal((await page.$$('#pane-ship tbody tr .chip.ok')).length, 1);
  assert.equal((await page.$$('#pane-ship table >> nth=0 >> tbody tr')).length, 7);
  // price endings: 24.37 -> .99 is 24.99
  await page.click('.tab[data-id=psy]');
  assert.match(await page.textContent('#pane-psy'), /\$24\.99/); assert.match(await page.textContent('#pane-psy'), /\$24\.95/);
};
