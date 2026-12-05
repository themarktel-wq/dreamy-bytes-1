/* Bolt Flow — site behaviour (no dependencies) */
(function () {
  'use strict';
  var INDEX = [{"s": "lead-capture-crm", "n": "Lead Capture → CRM", "c": "Automations", "t": "Every lead scored by AI, saved to your CRM and alerted to you in minutes.", "k": "lead capture → crm every lead scored by ai, saved to your crm and alerted to you in minutes. collects leads from meta lead ads, website forms and landing pages, scores intent with ai, removes duplicates and pushes clean records into your crm — with an instant alert for the hot ones. n8n openai meta lead ads google sheets hubspot ai automations", "pk": "Rs 7,999", "us": "$59"}, {"s": "ai-inbox-triage", "n": "AI Inbox Triage", "c": "Automations", "t": "Gmail sorted, prioritised and summarised — reply drafts waiting for you.", "k": "ai inbox triage gmail sorted, prioritised and summarised — reply drafts waiting for you. reads every new email, applies the right label, sets a priority and leaves a reply draft in the thread. nothing is sent without you. n8n gmail openai google sheets ai automations", "pk": "Rs 5,999", "us": "$49"}, {"s": "invoice-chaser", "n": "Invoice Chaser", "c": "Automations", "t": "Overdue invoices found every morning, polite reminders drafted.", "k": "invoice chaser overdue invoices found every morning, polite reminders drafted. checks your invoice sheet or stripe every weekday, finds anything overdue and drafts a reminder that gets firmer with time — without ever sounding rude. n8n google sheets stripe gmail openai ai automations", "pk": "Rs 5,999", "us": "$49"}, {"s": "meeting-to-tasks", "n": "Meeting Notes → Tasks", "c": "Automations", "t": "Paste a transcript — decisions, owners and deadlines land in your task list.", "k": "meeting notes → tasks paste a transcript — decisions, owners and deadlines land in your task list. turns any meeting transcript into a short summary, a list of decisions and one task per action item with owner and due date. n8n openai notion google sheets gmail ai automations", "pk": "Rs 4,999", "us": "$39"}, {"s": "content-repurposer", "n": "Content Repurposer", "c": "Automations", "t": "One long piece in — LinkedIn post, X thread, newsletter and hooks out.", "k": "content repurposer one long piece in — linkedin post, x thread, newsletter and hooks out. takes an article, video transcript or podcast notes and writes channel-ready drafts in your voice, saved to a content sheet for review. n8n openai google sheets notion ai automations", "pk": "Rs 6,999", "us": "$49"}, {"s": "review-responder", "n": "Review Responder", "c": "Automations", "t": "Every new Google review gets a thoughtful reply draft within the hour.", "k": "review responder every new google review gets a thoughtful reply draft within the hour. watches your reviews, drafts a reply that matches the rating and the details the customer mentioned, and flags negative reviews for a person. n8n google business profile openai slack ai automations", "pk": "Rs 4,999", "us": "$39"}, {"s": "order-whatsapp-sync", "n": "Order → Sheet → WhatsApp", "c": "Automations", "t": "Store orders logged, customers confirmed on WhatsApp, COD verified.", "k": "order → sheet → whatsapp store orders logged, customers confirmed on whatsapp, cod verified. every shopify or woocommerce order lands in a sheet, the customer gets a whatsapp confirmation and cod orders get a verify-before-dispatch step. n8n shopify woocommerce whatsapp cloud api google sheets ai automations", "pk": "Rs 7,999", "us": "$59"}, {"s": "weekly-kpi-report", "n": "Weekly KPI Report", "c": "Automations", "t": "Monday morning: your numbers, explained in plain English.", "k": "weekly kpi report monday morning: your numbers, explained in plain english. pulls the week's numbers from your sheet, store or ads account and emails a short digest — headline, wins, risks and three actions. n8n google sheets shopify meta ads openai ai automations", "pk": "Rs 4,999", "us": "$39"}, {"s": "receipt-ocr-ledger", "n": "Receipt & Invoice OCR", "c": "Automations", "t": "Snap a bill — vendor, date and total land in your ledger.", "k": "receipt & invoice ocr snap a bill — vendor, date and total land in your ledger. drop receipts into a folder or forward them by email; ai vision reads the details, files them by category and flags anything it isn't sure about. n8n google drive openai vision google sheets ai automations", "pk": "Rs 6,999", "us": "$49"}, {"s": "social-post-autopilot", "n": "Social Post Autopilot", "c": "Automations", "t": "Plan in a sheet — captions written, approved and scheduled.", "k": "social post autopilot plan in a sheet — captions written, approved and scheduled. write topics in a content calendar; ai drafts captions and hashtags, you approve in the sheet and approved posts are scheduled automatically. n8n google sheets openai meta business suite buffer ai automations", "pk": "Rs 5,999", "us": "$49"}, {"s": "whatsapp-sales-agent", "n": "WhatsApp Sales Agent", "c": "Agents", "t": "Answers product questions 24/7 from your catalogue and takes orders.", "k": "whatsapp sales agent answers product questions 24/7 from your catalogue and takes orders. a whatsapp agent on the official business platform that answers from your catalogue and policies, collects order details and hands real conversations to your team. whatsapp cloud api n8n openai google sheets ai agents", "pk": "Rs 19,999", "us": "$149"}, {"s": "website-support-agent", "n": "Website Support Agent", "c": "Agents", "t": "A chat widget that answers from your FAQ and hands off when unsure.", "k": "website support agent a chat widget that answers from your faq and hands off when unsure. embed one script on your site; the agent answers from your faq and help docs, cites the source and emails your team when a person is needed. n8n openai google sheets any website ai agents", "pk": "Rs 14,999", "us": "$119"}, {"s": "ai-voice-receptionist", "n": "AI Voice Receptionist", "c": "Agents", "t": "Answers calls, books appointments and sends you the summary.", "k": "ai voice receptionist answers calls, books appointments and sends you the summary. a phone agent that greets callers, answers common questions, books into your calendar and texts you a summary — with a transfer to a person any time. vapi / retell-type voice platform twilio google calendar n8n ai agents", "pk": "Rs 24,999", "us": "$199"}, {"s": "lead-qualifier-agent", "n": "Lead Qualifier Agent", "c": "Agents", "t": "Chats with new leads, asks the right questions, books the good ones.", "k": "lead qualifier agent chats with new leads, asks the right questions, books the good ones. engages every new lead on your site or whatsapp, asks your qualifying questions and books a call for leads that match — others get a polite next step. n8n openai calendly hubspot whatsapp ai agents", "pk": "Rs 12,999", "us": "$99"}, {"s": "appointment-booking-agent", "n": "Appointment Booking Agent", "c": "Agents", "t": "Clinics, salons and studios: open slots offered, details taken, booked.", "k": "appointment booking agent clinics, salons and studios: open slots offered, details taken, booked. offers only the slots you have open, collects name, phone and service, confirms the booking and sends reminders the day before. n8n google calendar whatsapp openai ai agents", "pk": "Rs 12,999", "us": "$99"}, {"s": "internal-knowledge-agent", "n": "Internal Knowledge Agent", "c": "Agents", "t": "Your team asks in plain English — answers come from your docs, with sources.", "k": "internal knowledge agent your team asks in plain english — answers come from your docs, with sources. connects to your handbook, sops and policies so the team gets instant answers with the source linked — and you see which questions have no answer yet. n8n openai notion google drive slack ai agents", "pk": "Rs 14,999", "us": "$119"}, {"s": "sdr-research-agent", "n": "AI SDR Research Agent", "c": "Agents", "t": "Give it a company — get a brief, likely pains and three openers.", "k": "ai sdr research agent give it a company — get a brief, likely pains and three openers. researches each target account from the notes and pages you provide and writes a brief with likely pains, a why-now and three specific openers. guesses are marked to verify. n8n openai google sheets hubspot ai agents", "pk": "Rs 12,999", "us": "$99"}, {"s": "recruiting-screener", "n": "Recruiting Screener Agent", "c": "Agents", "t": "Applications scored against your rubric, with interview questions ready.", "k": "recruiting screener agent applications scored against your rubric, with interview questions ready. scores job-related evidence in each application against your rubric and suggests interview questions. every decision stays with your hiring team. n8n openai google forms google sheets ai agents", "pk": "Rs 9,999", "us": "$79"}, {"s": "instagram-dm-agent", "n": "Instagram DM Agent", "c": "Agents", "t": "Replies to DMs and story replies from your catalogue — on the official API.", "k": "instagram dm agent replies to dms and story replies from your catalogue — on the official api. answers instagram dms about price, sizes and delivery from your catalogue, shares product links and passes buying conversations to your team. instagram api n8n openai google sheets ai agents", "pk": "Rs 14,999", "us": "$119"}, {"s": "order-tracking-agent", "n": "Order Tracking Agent", "c": "Agents", "t": "'Where is my order?' answered from your order sheet — returns by policy.", "k": "order tracking agent 'where is my order?' answered from your order sheet — returns by policy. looks up the order only when the email or phone matches, shares status and tracking, and sends refunds or damage claims to a person. n8n shopify google sheets openai ai agents", "pk": "Rs 9,999", "us": "$79"}, {"s": "boltreply", "n": "BoltReply", "c": "SaaS", "t": "One AI inbox for WhatsApp, Instagram and website chat.", "k": "boltreply one ai inbox for whatsapp, instagram and website chat. every conversation from whatsapp, instagram and your site in one shared inbox, with ai suggested replies, saved answers and assignment to your team. whatsapp cloud api instagram api web chat saas tools", "pk": "Rs 4,999/mo", "us": "$39/mo"}, {"s": "boltpost", "n": "BoltPost", "c": "SaaS", "t": "Plan, write and schedule social posts with AI — in one calendar.", "k": "boltpost plan, write and schedule social posts with ai — in one calendar. a content calendar with an ai writer: draft captions, add images, approve and schedule to facebook, instagram and linkedin. facebook instagram linkedin saas tools", "pk": "Rs 2,999/mo", "us": "$19/mo"}, {"s": "boltcrm", "n": "BoltCRM", "c": "SaaS", "t": "A fast pipeline CRM with AI follow-up reminders.", "k": "boltcrm a fast pipeline crm with ai follow-up reminders. deals, contacts and a clean pipeline view, with ai that drafts follow-ups and reminds you which deals have gone quiet. gmail whatsapp google sheets saas tools", "pk": "Rs 3,999/mo", "us": "$29/mo"}, {"s": "boltforms", "n": "BoltForms", "c": "SaaS", "t": "Beautiful forms that score every lead with AI.", "k": "boltforms beautiful forms that score every lead with ai. build branded forms in minutes; every response is scored, tagged and sent to your crm, sheet or whatsapp. webhooks google sheets hubspot saas tools", "pk": "Rs 1,999/mo", "us": "$15/mo"}, {"s": "boltdesk", "n": "BoltDesk", "c": "SaaS", "t": "Helpdesk ticketing with AI-suggested answers from your docs.", "k": "boltdesk helpdesk ticketing with ai-suggested answers from your docs. email and chat tickets in one queue with slas, ai-suggested replies from your knowledge base and simple reports. email web chat slack saas tools", "pk": "Rs 4,999/mo", "us": "$39/mo"}, {"s": "boltinvoice", "n": "BoltInvoice", "c": "SaaS", "t": "Invoices, payment reminders and links — in PKR and USD.", "k": "boltinvoice invoices, payment reminders and links — in pkr and usd. create invoices in pkr or usd, send payment links and let automatic, polite reminders follow up until you're paid. stripe bank transfer jazzcash / easypaisa (manual) saas tools", "pk": "Rs 2,499/mo", "us": "$19/mo"}, {"s": "boltlinks", "n": "BoltLinks", "c": "SaaS", "t": "A link-in-bio page that sells — with a WhatsApp storefront.", "k": "boltlinks a link-in-bio page that sells — with a whatsapp storefront. one fast page for your bio with products, links and a whatsapp order button — plus simple click analytics. instagram tiktok whatsapp saas tools", "pk": "Rs 1,499/mo", "us": "$9/mo"}, {"s": "boltseo", "n": "BoltSEO Writer", "c": "SaaS", "t": "Briefs and drafts for articles that deserve to rank — with an editor step.", "k": "boltseo writer briefs and drafts for articles that deserve to rank — with an editor step. turn a keyword into a brief, outline and first draft, then edit with a checklist for facts, sources and internal links before publishing. wordpress google search console saas tools", "pk": "Rs 3,999/mo", "us": "$29/mo"}, {"s": "boltpulse", "n": "BoltPulse", "c": "SaaS", "t": "Dashboards from your store, ads and sheets — with AI summaries.", "k": "boltpulse dashboards from your store, ads and sheets — with ai summaries. connect shopify, meta ads and google sheets to see revenue, spend and orders in one place, with a weekly summary written in plain english. shopify meta ads google sheets saas tools", "pk": "Rs 4,999/mo", "us": "$39/mo"}, {"s": "boltbook", "n": "BoltBook", "c": "SaaS", "t": "Booking pages with reminders on WhatsApp and email.", "k": "boltbook booking pages with reminders on whatsapp and email. share a booking page, take appointments for your services and send reminders automatically to cut no-shows. google calendar whatsapp email saas tools", "pk": "Rs 2,499/mo", "us": "$19/mo"}, {"s": "prompt-library-pro", "n": "Prompt Library Pro", "c": "Kits", "t": "300 tested prompts for sales, marketing, ops, HR and finance.", "k": "prompt library pro 300 tested prompts for sales, marketing, ops, hr and finance. a searchable library of fill-in-the-bracket prompts organised by department, with tips on getting better output from any ai assistant. chatgpt claude gemini notion templates & kits", "pk": "Rs 1,999", "us": "$19"}, {"s": "n8n-starter-pack", "n": "n8n Starter Pack", "c": "Kits", "t": "15 beginner workflows to learn n8n by building real things.", "k": "n8n starter pack 15 beginner workflows to learn n8n by building real things. fifteen small, useful workflows with a guide for each — from form-to-sheet to your first ai step — so you learn n8n by shipping. n8n google sheets gmail openai templates & kits", "pk": "Rs 3,999", "us": "$29"}, {"s": "notion-business-os", "n": "Notion Business OS", "c": "Kits", "t": "Clients, projects, tasks, SOPs and finance — one connected Notion workspace.", "k": "notion business os clients, projects, tasks, sops and finance — one connected notion workspace. a ready workspace with linked databases for clients, projects, tasks, meetings, sops and a simple finance tracker. notion templates & kits", "pk": "Rs 2,999", "us": "$29"}, {"s": "automation-roi-calculator", "n": "Automation ROI Calculator", "c": "Kits", "t": "Rank repeated tasks by hours and money — know what to automate first.", "k": "automation roi calculator rank repeated tasks by hours and money — know what to automate first. a spreadsheet that turns your task list into hours and cost per month, setup payback and a clear priority order. excel google sheets templates & kits", "pk": "Rs 1,499", "us": "$15"}, {"s": "ai-agency-starter-kit", "n": "AI Agency Starter Kit", "c": "Kits", "t": "Offers, pricing, proposals and contracts for an AI automation agency.", "k": "ai agency starter kit offers, pricing, proposals and contracts for an ai automation agency. everything to package and sell automation work: productised offers, a 3-tier pricing builder, proposal and contract templates and an onboarding checklist. google docs word notion templates & kits", "pk": "Rs 4,999", "us": "$39"}, {"s": "cold-email-kit", "n": "Cold Email Kit", "c": "Kits", "t": "A 4-step sequence, 40 first lines and a deliverability checklist.", "k": "cold email kit a 4-step sequence, 40 first lines and a deliverability checklist. templates and rules for outbound that respects inboxes: sequences, subject lines, personalisation prompts and a deliverability checklist. google sheets any sequencer templates & kits", "pk": "Rs 2,499", "us": "$25"}, {"s": "sop-template-pack", "n": "SOP Template Pack", "c": "Kits", "t": "Turn messy know-how into clear SOPs your team actually follows.", "k": "sop template pack turn messy know-how into clear sops your team actually follows. an sop template, an interview script for experts, an ai prompt that structures transcripts and a testing method. google docs notion word templates & kits", "pk": "Rs 1,999", "us": "$19"}, {"s": "ecommerce-ai-kit", "n": "E-commerce AI Kit", "c": "Kits", "t": "Product descriptions, ad copy and support macros — prompts and templates.", "k": "e-commerce ai kit product descriptions, ad copy and support macros — prompts and templates. prompts and templates for product listings, ad variations, size guides and customer support replies — for shopify, daraz and amazon-style stores. chatgpt shopify google sheets templates & kits", "pk": "Rs 2,999", "us": "$25"}, {"s": "content-calendar-kit", "n": "Content Calendar Kit", "c": "Kits", "t": "90 days of content planned in a sheet — with prompts for every post.", "k": "content calendar kit 90 days of content planned in a sheet — with prompts for every post. a content calendar with pillars, formats and a prompt per post type, plus a simple tracker for what performed. google sheets notion templates & kits", "pk": "Rs 1,499", "us": "$15"}, {"s": "chatbot-script-library", "n": "Chatbot Script Library", "c": "Kits", "t": "Conversation flows for sales, support and booking bots — ready to adapt.", "k": "chatbot script library conversation flows for sales, support and booking bots — ready to adapt. tested conversation scripts and system prompts for common bot jobs, with guardrails and handoff wording. any chatbot builder n8n voiceflow templates & kits", "pk": "Rs 2,499", "us": "$25"}, {"s": "dfy-whatsapp-bot", "n": "WhatsApp Bot Setup", "c": "Done-for-You", "t": "We build and launch your WhatsApp sales or support bot.", "k": "whatsapp bot setup we build and launch your whatsapp sales or support bot. we connect the whatsapp business platform, write the knowledge base with you, build the bot and handoff, test it and train your team. whatsapp cloud api n8n openai done-for-you", "pk": "from Rs 49,999", "us": "from $499"}, {"s": "dfy-crm-automation", "n": "CRM + Automation Setup", "c": "Done-for-You", "t": "Your CRM configured, leads flowing in and follow-ups automated.", "k": "crm + automation setup your crm configured, leads flowing in and follow-ups automated. we set up your pipeline, import contacts, connect your lead sources and automate follow-ups and reminders. hubspot / boltcrm n8n meta lead ads done-for-you", "pk": "from Rs 59,999", "us": "from $599"}, {"s": "dfy-ai-website", "n": "AI-Ready Website Build", "c": "Done-for-You", "t": "A fast, modern website with chat agent, forms and analytics wired in.", "k": "ai-ready website build a fast, modern website with chat agent, forms and analytics wired in. a custom website built for speed and conversion, with your chat agent, lead forms and analytics connected from day one. html / webflow / wordpress n8n analytics done-for-you", "pk": "from Rs 79,999", "us": "from $899"}, {"s": "dfy-voice-agent", "n": "Voice Agent Setup", "c": "Done-for-You", "t": "Your AI receptionist scripted, connected to your calendar and live.", "k": "voice agent setup your ai receptionist scripted, connected to your calendar and live. we write the call script with you, set up the number, connect bookings and transfers, test real calls and go live. voice ai platform twilio google calendar done-for-you", "pk": "from Rs 89,999", "us": "from $999"}, {"s": "dfy-lead-system", "n": "Lead Generation System", "c": "Done-for-You", "t": "Landing page, lead form, AI scoring and instant follow-up — built for you.", "k": "lead generation system landing page, lead form, ai scoring and instant follow-up — built for you. a complete lead engine: a focused landing page, a smart form, ai scoring, crm records and an instant first reply. n8n openai meta lead ads crm done-for-you", "pk": "from Rs 69,999", "us": "from $699"}, {"s": "dfy-ecommerce-automation", "n": "E-commerce Automation Pack", "c": "Done-for-You", "t": "Orders, COD verification, stock alerts and reviews — automated for your store.", "k": "e-commerce automation pack orders, cod verification, stock alerts and reviews — automated for your store. we automate the busywork of your store: order logging, customer confirmations, cod checks, low-stock alerts and review requests. shopify / woocommerce whatsapp n8n done-for-you", "pk": "from Rs 59,999", "us": "from $599"}, {"s": "dfy-internal-ai", "n": "Internal AI Assistant", "c": "Done-for-You", "t": "A private assistant trained on your docs, in Slack or a web app.", "k": "internal ai assistant a private assistant trained on your docs, in slack or a web app. we organise your documents, connect them to a private assistant your team can ask, set permissions and train your team. openai / claude notion / drive slack done-for-you", "pk": "from Rs 99,999", "us": "from $1,199"}, {"s": "dfy-automation-audit", "n": "Automation Audit", "c": "Done-for-You", "t": "A 90-minute audit and a ranked roadmap of what to automate first.", "k": "automation audit a 90-minute audit and a ranked roadmap of what to automate first. we interview your team, map repeated work and give you a ranked roadmap with hours, cost and effort — yours to build or ours. google docs miro done-for-you", "pk": "from Rs 19,999", "us": "from $199"}, {"s": "dfy-content-engine", "n": "Content Engine Setup", "c": "Done-for-You", "t": "Calendar, AI drafting and scheduling — your content system, running.", "k": "content engine setup calendar, ai drafting and scheduling — your content system, running. we set up your content pillars, calendar, ai drafting in your voice, approval steps and scheduling. n8n openai boltpost / buffer done-for-you", "pk": "from Rs 49,999", "us": "from $499"}, {"s": "dfy-custom-saas", "n": "Custom SaaS MVP", "c": "Done-for-You", "t": "Your idea built as a working SaaS MVP — accounts, billing and dashboard.", "k": "custom saas mvp your idea built as a working saas mvp — accounts, billing and dashboard. we scope, design and build a focused mvp of your saas idea with user accounts, payments and an admin dashboard, ready for first customers. next.js / supabase stripe openai done-for-you", "pk": "from Rs 299,999", "us": "from $2,999"}];
  var doc = document.documentElement;
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* ---------- market (PKR / USD) ---------- */
  function market() { return doc.getAttribute('data-market') === 'pk' ? 'pk' : 'us'; }
  function setMarket(m) {
    doc.setAttribute('data-market', m);
    try { localStorage.setItem('bf-market', m); } catch (e) {}
    $$('[data-set-market]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-set-market') === m)); });
    document.dispatchEvent(new CustomEvent('bf:market'));
  }
  $$('[data-set-market]').forEach(function (b) { b.addEventListener('click', function () { setMarket(b.getAttribute('data-set-market')); }); });
  setMarket(market());

  /* ---------- header ---------- */
  var hd = $('.hd');
  var sticky = $('#sticky'), buy = $('#buy');
  function onScroll() {
    var y = window.scrollY;
    if (hd) hd.classList.toggle('on', y > 6);
    if (sticky && buy) sticky.classList.toggle('on', buy.getBoundingClientRect().bottom < 0);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  var burger = $('.burger');
  if (burger) burger.addEventListener('click', function () {
    var open = !doc.classList.contains('menu-open');
    doc.classList.toggle('menu-open', open);
    burger.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  });
  $$('.drawer a').forEach(function (a) { a.addEventListener('click', function () { doc.classList.remove('menu-open'); document.body.style.overflow = ''; }); });

  /* ---------- reveal on scroll ---------- */
  var io = 'IntersectionObserver' in window && !reduce ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  $$('.rv').forEach(function (el) {
    var sib = $$(':scope > .rv', el.parentElement);
    el.style.transitionDelay = Math.min(sib.indexOf(el), 5) * 70 + 'ms';
    if (io) io.observe(el); else el.classList.add('in');
  });

  /* ---------- spotlight follows the pointer ---------- */
  if (!reduce && window.matchMedia('(hover:hover)').matches) {
    document.addEventListener('pointermove', function (e) {
      var t = e.target.closest && e.target.closest('.spot');
      if (!t) return;
      var r = t.getBoundingClientRect();
      t.style.setProperty('--x', (e.clientX - r.left) + 'px');
      t.style.setProperty('--y', (e.clientY - r.top) + 'px');
    }, { passive: true });
  }

  /* ---------- hero console log ---------- */
  var clog = $('#clog');
  if (clog && !reduce) {
    var lines = JSON.parse(clog.getAttribute('data-log')), k = 0, sec = 1;
    var pad = function (n) { return (n < 10 ? '0' : '') + n; };
    setInterval(function () {
      if (document.hidden) return;
      k = (k + 1) % lines.length; sec += 2 + (k % 3);
      var li = document.createElement('li');
      li.innerHTML = '<span class="t">00:' + pad(Math.floor(sec / 60) % 60) + ':' + pad(sec % 60) + '</span><span class="s"></span><b></b>';
      li.children[1].textContent = lines[k][0]; li.children[2].textContent = lines[k][1];
      clog.insertBefore(li, clog.firstChild);
      while (clog.children.length > 4) clog.removeChild(clog.lastChild);
    }, 2600);
  }

  /* ---------- featured carousel ---------- */
  var car = $('#car');
  $$('[data-car]').forEach(function (b) {
    b.addEventListener('click', function () {
      if (!car) return;
      var card = car.firstElementChild, step = card ? card.getBoundingClientRect().width + 18 : 300;
      car.scrollBy({ left: step * Number(b.getAttribute('data-car')), behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  /* ---------- SaaS tabs ---------- */
  var tabs = $$('.saas-tabs [role="tab"]');
  function showTab(i) {
    tabs.forEach(function (t, j) { t.setAttribute('aria-selected', String(i === j)); t.tabIndex = i === j ? 0 : -1; });
    $$('.pane').forEach(function (p, j) { p.classList.toggle('on', i === j); });
  }
  tabs.forEach(function (t, i) {
    t.addEventListener('click', function () { showTab(i); });
    if (window.matchMedia('(hover:hover)').matches) t.addEventListener('mouseenter', function () { showTab(i); });
    t.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); var n = (i + (e.key === 'ArrowDown' ? 1 : -1) + tabs.length) % tabs.length; showTab(n); tabs[n].focus(); }
    });
  });

  /* ---------- shop: filter / search / sort ---------- */
  var grid = $('#grid');
  if (grid && $('#toolbar')) {
    var cards = $$('.card', grid), state = { cat: 'all', bill: 'all', q: '', sort: 'feat' };
    var params = new URLSearchParams(location.search);
    if (params.get('cat')) state.cat = params.get('cat');
    if (params.get('q')) state.q = params.get('q').toLowerCase();
    var q = $('#q'), sortSel = $('#sort');
    if (q && state.q) q.value = state.q;
    function apply(animate) {
      var n = 0;
      var sorted = cards.slice().sort(function (a, b) {
        var m = market(), pa = Number(a.getAttribute('data-' + m)), pb = Number(b.getAttribute('data-' + m));
        if (state.sort === 'low') return pa - pb;
        if (state.sort === 'high') return pb - pa;
        if (state.sort === 'az') return a.getAttribute('data-name').localeCompare(b.getAttribute('data-name'));
        return Number(a.getAttribute('data-i')) - Number(b.getAttribute('data-i'));
      });
      sorted.forEach(function (c) {
        var hay = c.getAttribute('data-name') + ' ' + c.textContent.toLowerCase();
        var show = (state.cat === 'all' || c.getAttribute('data-cat') === state.cat) && (state.bill === 'all' || c.getAttribute('data-bill') === state.bill) && (!state.q || hay.indexOf(state.q) > -1);
        c.hidden = !show; grid.appendChild(c);
        if (show) { n++; if (animate && !reduce) { c.classList.remove('show'); void c.offsetWidth; c.classList.add('show'); c.style.animationDelay = Math.min(n, 12) * 25 + 'ms'; } }
      });
      $('#count').textContent = n;
      $('#empty').hidden = n > 0;
      $$('.chips .chip').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-cat') === state.cat); });
      $$('.seg [data-bill]').forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-bill') === state.bill); });
      var u = new URL(location.href);
      state.cat === 'all' ? u.searchParams.delete('cat') : u.searchParams.set('cat', state.cat);
      state.q ? u.searchParams.set('q', state.q) : u.searchParams.delete('q');
      history.replaceState(null, '', u.pathname + u.search);
    }
    $$('.chips .chip').forEach(function (b) { b.addEventListener('click', function () { state.cat = b.getAttribute('data-cat'); apply(true); }); });
    $$('.seg [data-bill]').forEach(function (b) { b.addEventListener('click', function () { state.bill = b.getAttribute('data-bill'); apply(true); }); });
    if (q) q.addEventListener('input', function () { state.q = q.value.trim().toLowerCase(); apply(false); });
    if (sortSel) sortSel.addEventListener('change', function () { state.sort = sortSel.value; apply(true); });
    document.addEventListener('bf:market', function () { if (state.sort === 'low' || state.sort === 'high') apply(false); });
    $('#clear').addEventListener('click', function () { state = { cat: 'all', bill: 'all', q: '', sort: state.sort }; if (q) q.value = ''; apply(true); });
    apply(false);
  }

  /* ---------- search palette ( / or ⌘K ) ---------- */
  var sx = $('#sx'), sq = $('#sx-q'), list = $('#sx-list'), sel = 0, results = [];
  var root = (function () { var s = $('script[src*="assets/site.js"]'); return s ? s.getAttribute('src').replace('assets/site.js', '') : ''; })();
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function render() {
    var v = sq.value.trim().toLowerCase(), words = v.split(/\s+/).filter(Boolean);
    results = INDEX.filter(function (p) { return words.every(function (w) { return p.k.indexOf(w) > -1; }); }).slice(0, v ? 12 : 8);
    sel = 0;
    if (!results.length) { list.innerHTML = '<li class="none">No products match “' + esc(v) + '”.</li>'; return; }
    var m = market();
    list.innerHTML = results.map(function (p, i) {
      return '<li role="option"' + (i === 0 ? ' class="on" aria-selected="true"' : '') + '><a href="' + root + 'products/' + p.s + '.html"><b><span class="c">' + esc(p.c) + '</span>' + esc(p.n) + '</b><small>' + esc(p.t) + '</small><span>' + esc(m === 'pk' ? p.pk : p.us) + '</span></a></li>';
    }).join('');
  }
  function move(d) {
    var items = $$('li[role="option"]', list); if (!items.length) return;
    items[sel].classList.remove('on'); items[sel].removeAttribute('aria-selected');
    sel = (sel + d + items.length) % items.length;
    items[sel].classList.add('on'); items[sel].setAttribute('aria-selected', 'true'); items[sel].scrollIntoView({ block: 'nearest' });
  }
  var lastFocus = null;
  function openSearch() { if (!sx) return; lastFocus = document.activeElement; sx.hidden = false; document.body.style.overflow = 'hidden'; sq.value = ''; render(); setTimeout(function () { sq.focus(); }, 10); }
  function closeSearch() { if (!sx || sx.hidden) return; sx.hidden = true; document.body.style.overflow = ''; if (lastFocus) lastFocus.focus(); }
  $$('[data-open-search]').forEach(function (b) { b.addEventListener('click', openSearch); });
  $$('[data-close-search]').forEach(function (b) { b.addEventListener('click', closeSearch); });
  if (sq) {
    sq.addEventListener('input', render);
    sq.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); move(1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); move(-1); }
      else if (e.key === 'Enter') { var a = $('li.on a', list); if (a) location.href = a.href; }
    });
  }
  document.addEventListener('keydown', function (e) {
    var tag = (e.target.tagName || '').toLowerCase(), typing = tag === 'input' || tag === 'textarea' || tag === 'select' || e.target.isContentEditable;
    if ((e.key === '/' && !typing) || ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === 'k')) { e.preventDefault(); openSearch(); }
    if (e.key === 'Escape') { closeSearch(); if (doc.classList.contains('menu-open') && burger) burger.click(); }
  });
})();
