// node tests/shot.js name tabId [tabId...]  -> prev/<name>-<tab>.png (desktop 1280)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const root = path.resolve(__dirname, '..');
(async () => {
  const [name, ...tabs] = process.argv.slice(2);
  fs.mkdirSync(root + '/prev', { recursive: true });
  const b = await chromium.launch();
  const page = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
  await page.goto('file://' + root + '/dist/' + name + '.html');
  await page.waitForSelector('.tab');
  for (const t of tabs) {
    await page.click(`.tab[data-id="${t}"]`);
    await page.waitForTimeout(400);
    await page.screenshot({ path: `${root}/prev/${name}-${t}.png`, fullPage: false });
  }
  await b.close();
})();
