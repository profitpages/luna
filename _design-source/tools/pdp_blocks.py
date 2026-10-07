"""Product page blocks for Luna: selectable reassurance icons; delivery block as the Canva "Delivery & pickup" card."""
import os, json, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'sections/main-product.liquid'
t = open(p, encoding='utf-8').read()

old = '''                {%- assign r_icons = 'truck,return,shield,gift' | split: ',' -%}
                {%- for i in (1..4) -%}
                  {%- assign key = 'text_' | append: i -%}
                  {%- if block.settings[key] != blank -%}
                    <li>{%- render 'icon', name: r_icons[forloop.index0], size: 20 -%}<span>{{ block.settings[key] | escape }}</span></li>'''
new = '''                {%- for i in (1..4) -%}
                  {%- assign key = 'text_' | append: i -%}
                  {%- assign ikey = 'icon_' | append: i -%}
                  {%- if block.settings[key] != blank -%}
                    <li>{%- if block.settings[ikey] != 'none' -%}{%- render 'icon', name: block.settings[ikey], size: 18 -%}{%- endif -%}<span>{{ block.settings[key] | escape }}</span></li>'''
if old in t:
    t = t.replace(old, new, 1)

old_d = '''              <ul class="pdp-trust" role="list" {{ block.shopify_attributes }}>'''
new_d = '''              <div class="pdp-delivery" {{ block.shopify_attributes }}>
              {%- if block.settings.card_title != blank -%}<h2 class="pdp-delivery__title">{{ block.settings.card_title | escape }}</h2>{%- endif -%}
              <ul class="pdp-trust" role="list">'''
end_d = '''                {%- if block.settings.returns_text != blank -%}
                  <li class="pdp-trust__row">{%- render 'icon', name: 'return', size: 18 -%}<div><strong>{{ block.settings.returns_title | escape }}</strong><span>{{ block.settings.returns_text | escape }}</span></div></li>
                {%- endif -%}
              </ul>'''
end_new = end_d + '''
              {%- if block.settings.details_label != blank and block.settings.details_text != blank -%}
                <details class="pdp-delivery__more"><summary>{{ block.settings.details_label | escape }}</summary><div class="rte">{{ block.settings.details_text }}</div></details>
              {%- endif -%}
              </div>'''
if 'pdp-delivery' not in t:
    assert old_d in t and end_d in t
    t = t.replace(old_d, new_d, 1).replace(end_d, end_new, 1)

m = re.search(r'{%\s*schema\s*%}(.*){%\s*endschema\s*%}', t, re.S)
j = json.loads(m.group(1))
ICONS = [('shield-check', 'Squat-proof / shield'), ('move', 'Four-way stretch'), ('droplets', 'Moisture-wicking'), ('return', 'Returns'),
         ('truck', 'Shipping'), ('wind', 'Breathable'), ('refresh', 'Recovery'), ('feather', 'Lightweight'), ('leaf', 'Leaf'),
         ('sparkle', 'Sparkle'), ('gift', 'Gift'), ('none', 'None')]
defaults = ['shield-check', 'move', 'droplets', 'return']
for b in j['blocks']:
    ids = [s.get('id') for s in b.get('settings', [])]
    if b['type'] == 'reassurance' and 'icon_1' not in ids:
        out = []
        for s in b['settings']:
            out.append(s)
            if s.get('id', '').startswith('text_'):
                n = s['id'][-1]
                out.append({"type": "select", "id": f"icon_{n}", "label": f"Icon {n}", "options": [{"value": v, "label": l} for v, l in ICONS], "default": defaults[int(n) - 1]})
        b['settings'] = out
    if b['type'] == 'delivery' and 'card_title' not in ids:
        b['settings'].insert(0, {"type": "text", "id": "card_title", "label": "Card title", "default": "Delivery & returns"})
        b['settings'] += [{"type": "text", "id": "details_label", "label": "Details label", "default": "Shipping details"},
                          {"type": "richtext", "id": "details_text", "label": "Details text", "default": "<p>Orders are packed within 1–2 business days. Free standard shipping applies automatically on qualifying orders.</p>"}]
t = t[:m.start(1)] + '\n' + json.dumps(j, indent=2, ensure_ascii=False) + '\n' + t[m.end(1):]
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok', 'pdp-delivery' in t, 'icon_1' in t)
