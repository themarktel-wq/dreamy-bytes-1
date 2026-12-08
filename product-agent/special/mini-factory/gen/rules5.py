# exec'd inside build_batch namespace: batch-4 rules
SEASON_N = {'kiryana-general-store', 'instagram-clothing-seller', 'stationery-book-shop', 'hardware-shop', 'jewellery-seller', 'perfume-attar-seller', 'fabric-cloth-merchant', 'beauty-parlour', 'tailor', 'bakery-owner', 'mithai-sweets-shop', 'gift-shop', 'toy-shop', 'shoe-shop', 'electronics-shop', 'cosmetics-seller', 'tuck-shop-owner', 'agri-input-shop', 'online-grocery', 'frozen-food-seller', 'dairy-shop', 'home-baker', 'cafe-owner', 'ice-cream-parlour', 'florist', 'event-decorator', 'makeup-artist', 'mehndi-artist', 'cattle-trader', 'mobile-accessories-shop', 'furniture-shop', 'thrift-seller'}
COMM = G('community') | {'society-apartment-committee'}
ONLY.update({
 'ielts-band-tracker': {'ielts-candidate', 'student-abroad-applicant', 'visa-applicant', 'scholarship-applicant', 'nursing-student', 'fresh-graduate', 'mbbs-student', 'bba-mba-student', 'computer-science-student'},
 'abroad-application-tracker': {'student-abroad-applicant', 'scholarship-applicant', 'ielts-candidate', 'bba-mba-student', 'engineering-undergrad', 'computer-science-student', 'law-student', 'mbbs-student', 'nursing-student', 'ca-acca-student', 'fresh-graduate'},
 'visa-document-tracker': {'visa-applicant', 'student-abroad-applicant', 'gulf-job-applicant', 'umrah-hajj-traveller', 'travel-agent', 'scholarship-applicant', 'gulf-expat-sending-money-home'},
 'sop-statement-worksheet': {'student-abroad-applicant', 'scholarship-applicant', 'bba-mba-student', 'computer-science-student', 'engineering-undergrad', 'law-student', 'mbbs-student', 'nursing-student', 'fresh-graduate', 'ielts-candidate'},
 'tax-year-income-summary': {'upwork-freelancer', 'fiverr-seller', 'virtual-assistant', 'graphic-designer', 'web-developer', 'video-editor', 'content-writer', 'social-media-manager', 'youtuber', 'tiktok-creator', 'instagram-creator', 'photographer', 'etsy-seller', 'daraz-seller', 'instagram-clothing-seller', 'online-course-instructor', 'podcaster', 'blogger'},
 'net-metering-tracker': {'solar-net-metering-owner', 'solar-installer', 'landlord-rental-owner', 'joint-family-household', 'hostel-owner', 'marquee-banquet-owner', 'society-apartment-committee'},
 'donation-register': COMM | {'school-principal-admin', 'academy-coaching-centre-owner', 'online-quran-tutor'}, 'volunteer-roster': COMM | {'birthday-party-planner', 'corporate-event-organiser'}, 'fund-utilization-tracker': COMM,
 'milk-collection-ledger': {'dairy-farmer', 'dairy-shop'}, 'poultry-flock-log': {'poultry-farmer'}, 'crop-expense-planner': {'crop-farmer', 'vegetable-grower', 'orchard-owner'}, 'livestock-ledger': {'cattle-trader', 'dairy-farmer'},
 'ramadan-30day-planner': {'ramadan-household', 'homemaker', 'working-mother', 'joint-family-household', 'hostel-student', 'new-parent', 'fresh-graduate', 'newlyweds'},
 'new-year-goals-planner': {'fresh-graduate', 'job-seeker', 'upwork-freelancer', 'fiverr-seller', 'youtuber', 'tiktok-creator', 'instagram-creator', 'home-baker', 'instagram-clothing-seller', 'gym-owner', 'personal-trainer', 'student-abroad-applicant', 'ca-acca-student', 'css-aspirant', 'mdcat-aspirant', 'marathon-runner', 'weight-loss-beginner', 'homemaker', 'working-mother'},
 'season-promo-calendar': SEASON_N, 'exam-season-countdown': STUD | {'css-aspirant', 'government-job-aspirant', 'ielts-candidate', 'student-abroad-applicant'},
 'wallet-agent-ledger': {'mobile-wallet-agent', 'mobile-accessories-shop', 'kiryana-general-store', 'printing-photocopy-shop', 'internet-cafe-owner', 'stationery-book-shop', 'tuck-shop-owner'}, 'driving-lesson-tracker': {'driving-instructor'}, 'water-delivery-log': {'water-ro-plant', 'dairy-shop', 'online-grocery'},
 'maintenance-charges-tracker': {'society-apartment-committee', 'hostel-owner', 'landlord-rental-owner'},
})
for _t, _a in {'udhaar-ledger': {'agri-input-shop', 'tuck-shop-owner', 'dairy-shop', 'water-ro-plant', 'internet-cafe-owner', 'mobile-wallet-agent'}, 'stock-sheet': {'agri-input-shop', 'tuck-shop-owner'}, 'wastage-log': {'dairy-shop', 'tuck-shop-owner', 'agri-input-shop'},
               'daily-cash-book': set(), 'pricing-calculator': {'agri-input-shop', 'tuck-shop-owner', 'dairy-shop'}, 'break-even-calculator': {'water-ro-plant', 'internet-cafe-owner', 'driving-instructor', 'tuck-shop-owner', 'agri-input-shop', 'mobile-wallet-agent'}, 'income-expense-ledger': {'water-ro-plant', 'internet-cafe-owner', 'tuck-shop-owner', 'agri-input-shop', 'mobile-wallet-agent', 'dairy-shop'},
               'monthly-budget': set(), 'kids': set()}.items():
    if _a: ONLY[_t] = set(ONLY.get(_t, set())) | _a
for _t in ONLY: ONLY[_t] = {n_ for n_ in ONLY[_t] if n_ in NICHES}
BATCH5 = {c: 80 for c in ('Study and Education', 'Career and Resume', 'Budget and Finance', 'Home and Family', 'Business Templates and Forms', 'Planners', 'Operations and Inventory', 'Sales and Customer', 'Checklists', 'Health Fitness and Meal', 'Trackers', 'Printables for Kids', 'Events and Weddings', 'Content and Social Media', 'Cheat Sheets and Quick References')}
NOT['vaccination-schedule'] = set(NOT.get('vaccination-schedule', set())) | {'hostel-student', 'gulf-job-applicant'}
# batch-5 post-filter (nonsense combos removed after review)
for _t, _n in (('vaccination-schedule', {'working-mother', 'homemaker'}),):
    NOT[_t] = set(NOT.get(_t, set())) | _n
