BOLT FLOW — WEBSITE
===================
Pages: index.html (home), shop.html (all 50 products), products/ (50 product pages), 404.html.
Plain HTML + CSS + JS — no build step, no framework.

HOST ON NETLIFY
1. Go to app.netlify.com/drop (log in).
2. Drag this whole folder (the one with index.html) onto the page. Done.
3. Custom domain: Site configuration > Domain management > Add a domain.

THINGS TO CHANGE BEFORE LAUNCH (find-and-replace across all files)
- WhatsApp number: 923147352474
- Email: hello@boltflow.store
- Domain (canonical links, sitemap): boltflow.store
- US checkout: "Buy now" for US visitors opens WhatsApp with the USD price until you add
  real checkout links (Stripe / Lemon Squeezy). Send them and they can be wired per product.

PRICES / MARKETS
- Visitors switch PKR / USD in the header. Pakistan time zone = PKR by default, everyone else USD.
  The choice is remembered.
