"""Adds the activewear icons to every icon picker."""
import os, json, re, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def schema(t):
    m = re.search(r'{%\s*schema\s*%}(.*){%\s*endschema\s*%}', t, re.S)
    return m, json.loads(m.group(1))

def put(t, m, j):
    return t[:m.start(1)] + '\n' + json.dumps(j, indent=2, ensure_ascii=False) + '\n' + t[m.end(1):]

NEW = [('move', 'Four-way stretch'), ('droplets', 'Moisture-wicking'), ('wind', 'Breathable'), ('refresh', 'Recovery'), ('feather', 'Lightweight'), ('shield-check', 'Squat-proof'), ('return', 'Returns')]
n = 0
for p in glob.glob('sections/*.liquid'):
    t = open(p, encoding='utf-8').read()
    if '{% schema %}' not in t: continue
    m, j = schema(t)
    changed = False
    def walk(settings):
        global changed
        for s in settings:
            if s.get('type') == 'select' and s.get('id') in ('icon', 'icon_1', 'icon_2', 'icon_3', 'icon_4'):
                vals = {o['value'] for o in s['options']}
                if 'leaf' in vals or 'truck' in vals:
                    for v, l in NEW:
                        if v not in vals: s['options'].append({'value': v, 'label': l}); changed = True
    flag = [False]
    def walk2(settings):
        for s in settings:
            if s.get('type') == 'select' and str(s.get('id', '')).startswith('icon'):
                vals = {o['value'] for o in s['options']}
                if 'leaf' in vals or 'truck' in vals:
                    for v, l in NEW:
                        if v not in vals:
                            s['options'].append({'value': v, 'label': l}); flag[0] = True
    walk2(j.get('settings', []))
    for b in j.get('blocks', []): walk2(b.get('settings', []))
    if flag[0]:
        open(p, 'w', encoding='utf-8', newline='\n').write(put(t, m, j)); n += 1
print('icon pickers extended in', n, 'sections')
