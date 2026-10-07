"""One-off: rebrand the forked Sunkissed backbone as Luna (LUNA FLEX activewear) and prune swim-only sections."""
import os, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
for s in ['sun-hero', 'shoreline-cards', 'postcard-edits', 'packing-list', 'wet-dry']:
    p = f'sections/{s}.liquid'
    if os.path.exists(p): os.remove(p)
if os.path.exists('snippets/packing-row.liquid'): os.remove('snippets/packing-row.liquid')
ren = {'assets/sunkissed.css': 'assets/luna.css', 'assets/section-sunkissed-more.css': 'assets/section-luna-more.css',
       'assets/section-sunkissed.css': 'assets/section-luna.css', 'assets/sunkissed-harmony.css': 'assets/luna-harmony.css',
       'assets/sunkissed-sections.js': 'assets/luna-sections.js'}
for a, b in ren.items():
    if os.path.exists(a): os.replace(a, b)
files = [f for d in ('assets', 'sections', 'snippets', 'config', 'locales', 'layout', 'templates') for f in glob.glob(f'{d}/**/*', recursive=True) if os.path.isfile(f)]
subs = [('section-sunkissed-more.css', 'section-luna-more.css'), ('section-sunkissed.css', 'section-luna.css'), ('sunkissed-harmony.css', 'luna-harmony.css'),
        ('sunkissed-sections.js', 'luna-sections.js'), ("'sunkissed.css'", "'luna.css'"),
        ('SunkissedCart', 'LunaCart'), ('SunkissedFormatMoney', 'LunaFormatMoney'), ('sunkissed:', 'luna:'),
        ('@sunkissedswim', '@lunaflex'), ('sunkissedswim', 'lunaflex'), ('#Sunkissed', '#LunaFlex'),
        ('The Sunkissed journal', 'The LUNA journal'), ('The Sunkissed mood', 'The LUNA mood'), ('Welcome to Sunkissed', 'Welcome to LUNA FLEX'),
        ('Sunkissed', 'Luna'), ('SUNKISSED', 'LUNA'), ('sunkissed', 'luna')]
n = 0
for f in files:
    try: t = open(f, encoding='utf-8').read()
    except UnicodeDecodeError: continue
    o = t
    for a, b in subs: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('changed', n)
