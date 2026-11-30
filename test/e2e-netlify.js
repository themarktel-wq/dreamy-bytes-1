/* Browser test of the LIVE build (dist/ + Netlify function on an in-memory store) with injected outages.
   Proves the app never turns into a demo. Run: node tools/netlify-build.js && node test/e2e-netlify.js */
'use strict';
const http = require('node:http'), fs = require('node:fs'), path = require('node:path');
const assert = require('node:assert/strict');
const { fakeStore } = require('./fake-blobs.js');
const { chromium } = require('playwright');
const DIST = path.join(__dirname, '..', 'dist');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.webmanifest': 'application/manifest+json' };
(async () => {
  const fn = await import('../netlify/functions/api.mjs');
  fn._setStores({ data: fakeStore(), uploads: fakeStore() });
  let fail = 0, failKind = '502';
  const srv = http.createServer(async (req, res) => {
    const u = new URL(req.url, 'http://x');
    if (u.pathname.startsWith('/api/') || u.pathname.startsWith('/uploads/')) {
      if (fail > 0 && u.pathname === '/api/info') { fail--; if (failKind === '502') { res.writeHead(502, { 'content-type': 'text/html' }); return res.end('<html>Bad gateway</html>'); } return req.destroy(); }
      const chunks = []; for await (const c of req) chunks.push(c);
      const r = await fn.default(new Request('http://localhost:' + srv.address().port + req.url, { method: req.method, headers: req.headers, body: ['GET', 'HEAD'].includes(req.method) ? undefined : Buffer.concat(chunks) }), {});
      const h = {}; r.headers.forEach((v, k) => (h[k] = v));
      res.writeHead(r.status, h); return res.end(Buffer.from(await r.arrayBuffer()));
    }
    let f = path.join(DIST, u.pathname === '/' ? 'index.html' : u.pathname);
    if (!f.startsWith(DIST) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) f = path.join(DIST, 'index.html');
    res.writeHead(200, { 'content-type': TYPES[path.extname(f)] || 'application/octet-stream' }); res.end(fs.readFileSync(f));
  }).listen(0);
  const base = 'http://localhost:' + srv.address().port + '/';
  const b = await chromium.launch(), ctx = await b.newContext({ viewport: { width: 1280, height: 900 } }), pg = await ctx.newPage();
  const errs = []; pg.on('pageerror', (e) => errs.push(e.message));
  let n = 0; const ok = (m) => console.log('  ✓', m, ++n);
  const demoGone = async () => { assert.equal(await pg.locator('.demo-bar,.demo-pick').count(), 0); assert.equal(await pg.evaluate(() => Object.keys(localStorage).some((k) => /demo/i.test(k))), false); };
  // old demo state left in the browser must be wiped
  await pg.addInitScript(() => { if (!sessionStorage.seeded) { localStorage.setItem('lm_wholesale_demo_v4', '{"old":1}'); sessionStorage.seeded = 1; } });
  await pg.goto(base + '#/login'); await pg.waitForSelector('#view input');
  await demoGone(); ok('first open: real login, no demo, old demo data wiped');
  // outage on open -> retries and recovers by itself (2 failures < 4 tries)
  fail = 2; await pg.reload(); await pg.waitForSelector('#view input', { timeout: 15000 }); await demoGone(); ok('2 failed /api/info calls are retried silently, no demo');
  // long outage -> explicit "Could not connect", never demo
  fail = 12; failKind = 'drop'; await pg.reload(); await pg.waitForSelector('text=Could not connect', { timeout: 20000 }); await demoGone(); ok('long outage shows "Could not connect", not demo');
  fail = 0; await pg.click('text=Try again'); await pg.waitForSelector('#view input', { timeout: 15000 }); ok('Try again recovers');
  // owner login with built-in defaults
  await pg.fill('input[name=phone], #phone', '03036603409'); await pg.fill('input[type=password]', 'lahoremobile9989'); await pg.click('#view form button[type=submit], #view form button');
  await pg.waitForURL(/#\/admin/, { timeout: 15000 }); ok('owner logged in');
  // categories + models
  const info = await pg.evaluate(() => API.info);
  assert.ok(info.categories.some((c) => c.id === 'parts' && c.name === 'Mobile Parts' && c.img)); ok('Mobile Parts category exists with picture');
  assert.ok(await pg.evaluate(() => ALL_PHONE_MODELS.length) > 400); ok('model catalogue loaded: ' + await pg.evaluate(() => ALL_PHONE_MODELS.length) + ' models');
  // add 3 products (with photo for first two) and reload between: must stay on the real server
  const jpg = 'data:image/jpeg;base64,/9j/4AAQSkZJRgABAQEASABIAAD/2wBDAP//////////////////////////////////////////////////////////////////////////////////////wgALCAABAAEBAREA/8QAFBABAAAAAAAAAAAAAAAAAAAAAP/aAAgBAQABPxA=';
  for (let i = 1; i <= 3; i++) {
    const up = i < 3 ? (await pg.evaluate(async (d) => (await API.post('/api/admin/upload', { dataUrl: d })).url, jpg)) : '';
    await pg.goto(base + '#/admin/product/new'); await pg.waitForSelector('#pfName');
    await pg.fill('#pfName', 'Test LCD ' + i); await pg.selectOption('#pfCat', 'parts'); await pg.fill('#pfPrice', '' + (1000 + i)); await pg.fill('#pfStock', '10');
    await pg.selectOption('#pfMBrand', 'Samsung'); await pg.fill('#pfMPick', 'Galaxy A15'); await pg.click('#pfMAdd');
    await pg.selectOption('#pfMBrand', 'iPhone'); await pg.fill('#pfMPick', 'iPhone 13'); await pg.press('#pfMPick', 'Enter');
    assert.equal(await pg.inputValue('#pfModels'), 'Galaxy A15, iPhone 13');
    if (up) await pg.evaluate((u) => { document.querySelector('#pForm').img.value = u; }, up);
    await pg.click('text=Save product'); await pg.waitForURL(/#\/admin\/product\/p[0-9a-f]+/, { timeout: 15000 });
    await pg.reload(); await pg.waitForSelector('#pfName'); await demoGone();
    assert.equal(await pg.evaluate(() => API.mode), 'server');
  }
  ok('3 products added (2 with photos), each followed by a reload: still live, still signed in');
  const list = await pg.evaluate(async () => (await API.get('/api/admin/products')).filter((p) => /Test LCD/.test(p.name)).length); assert.equal(list, 3); ok('all 3 products persisted on the server');
  // shop view: category, phone-brand filter
  await pg.goto(base + '#/catalog?cat=parts'); await pg.waitForSelector('#cfGrid .card, #cfGrid [class*=card]', { timeout: 10000 }).catch(() => {});
  await pg.selectOption('#cfPhone', 'Samsung'); assert.match(await pg.textContent('#cfCount'), /^3 product/); ok('catalogue: Mobile Parts + Samsung filter shows the 3 products');
  await pg.selectOption('#cfPhone', 'Infinix'); assert.match(await pg.textContent('#cfCount'), /^0 product/); ok('catalogue: other brand filter hides them');
  // rapid reload loop + brief outage mid-session while signed in: stay signed in
  for (let i = 0; i < 5; i++) { await pg.reload(); await pg.waitForSelector('#view h1, #view .wrap', { timeout: 10000 }); }
  fail = 1; failKind = '502'; await pg.reload(); await pg.waitForSelector('#view h1, #view .wrap', { timeout: 15000 });
  assert.equal(await pg.evaluate(() => API.isAdmin), true); await demoGone(); ok('5 quick reloads + a 502 during reload: still the signed-in owner, no demo');
  assert.deepEqual(errs, []); ok('no page errors');
  await b.close(); srv.close(); console.log('\nE2E OK (' + n + ' checks)');
})().catch((e) => { console.error('E2E FAILED:', e); process.exit(1); });
