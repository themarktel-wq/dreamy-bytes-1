const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ acceptDownloads: true });
  const page = await ctx.newPage();
  await page.goto('file://' + path.resolve(__dirname, '../dist/pawpal-pet-store.html'));
  await page.waitForSelector('#grid .card');
  await page.click('#editFab');
  const [dl] = await Promise.all([page.waitForEvent('download'), page.click('#exp')]);
  const f = await dl.path(); const html = fs.readFileSync(f, 'utf8');
  console.log('len', html.length, 'has app', html.includes('id="app"'), 'scripts', (html.match(/<script/g) || []).length);
  const i = html.indexOf('<script id="cfg"'); console.log(html.slice(i, i + 120));
  const p2 = await ctx.newPage(); p2.on('pageerror', (e) => console.log('ERR', e.message)); p2.on('console', (m) => console.log('CON', m.text()));
  await p2.goto('file://' + f); await p2.waitForTimeout(800);
  console.log('cards', (await p2.$$('#grid .card')).length, 'app html', (await p2.$eval('#app', (e) => e.innerHTML.length)));
  await b.close();
})();
