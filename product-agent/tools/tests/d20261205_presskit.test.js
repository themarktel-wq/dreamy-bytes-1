// Playwright (Chromium) test for PressKit Builder. usage: node d20261205_presskit.test.js <path-to-html>
const { chromium } = require('playwright'); const fs = require('fs'); const os = require('os'); const path = require('path');
const file = path.resolve(process.argv[2]); let fails = 0, n = 0;
const ok = (c, m) => { n++; if (!c) { fails++; console.log('FAIL', m); } else console.log('ok  ', m); };
(async () => {
  const b = await chromium.launch(); const ctx = await b.newContext({ acceptDownloads: true, viewport: { width: 1280, height: 900 } }); const p = await ctx.newPage(); const errs = [];
  p.on('pageerror', e => errs.push(String(e))); p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) errs.push(m.text()); }); p.on('dialog', d => d.accept());
  const U = 'file://' + file; const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'pk-')); await p.goto(U); await p.evaluate(() => localStorage.clear()); await p.goto(U);
  const html = () => p.evaluate(() => window.__pk.html()), fact = () => p.evaluate(() => window.__pk.fact());
  ok((await p.textContent('#chk-sum')).startsWith('0 of 13'), 'empty form: 0 of 13 checklist items'); ok((await html()).includes('Untitled game'), 'empty form still renders');
  await p.click('#btn-dl'); ok((await p.textContent('#msg')).includes('title'), 'download needs a title');
  await p.click('#btn-sample'); let h = await html(), f = await fact();
  ok((await p.textContent('#chk-sum')).startsWith('13 of 13'), 'sample game completes the checklist (13 of 13)');
  for (const s of ['Lantern Drift', 'A cozy puzzle adventure', '15 April 2027', 'PC (Steam)', '$14.99', 'Puzzle, Cozy, Adventure', 'hand-drawn puzzle adventure', '60 hand-built puzzles', 'Original soundtrack', 'Alex Doe', 'Design and code', 'Sam Roe', 'https://store.example.com/lantern-drift', 'Steam page', 'Discord', 'https://video.example.com/lantern-trailer', 'https://images.example.com/lantern/logo.png', 'press@example.com'])
    ok(h.includes(s), 'press kit html includes: ' + s);
  ok((h.match(/<img /g) || []).length === 4 && h.includes('mailto:press@example.com'), '1 logo + 3 screenshots as images; mailto link for the contact');
  ok(f.includes('LANTERN DRIFT') && f.includes('Release date: 15 April 2027') && f.includes('- 60 hand-built puzzles') && f.includes('Trailer: https://video') && f.includes('Press contact: Alex Doe, press@example.com') && f.includes('Steam page: https://store.example.com'), 'fact sheet text has title, facts, features, trailer, links, contact');
  ok(!!(await p.getAttribute('#pv', 'srcdoc')) && (await p.getAttribute('#pv', 'srcdoc')).includes('Lantern Drift') && (await p.getAttribute('#pv', 'sandbox')) !== null, 'preview iframe is sandboxed and shows the kit');
  // download
  const [dl] = await Promise.all([p.waitForEvent('download'), p.click('#btn-dl')]); ok(dl.suggestedFilename() === 'press-kit.html', 'downloads press-kit.html'); const dp = path.join(tmp, 'k.html'); await dl.saveAs(dp); const dh = fs.readFileSync(dp, 'utf8');
  ok(dh === h && dh.startsWith('<!DOCTYPE html>') && dh.includes('<meta charset="utf-8">'), 'downloaded file equals the preview and is a full standalone page'); ok(!/<script/i.test(dh), 'no script in the output');
  // copy
  await p.click('#btn-copy'); ok((await p.evaluate(() => window.__pkCopied)) === f, 'copy fact sheet sends the same text');
  // escaping and unsafe urls
  await p.fill('#f-title', '<script>alert(1)</script> & "Q"'); await p.fill('#f-tagline', '<img src=x onerror=alert(2)>'); await p.fill('#f-features', '<b>bold</b>\nsecond\nthird'); await p.fill('#f-links', 'Bad | javascript:alert(3)\nGood | https://ok.example.com/a?b=1&c=2\nhttps://plain.example.com'); await p.fill('#f-trailer', 'data:text/html,hi'); await p.fill('#f-shots', 'https://i.example.com/1.png\nfile:///etc/passwd\nhttp://i.example.com/2.png"onerror="x');
  h = await html(); ok(!/<script/i.test(h) && h.includes('&lt;script&gt;alert(1)&lt;/script&gt; &amp; &quot;Q&quot;'), 'title is escaped'); ok(!/<img src=x/i.test(h) && h.includes('&lt;img src=x onerror=alert(2)&gt;'), 'tagline HTML shown as text'); ok(h.includes('&lt;b&gt;bold&lt;/b&gt;') && !h.includes('<li><b>'), 'feature HTML escaped');
  ok(!h.includes('javascript:') && !h.includes('data:text') && !h.includes('file:///') && !h.includes('onerror="x'), 'javascript:, data:, file: and attribute-breaking URLs are dropped');
  ok(h.includes('href="https://ok.example.com/a?b=1&amp;c=2"') && h.includes('>https://plain.example.com<'), 'valid links kept, & escaped, bare URL used as its own label'); ok((await p.textContent('#warn')).includes('ignored'), 'warning shown for ignored lines');
  ok((h.match(/class="shots"/g) || []).length === 1 && (h.match(/alt="[^"]* screenshot \d"/g) || []).length === 1, 'only the valid screenshot is kept');
  // checklist updates
  ok((await p.textContent('#chk')).includes('Screenshots') && (await p.locator('#chk li.ok').count()) < 13, 'checklist reflects dropped items'); await p.fill('#f-cmail', 'not an email'); ok((await p.textContent('#warn')).includes('email'), 'invalid contact email warned'); ok(!(await html()).includes('mailto:'), 'no mailto link for an invalid email');
  // persistence and reset
  await p.goto(U); ok((await p.inputValue('#f-price')) === '$14.99', 'fields persist after reload'); await p.click('#btn-reset'); ok((await p.inputValue('#f-title')) === '' && (await p.textContent('#chk-sum')).startsWith('0 of 13'), 'clear resets the form');
  await p.evaluate(() => localStorage.setItem('presskit_v1', '{"title":5}')); await p.goto(U); ok((await p.inputValue('#f-title')) === '', 'corrupted saved data falls back');
  await p.setViewportSize({ width: 390, height: 800 }); ok((await p.evaluate(() => document.documentElement.scrollWidth)) <= 391, 'no horizontal overflow at 390 px');
  ok(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.join(' | ') : ''));
  console.log(fails ? fails + ' FAILED of ' + n : 'ALL ' + n + ' PASSED'); await b.close(); process.exit(fails ? 1 : 0);
})();
