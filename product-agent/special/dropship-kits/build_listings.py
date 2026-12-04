"""python3 build_listings.py -> dist/listings/shopify-products-60.csv (+ README). 60 ready product listings in Shopify's import format."""
import csv, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
# (name, price, tags, b1, b2, b3, great_for, spec)
G = {
 'Pet supplies': [
  ('Foldable Travel Water Bottle for Dogs', 24.90, 'dog,travel,water', 'Built-in bowl flips out and tucks away', 'Lock cap helps stop drips in a bag', 'Easy to rinse and refill', 'walks, hikes and car rides', 'About 500 ml, food-grade plastic'),
  ('Reusable Pet Hair Lint Roller', 19.90, 'pet hair,cleaning,sofa', 'Reusable: rinse and dry', 'Works on sofas, beds and clothes', 'No sticky sheets to buy', 'homes with shedding pets', 'Roller width about 12 cm'),
  ('Self-Cleaning Slicker Brush', 21.90, 'grooming,brush,dog,cat', 'One press releases collected hair', 'Fine bristles for everyday brushing', 'Comfortable non-slip grip', 'regular home grooming', 'Brush gently; suits most coats'),
  ('Collapsible Silicone Bowl Set', 14.90, 'travel,bowl,dog', 'Folds flat to save space', 'Carabiner clip for your bag', 'Easy to wash', 'trips, hikes and visits', 'Set of 2, silicone'),
  ('Soft-Side Pet Carrier Bag', 49.90, 'carrier,cat,small dog', 'Mesh windows for airflow', 'Padded strap and handles', 'Removable washable mat', 'vet visits and short trips', 'Check the size guide for your pet'),
  ('Slow-Feeder Lick Mat', 16.90, 'feeding,mat,dog', 'Textured surface slows eating', 'Suction cups hold it in place', 'Dishwasher-friendly silicone', 'calm, longer mealtimes', 'Supervise your pet while using'),
  ('Leash and Bag Wall Hooks', 17.90, 'leash,hooks,organiser', 'Four sturdy hooks', 'Keeps walk gear by the door', 'Screw or adhesive mounting', 'hallways and entryways', 'Mounting kit included'),
  ('Raised Pet Feeding Stand', 29.90, 'feeding,stand,bowls', 'Lifts bowls to a comfortable height', 'Non-slip feet', 'Two removable stainless bowls', 'neater mealtimes', 'Choose a height for your pet'),
  ('Pet Travel Seat Cover', 34.90, 'car,seat cover,dog', 'Protects the back seat from fur and mud', 'Non-slip backing', 'Machine washable', 'car trips with dogs', 'Check seat width before ordering'),
  ('Glow-in-the-Dark Dog Ball', 9.90, 'toy,dog,ball', 'Charges in light, glows in the dark', 'Bouncy and durable', 'Sized for easy carrying', 'evening play', 'Supervise play; replace if damaged')],
 'Home organising': [
  ('Adjustable Drawer Dividers (4 pack)', 18.90, 'drawer,organiser,storage', 'Expands to fit most drawers', 'No tools needed', 'Stops items sliding around', 'kitchen, bedroom and office drawers', 'Set of 4, adjustable length'),
  ('Stackable Shelf Organiser', 34.90, 'shelf,cupboard,storage', 'Adds a second level', 'Sturdy metal frame', 'Easy to assemble', 'cupboards and pantries', 'Measure inner height first'),
  ('Over-the-Door Hook Rack', 15.90, 'hooks,door,entryway', 'No drilling', 'Several sturdy hooks', 'Slim fit', 'coats, bags and towels', 'Fits most standard doors'),
  ('Under-Sink Organiser', 29.90, 'bathroom,kitchen,storage', 'Two-tier design', 'Fits around plumbing', 'Wipe-clean surface', 'under-sink cabinets', 'Measure width and height'),
  ('Fridge Storage Bins (set of 6)', 24.90, 'fridge,kitchen,bins', 'Clear, so you see what you have', 'Stackable with handles', 'Easy to wash', 'fridge and pantry shelves', 'Set of 6, BPA-free'),
  ('Slim Shoe Storage Rack', 32.90, 'shoes,rack,hallway', 'Slim hallway-friendly design', 'Holds several pairs', 'Simple assembly', 'entryways and wardrobes', 'Check capacity on the page'),
  ('Hanging Closet Shelf Set', 19.90, 'wardrobe,shelf,closet', 'Uses vertical hanging space', 'Folds when not in use', 'Fits most rails', 'jumpers and accessories', 'Not for heavy items'),
  ('Magnetic Spice Jar Set', 27.90, 'spice,kitchen,magnet', 'Sticks to the fridge or a metal board', 'Clear lids show contents', 'Frees up cupboard space', 'small kitchens', 'Set of 6 jars'),
  ('Cable Management Box', 21.90, 'cable,desk,tidy', 'Hides power strip and plugs', 'Vented design', 'Cable slots on both sides', 'living rooms and desks', 'Check strip size first'),
  ('Laundry Basket with Handles', 22.90, 'laundry,basket,home', 'Collapsible for storage', 'Sturdy handles', 'Breathable sides', 'bedrooms and bathrooms', 'About 50 litre capacity')],
 'Desk and office': [
  ('Adjustable Laptop Stand', 34.90, 'laptop,stand,desk', 'Adjustable height', 'Folds flat for travel', 'Non-slip pads', 'home offices and travel', 'Fits most laptops'),
  ('Large Desk Mat', 24.90, 'desk mat,mouse pad', 'Covers keyboard and mouse area', 'Non-slip base', 'Wipe clean', 'desks and gaming setups', 'About 80 x 40 cm'),
  ('LED Desk Lamp', 29.90, 'lamp,lighting,desk', 'Several brightness levels', 'Warm to cool light', 'Flexible neck', 'work and study', 'USB powered'),
  ('Cable Clips (10 pack)', 9.90, 'cable,clips,desk', 'Self-adhesive', 'Fits common cable sizes', 'Keeps cables from falling', 'desk edges and walls', 'Set of 10'),
  ('Adjustable Phone Holder', 14.90, 'phone,stand,desk', 'Adjustable angle', 'Stable base', 'Works with most phones', 'video calls and recipes', 'Check case thickness'),
  ('Under-Desk Footrest', 39.90, 'footrest,desk,comfort', 'Adjustable angle', 'Non-slip surface', 'Sturdy build', 'long desk sessions', 'Check dimensions for your desk'),
  ('Monitor Riser with Storage', 27.90, 'monitor,riser,shelf', 'Raises monitor height', 'Storage space underneath', 'Sturdy surface', 'tidy workspaces', 'Check weight limit'),
  ('Desk Organiser Set', 22.90, 'organiser,pens,desk', 'Several compartments', 'Compact footprint', 'Easy to clean', 'pens, notes and chargers', 'Set of compartments'),
  ('Wireless Keyboard and Mouse Combo', 36.90, 'keyboard,mouse,wireless', 'Quiet keys', 'Compact layout', 'Long battery life per charge or battery set', 'home offices', 'Check receiver and battery details'),
  ('Webcam Cover Slider (3 pack)', 5.90, 'webcam,privacy', 'Slides open and closed', 'Ultra-thin', 'Self-adhesive', 'laptops and monitors', 'Set of 3')],
 'Kitchen': [
  ('Silicone Food Storage Bags (set of 4)', 19.90, 'kitchen,storage,reusable', 'Reusable and washable', 'Leak-resistant seal', 'Freezer and microwave friendly', 'meal prep and lunches', 'Set of 4, food-grade silicone'),
  ('Collapsible Silicone Lunch Box', 22.90, 'lunch,box,commute', 'Folds flat when empty', 'Leak-resistant lid', 'Easy to wash', 'commuters and school', 'Check capacity on the page'),
  ('Vegetable Chopper with Container', 21.90, 'chopper,kitchen,prep', 'Several blade options', 'Catches pieces in a container', 'Easy to clean', 'quick prep', 'Handle with care, blades are sharp'),
  ('Oil Spray Bottle for Cooking', 11.90, 'oil,spray,kitchen', 'Even, fine spray', 'Refillable', 'Helps control portions', 'salads, air-frying and baking', 'About 200 ml glass'),
  ('Dish Drying Rack, Foldable', 26.90, 'dish rack,kitchen', 'Folds flat', 'Drip tray included', 'Holds plates and cups', 'small kitchens', 'Check size for your sink'),
  ('Digital Kitchen Scale', 16.90, 'scale,baking,kitchen', 'Accurate to 1 g', 'Easy-wipe surface', 'Tare button', 'baking and portions', 'Batteries may be needed'),
  ('Reusable Beeswax Wraps', 14.90, 'wraps,food,eco', 'Washable and reusable', 'Moulds around bowls', 'Alternative to cling film', 'covering food', 'Hand wash in cool water'),
  ('Garlic Press, Stainless Steel', 12.90, 'garlic,press,kitchen', 'Presses with little effort', 'Easy to clean', 'Sturdy build', 'everyday cooking', 'Dishwasher-safe, check care note'),
  ('Insulated Water Bottle (750 ml)', 24.90, 'bottle,insulated,drink', 'Keeps drinks cold or hot for hours*', 'Leak-resistant lid', 'Fits most cup holders', 'gym, commute and travel', '*Times vary by conditions'),
  ('Silicone Pot Holders (pair)', 9.90, 'kitchen,pot holder', 'Heat-resistant', 'Non-slip grip', 'Easy to wash', 'handling hot cookware', 'Check heat limit on the page')],
 'Travel': [
  ('Packing Cubes (set of 6)', 24.90, 'travel,packing,luggage', 'Compress and separate clothes', 'Breathable mesh panels', 'Different sizes in the set', 'suitcases and backpacks', 'Set of 6'),
  ('Neck Pillow, Memory Foam', 19.90, 'travel,pillow,neck', 'Soft supportive foam', 'Washable cover', 'Clip to a bag when not in use', 'flights and car trips', 'Not medical equipment'),
  ('Universal Travel Adapter', 18.90, 'travel,adapter,charger', 'Several plug types', 'USB ports', 'Compact', 'trips abroad', 'Check power ratings for your devices'),
  ('Travel Toiletry Bag, Hanging', 17.90, 'toiletry,bag,travel', 'Hangs on a hook', 'Several compartments', 'Water-resistant fabric', 'hotels and gyms', 'Check dimensions'),
  ('Luggage Scale, Digital', 8.90, 'luggage,scale,travel', 'Quick reading', 'Compact', 'Helps avoid airport surprises', 'packing at home', 'Batteries may be needed'),
  ('Passport Holder with Card Slots', 12.90, 'passport,wallet,travel', 'Holds passport and cards', 'Slim', 'Easy to reach in a bag', 'trips abroad', 'Check size for your passport'),
  ('Foldable Backpack, Daypack', 21.90, 'backpack,foldable,travel', 'Folds into its own pocket', 'Lightweight', 'Handy for day trips', 'sightseeing', 'Check capacity'),
  ('Silicone Travel Bottles (set)', 11.90, 'travel,bottles,toiletry', 'Squeezable and refillable', 'Leak-resistant caps', 'Carry-on friendly sizes', 'carry-on toiletries', 'Check airline liquid rules'),
  ('Compression Socks for Travel', 15.90, 'socks,travel,comfort', 'Snug, comfortable fit', 'Breathable fabric', 'Various sizes', 'long trips', 'Not medical equipment'),
  ('Portable Power Bank, 10,000 mAh', 26.90, 'power bank,charger', 'Charges phones on the go', 'Two ports', 'Slim body', 'travel and daily use', 'Check airline rules for power banks')],
 'Car and outdoors': [
  ('Car Phone Mount', 16.90, 'car,phone,mount', 'Holds a phone at eye level', 'Adjustable arm', 'Quick to attach', 'navigation and calls', 'Follow local rules for phone use'),
  ('Car Seat Gap Organiser', 14.90, 'car,organiser,seat', 'Fills the gap beside the seat', 'Pockets for small items', 'Easy fit', 'keys, cards and phones', 'Check seat type'),
  ('Trunk Organiser, Foldable', 29.90, 'car,trunk,organiser', 'Compartments for groceries', 'Folds flat', 'Non-slip bottom', 'shopping and trips', 'Check boot size'),
  ('Windscreen Sun Shade', 13.90, 'car,sun shade', 'Reflects sunlight', 'Folds compactly', 'Fits most cars', 'hot days', 'Measure your windscreen'),
  ('Portable Tyre Inflator', 39.90, 'car,tyre,inflator', 'Compact and rechargeable', 'Digital pressure display', 'Handy for emergencies', 'cars and bikes', 'Follow the manual and safety notes'),
  ('Microfibre Car Cleaning Cloths (6)', 11.90, 'car,cleaning,cloth', 'Soft, lint-free', 'Absorbent', 'Machine washable', 'interior and exterior', 'Pack of 6'),
  ('Collapsible Camping Cup Set', 12.90, 'camping,cup,outdoor', 'Folds flat', 'Lightweight', 'Clip for your pack', 'camping and hiking', 'Set of 2'),
  ('Compact Picnic Blanket', 23.90, 'picnic,blanket,outdoor', 'Water-resistant backing', 'Folds small', 'Carry strap', 'parks and beaches', 'Check size'),
  ('Headlamp, Rechargeable', 19.90, 'headlamp,camping,light', 'Several light modes', 'Adjustable strap', 'USB rechargeable', 'camping and night walks', 'Check battery run-time'),
  ('Dry Bag, 10 litre', 15.90, 'dry bag,outdoor,water', 'Roll-top seal', 'Keeps gear dry in splashes', 'Light and durable', 'boating and beach days', 'Not for full submersion unless stated')]}
COLS = ['Handle', 'Title', 'Body (HTML)', 'Vendor', 'Product Category', 'Type', 'Tags', 'Published', 'Option1 Name', 'Option1 Value', 'Variant SKU', 'Variant Grams', 'Variant Inventory Tracker', 'Variant Inventory Qty', 'Variant Inventory Policy', 'Variant Fulfillment Service', 'Variant Price', 'Variant Compare At Price', 'Variant Requires Shipping', 'Variant Taxable', 'Image Src', 'Image Position', 'Image Alt Text', 'Gift Card', 'SEO Title', 'SEO Description', 'Status']
INTRO = ['{n} is a simple, practical way to make everyday life a little easier. It is designed for {u}.', 'Looking for something useful for {u}? {n} keeps things simple and does one job well.', 'Meet {n}: a small upgrade with a clear purpose, made for {u}.']
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
os.makedirs(f'{HERE}/dist/listings', exist_ok=True)
rows = []
n = 0
for cat, items in G.items():
    for (name, price, tags, b1, b2, b3, use, spec) in items:
        n += 1
        body = f"<p>{INTRO[n % 3].format(n=name, u=use)}</p><ul><li>{b1}</li><li>{b2}</li><li>{b3}</li></ul><p><strong>Details:</strong> {spec}.</p><p><strong>Shipping and returns:</strong> ships with tracking in 2-3 business days; delivery times are shown at checkout. 30-day returns for damaged or not-as-described items.</p>"
        h = slug(name)
        rows.append({'Handle': h, 'Title': name, 'Body (HTML)': body, 'Vendor': 'Your Store', 'Product Category': '', 'Type': cat, 'Tags': ', '.join(tags.split(',') + [cat.lower()]), 'Published': 'FALSE', 'Option1 Name': 'Title', 'Option1 Value': 'Default Title', 'Variant SKU': f'SKU-{n:03d}', 'Variant Grams': '300', 'Variant Inventory Tracker': '', 'Variant Inventory Qty': '', 'Variant Inventory Policy': 'continue', 'Variant Fulfillment Service': 'manual', 'Variant Price': f'{price:.2f}', 'Variant Compare At Price': '', 'Variant Requires Shipping': 'TRUE', 'Variant Taxable': 'TRUE', 'Image Src': '', 'Image Position': '', 'Image Alt Text': name, 'Gift Card': 'FALSE', 'SEO Title': f'{name} | Your Store'[:70], 'SEO Description': f'{b1}. {b2}. Great for {use}.'[:155], 'Status': 'draft'})
with open(f'{HERE}/dist/listings/shopify-products-60.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print(len(rows), 'listings')
