import json, sys, datetime
OUT = sys.argv[1]; N = json.load(open(OUT + '/names.json'))
now = datetime.datetime.now(datetime.timezone.utc)
ago = lambda h: (now - datetime.timedelta(hours=h)).strftime('%Y-%m-%dT%H:%M:%S.000Z')
def row(i, **kw):
    r = dict(order_id=i, name='Ali Raza', phone='0300-1234567', address='House 12 Street 5 Gulshan Karachi', city='Karachi', product='Linen Kurta', amount=4500, status='', sent_at='', phone_clean='', confirmed_at='', reason='', flag=''); r.update(kw); return r
T = []
def t(slug, title, rows, sample=None, expect=(), notexpect=(), contains=()):
    T.append(dict(file=N[slug], title=title, sample=sample or {}, query={}, mocks={'Read Orders': rows}, expect=list(expect), notexpect=list(notexpect), contains=[list(c) for c in contains], trigger='x'))
S = 'send-confirmations'
t(S, 'new order: Roman Urdu confirmation, phone normalised, marked awaiting', [row('O1')], expect=['Send WhatsApp (disabled until credentials)', 'Mark awaiting'], notexpect=['Alert owner: bad phone'], contains=[('Mark awaiting', '"phone_clean":"+923001234567"'), ('Mark awaiting', '"status":"awaiting"'), ('Send WhatsApp (disabled until credentials)', 'Assalam o alaikum Ali'), ('Send WhatsApp (disabled until credentials)', 'order O1'), ('Send WhatsApp (disabled until credentials)', 'Rs 4500'), ('Send WhatsApp (disabled until credentials)', '923001234567')])
t(S, 'status "new" also counts as new', [row('O1', status='new')], expect=['Mark awaiting'])
for p, label in [('+92 300 1234567', '+92 with spaces'), ('0092-300-1234567', '0092 prefix'), ('3001234567', 'ten digits'), ('92 300 1234567', '92 prefix')]:
    t(S, 'phone format ' + label + ' normalised to +923001234567', [row('O1', phone=p)], expect=['Mark awaiting'], contains=[('Mark awaiting', '"phone_clean":"+923001234567"')])
t(S, 'landline is rejected: owner alert, status bad-phone, no message', [row('O2', phone='021-1234567')], expect=['Alert owner: bad phone', 'Mark bad phone'], notexpect=['Send WhatsApp (disabled until credentials)', 'Mark awaiting'], contains=[('Mark bad phone', '"status":"bad-phone"'), ('Alert owner: bad phone', 'invalid phone number')])
t(S, 'empty phone rejected', [row('O3', phone='')], expect=['Mark bad phone'], notexpect=['Mark awaiting'])
t(S, 'already awaiting / confirmed / cancelled rows are not messaged again', [row('O4', status='awaiting'), row('O5', status='confirmed'), row('O6', status='cancelled'), row('O7', status='no-reply')], notexpect=['Send WhatsApp (disabled until credentials)', 'Mark awaiting', 'Mark bad phone'])
t(S, 'two new orders in one run', [row('O8'), row('O9', name='Sana Malik', phone='0321-7654321')], expect=['Mark awaiting'], contains=[('Mark awaiting', '"order_id":"O8"'), ('Mark awaiting', '"order_id":"O9"'), ('Send WhatsApp (disabled until credentials)', 'Assalam o alaikum Sana')])
t(S, 'blank order_id rows and empty sheet are skipped', [row(''), {}], notexpect=['Send WhatsApp (disabled until credentials)', 'Mark awaiting'])
R = 'customer-reply'
aw = [row('A1', status='awaiting', sent_at=ago(2), phone_clean='+923001234567'), row('A2', status='awaiting', sent_at=ago(30), phone_clean='+923001234567', name='Old Order'), row('A3', status='awaiting', sent_at=ago(1), phone='0321-7654321', phone_clean='+923217654321', name='Sana Malik')]
t(R, 'YES confirms the most recent awaiting order for that phone and thanks in Roman Urdu', aw, {'from': '+923001234567', 'text': 'YES'}, expect=['Update order status', 'Reply by WhatsApp (disabled until credentials)'], notexpect=['Unmatched reply', 'Forward reply'], contains=[('Update order status', '"order_id":"A1"'), ('Update order status', '"status":"confirmed"'), ('Reply by WhatsApp (disabled until credentials)', 'Shukriya Ali, order A1 confirm ho gaya')])
t(R, 'Roman Urdu "haan ji" confirms', aw, {'from': '923001234567', 'text': 'Haan ji'}, expect=['Update order status'], contains=[('Update order status', '"status":"confirmed"')])
t(R, 'NO cancels and logs the customer reason', aw, {'from': '+923217654321', 'text': 'nahi, mujhe nahi chahiye'}, expect=['Update order status'], contains=[('Update order status', '"status":"cancelled"'), ('Update order status', 'customer replied: nahi, mujhe nahi chahiye'), ('Update order status', '"order_id":"A3"'), ('Reply by WhatsApp (disabled until credentials)', 'cancel kar diya gaya')])
t(R, 'Twilio style payload (Body / From whatsapp:+92...)', aw, {'From': 'whatsapp:+923001234567', 'Body': 'ok'}, expect=['Update order status'], contains=[('Update order status', '"status":"confirmed"')])
t(R, 'WhatsApp Cloud API native webhook payload', aw, {'entry': [{'changes': [{'value': {'messages': [{'from': '923217654321', 'text': {'body': 'Yes'}}]}}]}]}, expect=['Update order status'], contains=[('Update order status', '"order_id":"A3"')])
t(R, 'other text is forwarded to the owner and the order is not changed', aw, {'from': '+923001234567', 'text': 'Can you deliver tomorrow?'}, expect=['Forward reply'], notexpect=['Update order status'], contains=[('Forward reply', 'Can you deliver tomorrow?')])
t(R, 'reply from unknown number', aw, {'from': '+923331112222', 'text': 'YES'}, expect=['Unmatched reply'], notexpect=['Update order status'])
t(R, 'reply for an already confirmed order is not matched', [row('A9', status='confirmed', phone_clean='+923001234567')], {'from': '+923001234567', 'text': 'YES'}, expect=['Unmatched reply'], notexpect=['Update order status'])
t(R, 'empty body', aw, {}, expect=['Unmatched reply'], notexpect=['Update order status'])
C = 'no-reply-check'
t(C, 'awaiting for 8 hours: flagged call before dispatch and owner emailed', [row('N1', status='awaiting', sent_at=ago(8))], expect=['Update order', 'Alert owner'], contains=[('Update order', '"status":"no-reply"'), ('Update order', '"flag":"call before dispatch"'), ('Alert owner', 'Call before dispatch'), ('Alert owner', 'Ali Raza')])
t(C, 'awaiting for 3 hours: still waiting', [row('N2', status='awaiting', sent_at=ago(3))], notexpect=['Update order', 'Alert owner'])
t(C, 'autoCancel off: 40 hours is flagged, not cancelled', [row('N3', status='awaiting', sent_at=ago(40))], expect=['Update order'], contains=[('Update order', '"status":"no-reply"')])
t(C, 'confirmed, cancelled and new rows are ignored', [row('N4', status='confirmed', sent_at=ago(50)), row('N5', status='cancelled', sent_at=ago(50)), row('N6', status='')], notexpect=['Update order', 'Alert owner'])
t(C, 'awaiting with a broken sent_at is skipped, not crashed', [row('N7', status='awaiting', sent_at='yesterday')], notexpect=['Update order'])
t(C, 'empty sheet', [{}], notexpect=['Update order'])
json.dump(T, open(OUT + '/tests.json', 'w'), indent=1); print(len(T), 'tests')
