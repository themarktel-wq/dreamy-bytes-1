const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const root = __dirname;
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  const errs = []; pg.on('pageerror', (e) => errs.push(e.message));
  await pg.goto('file://' + root + '/dist/_ads.html');
  for (const slug of fs.readdirSync(root + '/dist/ads')) {
    const d = root + '/dist/ads/' + slug;
    const ads = JSON.parse(fs.readFileSync(d + '/_ads.json', 'utf8'));
    for (const a of ads) {
      await pg.evaluate((x) => render(x), a);
      await pg.locator('#ad').screenshot({ path: `${d}/ad-${String(a.n).padStart(2, '0')}.png` });
    }
    console.log(slug, ads.length, 'rendered');
  }
  console.log('errors', errs);
  await b.close();
})();
