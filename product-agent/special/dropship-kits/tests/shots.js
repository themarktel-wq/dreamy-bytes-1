const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const root = path.resolve(__dirname, '..');
(async () => {
  fs.mkdirSync(root + '/prev', { recursive: true });
  const b = await chromium.launch();
  for (const slug of process.argv.slice(2)) {
    for (const [tag, w, h, clip] of [['d', 1280, 900, 2300], ['m', 390, 844, 1700]]) {
      const page = await (await b.newContext({ viewport: { width: w, height: h } })).newPage();
      await page.goto('file://' + root + '/dist/' + slug + '.html');
      await page.waitForSelector('#grid .card');
      await page.waitForTimeout(500);
      await page.screenshot({ path: `${root}/prev/${slug}-${tag}.png`, fullPage: true, clip: { x: 0, y: 0, width: w, height: clip } });
      if (tag === 'd') {
        await page.click('#grid [data-view] >> nth=0'); await page.waitForTimeout(300);
        await page.screenshot({ path: `${root}/prev/${slug}-product.png` });
      }
    }
  }
  await b.close();
})();
