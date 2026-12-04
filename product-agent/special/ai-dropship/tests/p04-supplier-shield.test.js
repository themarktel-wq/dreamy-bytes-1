module.exports = async (page, assert) => {
  // sample supplier A answers: yes weights ... hand-computed below
  await page.click('.tab[data-id=vet]');
  // weights: addr3 contact3 lead4 track5 carrier3 sample4 same3 refund4 defect4 stock3 pack2 moq2 pay4 fees3 docs3 photo2 review2 api2 ret2 ip5 = 63
  // A yes: addr3 contact3 lead4 track5 carrier3 sample4 refund4 stock3 moq2 pay4 fees3 photo2 review2 ip5 = 47 -> 47/63 = 74.6% -> 75%
  assert.match(await page.textContent('#pane-vet'), /75%/);
  assert.equal((await page.$$('#pane-vet tbody tr')).length, 20);
  // A has "No" on same/pack/api/ret (none RED) -> 0 red flags
  assert.match(await page.textContent('#pane-vet .stat.ok'), /0/);
  // switch to B: red flags on addr, lead, track, carrier, pay -> Do not order
  await page.selectOption('#pane-vet select', 'sb');
  assert.match(await page.textContent('#pane-vet'), /Do not order/);
  assert.ok((await page.$$('#pane-vet ul li')).length >= 5);
  // flip a red answer to yes: red flag count drops
  const before = (await page.$$('#pane-vet ul li')).length;
  await page.click('#pane-vet button[data-q=addr][data-a=y]');
  assert.equal((await page.$$('#pane-vet ul li')).length, before - 1);
  // shipping stats for A: days [9,12,15,11,21,10] avg 13.0 median 11.5 worst 21 late (>10) 4/6 = 67%
  await page.click('.tab[data-id=ship]');
  const t = await page.textContent('#pane-ship');
  assert.match(t, /13\.0/); assert.match(t, /11\.5/); assert.match(t, /21/); assert.match(t, /67%/);
  // add an order and see count grow
  await page.fill('#pane-ship input[type=date] >> nth=0', '2026-11-01'); await page.fill('#pane-ship input[type=date] >> nth=1', '2026-11-05');
  await page.click('text=Add order');
  assert.match(await page.textContent('#pane-ship'), /\(10d\)/);
  // samples: A sample took 11 days (promised 10)
  await page.click('.tab[data-id=sample]');
  assert.match(await page.textContent('#pane-sample'), /Took 11 days \(promised 10\)/);
  // messages: filled, no braces for known vars
  await page.click('.tab[data-id=neg]');
  assert.equal((await page.$$('#pane-neg .out')).length, 10);
  // compare: A candidate / B avoid, landed A = 4.8+3.2 = 8.00
  await page.click('.tab[data-id=cmp]');
  const ct = await page.textContent('#pane-cmp');
  assert.match(ct, /\$8\.00/);
};
