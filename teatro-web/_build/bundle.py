#!/usr/bin/env python3
"""Inline every CSS, JS, font and image into one offline HTML file.

    python3 _build/bundle.py     ->  TEATRO-<name>.html

Kept out of git (see .gitignore) because it is a build artifact.
"""
import base64, pathlib, re
root = pathlib.Path('.')
html = (root/'index.html').read_text(encoding='utf-8')
css  = (root/'assets/css/style.css').read_text(encoding='utf-8')
js   = (root/'assets/js/app.js').read_text(encoding='utf-8')
MIME = {'.jpg':'image/jpeg','.png':'image/png','.woff2':'font/woff2','.webp':'image/webp','.svg':'image/svg+xml'}
cache={}
def data_uri(rel):
    rel=rel.lstrip('./')
    if rel not in cache:
        p=root/rel
        cache[rel]='data:%s;base64,'%MIME.get(p.suffix.lower(),'application/octet-stream')+base64.b64encode(p.read_bytes()).decode()
    return cache[rel]
css = re.sub(r'url\("\.\./(fonts/[^"]+)"\)', lambda m: 'url("%s")'%data_uri('assets/fonts/'+m.group(1).split('/')[-1]), css)
html = html.replace('<link rel="stylesheet" href="assets/css/style.css">', '<style>\n'+css+'\n</style>')
for attr in ('src','data-lightbox','href'):
    html = re.sub(r'(%s=")(assets/img/[^"]+)(")'%attr, lambda m: m.group(1)+data_uri(m.group(2))+m.group(3), html)
html = re.sub(r'<source srcset="assets/img/[^"]+" type="image/webp">', '', html)
html = re.sub(r'<link rel="icon"[^>]*>', '<link rel="icon" href="%s">'%data_uri('favicon.png'), html)
for pat in (r'<link rel="preload"[^>]*>', r'<link rel="alternate"[^>]*>', r'<link rel="canonical"[^>]*>',
            r'<link rel="manifest"[^>]*>', r'<link rel="apple-touch-icon"[^>]*>'):
    html = re.sub(pat, '', html)
for a,b in [('menu.html','#menus'),('about.html','#story'),('visit.html','#visit'),('reserve.html','#reserve'),('index.html','#top')]:
    html = html.replace('href="%s"'%a, 'href="%s"'%b)
html = re.sub(r'href="menu\.html(#[a-zA-Z]+)"', r'href="\1"', html)
html = html.replace('href="en/index.html"','href="https://ahmede2test.github.io/itqan_academy/teatro-web/en/index.html"')
html = html.replace('href="kit.html"','href="https://ahmede2test.github.io/itqan_academy/teatro-web/kit.html"')
html = html.replace('<script src="assets/js/app.js" defer></script>','<script>\n'+js+'\n</script>')
html = re.sub(r'<body([^>]*)>', r'<body\1 id="top">', html, count=1)
import re as _re
html = _re.sub(r'<meta http-equiv="Content-Security-Policy"[^>]*>',
  '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; img-src data:; font-src data:; style-src \'unsafe-inline\'; script-src \'unsafe-inline\'; base-uri \'none\'; form-action \'none\'">',
  html, count=1)
out = root/'TEATRO-موقع-كامل.html'
out.write_text(html, encoding='utf-8')
print('%s %.2f MB'%(out.name, out.stat().st_size/1048576))
