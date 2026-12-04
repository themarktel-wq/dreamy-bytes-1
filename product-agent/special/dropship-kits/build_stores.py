"""python3 build_stores.py -> dist/<slug>.html (three ready-made single-file dropshipping stores)"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = open(f'{HERE}/store_template.html', encoding='utf-8').read()

def P(id, name, price, kind, cat, short, desc, bullets, specs):
    return dict(id=id, name=name, price=price, compare=0, kind=kind, cat=cat, short=short, desc=desc, bullets=bullets, specs=specs)

POL = lambda brand, email: {
 'shipping': f"""Processing: orders are prepared within 2-3 business days.
Delivery: most orders arrive within 7-15 business days after dispatch, depending on your location. You get a tracking link by email as soon as your order ships.
Shipping cost: shown at checkout. Orders above the free-shipping amount shown in our cart ship free.
Delays: customs, carrier and weather delays can happen. If your order is late, write to {email} and we will check with the carrier and keep you updated.
Wrong address: tell us at once. We can change it only before the order ships.
(Edit these times to match your real supplier before you publish.)""",
 'returns': f"""You can ask for a return or refund within 30 days of delivery if the item arrives damaged, faulty or not as described, or if you simply change your mind (unused, in original condition).
How: email {email} with your order number and, for a problem, a photo. We reply within 1-2 business days.
Damaged or wrong item: we send a replacement or refund you, your choice, and you do not need to send it back.
Change of mind: we refund the item price once we receive the return. Return postage for a change of mind is paid by the customer.
Refunds go back to the original payment method and can take 5-10 business days to appear.
(Edit to fit your own policy and local consumer law.)""",
 'privacy': f"""We collect the details you give us at checkout (name, email, address, order) to process and deliver your order and to answer your questions. We do not sell your personal data. Payments are handled by our payment provider; we do not store card numbers. You can ask us to see or delete your data by emailing {email}.
(This is a starting draft, not legal advice. Check the rules where you operate and list any tools you use, such as analytics or email software.)""",
 'terms': f"""By ordering from {brand} you agree to these terms. Prices are shown in the store currency and may change. We may cancel and refund an order we cannot fulfil. Product descriptions and images are for guidance; colours may vary slightly. Our liability is limited to the amount you paid for the order, to the extent the law allows.
(This is a starting draft, not legal advice. Have it reviewed for your country.)"""}

FAQ = lambda extra: [
 ('How long does delivery take?', 'Orders are prepared in 2-3 business days and most arrive 7-15 business days after dispatch. You get a tracking link as soon as it ships.'),
 ('Can I return something?', 'Yes. Within 30 days of delivery, tell us and we will sort a refund or replacement. Damaged or wrong items are always on us. See the Returns policy for details.'),
 ('Do you ship to my country?', 'We ship to most countries. Shipping options and any taxes are shown at checkout before you pay.'),
 ('How do I track my order?', 'We email a tracking number when your order ships. Tracking can take 24-48 hours to start updating.'),
 extra,
 ('Who do I contact if something is wrong?', 'Email us at the address in the footer. A real person answers within 1-2 business days.')]

STORES = []
STORES.append(dict(slug='pawpal-pet-store', brand='PawPal', tagline='Everyday gear for happy dogs and cats', accent='#e8590c', accent2='#fcc419', currency='$', announcement='Free shipping over $50  |  30-day returns  |  Tracked delivery', freeShipFrom=50, email='hello@pawpal.example', hours='Replies within 1-2 business days',
 hero=dict(h1='Walks, trips and mealtimes made easier.', sub='Smart everyday pet gear picked to solve small daily annoyances: leaky bottles, fur on everything, messy feeding. Simple, useful, fairly priced.', cta='Shop pet favourites'),
 trust=[['Tracked shipping', 'Tracking link on every order'], ['30-day returns', 'Damaged or wrong? We fix it'], ['Secure checkout', 'Payments by your chosen provider'], ['Real support', 'A person replies in 1-2 days']],
 shopTitle='Pet favourites', shopSub='Eight everyday problem-solvers for walks, travel, grooming and feeding.',
 about='We pick useful gear for people who treat their pets like family. Every product here has to solve a real, everyday annoyance and be honest about what it is and what it is not.',
 why=[['Problem-first picks', 'Each item fixes one daily annoyance, shown clearly on its page.'], ['Honest descriptions', 'Real sizes and materials. No wild claims.'], ['Easy returns', 'If it is not right, tell us. We will fix it.']],
 deliveryNote='Ships in 2-3 business days. Tracked delivery.', checkoutUrl='', editor=True,
 products=[
  P('p1', 'Foldable Travel Water Bottle', 24.9, 'bottle', 'Travel', 'Leak-resistant bottle with a flip-out bowl.', 'A leak-resistant bottle with a built-in flip-out drinking bowl, so water for your dog is always one hand away on walks, hikes and car rides.', ['Built-in bowl flips out and tucks back in', 'Lock cap helps stop drips in a bag', 'Easy to rinse and refill'], ['Capacity about 500 ml', 'Food-grade plastic', 'Colours may vary']),
  P('p2', 'Reusable Pet Hair Lint Roller', 19.9, 'roller', 'Grooming', 'Lifts pet hair from sofas and clothes. No refills.', 'A reusable roller that lifts pet hair from sofas, beds and clothes. Rinse the roller and use it again, with no sticky sheets to buy.', ['Reusable: rinse and dry', 'Works on fabric and upholstery', 'Comfortable handle'], ['Roller width about 12 cm', 'Rinse and air dry']),
  P('p3', 'Self-Cleaning Slicker Brush', 21.9, 'brush', 'Grooming', 'One press releases hair from the bristles.', 'A slicker brush with a button that retracts the bristles so collected hair slides off in one go. Quicker, tidier brushing sessions.', ['One-press hair release', 'Fine bristles for everyday brushing', 'Non-slip comfortable grip'], ['Suits most coats', 'Brush gently, never press hard']),
  P('p4', 'Collapsible Silicone Travel Bowl Set', 14.9, 'bowl', 'Travel', 'Two foldable bowls with a clip for your bag.', 'Two silicone bowls that fold flat and clip to a bag, for water and snacks on trips, hikes and visits.', ['Folds flat to save space', 'Carabiner clip included', 'Easy to wash'], ['Set of 2', 'Silicone, BPA-free']),
  P('p5', 'Soft-Side Pet Carrier Bag', 49.9, 'carrier', 'Travel', 'Lightweight carrier with mesh windows.', 'A lightweight soft-sided carrier with mesh windows, a padded shoulder strap and a removable washable mat, made for short trips and vet visits.', ['Mesh windows for airflow', 'Padded strap, top and side handles', 'Removable washable mat'], ['Check size guide for your pet', 'Not for airline use unless approved by the airline']),
  P('p6', 'Slow-Feeder Lick Mat', 16.9, 'mat', 'Feeding', 'Textured mat that makes mealtime last longer.', 'A textured silicone mat you can spread food or treats on. It slows eating and gives pets a calm, engaging mealtime activity.', ['Textured surface for slow licking', 'Suction cups hold it in place', 'Dishwasher-friendly'], ['Silicone', 'Supervise pets while they use it']),
  P('p7', 'Leash and Bag Wall Hooks', 17.9, 'hooks', 'Home', 'Keep the leash, bags and keys in one place.', 'A wall rack with hooks for leash, harness, poop bags and keys, so everything for the walk is by the door.', ['Four sturdy hooks', 'Clean modern look', 'Screws or adhesive mounting'], ['Mounting kit included', 'Check wall type before mounting']),
  P('p8', 'Raised Feeding Stand', 29.9, 'stand', 'Feeding', 'Lifts bowls to a comfortable height.', 'A raised stand with two bowls that lifts mealtime to a comfortable height and keeps the floor cleaner.', ['Non-slip feet', 'Two stainless-steel bowls', 'Easy to wipe clean'], ['Pick a height for your pet', 'Assembly required'])],
 faq=FAQ(('Are the products safe for my pet?', 'We choose pet-safe materials and describe each product honestly. Always supervise your pet with new items and stop using anything that looks worn.'))))
STORES.append(dict(slug='nestwise-home-store', brand='NestWise', tagline='Calm, organised homes without the clutter', accent='#2f7d5b', accent2='#e0a458', currency='$', announcement='Free shipping over $60  |  30-day returns  |  Tracked delivery', freeShipFrom=60, email='hello@nestwise.example', hours='Replies within 1-2 business days',
 hero=dict(h1='A tidier home in a weekend.', sub='Simple storage and organising pieces that fix the messy corners: drawers, cables, shoes, fridge and the space under the sink.', cta='Shop organisers'),
 trust=[['Tracked shipping', 'Tracking link on every order'], ['30-day returns', 'Damaged or wrong? We fix it'], ['Secure checkout', 'Payments by your chosen provider'], ['Real support', 'A person replies in 1-2 days']],
 shopTitle='Organise every corner', shopSub='Eight practical pieces for the places that always get messy.',
 about='We pick storage that is useful, good-looking and easy to use. Measure your space, pick a piece, and be done in minutes.',
 why=[['Fits real homes', 'Sizes are listed clearly so you can measure first.'], ['Easy setup', 'No tools or tricky assembly on most items.'], ['Honest returns', 'If it does not fit, tell us. We will help.']],
 deliveryNote='Ships in 2-3 business days. Tracked delivery.', checkoutUrl='', editor=True,
 products=[
  P('p1', 'Adjustable Drawer Dividers (4 pack)', 18.9, 'organizer', 'Drawers', 'Expandable dividers for tidy drawers.', 'Four expandable dividers that split any drawer into neat zones for utensils, socks, office bits and more.', ['Expands to fit most drawers', 'No tools needed', 'Keeps items from sliding around'], ['Set of 4', 'Adjustable length']),
  P('p2', 'Cable Management Box', 21.9, 'cable', 'Desk and tech', 'Hides power strips and tangled cables.', 'A vented box that hides a power strip and cable tangle, with slots for cables to exit neatly.', ['Hides power strip and plugs', 'Vented design', 'Cable slots on both sides'], ['Check strip size before ordering']),
  P('p3', 'Stackable Shelf Organiser', 34.9, 'shelf', 'Kitchen', 'Doubles cupboard shelf space.', 'A sturdy stackable shelf that adds a second level in cupboards and pantries.', ['Adds a second level', 'Sturdy metal frame', 'Easy to assemble'], ['Measure inner cupboard height']),
  P('p4', 'Over-the-Door Hook Rack', 15.9, 'hooks', 'Entryway', 'Extra hooks without drilling.', 'A rack that hangs over a standard door and gives extra hooks for coats, bags and towels without drilling.', ['No drilling', 'Several sturdy hooks', 'Slim fit'], ['Fits most standard doors']),
  P('p5', 'Under-Sink Organiser', 29.9, 'shelf', 'Bathroom', 'Uses the awkward space under the sink.', 'A two-tier organiser that works around the pipes and turns the space under the sink into usable storage.', ['Two-tier design', 'Fits around plumbing', 'Wipe-clean surface'], ['Measure width and height first']),
  P('p6', 'Fridge Storage Bins (set of 6)', 24.9, 'organizer', 'Kitchen', 'Clear bins that keep the fridge tidy.', 'Six clear stackable bins with handles that group food by type, so you can find things and stop forgetting leftovers.', ['Clear, so you see what you have', 'Stackable with handles', 'Easy to wash'], ['Set of 6', 'BPA-free']),
  P('p7', 'Shoe Storage Rack', 32.9, 'shelf', 'Entryway', 'Neat shoe storage for the hallway.', 'A slim multi-tier rack that keeps shoes off the floor and by the door.', ['Slim hallway-friendly design', 'Holds several pairs', 'Simple assembly'], ['Check capacity on the product page']),
  P('p8', 'Hanging Closet Shelf Set', 19.9, 'hooks', 'Wardrobe', 'Turns hanging space into extra shelves.', 'A hanging shelf set that adds fold-and-stack space inside a wardrobe, handy for jumpers and accessories.', ['Uses vertical hanging space', 'Foldable when not in use', 'Fits most rails'], ['Not for heavy items'])],
 faq=FAQ(('Will it fit my space?', 'Every product lists its size. Measure your drawer, shelf or door first and compare. If it does not fit, our return policy has you covered.'))))
STORES.append(dict(slug='deskcraft-wfh-store', brand='DeskCraft', tagline='A better desk for working from home', accent='#4f46e5', accent2='#22d3ee', currency='$', announcement='Free shipping over $60  |  30-day returns  |  Tracked delivery', freeShipFrom=60, email='hello@deskcraft.example', hours='Replies within 1-2 business days',
 hero=dict(h1='Make your desk a place you want to work at.', sub='Useful, good-looking desk gear for remote workers and students: stands, lamps, mats and cable fixes that make the setup feel comfortable and tidy.', cta='Shop desk gear'),
 trust=[['Tracked shipping', 'Tracking link on every order'], ['30-day returns', 'Damaged or wrong? We fix it'], ['Secure checkout', 'Payments by your chosen provider'], ['Real support', 'A person replies in 1-2 days']],
 shopTitle='Desk essentials', shopSub='Eight upgrades for a tidier, more comfortable workspace.',
 about='We pick gear that makes a desk feel better to use every day. No gimmicks: just thoughtful basics, described honestly.',
 why=[['Everyday useful', 'Things you use daily, not novelty items.'], ['Honest specs', 'Sizes and materials are listed clearly.'], ['Easy returns', 'Not right? Tell us and we will sort it.']],
 deliveryNote='Ships in 2-3 business days. Tracked delivery.', checkoutUrl='', editor=True,
 products=[
  P('p1', 'Adjustable Laptop Stand', 34.9, 'stand', 'Setup', 'Raises your laptop to eye level.', 'A foldable aluminium stand that raises a laptop to a comfortable viewing height and improves airflow.', ['Adjustable height', 'Folds flat for travel', 'Non-slip pads'], ['Fits most laptops', 'Check max weight']),
  P('p2', 'Large Desk Mat', 24.9, 'mat', 'Setup', 'A smooth surface for mouse and keyboard.', 'A large non-slip desk mat that protects the desk and gives your mouse a smooth surface.', ['Large size covers keyboard and mouse', 'Non-slip base', 'Wipe clean'], ['Approx. 80 x 40 cm']),
  P('p3', 'LED Desk Lamp', 29.9, 'lamp', 'Lighting', 'Adjustable lamp with several brightness levels.', 'A slim LED lamp with adjustable brightness and colour temperature for work and study.', ['Several brightness levels', 'Warm to cool light', 'Flexible neck'], ['USB powered', 'Adapter may not be included, check listing']),
  P('p4', 'Cable Clips (10 pack)', 9.9, 'cable', 'Tidy', 'Keep cables where you want them.', 'Self-adhesive clips that hold charging and monitor cables in place on the desk edge.', ['Self-adhesive', 'Fits common cable sizes', 'Keeps cables from falling'], ['Set of 10']),
  P('p5', 'Adjustable Phone Holder', 14.9, 'holder', 'Setup', 'Keeps your phone visible at a good angle.', 'A stable phone stand with an adjustable angle, for video calls, recipes and watching while you work.', ['Adjustable angle', 'Stable base', 'Works with most phones'], ['Check phone case thickness']),
  P('p6', 'Under-Desk Footrest', 39.9, 'footrest', 'Comfort', 'A raised, adjustable place for your feet.', 'An adjustable footrest that gives you a comfortable place to rest your feet at your desk.', ['Adjustable angle', 'Non-slip surface', 'Sturdy build'], ['Check dimensions for your desk']),
  P('p7', 'Monitor Riser with Storage', 27.9, 'shelf', 'Tidy', 'Lifts the screen and adds a storage shelf.', 'A riser that lifts your monitor to eye level and gives you a shelf underneath for the keyboard and notebooks.', ['Raises monitor height', 'Storage space underneath', 'Sturdy surface'], ['Check weight limit']),
  P('p8', 'Desk Organiser Set', 22.9, 'organizer', 'Tidy', 'Compartments for pens, notes and small items.', 'A multi-compartment organiser that keeps pens, notes, chargers and small items within reach.', ['Several compartments', 'Compact footprint', 'Easy to clean'], ['Set of compartments'])],
 faq=FAQ(('Will it fit my desk and laptop?', 'Each product lists its dimensions and limits. Measure your desk and check your laptop size first. If it does not fit, you can return it within 30 days.'))))

os.makedirs(f'{HERE}/dist', exist_ok=True)
for s in STORES:
    s['policies'] = POL(s['brand'], s['email'])
    cfg = json.dumps(s, ensure_ascii=False).replace('</', '<\\/')
    html = TPL.replace('__CFG__', cfg).replace('__TITLE__', f"{s['brand']} | {s['tagline']}").replace('__DESC__', s['tagline'])
    open(f"{HERE}/dist/{s['slug']}.html", 'w', encoding='utf-8').write(html)
    print(s['slug'], round(len(html) / 1024), 'KB')
