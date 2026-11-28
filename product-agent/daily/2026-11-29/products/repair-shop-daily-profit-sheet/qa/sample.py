import datetime as dt, random
TYPES = ['Screen replacement', 'Battery', 'Charging port', 'Software / data', 'Water damage', 'Diagnostic only']
PROFILE = {'Screen replacement': (140, 55, 45), 'Battery': (70, 22, 25), 'Charging port': (95, 18, 50), 'Software / data': (60, 0, 55), 'Water damage': (110, 25, 120), 'Diagnostic only': (30, 0, 25)}   # price, parts, minutes (centres)
def make():
    rng = random.Random(7); out = []; day = dt.date(2026, 11, 16); n = 1
    while day <= dt.date(2026, 11, 28):
        if day.weekday() < 6:
            for _ in range(rng.choice([2, 3, 3, 4])):
                t = rng.choice(TYPES); p, parts, mins = PROFILE[t]
                price = round(p * rng.uniform(.85, 1.2) / 5) * 5; pc = round(parts * rng.uniform(.9, 1.15), 2); m = int(round(mins * rng.uniform(.8, 1.4) / 5) * 5) or 5
                ret = 'Yes' if rng.random() < (.25 if t == 'Water damage' else .1) else 'No'
                out.append((day, 'T-%03d' % n, t, price, pc, m, ret)); n += 1
        day += dt.timedelta(days=1)
    return out
SAMPLE = make()
