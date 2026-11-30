/* Lahore Mobile — API client.
   'server' mode: talks to server/server.js over HTTP (cookies) with live updates over SSE.
   There is no demo mode in the live app. (A sample-data backend exists only for the claude.ai preview page: see js/demo.js.) */
const API = {
  mode: 'server',
  me: null,          // { user, balance, unread, ... }
  info: null,        // { business, categories, grades, tiers, markets }
  listeners: new Set(),
  es: null,

  async init() {
    /* The live app always talks to the real server. It never switches to sample data by itself.
       If the server cannot be reached, it keeps retrying and shows a 'could not connect' screen (see main.js). */
    this.mode = 'server';
    let last;
    for (let i = 0; i < 4; i++) {
      try {
        const r = await fetch('api/info', { credentials: 'same-origin', cache: 'no-store' });
        const isJson = (r.headers.get('content-type') || '').includes('json');
        if (r.ok && isJson) { this.info = await r.json(); await this.refreshMe(); return; }
        const d = isJson ? await r.json().catch(() => ({})) : {};
        if (isJson && r.status === 503 && d.error && /Setup needed/i.test(d.error)) throw Object.assign(new Error(d.error), { setup: true });
        last = new Error(d.error || 'The store did not answer (' + r.status + ').');
      } catch (e) { if (e && e.setup) throw e; last = e; }
      await new Promise((res) => setTimeout(res, 700 * (i + 1)));
    }
    throw Object.assign(new Error('Could not connect to the store. Please check your internet and try again.'), { offline: true, cause: last });
  },

  async call(method, path, body) {
    let r;
    try {
      r = await fetch(path.replace(/^\//, ''), { method, credentials: 'same-origin', headers: body ? { 'Content-Type': 'application/json' } : {}, body: body ? JSON.stringify(body) : undefined });
    } catch { throw Object.assign(new Error('No internet connection. Check your connection and try again.'), { status: 0 }); }
    const build = r.headers.get('X-App-Build');
    if (build) { if (!this.build) this.build = build; else if (build !== this.build) { this.build = build; this.emit({ type: 'newBuild' }); } }
    const data = await r.json().catch(() => ({}));
    if (!r.ok) {
      if (r.status === 401 && this.me && this.me.user) { this.me = { user: null }; this.emit({ type: 'auth' }); }
      throw Object.assign(new Error(data.error || 'Something went wrong'), { status: r.status });
    }
    return data;
  },
  get(p) { return this.call('GET', p); },
  post(p, b = {}) { return this.call('POST', p, b); },
  put(p, b = {}) { return this.call('PUT', p, b); },
  del(p) { return this.call('DELETE', p); },

  async refreshMe() {
    try { this.me = await this.get('/api/me'); }
    catch (e) {
      /* Only a real 401 means 'signed out'. A network hiccup must not log the owner out or change anything. */
      if (e && e.status === 401) this.me = { user: null };
      else if (!this.me) { try { this.me = await this.get('/api/me'); } catch (e2) { this.me = { user: null }; } }
    }
    this.connectLive();
    return this.me;
  },
  get user() { return this.me && this.me.user; },
  get isAdmin() { return !!(this.user && (this.user.role === 'admin' || this.user.role === 'staff')); },
  get isOwner() { return !!(this.user && this.user.role === 'admin'); },
  get isShop() { return !!(this.user && this.user.role === 'shop'); },
  get isActiveShop() { return this.isShop && this.user.status === 'active'; },

  async login(phone, password) { const r = await this.post('/api/auth/login', { phone, password }); await this.refreshMe(); this.emit({ type: 'auth' }); return r; },
  async register(data) { const r = await this.post('/api/auth/register', data); await this.refreshMe(); this.emit({ type: 'auth' }); return r; },
  async logout() { await this.post('/api/auth/logout').catch(() => {}); this.me = { user: null }; this.connectLive(); this.emit({ type: 'auth' }); },

  on(fn) { this.listeners.add(fn); return () => this.listeners.delete(fn); },
  emit(ev) { this.listeners.forEach((fn) => { try { fn(ev); } catch (e) { console.error(e); } }); },
  connectLive() {
    if (this.mode !== 'server') return;
    if (this.es) { this.es.close(); this.es = null; }
    clearInterval(this.pollTimer); this.pollTimer = null;
    if (!this.user) return;
    if (this.info && this.info.live === 'poll') {
      // Hosts without long-lived connections (Netlify): ask for new events every 30 s while the app is open.
      if (!this.pollSince) this.pollSince = Date.now();
      const tick = async () => {
        if (document.visibilityState !== 'visible' || !this.user) return;
        try { const r = await this.get('/api/poll?since=' + this.pollSince); this.pollSince = r.now; r.events.forEach((e) => this.emit(e)); } catch {}
      };
      this.pollTimer = setInterval(tick, 30000);
      if (!this.pollVis) { this.pollVis = true; document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && this.pollTimer) tick(); }); }
      return;
    }
    if (!('EventSource' in window)) return;
    this.es = new EventSource('api/events');
    this.es.addEventListener('change', (e) => { try { this.emit(JSON.parse(e.data)); } catch {} });
  },
};
