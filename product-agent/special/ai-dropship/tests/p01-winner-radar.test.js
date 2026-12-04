module.exports = async (page, assert) => {
  // sample loaded on first open: 6 rows, ranked
  await page.click('.tab[data-id=cand]');
  assert.equal((await page.$$('#pane-cand tbody tr')).length, 6);
  const scores = await page.$$eval('#pane-cand tbody tr td:nth-child(2) b', (e) => e.map((x) => +x.textContent));
  assert.deepEqual(scores, [...scores].sort((a, b) => b - a), 'sorted by score');
  assert.ok(scores.every((s) => s > 0 && s <= 100));
  // add a product, loses-money flag
  await page.click('text=+ Add product');
  await page.click('.tab[data-id=radar]');
  const inputs = await page.$$('#pane-radar .card input[type=number]');
  await inputs[0].fill('10'); await inputs[1].fill('9'); await inputs[2].fill('5');
  assert.match(await page.textContent('#pane-radar'), /Loses money on every sale/);
  // hand-checked maths: price 29.9 cost 5.9 ship 3.0 -> fees 29.9*0.029+0.3=1.1671 -> contrib 19.8329 -> BE ROAS 1.5075
  await page.click('.tab[data-id=cand]');
  await page.click('tr:has-text("Posture reminder clip") >> text=Open');
  assert.match(await page.textContent('#pane-radar'), /1\.51x/);
  assert.match(await page.textContent('#pane-radar'), /\$19\.83/);
  // compare
  await page.click('.tab[data-id=compare]');
  const pills = await page.$$('#pane-compare .pill'); await pills[0].click(); await (await page.$$('#pane-compare .pill'))[1].click();
  assert.ok(await page.$('#pane-compare svg.ch'));
  // prompts: 12 and filled
  await page.click('.tab[data-id=prompts]');
  assert.equal((await page.$$('#pane-prompts .out')).length, 12);
  // export/import roundtrip
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('text=Export')]);
  const p = await dl.path(); const data = JSON.parse(require('fs').readFileSync(p, 'utf8'));
  assert.equal(data.__app, 'winner-radar'); assert.ok(data.products.length >= 7);
  // persistence
  await page.reload(); await page.waitForSelector('.tab'); await page.click('.tab[data-id=cand]');
  assert.ok((await page.$$('#pane-cand tbody tr')).length >= 7, 'persisted after reload');
  // currency switch
  await page.selectOption('.top select', 'Rs'); await page.click('.tab[data-id=short]');
  assert.match(await page.textContent('#pane-short'), /Rs/);
};
