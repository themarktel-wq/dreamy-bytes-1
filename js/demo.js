/* Lahore Mobile: in-browser sample-data backend.
   NOT part of the live app. It is only bundled into the claude.ai preview page (tools/build-artifact.py). */
/* ---------- In-browser demo backend ---------- */
const Demo = {
  core: null, store: null, token: '',
  KEY: 'lm_wholesale_demo_v4',
  start() {
    let initial = {};
    try { initial = JSON.parse(localStorage.getItem(this.KEY) || '{}'); } catch {}
    try { this.token = localStorage.getItem(this.KEY + '_tok') || ''; } catch {}
    let saveTimer;
    this.store = LMMemStore.createMemStore(initial, { onCommit: () => { clearTimeout(saveTimer); saveTimer = setTimeout(() => this.save(), 150); } });
    const rnd = (n) => [...crypto.getRandomValues(new Uint8Array(n))].map((b) => b.toString(16).padStart(2, '0')).join('');
    this.core = LMCore.createCore({
      store: this.store,
      deps: {
        hashPassword: (p) => 'demo$' + p, verifyPassword: (p, h) => h === 'demo$' + p, sha: (s) => 'k' + s, rid: rnd, now: () => Date.now(),
        saveImage: (dataUrl) => dataUrl,
      },
    });
    if (this.core.seed({ demo: true, images: window.LMSeedImages || {} })) this.save();
  },
  save() { try { localStorage.setItem(this.KEY, JSON.stringify(this.store.dump())); } catch { toast('Browser storage is full. The demo will reset when you reload.', 'info'); } },
  setToken(t) { this.token = t; try { t ? localStorage.setItem(this.KEY + '_tok', t) : localStorage.removeItem(this.KEY + '_tok'); } catch {} },
  reset() { try { localStorage.removeItem(this.KEY); localStorage.removeItem(this.KEY + '_tok'); } catch {} this.token = ''; this.start(); },
  async call(method, path, body) {
    const [p, qs] = path.split('?');
    const r = this.core.handle({ method, path: p, query: Object.fromEntries(new URLSearchParams(qs || '')), body: body ? JSON.parse(JSON.stringify(body)) : {}, token: this.token });
    if (r.crash) console.error(r.crash);
    if (r.clearToken) this.setToken('');
    if (r.status >= 400) throw Object.assign(new Error(r.body.error), { status: r.status });
    if (r.events && r.events.length) setTimeout(() => r.events.forEach((e) => API.emit({ type: e.type })), 0);
    return r.token ? { ...r.body, token: r.token } : r.body;
  },
};

/* Turn the live API client into the sample-data preview (only when this file is loaded). */
(function () {
  API.init = async function () { this.mode = 'demo'; Demo.start(); this.info = await this.get('/api/info'); await this.refreshMe(); };
  API.call = async function (method, path, body) { return Demo.call(method, path, body); };
  const post = (p, b) => API.post(p, b);
  API.login = async function (phone, password) { const r = await post('/api/auth/login', { phone, password }); if (r.token) Demo.setToken(r.token); await this.refreshMe(); this.emit({ type: 'auth' }); return r; };
  API.register = async function (data) { const r = await post('/api/auth/register', data); if (r.token) Demo.setToken(r.token); await this.refreshMe(); this.emit({ type: 'auth' }); return r; };
  API.logout = async function () { await post('/api/auth/logout').catch(() => {}); Demo.setToken(''); this.me = { user: null }; this.connectLive(); this.emit({ type: 'auth' }); };
  const st = document.createElement('style'); st.textContent = '.demo-pick{display:grid;gap:8px;margin-top:12px}.demo-pick button{display:flex;gap:12px;align-items:center;text-align:left;padding:12px 14px;border:1px solid var(--line-2);border-radius:10px}.demo-pick small{color:var(--muted);display:block}.demo-bar{background:var(--warn-bg);color:var(--warn);font-size:13px;text-align:center;padding:6px 16px}.demo-bar button{text-decoration:underline;font-weight:600}'; document.head.appendChild(st);
  const bar = document.createElement('div'); bar.className = 'demo-bar'; bar.innerHTML = 'Demo mode: sample data stored in this browser only. <button onclick="switchAccount()">Switch account</button>'; document.body.prepend(bar);
  window.demoLogin = async (phone, pw) => { await API.login(phone, pw).catch(errBox); go(API.isAdmin ? '#/admin' : '#/'); };
  window.resetDemo = async () => { if (!(await uiConfirm('Reset the demo?', 'All demo changes in this browser will be cleared.', 'Reset'))) return; Demo.reset(); await API.refreshMe(); PRODUCTS = null; go('#/login'); };
  const baseLogin = window.loginView;
  window.loginView = function (note) {
    const html = baseLogin(note);
    return html.replace(/<\/div><\/div><\/div>\s*$/, `<div style="border-top:1px solid var(--line);margin-top:22px;padding-top:18px"><b style="color:var(--ink);font-size:14px">Try the demo</b><div class="demo-pick"><button onclick="demoLogin('03000000000','admin123')">${icon('lock')}<span><b>Owner / admin</b><small>Dashboard, orders, inventory, reports</small></span></button><button onclick="demoLogin('03011111111','shop123')">${icon('store')}<span><b>Raza Mobiles (shop)</b><small>Hall Road</small></span></button><button onclick="demoLogin('03033333333','shop123')">${icon('store')}<span><b>Tariq Mobile Zone (shop)</b><small>Johar Town</small></span></button></div></div></div></div></div>`);
  };
})();
