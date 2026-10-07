"""Luna foundation: color schemes, fonts, layout defaults (from the Canva 2.5D leggings tokens)."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

SCHEMES = {
    # name: bg, text, muted, accent, card, border, button, button_label, outline, shadow
    'scheme-1': ('Cloud', '#f6f4ef', '#211d20', '#62585d', '#5f294e', '#ffffff', '#ded8d3', '#351329', '#ffffff', '#351329', '#351329'),
    'scheme-2': ('Stone', '#efece7', '#211d20', '#62585d', '#5f294e', '#ffffff', '#ddd6d0', '#351329', '#ffffff', '#351329', '#351329'),
    'scheme-3': ('Sage', '#dce4d6', '#211d20', '#4f5b4d', '#486143', '#f6f4ef', '#c5d1bf', '#351329', '#ffffff', '#351329', '#2a3a27'),
    'scheme-4': ('Blush', '#eadfe1', '#211d20', '#51484d', '#5f294e', '#f6f4ef', '#d9c8cc', '#351329', '#ffffff', '#351329', '#351329'),
    'scheme-5': ('Plum', '#351329', '#ffffff', '#ece3e8', '#cfdcc7', '#4a2240', '#5f3a55', '#b8c8ad', '#22331d', '#ffffff', '#120510'),
    'scheme-6': ('Graphite', '#232427', '#ffffff', '#d9d7d5', '#b8c8ad', '#2f3034', '#44454a', '#ffffff', '#232427', '#ffffff', '#000000'),
    'scheme-7': ('Sage strong', '#b8c8ad', '#22331d', '#3d4c39', '#351329', '#e4ebdf', '#a3b597', '#351329', '#ffffff', '#22331d', '#22331d'),
    'scheme-8': ('White', '#ffffff', '#211d20', '#62585d', '#5f294e', '#f6f4ef', '#e6e1dd', '#351329', '#ffffff', '#351329', '#351329'),
}
keys = ['background', 'text', 'muted', 'accent', 'card', 'border', 'button', 'button_label', 'secondary_button_label', 'shadow']
defaults = {
    'logo_width': 150, 'wordmark_style': 'spaced', 'wordmark_font': 'heading',
    'type_heading_font': 'raleway_n8', 'type_body_font': 'dm_sans_n4', 'heading_scale': 100, 'body_scale': 100,
    'title_case': 'none', 'heading_case': 'uppercase',
    'page_width': 1280, 'section_spacing': 80, 'radius_card': 24, 'radius_image': 24, 'radius_button': 40, 'button_weight': '700',
    'animations_enable': True, 'reveal_enable': True, 'parallax_enable': True, 'depth': 6, 'shadow_intensity': 80,
    'decor_enable': False, 'float_enable': True, 'grain_enable': False, 'slab_offset': 10,
    'card_style': 'plain', 'card_ratio': 'portrait', 'card_quick_add': 'below', 'card_button': 'solid', 'card_show_type': False, 'card_show_rating': True,
    'free_shipping_threshold': 75, 'cart_reassurance': 'Free shipping over $75 · 30-day free returns', 'cart_gift_label': 'This order is a gift',
    'color_action': '#5f294e', 'color_action_label': '#ffffff', 'color_accent_button': '#b8c8ad', 'color_accent_button_label': '#22331d',
    'color_linen': '#e6e1de', 'color_blush': '#eadfe1', 'color_champagne': '#d4bacb', 'color_stars': '#5f294e',
    'color_sale': '#9b263f', 'color_sale_text': '#ffffff', 'color_badge_new': '#351329', 'color_low_stock': '#a24e3e',
    'search_suggestions': 'Leggings, Sports bras, Bike shorts, Sets',
    'swatch_enable': True,
    'swatch_map': '\n'.join([
        'Deep Plum: #351329', 'Plum: #5f294e', 'Mulberry: #6b2d5c', 'Graphite: #3c3d40', 'Charcoal: #36373b', 'Black: #1d1c1f',
        'Soft Sage: #b8c8ad', 'Sage: #b8c8ad', 'Olive: #6e7a5a', 'Cloud: #f6f4ef', 'Stone: #d8d1c9', 'Mocha: #7a5c4f',
        'Rose: #d4a5ad', 'Lilac: #c3b1d0', 'Navy: #26324a', 'White: #ffffff', 'Grey: #9a9590', 'Gray: #9a9590']),
}
labels = {'color_action': 'Button hover (plum)', 'color_linen': 'Image backdrop', 'color_blush': 'Blush', 'color_champagne': 'Orchid',
          'color_accent_button': 'Accent button (sage)'}
sp = 'config/settings_schema.json'
d = json.load(open(sp, encoding='utf-8'))
d[0]['theme_name'] = 'Luna'
d[0]['theme_author'] = 'Profit Pages'
for g in d:
    for s in g.get('settings', []):
        i = s.get('id')
        if s.get('type') == 'color_scheme_group':
            defs = {x['id']: x for x in s['definition']}
            for k, v in zip(keys, SCHEMES['scheme-1'][1:]): defs[k]['default'] = v
        if i == 'card_ratio':
            s['options'] = [{'value': 'portrait', 'label': 'Portrait 4:5 (Luna)'}, {'value': 'portrait34', 'label': 'Portrait 3:4'},
                            {'value': 'classic', 'label': 'Classic (4:4.75)'}, {'value': 'square', 'label': 'Square'}, {'value': 'tall', 'label': 'Tall 2:3'}]
        if i == 'radius_button': s['info'] = '40 = pill (Luna). 0 = square.'
        if i in defaults: s['default'] = defaults[i]
        if i in labels: s['label'] = labels[i]
json.dump(d, open(sp, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

data = {'current': dict(defaults)}
data['current'].update({'social_instagram': 'https://instagram.com', 'social_tiktok': 'https://tiktok.com', 'social_pinterest': 'https://pinterest.com'})
data['current']['color_schemes'] = {sid: {'settings': {**dict(zip(keys, v[1:])), 'background_gradient': ''}} for sid, v in SCHEMES.items()}
json.dump(data, open('config/settings_data.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
