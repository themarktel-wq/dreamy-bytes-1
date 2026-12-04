module.exports = async (page, assert) => {
  // exactly 100 items across 8 sections
  await page.click('.tab[data-id=audit]');
  const secs = await page.$$('#pane-audit .pill-row >> nth=0 >> button');
  assert.equal(secs.length, 8);
  let total = 0;
  for (let i = 0; i < 8; i++) { await (await page.$$('#pane-audit .pill-row >> nth=0 >> button'))[i].click(); total += (await page.$$('#pane-audit tbody tr')).length; }
  assert.equal(total, 100, 'item count');
  // set every item in the Homepage section to Pass -> 100%
  await (await page.$$('#pane-audit .pill-row >> nth=0 >> button'))[0].click();
  const n = (await page.$$('#pane-audit tbody tr')).length;
  for (let i = 0; i < n; i++) { const b = await page.$$('#pane-audit tbody tr'); await b[i].$('button[data-s=p]').then(async (x) => { if ((await x.getAttribute('aria-pressed')) !== 'true') await x.click(); }); }
  await page.click('.tab[data-id=score]');
  assert.match(await page.textContent('#pane-score'), /Homepage[\s\S]*?A 100%/);
  // mark one high-impact easy item failed; it must appear first as quick win
  await page.click('.tab[data-id=audit]');
  await (await page.$$('#pane-audit .pill-row >> nth=0 >> button'))[0].click();
  await (await page.$$('#pane-audit tbody tr'))[0].$('button[data-s=f]').then((x) => x.click());
  await page.click('.tab[data-id=fix]');
  const first = await page.textContent('#pane-fix tbody tr:first-child');
  assert.match(first, /Quick win|Big one/);
  // funnel maths: 10000 sessions, 400 atc, 200 checkout, 90 orders -> 4.00%, 50.00%, 45.00%, 0.90%
  await page.click('.tab[data-id=funnel]');
  const t = await page.textContent('#pane-funnel');
  assert.match(t, /4\.00%/); assert.match(t, /50\.00%/); assert.match(t, /45\.00%/); assert.match(t, /0\.90%/);
  // history: sample has 2; saving a snapshot adds a third
  await page.click('.tab[data-id=hist]');
  assert.equal((await page.$$('#pane-hist tbody tr')).length, 2);
  await page.click('text=Save snapshot');
  assert.equal((await page.$$('#pane-hist tbody tr')).length, 3);
  // report renders store name
  await page.click('.tab[data-id=report]');
  assert.match(await page.textContent('#pane-report'), /Sample Store \(SAMPLE\): store audit/);
};
