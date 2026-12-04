module.exports = async (page, assert) => {
  await page.click('.tab[data-id=spin]');
  // deterministic RNG: always the first item of every list
  await page.evaluate(() => { window.__rnd = () => 0; });
  await page.click('#spinBtn'); await page.waitForTimeout(1500);
  assert.equal(await page.textContent('#reel-prob'), 'wakes up tired and groggy');
  assert.equal(await page.textContent('#reel-aud'), 'remote workers');
  assert.match(await page.textContent('#pane-spin'), /Organiser for remote workers who wakes up tired and groggy\./);
  // lock the audience, change RNG to last item, spin: audience stays
  await page.click('[data-lock=aud]');
  await page.evaluate(() => { window.__rnd = () => 0.999; });
  await page.click('#spinBtn'); await page.waitForTimeout(1500);
  assert.equal(await page.textContent('#reel-aud'), 'remote workers');
  assert.notEqual(await page.textContent('#reel-prob'), 'wakes up tired and groggy');
  // save and see it on the board (sample has 2)
  await page.click('#saveIdea');
  await page.click('.tab[data-id=board]');
  assert.equal((await page.$$('#pane-board .card')).length, 3);
  // vote ordering: +1 on the new one twice makes it first
  const firstBefore = await page.textContent('#pane-board .card >> nth=0 >> b');
  for (let i = 0; i < 4; i++) await page.locator('#pane-board .card').nth(2).locator('[data-vote=up]').click();
  assert.notEqual(await page.textContent('#pane-board .card >> nth=0 >> b'), firstBefore);
  // lab: 7 SCAMPER + 5 kill questions
  await page.click('.tab[data-id=lab]');
  assert.equal((await page.$$('#pane-lab .card')).length, 8); assert.equal((await page.$$('#pane-lab ol li')).length, 5);
  // season: 12 rows, month switch changes the first card
  await page.click('.tab[data-id=season]');
  assert.equal((await page.$$('#pane-season tbody tr')).length, 12);
  await page.click('#pane-season [data-m="10"]'); assert.match(await page.textContent('#pane-season .card.hi'), /Black Friday/);
  // scorecard: sample s2 = 4+3+5+4+5 = 21, s1 = 3+4+4+3+4 = 18
  await page.click('.tab[data-id=score]');
  const chips = await page.$$eval('#pane-score .chip', (e) => e.map((x) => x.textContent));
  assert.ok(chips.includes('21 / 25') && chips.includes('18 / 25'), JSON.stringify(chips));
  assert.equal(chips[0], '21 / 25');
};
