module.exports = async (page, assert) => {
  // hand-computed: contrib = 39.9*.935 - 13.1 - (39.9*.029+.3) - .06*3 - .005*15 = 22.4944 ; BE ROAS = 39.9/22.4944 = 1.7737
  await page.click('.tab[data-id=unit]');
  let t = await page.textContent('#pane-unit');
  assert.match(t, /\$22\.49/); assert.match(t, /1\.77x/);
  // raise product cost to lose money
  const ins = await page.$$('#pane-unit input[type=number]');
  await ins[1].fill('40');
  assert.match(await page.textContent('#pane-unit'), /lose money on every order/);
  await ins[1].fill('8.5');
  // funnel: CPC = 12/1000/0.014 = 0.857 ; CPA = 0.857/0.016 = 53.57 -> loses money (profit/order after ads negative)
  await page.click('.tab[data-id=funnel]');
  t = await page.textContent('#pane-funnel');
  assert.match(t, /\$53\.57/);
  assert.ok((await page.$$('#pane-funnel tbody tr')).length === 7);
  // simulator: 30 rows, budget never grows when losing money
  await page.click('.tab[data-id=scale]');
  assert.equal((await page.$$('#pane-scale tbody tr')).length, 30);
  const budgets = await page.$$eval('#pane-scale tbody tr td:nth-child(2)', (e) => e.map((x) => x.textContent));
  assert.ok(budgets.every((b) => b === budgets[0]), 'no scaling while unprofitable');
  // make it profitable: CVR 6% -> budget should grow
  const si = await page.$$('#pane-scale input[type=number]');
  const labels = await page.$$eval('#pane-scale label.f > span', (e) => e.map((x) => x.textContent));
  await si[labels.indexOf('Conversion rate (click to order) %') === -1 ? 2 : labels.indexOf('Conversion rate (click to order) %')].fill('6');
  const b2 = await page.$$eval('#pane-scale tbody tr td:nth-child(2)', (e) => e.map((x) => +x.textContent.replace(/[^0-9.]/g, '')));
  assert.ok(b2[29] > b2[0], 'budget scales when profitable');
  // stress: 9 rows, combined shock is worse than base
  await page.click('.tab[data-id=stress]');
  const prof = await page.$$eval('#pane-stress tbody tr td:nth-child(3)', (e) => e.map((x) => +x.textContent.replace(/[^0-9.-]/g, '').replace(/^-?\$?/, (m) => (x.textContent.trim().startsWith('-') ? '-' : ''))));
  assert.equal(prof.length, 9); assert.ok(prof[8] < prof[0], 'combined shock hurts');
  // price ladder lowest price for 2x: solve and check
  await page.click('.tab[data-id=price]');
  assert.match(await page.textContent('#pane-price'), /ROAS 2x/);
  // scenarios save/load
  await page.click('.tab[data-id=scen]'); await page.fill('#pane-scen input', 'Test A'); await page.click('text=Save current as scenario');
  assert.match(await page.textContent('#pane-scen'), /Test A/);
};
