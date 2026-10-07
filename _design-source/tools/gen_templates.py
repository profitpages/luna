"""Builds Luna's JSON templates + header/footer groups from section presets (Canva copy).
Run: python _design-source/tools/gen_templates.py   (QA demo templates index.sections-demo*.json are git-ignored)."""
import json, os, re, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def schema(name):
    t = open(f'sections/{name}.liquid', encoding='utf-8').read()
    return json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])


def sec(name, preset=None, settings=None, blocks=None):
    sc = schema(name)
    pr = None
    if sc.get('presets'):
        pr = next((p for p in sc['presets'] if p['name'] == preset), None) if preset else sc['presets'][0]
        assert pr is not None or preset is None, (name, preset, [p['name'] for p in sc['presets']])
    st = dict(pr.get('settings', {})) if pr else {}
    st.update(settings or {})
    st = {k: v for k, v in st.items() if v is not None}
    defs = {x['id']: x for x in sc.get('settings', []) if 'id' in x}
    bad = set(st) - set(defs)
    assert not bad, (name, bad)
    for k, v in st.items():
        if defs[k].get('type') == 'select': assert v in [o['value'] for o in defs[k]['options']], (name, k, v)
    out = {"type": name, "settings": st}
    bl = blocks if blocks is not None else (pr.get('blocks', []) if pr else [])
    if bl:
        btypes = {b['type']: {x['id']: x for x in b.get('settings', []) if 'id' in x} for b in sc.get('blocks', [])}
        out['blocks'] = {}; out['block_order'] = []
        for i, b in enumerate(bl, 1):
            assert b['type'] in btypes, (name, b['type'])
            bad = set(b.get('settings', {})) - set(btypes[b['type']])
            assert not bad, (name, b['type'], bad)
            for k, v in b.get('settings', {}).items():
                d = btypes[b['type']][k]
                if d.get('type') == 'select': assert v in [o['value'] for o in d['options']], (name, b['type'], k, v)
            bid = f"{b['type'].replace('@', '')}_{i}"
            out['blocks'][bid] = {"type": b['type'], "settings": b.get('settings', {})}
            out['block_order'].append(bid)
    return out


def write(path, secs, layout=None):
    assert len(secs) <= 25, path
    d = {"sections": {k: v for k, v in secs}, "order": [k for k, _ in secs]}
    if layout: d = {"layout": layout, **d}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(d, open(path, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)


for f in glob.glob('templates/*.json') + glob.glob('templates/customers/*.json'):
    os.remove(f)

ALL = '/collections/all'
BEST = '/collections/all?sort_by=best-selling'
NEW = '/collections/all?sort_by=created-descending'
cat = lambda title: {"type": "collection", "settings": {"title": title}}
quote = lambda q: {"type": "testimonial", "settings": {"stars": 5, "quote": q, "author": "Customer name", "detail": "Verified buyer"}}

# ---------- HOME (Canva order) ----------
quote_s = lambda q: {"type": "testimonial", "settings": {"stars": 5, "quote": q, "author": "Customer name", "detail": "Verified buyer"}}
benefit = lambda t: {"type": "item", "settings": {"icon": "none", "title": t, "text": ""}}
write('templates/index.json', [
    ("hero", sec('luna-hero')),
    ("benefits", sec('trust-bar', settings={"show_icons": False, "caps": True, "full_width": True, "color_scheme": "scheme-6"}, blocks=[
        benefit("Squat-proof fabric"), benefit("Four-way stretch"), benefit("Moisture-wicking comfort"), benefit("Free shipping $75+")])),
    ("movement", sec('movement-tabs')),
    ("collection", sec('featured-products', settings={"kicker": "The edit", "heading": "Leggings that hold their own", "text": "", "heading_align": "left",
        "link_label": "Build your set", "link": "#bundle", "link_position": "header", "limit": 4, "columns": 4, "layout": "grid", "card_style": "plain",
        "image_ratio": "portrait", "card_button": "solid", "quick_add_position": "below", "show_rating": True, "color_scheme": "scheme-2"})),
    ("spotlight", sec('spotlight-panel')),
    ("fit_finder", sec('fit-finder')),
    ("editorial", sec('image-with-text', settings={"layout": "card", "image_side": "left", "placeholder_art": "sofa", "min_height": 440, "kicker": "LUNA in motion", "kicker_plain": True,
        "heading": "From studio to street", "text": "<p>Pieces that perform beautifully in practice and look right at home wherever the rest of your day takes you.</p>",
        "button_label": "See the edit", "button_link": ALL, "button_style": "solid", "color_scheme": "scheme-6", "section_scheme": "scheme-1"})),
    ("technology", sec('icon-columns', settings={"style": "cards", "align": "left", "bordered": False, "kicker": "Built into every layer",
        "heading": "Fabric that works quietly hard", "color_scheme": "scheme-2"}, blocks=[
        {"type": "column", "settings": {"icon": "shield-check", "title": "Squat-proof", "text": "Dense enough for confidence, light enough to forget you're wearing it."}},
        {"type": "column", "settings": {"icon": "move", "title": "Four-way stretch", "text": "Responsive recovery that follows your full range of motion."}},
        {"type": "column", "settings": {"icon": "wind", "title": "Breathable knit", "text": "Moisture-managing fibres keep your temperature comfortably balanced."}},
        {"type": "column", "settings": {"icon": "refresh", "title": "Durable recovery", "text": "Built to bounce back, wash after wash and wear after wear."}}])),
    ("shades", sec('shade-picker')),
    ("fit_chart", sec('fit-chart')),
    ("reviews", sec('testimonials', settings={"layout": "cards", "kicker": "Worn, loved, repeated", "heading": "What the community says", "text": "", "color_scheme": "scheme-1"}, blocks=[
        quote_s("Add a real customer quote here — how the waistband felt, where they wore them."),
        quote_s("Swap in a second genuine review: fit, fabric, the class they took."),
        quote_s("A third customer voice works well. Keep it to one or two sentences.")])),
    ("community", sec('community-wall')),
    ("bundle", sec('bundle-builder')),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "The LUNA list", "heading": "Get first access to new drops",
        "text": "<p>New colour stories, limited edits, and a little movement inspiration — delivered with intention.</p>", "placeholder": "Email address",
        "button_label": "Join the list", "consent": "", "color_scheme": "scheme-4"})),
])

# ---------- PRODUCT (Canva order) ----------
coll = lambda h, src, c, o=False: {"type": "collapsible", "settings": {"heading": h, "source": src, "content": c, "open": o}}
main_blocks = [
    {"type": "kicker", "settings": {"source": "collection"}},
    {"type": "title"},
    {"type": "rating"},
    {"type": "price", "settings": {"show_stock": False, "show_rating": False}},
    {"type": "description", "settings": {"words": 30}},
    {"type": "variant_picker", "settings": {"label_prefix": "Select your", "size_guide_option": "Size", "size_guide_label": "Find my size", "size_guide_title": "Find your fit",
        "size_guide_text": "<p>Between sizes? Choose your usual size for a sculpted fit, or size up for a more relaxed everyday feel.</p><ul><li>XS — waist 24–26\" · hip 34–36\"</li><li>S — waist 27–29\" · hip 37–39\"</li><li>M — waist 30–32\" · hip 40–42\"</li><li>L — waist 33–35\" · hip 43–45\"</li><li>XL — waist 36–38\" · hip 46–48\"</li></ul>"}},
    {"type": "inventory", "settings": {"show_in_stock": False, "in_stock_text": "", "threshold": 5}},
    {"type": "buy_buttons", "settings": {"inline_qty": True, "show_buy_now": True, "show_wishlist": False}},
    {"type": "reassurance", "settings": {"text_1": "Squat-proof", "icon_1": "shield-check", "text_2": "Four-way stretch", "icon_2": "move",
        "text_3": "Moisture-wicking", "icon_3": "droplets", "text_4": "Free returns", "icon_4": "return", "color_scheme": "scheme-1"}},
    {"type": "delivery", "settings": {"card_title": "Delivery & returns", "shipping_title": "Free shipping", "shipping_text": "On orders over $75",
        "delivery_title": "Delivery", "returns_title": "Returns", "returns_text": "Free returns within 30 days", "details_label": "Shipping details"}},
    coll("Fabric & feel", "materials", "<p>Buttery-soft recycled nylon and elastane with an opaque, peach-skin finish.</p>"),
    coll("Fit & compression", "custom", "<p>High rise with supportive medium compression. Designed to hug without restricting.</p>"),
    coll("Care instructions", "care", "<p>Cold machine wash inside out. Skip fabric softener and hang dry to protect the fibres.</p>"),
    coll("Shipping & returns", "custom", "<p>Try them at home. Unworn pieces with tags are eligible for complimentary returns within 30 days.</p>"),
]
write('templates/product.json', [
    ("main", sec('main-product', settings={"show_breadcrumb": True, "sticky_bar": True, "thumbs_position": "left", "lifestyle_first": False, "show_badge": False,
        "show_wishlist": False, "enable_zoom": True, "zoom_hint": "Tap to zoom", "stage_chip": "", "show_float": False}, blocks=main_blocks)),
    ("features", sec('multicolumn', 'Multicolumn', settings={"kicker": "Designed in motion", "heading": "Quiet details. Serious performance.", "text": "", "heading_align": "left",
        "link_label": "", "style": "image", "image_ratio": "landscape", "columns": 3, "align": "left", "mobile_swipe": True, "button_label": "", "color_scheme": "scheme-3"}, blocks=[
        {"type": "column", "settings": {"title": "Sculpting waistband", "text": "<p>A doubled-over, no-dig band smooths and stays exactly where you put it.</p>", "link_label": ""}},
        {"type": "column", "settings": {"title": "Hidden waistband pocket", "text": "<p>A discreet interior pocket holds your key or card while you move freely.</p>", "link_label": ""}},
        {"type": "column", "settings": {"title": "Ankle-length 7/8 cut", "text": "<p>The intentionally cropped length makes every stride feel streamlined.</p>", "link_label": ""}}])),
    ("fit_story", sec('fit-story')),
    ("reviews", sec('reviews', settings={"kicker": "Community notes", "heading": "Loved in every direction.", "write_label": "Write a review", "color_scheme": "scheme-3"})),
    ("complete", sec('frequently-bought', settings={"kicker": "Build your set", "heading": "Complete the look", "color_scheme": "scheme-1"})),
    ("recommendations", sec('product-recommendations', settings={"intent": "related", "kicker": "Keep exploring", "heading": "You may also like", "limit": 6, "columns": 3,
        "layout": "carousel", "card_style": "boxed", "image_ratio": "portrait", "card_button": "solid", "show_quick_add": True, "color_scheme": "scheme-3"})),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-1"})),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "LUNA letters", "heading": "Get first access to new drops.",
        "text": "<p>New colourways, movement notes, and the occasional very good offer.</p>", "placeholder": "Email address",
        "button_label": "Join the list", "consent": "", "color_scheme": "scheme-5"})),
])

# ---------- COLLECTION (Canva order) ----------
catlink = lambda l: {"type": "link", "settings": {"label": l}}
write('templates/collection.json', [
    ("banner", sec('collection-banner')),
    ("categories", sec('category-bar', settings={"color_scheme": "scheme-1"}, blocks=[catlink(l) for l in ['All leggings', 'Everyday', 'Training', 'Studio', 'Lounge', 'New arrivals']])),
    ("grid", sec('main-collection', settings={"filter_layout": "sidebar", "columns": 4, "columns_mobile": "2", "card_style": "plain", "image_ratio": "portrait",
        "quick_add_position": "below", "per_page": 12, "load_more": True, "show_density": False, "open_filters": 4, "color_scheme": "scheme-1"}, blocks=[
        {"type": "promo", "settings": {"style": "split", "position": 9, "width": "full", "kicker": "Studio to street", "heading": "One legging. Every plan.",
            "text": "<p>Sculpting support that softens into your day — from the first stretch to the last stop.</p>", "link_label": "Shop the edit", "link": NEW, "color_scheme": "scheme-5"}}])),
    ("fits", sec('fit-compare')),
    ("recent", sec('recently-viewed', settings={"kicker": "Complete the rotation", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-3"})),
    ("newsletter", sec('newsletter', settings={"layout": "split", "field_style": "box", "kicker": "From the studio first", "heading": "Get first access to new drops",
        "text": "<p>New colors, considered sets and limited releases — delivered softly to your inbox.</p>", "placeholder": "Email address",
        "button_label": "Join the list", "consent": "", "color_scheme": "scheme-5"})),
])

# ---------- Other pages ----------
write('templates/list-collections.json', [("main", sec('main-list-collections', settings={"kicker": "Discover LUNA FLEX", "heading": "All collections", "tile_link_label": "Explore →"}))])
write('templates/cart.json', [("main", sec('main-cart')),
    ("also", sec('featured-products', settings={"kicker": "", "heading": "You might also like", "heading_align": "left", "link_label": "", "limit": 4, "columns": 4, "card_style": "boxed", "image_ratio": "portrait"}))])
write('templates/search.json', [("main", sec('main-search'))])
write('templates/page.json', [("main", sec('main-page'))])
write('templates/page.contact.json', [("main", sec('main-page')), ("form", sec('contact-form')), ("stores", sec('boutiques'))])
write('templates/page.wishlist.json', [("main", sec('main-wishlist'))])
write('templates/blog.json', [("main", sec('main-blog'))])
write('templates/article.json', [("main", sec('main-article')),
    ("journal", sec('blog-posts', settings={"heading": "More from the journal", "kicker": "Keep reading", "link_label": ""}))])
write('templates/404.json', [("main", sec('main-404')),
    ("best", sec('featured-products', settings={"kicker": "While you're here", "heading": "Best Sellers", "heading_align": "left", "link_label": "", "card_style": "boxed", "image_ratio": "portrait", "limit": 4, "columns": 4}))])
write('templates/password.json', [("main", sec('main-password'))], layout='password')
for n, s in [("login", "main-login"), ("register", "main-register"), ("account", "main-account"), ("order", "main-order"),
             ("addresses", "main-addresses"), ("activate_account", "main-reset-password"), ("reset_password", "main-reset-password")]:
    write(f'templates/customers/{n}.json', [("main", sec(s))])

# ---------- QA demo pages ----------
optional = [s for s in sorted(os.path.basename(f)[:-7] for f in glob.glob('sections/*.liquid'))
            if not s.startswith('main-') and s not in ('header', 'footer', 'announcement-bar', 'cart-drawer', 'cart-icon-bubble',
               'predictive-search', 'quick-add', 'card-render', 'cart-recommendations')]
entries = []
for n in optional:
    sc = schema(n)
    if not sc.get('presets'): continue
    eo = sc.get('enabled_on')
    if eo and 'index' not in eo.get('templates', []): continue
    for p in sc['presets']:
        key = re.sub(r'[^a-z0-9]+', '_', (n + '_' + p['name']).lower())[:40]
        entries.append((key, sec(n, p['name'])))
for i in range(0, len(entries), 25):
    write(f'templates/index.sections-demo{"" if i == 0 else "-" + str(i // 25 + 1)}.json', entries[i:i + 25])
print('demo sections:', len(entries))

# ---------- Header & footer groups ----------
hg = {"type": "header", "name": "Header group", "sections": {
    "announcement": {"type": "announcement-bar", "blocks": {
        "a1": {"type": "announcement", "settings": {"text": "Free shipping on orders over $75", "link": "", "icon": "sparkle"}},
        "a2": {"type": "announcement", "settings": {"text": "New colour stories, every season", "link": "", "icon": "return"}}},
        "block_order": ["a1", "a2"], "settings": {"enable": True, "color_scheme": "scheme-5", "caps": False, "interval": 5}},
    "header": {"type": "header", "settings": {"menu": "main-menu", "logo_position": "left", "nav_style": "plain", "sticky": True, "mega_images": True, "cart_style": "icon",
        "show_search": True, "show_account": True, "show_wishlist": True, "color_scheme": "scheme-1", "menu_scheme": "scheme-1",
        "sheet_note": "Free shipping on orders over $75."}}},
    "order": ["announcement", "header"]}
json.dump(hg, open('sections/header-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
fg = {"type": "footer", "name": "Footer group", "sections": {"footer": {"type": "footer", "blocks": {
    "shop": {"type": "menu", "settings": {"heading": "Shop", "menu": "main-menu"}},
    "help": {"type": "menu", "settings": {"heading": "Help", "menu": "footer"}},
    "about": {"type": "menu", "settings": {"heading": "About", "menu": "footer"}},
    "contact": {"type": "newsletter", "settings": {"heading": "Join the list", "text": "<p>New colour stories, limited edits and movement notes.</p>"}}},
    "block_order": ["shop", "help", "about", "contact"],
    "settings": {"color_scheme": "scheme-6", "blurb": "<p>Considered activewear for the way you actually move.</p>", "show_social": True,
                 "show_country": True, "show_language": True, "show_policies": True, "show_payment": True}},
    "welcome": sec('welcome-popup')}, "order": ["footer", "welcome"]}
json.dump(fg, open('sections/footer-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print(sorted(os.listdir('templates')))
