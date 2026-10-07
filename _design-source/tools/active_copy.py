"""Copy pass: inherited Sunkissed beachwear defaults -> Luna activewear (leggings, bras, layers)."""
import os, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
subs = [
    ('$120', '$75'), ('$150', '$75'),
    ('"Resortwear"', '"Sets"'), ('Cover-ups, totes and sun hats.', 'Sports bras, layers and bags.'),
    ('Kaftans, linen shirts and sarongs.', 'Hoodies, wraps and joggers.'),
    ('Rinse in cool fresh water after every swim.', 'Wash cold, inside out, after every session.'),
    ('Rinse in cool fresh water straight after salt or chlorine.', 'Wash cold and inside out to protect the fibres.'),
    ('"Rinse"', '"Turn inside out"'), ('Hand wash with a mild detergent — never the machine.', 'Use a gentle cycle and skip fabric softener.'),
    ('"Wash gently"', '"Skip the softener"'), ('Press out water in a towel and dry flat, never wrung.', 'Hang or lay flat to dry — never the tumble dryer.'),
    ('"Dry flat"', '"Air dry"'), ('Dry and store away from direct sun to keep colour rich.', 'Store folded, away from heat, to keep the stretch.'),
    ('"Keep in shade"', '"Store cool"'), ('"Swim care"', '"Care"'), ('Make it last all summer', 'Make every pair last'),
    ('Full care guide', 'Full care guide'),
    ('Check the spelling or try a broader word, like “bikini” or “cover-up”.', 'Check the spelling or try a broader word, like “legging” or “bra”.'),
    ('Search bikinis, one-pieces, cover-ups…', 'Search leggings, sports bras, sets…'),
    ('"Bikinis"', '"Leggings"'), ('The resort edit', 'The studio edit'), ('Designed for your next escape', 'Designed for your next session'),
    ('From first swim to last-light dinners', 'From first stretch to last stop'),
    ('Less fuss. More salt on your skin.', 'Less fuss. More movement.'),
    ('We make sun-ready layers for slow starts, long swims, and last-light dinners. Every cut is considered for a confident, effortless fit.',
     'We make sculpting layers for early classes, long walks and everything in between. Every cut is considered for a confident, effortless fit.'),
    ('The LUNA mood', 'The LUNA way'),
    ('The material story is softer on skin — and shore.', 'The fabric story: soft on skin, strong in motion.'),
    ('Made for salt, sun, and a second life.', 'Recycled yarns, made to move.'),
    ('sun-smart fabric protection', 'squat-proof opacity'), ('"UPF 50+"', '"100%"'), ('recycled nylon shell', 'recycled nylon'),
    ('From the coast', 'In motion'), ('The LUNA journal', 'The LUNA journal'),
    ('Barefoot mornings', 'Early reformer'), ('Beach club ease', 'Studio to street'), ('Blue hour', 'Golden hour run'),
    ('Packed for pleasure', 'Weekend walks'), ('Last light', 'Cool-down'), ('Palm print', 'Off duty'),
    ('Seen by the sea', 'Seen in motion'), ('"#LunaFlex"', '"@lunaflex"'),
    ('Take 15% off your first sun-soaked order', 'Get first access to new drops'),
    ('<p>Sign up for first looks, fit notes, and coastal dispatches. No noise, just the good part.</p>', '<p>New colour stories, limited edits, and a little movement inspiration — delivered with intention.</p>'),
    ('"Unlock 15%"', '"Join the list"'), ('"A little something for your inbox"', '"The LUNA list"'),
    ('"Swim"', '"Leggings"'), ('Sculpting cuts for long swims.', 'Sculpting support for every session.'),
    ('"Intimates"', '"Sports bras"'), ('Seamless layers that disappear under linen.', 'Hold that moves with you, never against you.'),
    ('"Resort"', '"Layers"'), ('Kaftans, shirts and sarongs for last light.', 'Hoodies and wraps for the walk home.'),
    ('Totes, hats and everything for the sand.', 'Bags, socks and the little extras.'),
    ('Endless summer', 'Every move'), ('Every shade of escape', 'Find your movement'),
    ('<p>Swim, intimates and resort layers for every shade of escape.</p>', '<p>Leggings, sports bras and easy layers for every kind of day.</p>'),
    ('<p>Sculpting swim, seamless layers and easy linen for the new season.</p>', '<p>Sculpting leggings, supportive bras and easy layers for the new season.</p>'),
    ('Sculpting swim, seamless layers and easy linen.', 'Sculpting leggings, supportive bras and easy layers.'),
    ('Chlorine resistant\\nQuick drying\\nUPF 50+ fabric', 'Squat-proof\\nFour-way stretch\\nMoisture-wicking'),
    ('bikinis, one-pieces, cover-ups, totes', 'leggings, sports bras, bike shorts, sets'),
    ('Swim, intimates and resort layers designed to work together.', 'Leggings, bras and layers designed to work together.'),
    ('The holiday edit', 'The studio edit'),
    ('Pick a top, pick a bottom, choose a size for each — sized separately, the way bodies are.', 'Pick a bra, pick a legging, choose a size for each — sized separately, the way bodies are.'),
    ('"Choose a top"', '"Choose a bra"'), ('"Choose a bottom"', '"Choose a legging"'),
    ('Tops and bottoms are sized separately.', 'Bras and leggings are sized separately.'),
    ('"Show sun orb"', '"Show orb"'), ('Beach umbrella', 'Umbrella'), ('Sun protection', 'Sun'),
    ('A fit guide made for real bodies', 'A fit guide made for real bodies'),
    ('Same colour, in and out of the water', 'Same colour, every angle'),
    ('Free shipping over $75 · 30-day try-on returns', 'Free shipping over $75 · 30-day free returns'),
]
n = 0
for f in glob.glob('sections/*.liquid') + glob.glob('snippets/*.liquid') + ['locales/en.default.json', 'config/settings_schema.json', 'config/settings_data.json']:
    t = open(f, encoding='utf-8').read()
    o = t
    for a, b in subs: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('changed', n)
