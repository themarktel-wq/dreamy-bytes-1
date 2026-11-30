/* Business-rule tests for core.js. Run: node test/core.test.js */
const assert = require('node:assert/strict');
const { createCore } = require('../core/core.js');
const { createMemStore } = require('../core/memstore.js');

let clock = Date.UTC(2026, 10, 17, 9);
const deps = {
  hashPassword: (p) => 'h:' + p, verifyPassword: (p, h) => h === 'h:' + p, sha: (s) => 's:' + s,
  rid: (() => { let i = 0; return () => 'x' + (++i).toString(36); })(), now: () => clock, saveImage: () => '/uploads/x.jpg',
};
const store = createMemStore();
const core = createCore({ store, deps });
core.seed({ demo: false });

const call = (method, path, body, token, query) => core.handle({ method, path, body, token, query });
const ok = (r) => { if (r.status >= 400) throw new Error(`${r.status} ${JSON.stringify(r.body)}`); return r; };
let passed = 0;
const t = (name, fn) => { fn(); passed++; console.log('  ✓', name); };

const admin = ok(call('POST', '/api/auth/login', { phone: '0300 0000000', password: 'admin123' })).token;
let shopTok, shopId;

t('guests see products without prices', () => {
  const list = ok(call('GET', '/api/products')).body;
  assert.ok(list.length > 20);
  assert.equal(list[0].price, null);
  assert.equal(list[0].cost, undefined);
});
t('shop registers as pending and cannot order', () => {
  const r = ok(call('POST', '/api/auth/register', { name: 'Ali', shopName: 'Ali Mobiles', phone: '+92 301 2345678', password: 'secret1', market: 'Hall Road' }));
  shopTok = r.token; shopId = r.body.user.id;
  assert.equal(r.body.user.status, 'pending');
  assert.equal(call('GET', '/api/products', null, shopTok).body[0].price, null);
  assert.equal(call('POST', '/api/orders', { items: [{ pid: 'p_cb-cc-1m', qty: 40 }] }, shopTok).status, 403);
});
t('duplicate phone and bad password are rejected', () => {
  assert.equal(call('POST', '/api/auth/register', { name: 'X', shopName: 'Y', phone: '03012345678', password: 'secret1' }).status, 400);
  assert.equal(call('POST', '/api/auth/login', { phone: '03012345678', password: 'nope' }).status, 401);
});
t('shops cannot reach admin routes', () => {
  assert.equal(call('GET', '/api/admin/dashboard', null, shopTok).status, 403);
  assert.equal(call('GET', '/api/admin/dashboard').status, 401);
});
t('admin approves shop; everyone pays the list price', () => {
  ok(call('POST', `/api/admin/shops/${shopId}`, { status: 'active' }, admin));
  const p = call('GET', '/api/products/p_cb-cc-1m', null, shopTok).body;
  assert.equal(p.price, 140);
  assert.equal(p.cost, undefined, 'shops never see cost');
});
t('MOQ and pack size are enforced', () => {
  assert.match(call('POST', '/api/orders', { items: [{ pid: 'p_cb-cc-1m', qty: 20 }] }, shopTok).body.error, /Minimum order/);
  assert.match(call('POST', '/api/orders', { items: [{ pid: 'p_cb-cc-1m', qty: 50 }] }, shopTok).body.error, /packs of 20/);
});
t('stock is checked when ordering', () => {
  assert.match(call('POST', '/api/orders', { items: [{ pid: 'p_pb-mag-5k', qty: 2 }] }, shopTok).body.error, /out of stock/);
});
let order;
t('order is placed with server-side prices; only cash or bank payment', () => {
  order = ok(call('POST', '/api/orders', { items: [{ pid: 'p_cb-cc-1m', qty: 40, price: 1 }, { pid: 'p_pn-ip11-in', qty: 2 }], payment: 'credit' }, shopTok)).body;
  assert.equal(order.total, 40 * 140 + 2 * 3400);
  assert.equal(order.status, 'pending');
  assert.equal(order.payment, 'cash', 'credit is not a payment option');
  assert.equal(order.items[0].cost, undefined);
});
t('khata and rider routes are gone', () => {
  assert.equal(call('GET', '/api/ledger', null, shopTok).status, 404);
  assert.equal(call('POST', '/api/admin/payments', { shopId, amount: 5 }, admin).status, 404);
  assert.equal(call('GET', '/api/admin/receivables', null, admin).status, 404);
  assert.equal(call('GET', '/api/admin/riders', null, admin).status, 404);
  assert.equal(call('GET', '/api/rider/orders', null, admin).status, 404);
  assert.equal(call('POST', '/api/admin/reminders/run', {}, admin).status, 404);
  assert.equal(call('GET', '/api/me', null, shopTok).body.balance, undefined);
});
t('confirming deducts stock and records profit', () => {
  const before = store.get('products', 'p_pn-ip11-in').stock;
  const o = ok(call('POST', `/api/admin/orders/${order.id}/status`, { status: 'confirmed' }, admin)).body;
  assert.equal(store.get('products', 'p_pn-ip11-in').stock, before - 2);
  assert.equal(o.profit, 40 * (140 - 88) + 2 * (3400 - 2850));
  assert.equal(store.all('ledger').length, 0, 'no khata entries are written');
});
t('invalid transitions are refused and leave data unchanged', () => {
  const stock = store.get('products', 'p_pn-ip11-in').stock;
  assert.equal(call('POST', `/api/admin/orders/${order.id}/status`, { status: 'pending' }, admin).status, 400);
  assert.equal(store.get('products', 'p_pn-ip11-in').stock, stock);
});
t('shop cannot cancel a confirmed order', () => {
  assert.equal(call('POST', `/api/orders/${order.id}/cancel`, {}, shopTok).status, 400);
});
t('claim approval records a refund and tracks faulty stock', () => {
  const c = ok(call('POST', '/api/claims', { orderId: order.id, pid: 'p_pn-ip11-in', qty: 1, reason: 'Dead pixels' }, shopTok)).body;
  assert.equal(call('POST', '/api/claims', { orderId: order.id, pid: 'p_pn-ip11-in', qty: 2, reason: 'x' }, shopTok).status, 400, 'cannot claim more than bought');
  const done = ok(call('POST', `/api/admin/claims/${c.id}`, { status: 'approved' }, admin)).body;
  assert.equal(done.resolution, 'refunded'); assert.equal(done.refund, 3400);
  assert.equal(store.get('products', 'p_pn-ip11-in').faulty, 1);
});
t('cancelling a confirmed order restocks', () => {
  const stock = store.get('products', 'p_cb-cc-1m').stock;
  ok(call('POST', `/api/admin/orders/${order.id}/status`, { status: 'cancelled' }, admin));
  assert.equal(store.get('products', 'p_cb-cc-1m').stock, stock + 40);
});
t('purchase updates stock and average cost', () => {
  ok(call('POST', '/api/admin/purchases', { supplier: 'Shenzhen Co', items: [{ pid: 'p_pb-mag-5k', qty: 10, cost: 2000 }] }, admin));
  const p = store.get('products', 'p_pb-mag-5k');
  assert.equal(p.stock, 10); assert.equal(p.cost, 2000);
});
t('counter sales are paid in full, for walk-ins and shops', () => {
  const w = ok(call('POST', '/api/admin/sales', { items: [{ pid: 'p_au-hf-tc', qty: 2 }], method: 'jazzcash' }, admin)).body;
  assert.equal(w.paid, w.total); assert.equal(w.payment, 'jazzcash');
  const sh = ok(call('POST', '/api/admin/sales', { shopId, items: [{ pid: 'p_au-hf-tc', qty: 10 }], paid: 500 }, admin)).body;
  assert.equal(sh.paid, 10 * 165); assert.equal(sh.status, 'delivered');
});
t('failed request rolls back every change', () => {
  const p = store.get('products', 'p_pn-a15-or'), stock = p.stock;
  const o = ok(call('POST', '/api/orders', { items: [{ pid: 'p_pn-a15-or', qty: 1 }, { pid: 'p_cb-cc-1m', qty: 40 }], payment: 'cash' }, shopTok)).body;
  store.get('products', 'p_cb-cc-1m').stock = 10; // second line can no longer be fulfilled
  assert.equal(call('POST', `/api/admin/orders/${o.id}/status`, { status: 'confirmed' }, admin).status, 400);
  assert.equal(store.get('products', 'p_pn-a15-or').stock, stock, 'first line restored');
  assert.equal(store.get('orders', o.id).status, 'pending');
});
t('messages flow both ways with unread counts', () => {
  ok(call('POST', '/api/messages', { text: 'Panel rate?' }, shopTok));
  assert.equal(call('GET', '/api/me', null, admin).body.unread, 1);
  ok(call('GET', `/api/admin/messages/${shopId}`, null, admin));
  assert.equal(call('GET', '/api/me', null, admin).body.unread, 0);
  ok(call('POST', `/api/admin/messages/${shopId}`, { text: 'Rs 3,230' }, admin));
  assert.equal(call('GET', '/api/me', null, shopTok).body.unread, 1);
});
t('staff cannot see cost or reports', () => {
  ok(call('POST', '/api/admin/staff', { name: 'Asif', phone: '03119999999', password: 'staff12' }, admin));
  const staff = ok(call('POST', '/api/auth/login', { phone: '03119999999', password: 'staff12' })).token;
  assert.equal(call('GET', '/api/admin/products', null, staff).body[0].cost, undefined);
  assert.equal(call('GET', '/api/admin/reports/sales', null, staff).status, 403);
  assert.equal(call('POST', '/api/admin/staff', { name: 'R', phone: '03118888888', password: 'rider12', role: 'rider' }, admin).body.role, 'staff', 'no rider accounts');
});
t('reports add up', () => {
  const r = ok(call('GET', '/api/admin/reports/sales', null, admin)).body;
  assert.equal(r.total, r.byDay.reduce((a, d) => a + d.total, 0));
  assert.equal(r.total, r.byShop.reduce((a, d) => a + d.total, 0));
});
t('login is locked after 5 wrong attempts', () => {
  for (let i = 0; i < 5; i++) call('POST', '/api/auth/login', { phone: '03012345678', password: 'bad' });
  assert.equal(call('POST', '/api/auth/login', { phone: '03012345678', password: 'secret1' }).status, 429);
  clock += 11 * 60e3;
  assert.equal(call('POST', '/api/auth/login', { phone: '03012345678', password: 'secret1' }).status, 200);
});
t('demo seed builds a consistent dataset', () => {
  const s2 = createMemStore(); const c2 = createCore({ store: s2, deps }); c2.seed({ demo: true });
  const tok = c2.handle({ method: 'POST', path: '/api/auth/login', body: { phone: '03000000000', password: 'admin123' } }).token;
  const d = c2.handle({ method: 'GET', path: '/api/admin/dashboard', token: tok }).body;
  assert.ok(d.month.total > 0 && d.pendingOrders === 2 && d.pendingShops === 1 && d.openClaims === 1 && d.receivable === undefined);
  assert.ok(s2.all('products').every((p) => p.stock >= 0));
});

/* ---------- new features ---------- */
t('special price overrides the tier price for one shop only', () => {
  ok(call('POST', `/api/admin/shops/${shopId}/special`, { pid: 'p_ch-sam-25', price: 555 }, admin));
  const p = call('GET', '/api/products/p_ch-sam-25', null, shopTok).body;
  assert.equal(p.price, 555); assert.equal(p.priceKind, 'special');
  const other = ok(call('POST', '/api/auth/register', { name: 'B', shopName: 'B Shop', phone: '03215555555', password: 'secret1' }));
  ok(call('POST', `/api/admin/shops/${other.body.user.id}`, { status: 'active' }, admin));
  assert.equal(call('GET', '/api/products/p_ch-sam-25', null, other.token).body.price, 620);
});
let deal;
t('flash deal lowers price, respects per-shop limit, and expires', () => {
  assert.equal(call('POST', '/api/admin/deals', { pid: 'p_au-hf-tc', price: 999, endsAt: clock + 3600e3 }, admin).status, 400, 'deal must be below list');
  deal = ok(call('POST', '/api/admin/deals', { pid: 'p_au-hf-tc', price: 120, endsAt: clock + 3600e3, maxPerShop: 40 }, admin)).body;
  const p = call('GET', '/api/products/p_au-hf-tc', null, shopTok).body;
  assert.equal(p.price, 120); assert.equal(p.priceKind, 'deal'); assert.equal(p.regularPrice, 165);
  assert.equal(call('GET', '/api/deals', null, shopTok).body.length, 1);
  ok(call('POST', '/api/orders', { items: [{ pid: 'p_au-hf-tc', qty: 40 }], payment: 'cash' }, shopTok));
  assert.match(call('POST', '/api/orders', { items: [{ pid: 'p_au-hf-tc', qty: 40 }], payment: 'cash' }, shopTok).body.error, /deal limit/);
  clock += 2 * 3600e3;
  assert.equal(call('GET', '/api/products/p_au-hf-tc', null, shopTok).body.price, 165, 'price returns after the deal ends');
});
t('purchase creates a supplier account; payment and faulty return reduce it', () => {
  const pu = ok(call('POST', '/api/admin/purchases', { supplier: 'Display House', items: [{ pid: 'p_pn-ip11-in', qty: 10, cost: 2800 }], paid: 8000 }, admin)).body;
  const sups = ok(call('GET', '/api/admin/suppliers', null, admin)).body; const sp = sups.find((x) => x.name === 'Display House');
  assert.equal(sp.balance, 28000 - 8000);
  ok(call('POST', `/api/admin/suppliers/${sp.id}/payments`, { amount: 5000 }, admin));
  assert.equal(store.get('products', 'p_pn-ip11-in').supplierId, sp.id);
  const faulty = store.get('products', 'p_pn-ip11-in').faulty;
  assert.equal(call('POST', `/api/admin/suppliers/${sp.id}/returns`, { items: [{ pid: 'p_pn-ip11-in', qty: faulty + 1 }] }, admin).status, 400);
  const r = ok(call('POST', `/api/admin/suppliers/${sp.id}/returns`, { items: [{ pid: 'p_pn-ip11-in', qty: 1 }] }, admin)).body;
  assert.equal(r.balance, 28000 - 8000 - 5000 - store.get('products', 'p_pn-ip11-in').cost);
  assert.equal(store.get('products', 'p_pn-ip11-in').faulty, faulty - 1);
  void pu;
});
t('faulty rate per supplier counts approved claims', () => {
  const o = ok(call('POST', '/api/orders', { items: [{ pid: 'p_pn-ip11-in', qty: 2 }], payment: 'cash' }, shopTok)).body;
  ok(call('POST', `/api/admin/orders/${o.id}/status`, { status: 'confirmed' }, admin));
  const c = ok(call('POST', '/api/claims', { orderId: o.id, pid: 'p_pn-ip11-in', qty: 1, reason: 'No touch' }, shopTok)).body;
  ok(call('POST', `/api/admin/claims/${c.id}`, { status: 'approved' }, admin));
  const rep = ok(call('GET', '/api/admin/reports/faulty', null, admin)).body.find((x) => x.name === 'Display House');
  assert.equal(rep.faultyUnits, 1); assert.equal(rep.units, 10); assert.equal(rep.faultyRate, 10);
});
t('barcodes must be unique', () => {
  const p = store.get('products', 'p_cb-cc-1m');
  ok(call('PUT', '/api/admin/products/p_cb-cc-1m', { ...p, barcode: '123456789012' }, admin));
  const q = store.get('products', 'p_cb-cl-1m');
  assert.match(call('PUT', '/api/admin/products/p_cb-cl-1m', { ...q, barcode: '123456789012' }, admin).body.error, /already used/);
});
t('push subscriptions are stored per user and targeted', () => {
  ok(call('POST', '/api/push/subscribe', { subscription: { endpoint: 'https://push.example/abc', keys: { p256dh: 'k', auth: 'a' } } }, shopTok));
  assert.equal(core.pushTargets('shop:' + shopId).length, 1);
  assert.equal(core.pushTargets('admin').length, 0);
  assert.equal(core.pushTargets('all').length, 1);
});
t('owner edits app content; shops get it live and bad input is refused', () => {
  const info0 = call('GET', '/api/info').body;
  assert.equal(info0.site.slides.length, 4); assert.equal(info0.categories.length, 10);
  const cats = info0.categories.map((c) => (c.id === 'battery' ? { ...c, hidden: true } : c.id === 'panel' ? { ...c, name: 'Panels' } : c));
  cats.push({ name: 'Smart Watches', img: '' });
  const r = call('PUT', '/api/admin/site', { slides: [{ title: 'Eid stock is in', img: 'assets/img/store.jpg', link: '#/catalog?cat=audio', cta: 'See' }], categories: cats, notice: 'Closed Friday till 3 pm', sections: { brands: false }, ticker: ['Line one', ''] }, admin);
  ok(r); assert.deepEqual(r.events.map((e) => e.type), ['site', 'site']);
  const info = call('GET', '/api/info').body;
  assert.equal(info.site.slides[0].title, 'Eid stock is in'); assert.equal(info.site.notice, 'Closed Friday till 3 pm');
  assert.equal(info.site.sections.brands, false); assert.equal(info.site.sections.deals, true);
  assert.deepEqual(info.site.ticker, ['Line one']);
  assert.equal(info.categories.find((c) => c.id === 'panel').name, 'Panels');
  assert.ok(info.categories.find((c) => c.id === 'battery').hidden);
  assert.ok(info.categories.some((c) => c.id === 'smart-watches'), 'new category gets an id');
  assert.equal(call('PUT', '/api/admin/site', { categories: cats.filter((c) => c.id !== 'panel') }, admin).status, 400, 'cannot delete a category that has products');
  assert.equal(call('PUT', '/api/admin/site', { slides: [{ title: 'x', link: 'javascript:alert(1)' }] }, admin).status, 400);
  assert.equal(call('PUT', '/api/admin/site', { slides: [{ title: 'x', img: 'http://evil/x.jpg' }] }, admin).status, 400);
  assert.equal(call('PUT', '/api/admin/site', { slides: [] }, admin).status, 400);
  assert.equal(call('PUT', '/api/admin/site', { notice: 'x' }, shopTok).status, 403);
  ok(call('PUT', '/api/admin/products/p_cb-cc-1m', { ...store.get('products', 'p_cb-cc-1m'), cat: 'smart-watches' }, admin));
  assert.equal(store.get('products', 'p_cb-cc-1m').cat, 'smart-watches', 'products can move to a new category');
});
t('spreadsheet import adds and updates products, and is all-or-nothing', () => {
  const before = store.all('products').length;
  const r = ok(call('POST', '/api/admin/products/import', { rows: [
    { sku: 'p-new-1', name: 'Type-C OTG Adapter', category: 'Data Cables', price: '45', retail: '120', cost: '25', stock: '300', packSize: '10', moq: '20' },
    { sku: 'AU-HF-35', price: '1,99', stock: '77' },
  ] }, admin)).body;
  assert.deepEqual(r, { added: 1, updated: 1 });
  const n = store.all('products').find((p) => p.sku === 'p-new-1');
  assert.equal(n.cat, 'cable'); assert.equal(n.stock, 300); assert.equal(n.price, 45);
  const u = store.all('products').find((p) => p.sku === 'AU-HF-35');
  assert.equal(u.price, 199); assert.equal(u.stock, 77); assert.ok(u.name.includes('Handsfree'), 'empty cells keep values');
  const bad = call('POST', '/api/admin/products/import', { rows: [{ sku: 'p-new-2', name: 'Fine', price: '10' }, { sku: 'p-new-3', name: 'No price' }] }, admin);
  assert.equal(bad.status, 400); assert.match(bad.body.error, /^Row 3:/);
  assert.equal(store.all('products').length, before + 1, 'nothing saved from a bad file');
  assert.equal(call('POST', '/api/admin/products/import', { rows: [{ name: 'x', price: 1 }] }, shopTok).status, 403);
});
t('sign-up is controlled by the owner: alerts, approve, reject, forgot password, closed mode', () => {
  const reg = call('POST', '/api/auth/register', { name: 'Bilal', shopName: 'Bilal Telecom', phone: '03215550001', password: 'pass123', market: 'Tajpura' });
  assert.equal(reg.status, 201); assert.equal(reg.body.user.status, 'pending');
  assert.equal(reg.events[0].to, 'admin'); assert.match(reg.events[0].title, /waiting for approval/);
  const bid = reg.body.user.id;
  assert.ok(call('GET', '/api/me', null, admin).body.shopAlerts >= 1);
  const ap = ok(call('POST', `/api/admin/shops/${bid}`, { status: 'active' }, admin));
  assert.equal(ap.events[0].to, 'shop:' + bid); assert.equal(ap.events[0].title, 'Your shop is approved');
  assert.equal(call('POST', `/api/admin/shops/${bid}`, { name: 'Bilal A' }, admin).events[0].title, undefined, 'no repeat alert');
  assert.equal(call('DELETE', `/api/admin/shops/${bid}`, null, admin).status, 400, 'active shops are blocked, not rejected');
  const r2 = call('POST', '/api/auth/register', { name: 'Spam', shopName: 'X', phone: '03215550002', password: 'pass123' });
  ok(call('DELETE', `/api/admin/shops/${r2.body.user.id}`, null, admin));
  assert.equal(store.get('users', r2.body.user.id), undefined);
  // forgot password
  const f = ok(call('POST', '/api/auth/forgot', { phone: '0321 5550001' }));
  assert.match(f.body.message, /Request sent/); assert.equal(f.events[0].title, 'Password reset request');
  assert.equal(call('POST', '/api/auth/forgot', { phone: '03215550001' }).events.length, 0, 'repeat requests are throttled');
  assert.deepEqual(call('POST', '/api/auth/forgot', { phone: '03219999999' }).body.ok, true, 'unknown numbers get the same answer');
  assert.ok(call('GET', '/api/admin/shops', null, admin).body.find((x) => x.id === bid).resetAsked);
  ok(call('POST', `/api/admin/shops/${bid}`, { password: 'newpass9' }, admin));
  assert.equal(call('GET', '/api/admin/shops', null, admin).body.find((x) => x.id === bid).resetAsked, null);
  ok(call('POST', '/api/auth/login', { phone: '03215550001', password: 'newpass9' }));
  // closed mode
  const st = call('GET', '/api/admin/settings', null, admin).body;
  ok(call('PUT', '/api/admin/settings', { business: st.business, signup: 'closed' }, admin));
  assert.equal(call('GET', '/api/info').body.signup, 'closed');
  assert.match(call('POST', '/api/auth/register', { name: 'A', shopName: 'B', phone: '03215550003', password: 'pass123' }).body.error, /created by the store/);
  ok(call('PUT', '/api/admin/settings', { business: st.business, signup: 'approval' }, admin));
});
t('sample products can be cleared before going live', () => {
  const mine = ok(call('POST', '/api/admin/products', { name: 'My own cable', price: 50, cat: 'cable' }, admin)).body;
  const r = ok(call('POST', '/api/admin/products/clear-samples', {}, admin)).body;
  assert.ok(r.removed > 10 && r.archived > 0, JSON.stringify(r));
  const left = store.all('products').filter((p) => p.active !== false);
  assert.ok(left.some((p) => p.id === mine.id)); assert.ok(left.every((p) => !/^p_/.test(p.id)));
  assert.equal(call('POST', '/api/admin/products/clear-samples', {}, shopTok).status, 403);
});
t('Mobile Parts category exists, takes products with models, and is added for shops that edited categories earlier', () => {
  const info = ok(call('GET', '/api/info')).body;
  assert.ok(info.categories.some((c) => c.id === 'parts' && c.name === 'Mobile Parts' && /cat-parts/.test(c.img)));
  const p = ok(call('POST', '/api/admin/products', { name: 'Galaxy A15 LCD', price: 2500, cat: 'parts', models: ['Galaxy A15', 'Galaxy A15 5G'] }, admin)).body;
  assert.equal(p.cat, 'parts'); assert.deepEqual(p.models, ['Galaxy A15', 'Galaxy A15 5G']);
  assert.ok(ok(call('GET', '/api/products', null, null, { model: 'a15' })).body.some((x) => x.id === p.id));
  // an older shop whose saved category list has no "parts": it appears automatically
  const s = store.get('settings', 'main'); const keep = s.categories; s.categories = (keep || info.categories).filter((c) => c.id !== 'parts'); store.put('settings', s);
  assert.ok(ok(call('GET', '/api/info')).body.categories.some((c) => c.id === 'parts'));
  // owner removes it on purpose (after moving the product): it stays removed
  ok(call('PUT', '/api/admin/products/' + p.id, { name: 'Galaxy A15 LCD', price: 2500, cat: 'other' }, admin));
  const cur = ok(call('GET', '/api/info')).body.categories.filter((c) => c.id !== 'parts');
  ok(call('PUT', '/api/admin/site', { categories: cur }, admin));
  assert.ok(!ok(call('GET', '/api/info')).body.categories.some((c) => c.id === 'parts'));
});
console.log(`\n${passed} tests passed`);
