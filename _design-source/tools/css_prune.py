"""Removes CSS for the swim-only sections that were pruned from the fork (blocks + their responsive lines)."""
import os, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def drop_blocks(path, names):
    t = open(path, encoding='utf-8').read()
    for n in names:
        m = re.search(r'/\* ---------- ' + re.escape(n) + r' ---------- \*/\n.*?(?=/\* ---------- )', t, re.S)
        if m: t = t[:m.start()] + t[m.end():]
    return t

def drop_lines(t, prefixes):
    out = []
    for line in t.split('\n'):
        s = line.strip()
        if any(s.startswith(p) for p in prefixes): continue
        out.append(line)
    return '\n'.join(out)

p = 'assets/section-luna.css'
t = drop_blocks(p, ['Sun hero', 'Shoreline cards'])
t = drop_lines(t, ['.sunhero', '.shore', '.has-motion .shore', '.has-motion .sunhero', '@keyframes sun-float'])
t = t.replace('   Sunkissed sections: sun hero, shoreline cards, slab story,', '   Luna sections: slab story,')
open(p, 'w', encoding='utf-8', newline='\n').write(t)

p = 'assets/section-luna-more.css'
t = drop_blocks(p, ['Coverage finder', 'Postcard edits', 'Packing list', 'Wet & dry'])
t = drop_lines(t, ['.covf', '.postc', '.packl', '.wetdry', '@keyframes covf-in', '@media (prefers-reduced-motion: reduce) { .covf'])
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print(open('assets/section-luna.css', encoding='utf-8').read().count('{'), open(p, encoding='utf-8').read().count('{'))
