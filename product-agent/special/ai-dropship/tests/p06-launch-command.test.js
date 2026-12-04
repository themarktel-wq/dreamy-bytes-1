module.exports = async (page, assert) => {
  await page.click('.tab[data-id=verdict]');
  const got = await page.$$eval('#pane-verdict .card', (cs) => Object.fromEntries(cs.map((c) => [c.querySelector('h3').textContent, c.querySelector('[data-verdict]').dataset.verdict])));
  // Hand-checked against the rules (BE 20, target 18, kill 1.5x=30, hook>=20%, hold>=20%, atc>=5%, scaleMin 5):
  assert.equal(got['UGC pain'], 'SCALE');          // 7 buys, spend 120 -> CPA 17.14 <= 18
  assert.equal(got['Static offer'], 'KILL');       // spend 35 >= 30, no buy
  assert.equal(got['Demo weak hook'], 'FIX HOOK'); // hook 12%, spend 15 >= 10
  assert.equal(got['Carousel'], 'FIX BODY');       // hook 30%, hold 400/2400 = 16.7%
  assert.equal(got['Landing issue'], 'FIX LANDING PAGE'); // clicks 400, atc 6 = 1.5%
  assert.equal(got['New test'], 'WAIT');           // spend 6 < 10
  assert.match(await page.textContent('#pane-verdict .stat.ok'), /1/);
  // changing the break-even CPA changes verdicts: BE 60 -> Static offer is no longer killed (35 < 90)
  await page.click('.tab[data-id=setup]');
  const ins = await page.$$('#pane-setup input[type=number]'); await ins[0].fill('60'); await ins[1].fill('50');
  await page.click('.tab[data-id=verdict]');
  const got2 = await page.$$eval('#pane-verdict .card', (cs) => Object.fromEntries(cs.map((c) => [c.querySelector('h3').textContent, c.querySelector('[data-verdict]').dataset.verdict])));
  assert.notEqual(got2['Static offer'], 'KILL');
  // add a row: new ad with zero spend remains WAIT
  await page.click('.tab[data-id=log]');
  await page.fill('#pane-log input[type=text] >> nth=0', 'Brand new ad'); await page.click('text=Add row');
  await page.click('.tab[data-id=verdict]');
  assert.match(await page.textContent('#pane-verdict'), /Brand new ad/);
  // charts render, scale planner 14 bars, plan checklist
  await page.click('.tab[data-id=charts]'); assert.equal((await page.$$('#pane-charts svg.ch')).length, 2);
  await page.click('.tab[data-id=scale]'); assert.equal((await page.$$('#pane-scale svg.ch rect')).length, 14);
  await page.click('.tab[data-id=plan]'); await page.click('#pane-plan input[type=checkbox] >> nth=0');
  assert.match(await page.textContent('#pane-plan'), /1 of 12 done/);
};
