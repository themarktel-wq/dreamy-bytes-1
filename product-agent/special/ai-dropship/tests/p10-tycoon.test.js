const play = async (page, budget) => {
  await page.click('.tab[data-id=set]'); await page.click('text=Start new game with this seed');
  await page.click('.tab[data-id=play]');
  for (let d = 0; d < 30; d++) {
    await page.$eval('#pane-play input[type=range] >> nth=0', () => {}).catch(() => {});
    await page.locator('#pane-play input[type=range]').first().fill(String(budget));
    await page.click('#next');
  }
  return page.textContent('#pane-play');
};
module.exports = async (page, assert) => {
  await page.click('.tab[data-id=play]');
  assert.match(await page.textContent('#pane-play'), /Day 1 of 30/);
  assert.match(await page.textContent('#pane-play'), /Cash\s*\$1,000/);
  // one day changes state
  await page.locator('#pane-play input[type=range]').first().fill('50');
  await page.click('#next');
  assert.match(await page.textContent('#pane-play'), /Day 2 of 30/);
  assert.ok((await page.$$('#dlog p')).length === 1);
  assert.match(await page.textContent('#dlog'), /Day 1: spent \$50/);
  // switching product resets creative and price; unit economics visible
  await page.selectOption('#pane-play select >> nth=0', 'p1');
  assert.match(await page.textContent('#pane-play'), /LED sunrise alarm lamp/);
  // full run at 40/day, twice: identical world gives identical result (determinism)
  const a = await play(page, 40);
  assert.match(a, /Game over/); assert.match(a, /Final cash/);
  const grade1 = await page.textContent('#grade'); const cash1 = a.match(/Final cash (\$[\d,.-]+)/)[1];
  const b = await play(page, 40);
  assert.equal(b.match(/Final cash (\$[\d,.-]+)/)[1], cash1, 'same seed, same choices, same result');
  assert.equal(await page.textContent('#grade'), grade1);
  // zero budget all game: no orders, final cash = start $1,000
  const z = await play(page, 0);
  assert.match(z, /Final cash \$1,000/);
  // a different seed changes the world for the same choices
  await page.click('.tab[data-id=set]'); await page.fill('#pane-set input[type=number]', '777'); await page.click('text=Start new game with this seed');
  await page.click('.tab[data-id=play]');
  for (let d = 0; d < 30; d++) { await page.locator('#pane-play input[type=range]').first().fill('40'); await page.click('#next'); }
  const c2 = (await page.textContent('#pane-play')).match(/Final cash (\$[\d,.-]+)/)[1];
  assert.notEqual(c2, cash1, 'different seed differs');
  // save score
  await page.click('#again'); await page.click('.tab[data-id=scores]');
  assert.equal((await page.$$('#pane-scores tbody tr')).length, 1);
  await page.click('.tab[data-id=book]'); assert.equal((await page.$$('#pane-book .card')).length, 10);
};
