// node tests/store.test.js  (needs Playwright)
const { chromium } = require('playwright');
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const root = path.resolve(__dirname, '..');
(async () => {
  const b = await chromium.launch();
  let failed = 0;
  for (const slug of ['pawpal-pet-store', 'nestwise-home-store', 'deskcraft-wfh-store']) {
    for (const [label, vp] of [['desktop', { width: 1280, height: 900 }], ['phone', { width: 390, height: 800 }]]) {
      const ctx = await b.newContext({ viewport: vp, acceptDownloads: true });
      const page = await ctx.newPage();
      const errs = [];
      page.on('pageerror', (e) => errs.push(e.message));
      page.on('console', (m) => { if (m.type() === 'error') errs.push(m.text()); });
      page.on('request', (r) => { if (!/^(file|data|blob):/.test(r.url())) errs.push('network: ' + r.url()); });
      try {
        await page.goto('file://' + path.join(root, 'dist', slug + '.html'));
        await page.waitForSelector('#grid .card');
        assert.equal((await page.$$('#grid .card')).length, 8);
        assert.equal((await page.$$('h1')).length, 1);
        assert.ok((await page.$$eval('#grid svg, #grid img', (e) => e.length)) >= 8);
        const ov = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
        assert.ok(ov <= 1, 'overflow ' + ov);
        // filter
        const chips = await page.$$('#filters .chip'); assert.ok(chips.length >= 3);
        await chips[1].click(); const n1 = (await page.$$('#grid .card')).length; assert.ok(n1 > 0 && n1 < 8);
        await chips[0].click(); assert.equal((await page.$$('#grid .card')).length, 8);
        // add 2 items, drawer maths + free shipping
        const prices = await page.$$eval('#grid .price b', (e) => e.map((x) => parseFloat(x.textContent.replace(/[^0-9.]/g, ''))));
        await page.click('#grid [data-add]:nth-of-type(1) >> nth=0');
        await page.waitForSelector('#drawer.on');
        let t = await page.textContent('#dfoot');
        assert.ok(t.includes('Subtotal') && t.includes('$' + String(prices[0]).replace(/\.0$/, '')), 'subtotal ' + t);
        await page.click('#dbg', { force: true }); await page.waitForSelector('#drawer:not(.on)');
        await page.click('#grid .card >> nth=1 >> [data-add]'); await page.waitForSelector('#drawer.on');
        await page.click('[data-q][data-d="1"] >> nth=0');
        const sub = prices[0] * 2 + prices[1];
        t = await page.textContent('#dfoot'); assert.ok(t.replace(/,/g, '').includes(String(Number(sub.toFixed(2)))), 'subtotal after qty: ' + t + ' expected ' + sub);
        assert.equal(await page.textContent('#cn'), '3');
        // persists after reload
        await page.reload(); await page.waitForSelector('#grid .card'); assert.equal(await page.textContent('#cn'), '3');
        // product modal
        await page.click('#grid [data-view] >> nth=2'); await page.waitForSelector('#modal.on');
        assert.ok((await page.textContent('#modal')).includes('Add to cart')); await page.keyboard.press('Escape');
        // demo checkout
        await page.click('#openCart'); await page.click('#co'); await page.waitForSelector('#cof');
        await page.fill('#cof input >> nth=0', 'A B'); await page.fill('#cof input >> nth=1', 'a@b.co'); await page.fill('#cof textarea', '1 Road');
        await page.click('#cof button'); await page.waitForSelector('text=This was a demo order');
        assert.equal(await page.textContent('#cn'), '0');
        // policies and faq
        await page.keyboard.press('Escape'); await page.click('[data-pol=returns]'); assert.ok((await page.textContent('#modal')).includes('30 days')); await page.keyboard.press('Escape');
        assert.ok((await page.$$('details')).length >= 5);
        // editor: rename brand, change a price, export, open export
        if (label === 'desktop') {
          await page.click('#editFab'); await page.waitForSelector('#ed.on');
          await page.fill('#ed [data-g=brand]', 'ZedMart'); await page.waitForTimeout(700);
          await page.fill('#ed [data-p="0.price"]', '12.5'); await page.waitForTimeout(700);
          assert.ok((await page.textContent('.logo')).includes('ZedMart'));
          const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#exp')]);
          const f = path.join(require('os').tmpdir(), 'export-' + slug + '.html'); await dl.saveAs(f); const html = fs.readFileSync(f, 'utf8');
          assert.ok(html.includes('ZedMart') && !html.includes('edit-fab"') && html.includes('"editor":false'));
          const p2 = await ctx.newPage(); const e2 = []; p2.on('pageerror', (e) => e2.push(e.message));
          await p2.goto('file://' + f); await p2.waitForSelector('#grid .card');
          assert.ok((await p2.textContent('.logo')).includes('ZedMart')); assert.equal((await p2.$$('#editFab')).length, 0);
          assert.ok((await p2.textContent('#grid .price b >> nth=0')).includes('12.5'));
          assert.deepEqual(e2, []);
        }
        assert.deepEqual(errs, []);
        console.log('PASS', slug, label);
      } catch (e) { failed++; console.log('FAIL', slug, label, e.message.split('\n')[0], (e.stack.split('\n').find((l) => l.includes('store.test.js')) || '').trim()); }
      await ctx.close();
    }
  }
  await b.close(); process.exit(failed ? 1 : 0);
})();
