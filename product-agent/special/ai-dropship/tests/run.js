// Usage: node tests/run.js p01-winner-radar [more names]. Needs Playwright.
const { chromium } = require('playwright');
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
(async () => {
  const names = process.argv.slice(2);
  const b = await chromium.launch();
  let failed = 0;
  for (const name of names) {
    const file = path.join(root, 'dist', name + '.html');
    const custom = path.join(__dirname, name + '.test.js');
    for (const [label, vp] of [['desktop', { width: 1280, height: 860 }], ['phone', { width: 390, height: 800 }]]) {
      const ctx = await b.newContext({ viewport: vp });
      const page = await ctx.newPage();
      const errs = [];
      page.on('pageerror', (e) => errs.push('pageerror: ' + e.message));
      page.on('console', (m) => { if (m.type() === 'error') errs.push('console: ' + m.text()); });
      page.on('request', (r) => { if (!r.url().startsWith('file:') && !r.url().startsWith('data:') && !r.url().startsWith('blob:')) errs.push('network request: ' + r.url()); });
      try {
        await page.goto('file://' + file);
        await page.waitForSelector('.tab');
        const tabs = await page.$$eval('.tab', (t) => t.map((x) => x.dataset.id));
        for (const id of tabs) {
          await page.click(`.tab[data-id="${id}"]`);
          const len = await page.$eval('#pane-' + id, (e) => e.innerText.length);
          assert.ok(len > 40, `tab ${id} is empty`);
        }
        const ov = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
        assert.ok(ov <= 1, 'horizontal overflow ' + ov + 'px on ' + label);
        if (label === 'desktop' && fs.existsSync(custom)) await require(custom)(page, assert, { file, ctx });
        assert.deepEqual(errs, []);
        console.log('PASS', name, label, tabs.length + ' tabs');
      } catch (e) { failed++; console.log('FAIL', name, label, e.message.split('\n')[0], errs.slice(0, 3)); }
      await ctx.close();
    }
  }
  await b.close();
  process.exit(failed ? 1 : 0);
})();
