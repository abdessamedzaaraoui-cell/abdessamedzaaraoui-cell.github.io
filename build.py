"""Rebuild index.html from src/template.html and data/*.json.
Also writes ../website-preview.html (single file, portrait embedded)."""
import json, base64, pathlib
here = pathlib.Path(__file__).parent
keys = ['profile','thesis','publications','talks','posters','events','teaching','collaborations','gallery','posts']
data = {}
for k in keys:
    d = json.loads((here/'data'/f'{k}.json').read_text(encoding='utf-8'))
    data[k] = d['items'] if isinstance(d, dict) and 'items' in d else d
blob = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
html = (here/'src'/'template.html').read_text(encoding='utf-8').replace('__DATA__', blob)
(here/'index.html').write_text(html, encoding='utf-8')
import re
mime = {'.jpg':'image/jpeg','.jpeg':'image/jpeg','.png':'image/png','.webp':'image/webp','.gif':'image/gif','.mp4':'video/mp4','.pdf':'application/pdf'}
def inline(m):
    f = here/m.group(1)
    if not f.exists() or f.suffix.lower() == '.pdf': return m.group(0)
    return 'data:%s;base64,%s' % (mime.get(f.suffix.lower(),'application/octet-stream'), base64.b64encode(f.read_bytes()).decode())
prev = re.sub(r'(assets/(?:img|media)/[^"\\\s]+)', inline, html)
(here.parent/'website-preview.html').write_text(prev, encoding='utf-8')
print('built')
