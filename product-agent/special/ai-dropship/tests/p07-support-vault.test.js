module.exports = async (page, assert) => {
  await page.click('.tab[data-id=mac]');
  const n = (await page.$$('#pane-mac .macro')).length;
  assert.ok(n >= 48, 'macro count ' + n);
  // variables filled from the sample: name Sam, store Sample Store, tone Neutral greeting
  let t = await page.textContent('#pane-mac .macro >> nth=0');
  assert.match(t, /Hello Sam,/); assert.match(t, /Sample Store support/);
  // no unfilled braces for known vars
  const all = await page.$$eval('#pane-mac .macro', (e) => e.map((x) => x.textContent));
  assert.ok(all.every((x) => !/\{[a-z]+\}/.test(x)), 'braces');
  // tone switch changes greeting
  await page.click('#pane-mac .pill:has-text("Formal")');
  assert.match(await page.textContent('#pane-mac .macro >> nth=0'), /Dear Sam,/);
  // search narrows
  await page.fill('#pane-mac input[type=search]', 'double charge');
  assert.equal((await page.$$('#pane-mac .macro')).length, 1);
  // dispute kit: letter contains the sample tracking + checked evidence
  await page.click('.tab[data-id=disp]');
  assert.match(await page.textContent('#pane-disp .out'), /track\.example\/ABC123/);
  await page.click('#pane-disp input[type=checkbox] >> nth=0');
  assert.match(await page.textContent('#pane-disp .out'), /Tracking page showing delivered/);
  await page.selectOption('#pane-disp select', 'Duplicate charge');
  assert.ok((await page.$$('#pane-disp input[type=checkbox]')).length === 4);
  // policies: 4 drafts, filled
  await page.click('.tab[data-id=pol]');
  assert.equal((await page.$$('#pane-pol .out')).length, 4);
  assert.match(await page.textContent('#pane-pol'), /within 2 business days|prepared within 2 business days/);
  // delay notice uses inputs
  await page.click('.tab[data-id=delay]');
  assert.match(await page.textContent('#pane-delay .out'), /Friday 12 December/);
  // risk screen: tick items with weights 3+3+3+2 = 11 -> hold
  await page.click('.tab[data-id=risk]');
  for (const i of [3, 4, 9, 11]) await page.locator('#pane-risk input[type=checkbox]').nth(i).check();
  assert.match(await page.textContent('#pane-risk'), /11/); assert.match(await page.textContent('#pane-risk'), /Hold and verify/);
  // dispute rate: 11 / 1850 = 0.59% -> Watch ; change to 20 / 1850 = 1.08% -> High
  await page.click('.tab[data-id=log]');
  assert.match(await page.textContent('#pane-log'), /0\.59%/);
  const nums = await page.$$('#pane-log input[type=number]'); await nums[1].fill('20');
  assert.match(await page.textContent('#pane-log'), /1\.08%/); assert.match(await page.textContent('#pane-log'), /High/);
  assert.equal((await page.$$('#pane-log tbody tr')).length, 2);
};
