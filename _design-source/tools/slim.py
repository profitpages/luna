"""Makes readable <page>.slim.html (styles + body + inline script, SVG paths collapsed) and texts.txt from the codelets."""
import os, re, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
out = []
for n in ('home', 'product', 'collection'):
    h = open(f'{n}.codelet.html', encoding='utf-8').read()
    fonts = re.findall(r'fonts\.googleapis\.com/css2\?[^"\']+', h)
    styles = '\n'.join(re.findall(r'<style[^>]*>.*?</style>', h, re.S))
    body = re.search(r'<body.*', h, re.S).group(0)
    body = re.sub(r'<script[^>]*src=[^>]*></script>', '', body)
    body = re.sub(r'<svg\b.*?</svg>', '<svg/>', body, flags=re.S)
    body = re.sub(r'\n\s*\n', '\n', body)
    open(f'{n}.slim.html', 'w', encoding='utf-8').write(f'<!-- fonts: {" | ".join(fonts)} -->\n{styles}\n{body}')
    d = json.load(open(f'{n}.json', encoding='utf-8'))
    out.append(f'===== {n}')
    out += [f'{k} | {v["text"]}' for k, v in sorted(d.items()) if v.get('text')]
open('texts.txt', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print({n: os.path.getsize(f'{n}.slim.html') for n in ('home', 'product', 'collection')})
