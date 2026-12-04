module.exports = async (page, assert) => {
  await page.click('.tab[data-id=hooks]');
  const hooks = await page.$$eval('#pane-hooks .card .row > span:first-child', (e) => e.map((x) => x.textContent));
  assert.equal(hooks.length, 48);
  assert.ok(hooks.every((t) => !/\{\w+\}/.test(t)), 'no unfilled braces');
  assert.ok(hooks.some((t) => t.includes('dog owners')), 'brief words are used');
  // star one and see it count
  await page.click('#pane-hooks .btn.s:has-text("Star") >> nth=0');
  assert.match(await page.textContent('#pane-hooks'), /1 starred/);
  // scripts: 3 formats, no braces
  await page.click('.tab[data-id=scripts]');
  assert.equal((await page.$$('#pane-scripts .card')).length, 3);
  assert.ok(!/\{\w+\}/.test(await page.textContent('#pane-scripts')));
  // copy tab: char counts
  await page.click('.tab[data-id=copy]');
  assert.ok((await page.$$('#pane-copy .chip')).length >= 4);
  // image prompts: 12 with negative prompt
  await page.click('.tab[data-id=images]');
  const imgs = await page.$$eval('#pane-images .out', (e) => e.map((x) => x.textContent));
  assert.equal(imgs.length, 12); assert.ok(imgs.every((t) => /Negative prompt/.test(t)));
  // matrix: sample has 3 angles -> 9 ads, budget math 9*25=225/day
  await page.click('.tab[data-id=matrix]');
  assert.equal((await page.$$('#pane-matrix tbody tr')).length, 9);
  assert.match(await page.textContent('#pane-matrix'), /\$225/);
  assert.match(await page.textContent('#pane-matrix'), /\$1,575/);
  assert.match(await page.textContent('#pane-matrix'), /\$31\.50 \/ \$21/);
  // claim guard: sample text triggers guarantee, cure, #1, urgency
  await page.click('.tab[data-id=guard]');
  assert.ok((await page.$$('#pane-guard .chip.bad')).length >= 4);
  await page.fill('#pane-guard textarea', 'Simple foldable bottle with a 30-day refund.');
  assert.match(await page.textContent('#pane-guard'), /No known risky phrases/);
};
